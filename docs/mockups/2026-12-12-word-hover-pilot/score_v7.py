"""Score aligner runs against John's reading, with his table decisions applied (1-22 of 2026-12-15, 23-26 of 2026-12-16).

    python3 -I score_v7.py eu10            # table; writes scores-v7-eu10.json
    python3 -I score_v7.py ap17 --list     # also every unit whose Literal English differs

Gold: john-<cut>.json (his saved rows; units he left are the pooled base reading).
His rows predate the decisions, so a scoring copy moves the English the decisions move
(REMAP below, one line per unit, with the decision's number from TABLE-DECISIONS.md).
His rows in the review database are not changed. "as saved" scores against his rows as
they stand; "decided" against the scoring copy.

Runs are pooled over each of John's units, as in score_ap17.py: a model that splits or
joins differently is scored on the English it gives the tokens of his unit. A v7 phrase's
own English is pooled into his unit when all the phrase's tokens lie inside that unit;
otherwise it is counted under "phrase English left over".

Reader view, per unit: Literal exactly right; a wrong word Literal; a Literal word missing.
"exact": Literal, Loose and Supplied all match.

The Apology and Euthyphro shaped the table (its examples cite them), so these scores
flatter any run that follows it. The Ion, once John has reviewed it, is the fair test.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent

# unit -> [(from list, to list, English words), decision]
REMAP = {
    "eu10": {
        # 1: "which is" with article + adjective is Literal
        "10a2.2+10a2.3": [("loose", "lit", "which is")], "10d1.4+10d1.5+10d1.6": [("loose", "lit", "which is")],
        "10d12.2+10d12.3": [("loose", "lit", "which is")], "10d13.0+10d13.1": [("loose", "lit", "which is")],
        "10e5.0+10e5.3": [("loose", "lit", "is")],
        # 2 and 21: "a thing" with a participle is Literal
        **{u: [("loose", "lit", "a thing")] for u in (
            "10a11.0+10a11.1", "10b1.4+10b1.5", "10b2.0", "10b4.1+10b4.2", "10b4.7+10b4.8", "10b7.3", "10b8.7",
            "10b9.1", "10b10.2", "10b10.5", "10b11.2", "10c3.4", "10c4.1", "10c10.1", "10c11.1")},
        # 3: a generic noun for an adjective used as a noun is Literal
        "10c9.6+10c9.7": [("sup", "lit", "ones")],
        # 14: a passive rendered active is Loose, the verb included
        **{u: [("lit", "loose", "*")] for u in (
            "10b1.7", "10b4.5", "10b5.1", "10b7.8", "10b8.4", "10b9.5", "10b9.8", "10b10.6", "10b11.1",
            "10c10.3", "10c10.6", "10c11.0", "10d9.5", "10e5.5")},
        "10e7.2": [("lit", "loose", "love")],
        # 6: the subject of a participle or infinitive is Literal
        "10e3.8": [("loose", "lit", "it")],
        # 11: ἀλλ' οὐ "and not"; 12: ἦ γάρ "are we not?"
        "10e3.3": [("loose", "lit", "and")], "10e3.9+10e3.10": [("loose", "lit", "are we not")],
        # 23 (2026-12-16): διὰ τοῦτο "for this reason", δι' ἄλλο τι "for some other reason": "reason" Literal
        **{u: [("sup", "lit", "reason")] for u in (
            "10b2.3+10b2.4+10b2.5", "10b3.2+10b3.3", "10d4.1+10d4.2", "10d4.7+10d4.8+10d4.9", "10d5.2+10d5.3")},
        # 24: a noun subject the English adds for a finite verb is Loose (replaces the 10d9 row)
        "10d10.0": [("sup", "loose", "that which is dear to the gods")],
        # 25: τί with γιγνόμενον takes "a thing" Literal (moved from ἐστιν, Supplied)
        "10c6.7": [("sup", "lit", "a thing", "10c6.6")],
    },
    "ap17": {
        # 6: participle and infinitive subjects Literal; 4 and 5: "that" with the infinitive
        "17b1.2": [("loose", "lit", "I")], "17b6.4": [("loose", "lit", "I")], "17d2.7": [("loose", "lit", "I")],
        "17b1.4+17b1.7": [("loose", "lit", "that they")], "18a3.0": [("loose", "lit", "that you")],
        # 3: generic noun Literal
        "17c2.1": [("sup", "lit", "things")], "18a2.1": [("sup", "lit", "a one")],
        # 13: "the" Literal after a preposition, with a superlative, on a predicate noun
        "17c8.5+17c8.6": [("loose", "lit", "the")], "17d2.3+17d2.4": [("loose", "lit", "the")],
        "17b3.7": [("loose", "lit", "the")], "18a5.7": [("loose", "lit", "the")],
        # 10: αὐτό "merely"; 16: τῇδε "my" Loose
        "18a3.10": [("loose", "lit", "merely")], "17c4.8+17c4.9+17c5.0": [("lit", "loose", "my")],
    },
}

RUNS = {
    "eu10": {"Opus v6": "out6-eu10-claude-opus-5-5.json", "Sonnet v6": "out6-eu10-claude-sonnet-5-5.json",
             "Opus v7": "out7-eu10-claude-opus-5-5.json", "Sonnet v7": "out7-eu10-claude-sonnet-5-5.json",
             "Opus v7 + judge": "out7j-eu10.json"},
    "ap17": {"Opus v5p": "out5s-ap17-claude-opus-5-5.json", "Sonnet v5p": "out5s-ap17-claude-sonnet-5-5.json",
             "Opus v7": "out7-ap17-claude-opus-5-5.json", "Sonnet v7": "out7-ap17-claude-sonnet-5-5.json",
             "Opus v7 + judge": "out7j-ap17.json"},
}
L3 = ("lit", "loose", "sup")


def gold(cut, W, remap):
    units = json.loads((HERE / f"john-{cut}.json").read_text())["units"]
    G, seen, L = {}, set(), {}
    for x in units:
        L[tuple(x["g"])] = {k: list(x.get(k) or []) for k in L3}
    key = {"+".join(u): u for u in L}
    for k, moves in (remap or {}).items():
        if k not in key:
            continue
        lists = L[key[k]]
        for src, dst, words, *to in moves:
            want = None if words == "*" else words.split()
            moved = [i for i in lists[src] if want is None or W[i] in want]
            assert moved and (want is None or sorted(W[i] for i in moved) == sorted(want)), ("remap", k, src, words)
            lists[src] = [i for i in lists[src] if i not in moved]
            L[key[to[0]] if to else key[k]][dst] += moved
            seen.add(k)
    for u, lists in L.items():
        l = set(lists["lit"]); s = set(lists["sup"]) - l
        G[u] = (l, set(lists["loose"]) - l - s, s)
    if remap:
        missing = set(remap) - seen
        assert not missing, ("remap names units not in the gold", missing)
    return G


def run(f, UNITS, nwords):
    r = json.loads((HERE / f).read_text())
    tok = {}
    for x in r["units"]:
        for k in x["g"]:
            tok[k] = {c: {w for w in x.get(c) or [] if 0 <= w < nwords} for c in L3}
    M, left = {}, 0
    for u in UNITS:
        M[u] = {c: set().union(*(tok.get(k, {}).get(c, set()) for k in u)) for c in L3}
    for p in r.get("phrases") or []:
        own = {c: set(p.get(c) or []) for c in L3}
        if not any(own.values()):
            continue
        home = next((u for u in UNITS if set(p["g"]) <= set(u)), None)
        if home:
            for c in L3: M[home][c] |= own[c]
        else:
            left += sum(len(v) for v in own.values())
    out = {}
    for u in UNITS:
        l = M[u]["lit"]; s = M[u]["sup"] - l
        out[u] = (l, M[u]["loose"] - l - s, s)
    return out, left


def score(G, M):
    ex = wr = mi = full = 0
    for u, g in G.items():
        m = M[u]
        ex += m[0] == g[0]; wr += bool(m[0] - g[0]); mi += bool(g[0] - m[0]); full += m == g
    return ex, wr, mi, full


def main(a):
    cut = a[0]
    d = json.loads((HERE / f"{cut}.json").read_text()); W = d["words"]; form = dict(d["greek"])
    G0, G1 = gold(cut, W, None), gold(cut, W, REMAP[cut])
    UNITS = list(G0)
    n = len(UNITS)
    print(f"{cut}: {n} of John's units; the scoring copy moves English in {len(REMAP[cut])} of them\n")
    print(f"{'run':18} │ {'as saved: Lit exact':>19} {'wrong':>6} {'missing':>8} {'exact':>6} │ {'decided: Lit exact':>18} {'wrong':>6} {'missing':>8} {'exact':>6} │ phrase English left over")
    rows, runs = [], {}
    for label, f in RUNS[cut].items():
        if not (HERE / f).exists():
            print(f"{label:18} │ (no file {f})"); continue
        M, left = run(f, UNITS, len(W)); runs[label] = M
        s0, s1 = score(G0, M), score(G1, M)
        pc = lambda x: f"{100 * x / n:.0f}%"
        print(f"{label:18} │ {pc(s0[0]):>19} {pc(s0[1]):>6} {pc(s0[2]):>8} {pc(s0[3]):>6} │ {pc(s1[0]):>18} {pc(s1[1]):>6} {pc(s1[2]):>8} {pc(s1[3]):>6} │ {left}")
        rows.append({"run": label, "file": f, "units": n, "as_saved": dict(zip(("lit_exact", "wrong_lit", "lit_missing", "exact"), s0)),
                     "decided": dict(zip(("lit_exact", "wrong_lit", "lit_missing", "exact"), s1)), "phrase_english_left": left})
    if "Opus v7" in runs and "Sonnet v7" in runs:
        o, s = runs["Opus v7"], runs["Sonnet v7"]
        agree = [u for u in UNITS if o[u][0] == s[u][0]]
        right = sum(o[u][0] == G1[u][0] for u in agree)
        print(f"\nv7 Opus and Sonnet give the same Literal English on {len(agree)} of {n} units; "
              f"{right} of those match the decided gold ({100 * right / max(1, len(agree)):.0f}%).")
    (HERE / f"scores-v7-{cut}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    if "--list" in a:
        for label in ("Opus v7", "Sonnet v7", "Opus v7 + judge"):
            if label not in runs: continue
            print(f"\n{label}: units whose Literal differs from the decided gold")
            for u in UNITS:
                m, g = runs[label][u][0], G1[u][0]
                if m != g:
                    print(f"  {'+'.join(u):30} {' '.join(form[k] for k in u)[:34]:34} extra: {' '.join(W[w] for w in sorted(m - g)) or '-':22} missing: {' '.join(W[w] for w in sorted(g - m)) or '-'}")


if __name__ == "__main__":
    main(sys.argv[1:])
