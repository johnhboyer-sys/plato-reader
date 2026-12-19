"""Score the Crito 43a1–44b4 runs against John's reading (john-cr43.json), over the
stretch he has reviewed.

  python3 -I score_cr43.py 43d1.2          # last token he reviewed; writes scores-cr43.json
  python3 -I score_cr43.py 43d1.2 --list   # also every unit whose Literal English differs

Built on score_ap17.py: each model's lists are pooled over the tokens of each of John's
units, so a model's split or join counts only in the "joins" column. The gold is
john_reading_dialog.py's output: units he saved, and units he passed over, which keep
the page's start reading (Opus v7 + judge, articles joined: out7ja-cr43.json). Only
units wholly inside the reviewed stretch count.

Anchoring: the page started from out7ja, so it and Opus v7 are anchored; Sonnet v7 is
the fairer test. The v7 runs predate the article ruling (John, 2026-12-15); the "a"
readings (out7a-*) have it applied by join_articles.py, so they are the ones scored.
The v6p runs predate the table and two levels; they are scored for comparison only.

Columns as score_ap17.py: reader view per unit (Literal exactly right; a wrong word lit;
a Literal word missing), then exact (all three lists), s→l (Supplied folded into Loose),
joins, and precision and recall per list.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
d = json.loads((HERE / "cr43.json").read_text())
order = [g for g, _ in d["greek"]]; pos = {g: i for i, g in enumerate(order)}
W = d["words"]; nwords = len(W); form = dict(d["greek"])
last = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else order[-1]
reviewed = set(order[:pos[last] + 1])


def load(f):
    r = json.loads((HERE / f).read_text())
    lit, loose, sup, units = {}, {}, {}, []
    for x in r["units"]:
        g = [k for k in x["g"] if k in pos]
        if len(g) > 1: units.append(tuple(g))
        for k in g:
            lit[k] = {w for w in x["lit"] if 0 <= w < nwords}
            sup[k] = {w for w in x.get("sup") or [] if 0 <= w < nwords} - lit[k]
            loose[k] = {w for w in x["loose"] if 0 <= w < nwords} - lit[k] - sup[k]
    return lit, loose, sup, units


RUNS = {"Opus v6p": "out6-cr43-claude-opus-5-5.json", "Sonnet v6p": "out6-cr43-claude-sonnet-5-5.json",
        "Opus v7a": "out7a-cr43-claude-opus-5-5.json", "Sonnet v7a": "out7a-cr43-claude-sonnet-5-5.json",
        "Opus v7a+judge": "out7ja-cr43.json"}
runs = {l: load(f) for l, f in RUNS.items()}
o, s = runs["Opus v7a"], runs["Sonnet v7a"]      # the production rule: Literal both give
runs["Opus∩Sonnet v7a"] = ({k: o[0].get(k, set()) & s[0].get(k, set()) for k in order}, {}, {}, [])

gold = json.loads((HERE / "john-cr43.json").read_text())["units"]
assert sorted((k for u in gold for k in u["g"]), key=pos.get) == order
gold = [x for x in gold if set(x["g"]) <= reviewed]
UNITS = [tuple(x["g"]) for x in gold]
G = {}
for u, x in zip(UNITS, gold):
    l = set(x["lit"]); sp = set(x["sup"]) - l
    G[u] = (l, set(x["loose"]) - l - sp, sp)
SRC = {u: x["src"] for u, x in zip(UNITS, gold)}
U = lambda m, u: set().union(*(m.get(k, set()) for k in u))


def prf(m, g):
    mp = {(u, w) for u in UNITS for w in m[u]}; gp = {(u, w) for u in UNITS for w in g[u]}
    return (len(mp & gp) / len(mp) if mp else 0), (len(mp & gp) / len(gp) if gp else 0)


def reader(ml, units):
    ex = wr = mi = 0
    for u in units:
        m, g = U(ml, u), G[u][0]
        ex += m == g; wr += bool(m - g); mi += bool(g - m)
    return ex, wr, mi


if __name__ == "__main__":
    n = len(UNITS); multi = [u for u in UNITS if len(u) > 1]
    saved = [u for u in UNITS if SRC[u] == "john"]
    print(f"Crito 43a1–{last}, Fowler: {n} units of John's ({len(saved)} he saved), "
          f"{sum(map(len, UNITS))} of {len(order)} tokens, {len(multi)} joined units")
    print(f"gold: {sum(len(x[0]) for x in G.values())} Literal, {sum(len(x[1]) for x in G.values())} Loose, "
          f"{sum(len(x[2]) for x in G.values())} Supplied links\n")
    print(f"{'reading':16} {'Lit exact':>9} {'wrong':>6} {'missing':>8} │ {'saved':>5} {'wrong':>6} {'missing':>8} │"
          f" {'exact':>5} {'s→l':>5} {'joins':>6} {'lit P':>6} {'lit R':>6} {'loose P':>8} {'loose R':>8} {'sup P':>6} {'sup R':>6}")
    rows = []
    for label, (ml, mo, ms, mu) in runs.items():
        ex, wr, mi = reader(ml, UNITS); sx, sw, sm = reader(ml, saved)
        pc = lambda a, k=n: f"{100 * a / k:.0f}%"
        line = f"{label:16} {pc(ex):>9} {pc(wr):>6} {pc(mi):>8} │ {pc(sx, len(saved)):>5} {pc(sw, len(saved)):>6} {pc(sm, len(saved)):>8} │"
        row = {"reading": label, "units": n, "lit_exact": ex, "wrong_lit": wr, "lit_missing": mi,
               "saved_units": len(saved), "saved_lit_exact": sx, "saved_wrong_lit": sw, "saved_lit_missing": sm}
        if mo or ms or mu:
            M = {u: (U(ml, u), U(mo, u) - U(ml, u) - U(ms, u), U(ms, u) - U(ml, u)) for u in UNITS}
            e1 = sum(M[u] == G[u] for u in UNITS)
            e2 = sum(M[u][0] == G[u][0] and M[u][1] | M[u][2] == G[u][1] | G[u][2] for u in UNITS)
            jn = sum(any(set(u) <= set(m) for m in mu) for u in multi)
            (lp, lr), (op, orr), (sp, sr) = (prf({u: M[u][i] for u in UNITS}, {u: G[u][i] for u in UNITS}) for i in range(3))
            line += f" {e1:5} {e2:5} {jn:3}/{len(multi):<2} {lp:6.2f} {lr:6.2f} {op:8.2f} {orr:8.2f} {sp:6.2f} {sr:6.2f}"
            row.update({"exact": e1, "exact_sup_as_loose": e2, "joins": jn, "lit_p": lp, "lit_r": lr,
                        "loose_p": op, "loose_r": orr, "sup_p": sp, "sup_r": sr})
        print(line); rows.append(row)
    print("\n'saved' counts only the units he saved (changed or confirmed); the rest he passed over,"
          " so they equal the page's start (Opus v7a+judge).")
    json.dump({"last": last, "rows": rows}, open(HERE / "scores-cr43.json", "w"), ensure_ascii=False, indent=1)

    if "--list" in sys.argv:
        for label in ("Sonnet v7a", "Opus v7a"):
            ml = runs[label][0]
            print(f"\n{label}: units whose Literal differs (* = a unit he saved)")
            for u in UNITS:
                m, g = U(ml, u), G[u][0]
                if m != g:
                    print(f"  {'*' if SRC[u] == 'john' else ' '} {'+'.join(u):28} {' '.join(form[k] for k in u)[:40]:40} "
                          f"extra: {' '.join(W[w] for w in sorted(m - g)) or '-':20} missing: {' '.join(W[w] for w in sorted(g - m)) or '-'}")
