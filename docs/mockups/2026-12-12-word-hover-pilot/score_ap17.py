"""Score the Apology 17a1–18a6 runs against John's reading (john-ap17.json).

  python3 -I score_ap17.py            # table; writes scores-ap17.json
  python3 -I score_ap17.py --list     # also every unit whose Literal English differs

Modelled on aristotle-reader's I.4/I.5 scorers: each model's lists are pooled over the
tokens of each of John's units, so a model's split or join counts only in the "joins"
column. Columns:
- reader view, per unit: Literal exactly right; a wrong word lit (Literal that John does
  not have as Literal); a Literal word missing.
- exact: Literal, Loose and Supplied all match; "s→l" folds Supplied into Loose (v4 has
  no Supplied list).

The runs predate several rulings (John, 2026-12-14): an English "the" with no Greek
article is Loose, the "that" before an infinitive after a verb of saying or thinking
is Literal, the preposition joins, the idiom marks, the particle units, and his
rulings during the review (ὄντος, δεινοῦ λέγειν, "identity"). Three reader views:
all units; "fair", without the words the "the" and "that" rulings moved (AFTER);
"fair2", also without the units in POST, whose Literal English follows one of the
other later rulings. fair2 measures the models against the rules they were given.
The exact and P/R columns are against John's reading as it stands, joins included.

Anchoring: the review page started from Opus (v4 to 17b1.6, v5 after), and from
2026-12-14 from Revised, which took the Smyth evaluation's picks from both models.
Opus is anchored more than Sonnet; neither is a blind test.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
d = json.loads((HERE / "ap17.json").read_text())
order = [g for g, _ in d["greek"]]; pos = {g: i for i, g in enumerate(order)}
W = d["words"]; nwords = len(W); form = dict(d["greek"])
AFTER = {84, 282, 324, 427,   # "the" with no Greek article, Loose (revise.py THE)
         146, 215}            # infinitive "that", Literal (revise.py THAT)
POST = {  # units whose Literal English follows a ruling neither prompt had (v4: 12-12, v5p: 12-13)
    "17b1.2": "participle subject Loose (ὄντος)", "17d2.7": "participle subject Loose; idiom (ἔτη γεγονώς)",
    "17b1.3": "δεινοῦ λέγειν: 'speaker' Loose", "17b3.2": "δεινοῦ λέγειν: 'speaker' Loose", "17b4.7": "δεινοῦ λέγειν: 'speaker' Loose",
    "17a3.1": "'identity' Loose", "17a2.7": "idiom (καὶ αὐτός)", "17a4.3": "idiom (ὡς ἔπος εἰπεῖν)",
    "17a4.5": "idiom (ὡς ἔπος εἰπεῖν)", "17d1.5": "idiom (ἔχει οὑτωσί)", "18a1.4": "idiom (καὶ δὴ καί)",
    "17d3.3": "idiom (ξένως ἔχω)", "17c6.3": "particle units (καὶ μέντοι καί)", "17b7.3": "τι, ruled 12-14",
    "17c2.2": "split, ruled 12-14", "17c2.3": "split, ruled 12-14", "17c8.7": "'bankers', ruled 12-14",
    "17d5.4": "second 'that', ruled 12-14",
}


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


RUNS = {"Opus v4": "out4s-ap17-claude-opus-5-5.json", "Sonnet v4": "out4s-ap17-claude-sonnet-5-5.json",
        "Opus v5p": "out5s-ap17-claude-opus-5-5.json", "Sonnet v5p": "out5s-ap17-claude-sonnet-5-5.json",
        "Revised": "out-rev-ap17.json"}
runs = {l: load(f) for l, f in RUNS.items()}
o, s = runs["Opus v5p"], runs["Sonnet v5p"]          # the production rule: Literal both give
runs["Opus∩Sonnet v5p"] = ({k: o[0].get(k, set()) & s[0].get(k, set()) for k in order}, {}, {}, [])

gold = json.loads((HERE / "john-ap17.json").read_text())["units"]
UNITS = [tuple(u["g"]) for u in gold]
assert sorted((k for u in UNITS for k in u), key=pos.get) == order and len({k for u in UNITS for k in u}) == len(order)
G = {}
for u, x in zip(UNITS, gold):
    l = set(x["lit"]); sp = set(x["sup"]) - l
    G[u] = (l, set(x["loose"]) - l - sp, sp)
U = lambda m, u: set().union(*(m.get(k, set()) for k in u))


def prf(m, g):
    mp = {(u, w) for u in UNITS for w in m[u]}; gp = {(u, w) for u in UNITS for w in g[u]}
    return (len(mp & gp) / len(mp) if mp else 0), (len(mp & gp) / len(gp) if gp else 0)


def reader(ml, drop=frozenset(), units=None):
    ex = wr = mi = 0
    for u in units or UNITS:
        m, g = U(ml, u) - drop, G[u][0] - drop
        ex += m == g; wr += bool(m - g); mi += bool(g - m)
    return ex, wr, mi


if __name__ == "__main__":
    n = len(UNITS); multi = [u for u in UNITS if len(u) > 1]
    print(f"Apology 17a1–18a6, Fowler: {n} units of John's, {len(order)} tokens, {len(multi)} joined units")
    print(f"gold: {sum(len(x[0]) for x in G.values())} Literal, {sum(len(x[1]) for x in G.values())} Loose, "
          f"{sum(len(x[2]) for x in G.values())} Supplied links\n")
    REST = [u for u in UNITS if not set(u) & set(POST)]; nr = len(REST)
    print(f"{'reading':16} {'Lit exact':>9} {'wrong':>6} {'missing':>8} │ {'fair':>5} {'wrong':>6} {'missing':>8} │ {'fair2':>5} {'wrong':>6} {'missing':>8} │"
          f" {'exact':>5} {'s→l':>5} {'joins':>6} {'lit P':>6} {'lit R':>6} {'loose P':>8} {'loose R':>8} {'sup P':>6} {'sup R':>6}")
    rows = []
    for label, (ml, mo, ms, mu) in runs.items():
        ex, wr, mi = reader(ml); fx, fw, fm = reader(ml, AFTER); f2x, f2w, f2m = reader(ml, AFTER, REST)
        pc = lambda a, k=n: f"{100 * a / k:.0f}%"
        line = (f"{label:16} {pc(ex):>9} {pc(wr):>6} {pc(mi):>8} │ {pc(fx):>5} {pc(fw):>6} {pc(fm):>8} │"
                f" {pc(f2x, nr):>5} {pc(f2w, nr):>6} {pc(f2m, nr):>8} │")
        row = {"reading": label, "lit_exact": ex, "wrong_lit": wr, "lit_missing": mi,
               "fair_lit_exact": fx, "fair_wrong_lit": fw, "fair_lit_missing": fm, "units": n,
               "fair2_lit_exact": f2x, "fair2_wrong_lit": f2w, "fair2_lit_missing": f2m, "fair2_units": nr}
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
    print(f"\n'fair' leaves out the {len(AFTER)} words moved by the 'the' and infinitive-'that' rulings. "
          f"'fair2' also leaves out the {n - nr} units in POST, whose Literal follows a ruling made after the runs.\n"
          "Revised and Opus are anchored (the page's start readings).")
    json.dump(rows, open(HERE / "scores-ap17.json", "w"), ensure_ascii=False, indent=1)

    if "--list" in sys.argv:
        for label in ("Opus v5p", "Sonnet v5p", "Opus v4", "Sonnet v4"):
            ml = runs[label][0]
            print(f"\n{label}: units whose Literal differs (fair view; * = a ruling made after the run)")
            for u in UNITS:
                m, g = U(ml, u) - AFTER, G[u][0] - AFTER
                if m != g:
                    why = next((POST[k] for k in u if k in POST), "")
                    print(f"  {'*' if why else ' '} {'+'.join(u):28} {' '.join(form[k] for k in u)[:40]:40} "
                          f"extra: {' '.join(W[w] for w in sorted(m - g)) or '-':20} missing: {' '.join(W[w] for w in sorted(g - m)) or '-':16} {why}")
