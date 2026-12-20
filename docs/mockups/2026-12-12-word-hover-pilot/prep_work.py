"""Cut a whole dialogue into stretches of about 370 Greek tokens for the full-work run
(John, 2026-12-20: "Euthyphro. Do fable, opus, and sonnet"; "Sub not batch").

  curl -s https://plato-data.johnhboyer.com/Euthyphro/book-01.json -o euth.json
  python3 -I prep_work.py euth.json          # writes eu*.json and cuts-euthyphro.json

Same format as prep_dialog.py. Cuts fall only at the start of a speaker turn that is
paired in both languages: the Greek and English turn lists are aligned by speaker over
the whole work (they differ by one or two in places, e.g. an extra English label at
2a), so each cut's English runs from its first turn to the next cut's first turn. The
existing eu10.json (10a1–10e8) is kept as one cut and not re-cut; the cuts around it
end and start where it does. As with every cut: run once, commit, never re-cut.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE
WHO = {"ΣΩ.": "Socrates", "ΕΥΘ.": "Euthyphro"}
TARGET = 370
j = json.load(open(sys.argv[1]))
segs = j["segments"]

# Greek: every token in order, with its line; turns as (token index, label)
toks, lines, gturns = [], {}, []
for s in segs:
    sp = {}
    for x in s.get("speakers", []):
        sp.setdefault(x["line"], []).append((x["offset"], x["label"]))
    for l in s["greek"]:
        ln = f"{s['column']}{l['n']}"
        lines[ln] = l["text"]
        first = len(toks)
        for i, t in enumerate(l["tokens"]):
            toks.append((f"{ln}.{i}", t["t"], t["o"], ln))
        for o, lab in sp.get(l["n"], []):
            k = next((first + i for i, t in enumerate(l["tokens"]) if t["o"] >= o), len(toks))
            gturns.append((k, lab.lstrip("—")))

# English: the sections joined with one space; turns as (char offset, name); section starts
eng, eturns, starts = "", [], []
for s in segs:
    raw = s["english"]["text"]; lead = len(raw) - len(raw.lstrip()); text = raw.strip()
    base = len(eng) + (1 if eng else 0)
    starts.append((s["column"], base))
    for t in s["english"].get("turns", []):
        eturns.append((base + t["offset"] - lead, t["display"].rstrip(".")))
    eng = (eng + " " if eng else "") + text
assert "[^" not in eng and "\n" not in eng

# align the two turn lists by speaker (edit distance; a pair needs the same speaker)
G, E = gturns, eturns
n, m = len(G), len(E)
D = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(n + 1):
    for k in range(m + 1):
        if i == 0 or k == 0: D[i][k] = i + k; continue
        best = min(D[i - 1][k] + 1, D[i][k - 1] + 1)
        if WHO[G[i - 1][1]] == E[k - 1][1]: best = min(best, D[i - 1][k - 1])
        D[i][k] = best
pairs, i, k = [], n, m
while i and k:
    if WHO[G[i - 1][1]] == E[k - 1][1] and D[i][k] == D[i - 1][k - 1]: pairs.append((G[i - 1][0], E[k - 1][0])); i -= 1; k -= 1
    elif D[i][k] == D[i - 1][k] + 1: i -= 1
    else: k -= 1
pairs = sorted(pairs)
print(f"{n} Greek turns, {m} English, {len(pairs)} paired, {D[n][m]} edits")

# fixed boundaries from eu10: its first token and the token after its last
eu10 = json.loads((HERE / "eu10.json").read_text())
ids = [t[0] for t in toks]
a, b = ids.index(eu10["greek"][0][0]), ids.index(eu10["greek"][-1][0]) + 1
pmap = dict(pairs)
ea, eb = eng.index(eu10["english"]), eng.index(eu10["english"]) + len(eu10["english"])
assert pmap.get(a) == ea, ("eu10 start", pmap.get(a), ea)
eb2 = next(e for g, e in pairs if g == b)
assert eng[eb:eb2].strip() == "", eng[eb:eb2]

def bounds(lo, hi):
    """greedy cuts between token lo and hi at paired turns, each near TARGET"""
    out, cur = [lo], lo
    cand = [g for g, _ in pairs if lo < g < hi]
    while hi - cur > TARGET * 1.4:
        nxt = min((g for g in cand if g > cur + TARGET * 0.6), key=lambda g: abs(g - cur - TARGET), default=None)
        if nxt is None or hi - nxt < TARGET * 0.5: break
        out.append(nxt); cur = nxt
    return out

cuts = bounds(0, a) + [a] + bounds(b, len(toks)) + [len(toks)]
estart = lambda g: 0 if g == 0 else (len(eng) if g == len(toks) else pmap[g])
meta = []
for c0, c1 in zip(cuts, cuts[1:]):
    sec0 = re.match(r"\d+[a-e]", toks[c0][3]).group()
    name = "eu10" if c0 == a else "eu" + sec0
    T = toks[c0:c1]
    e0, e1 = estart(c0), estart(c1)
    part = eng[e0:e1].strip()
    lead = len(eng[e0:e1]) - len(eng[e0:e1].lstrip())
    words = [w.group() for w in re.finditer(r"[A-Za-z’'-]+", part)]
    meta.append({"cut": name, "first": T[0][0], "last": T[-1][0], "tokens": len(T), "words": len(words)})
    if name == "eu10": continue
    gt = [(toks[g][3], toks[g][2], lab) for g, lab in gturns if c0 <= g < c1]
    et = [[e - e0 - lead, nm + "."] for e, nm in eturns if e0 <= e < e1]
    ticks = [[sec, max(0, o - e0 - lead), True] for sec, o in starts if e0 <= o < e1]
    if not ticks or ticks[0][1] != 0: ticks.insert(0, [sec0, 0, True])
    lns = list(dict.fromkeys(t[3] for t in T))
    title = f"Plato, Euthyphro {T[0][0].rsplit('.', 1)[0]}–{T[-1][0].rsplit('.', 1)[0]}"
    json.dump({"greek": [[t[0], t[1]] for t in T], "lines": {l: lines[l] for l in lns}, "offs": {t[0]: t[2] for t in T},
               "english": part, "words": words, "ticks": ticks, "gturns": [list(x) for x in gt], "eturns": et,
               "translator": "H. N. Fowler, 1914", "title": title}, open(OUT / f"{name}.json", "w"), ensure_ascii=False, indent=1)
json.dump(meta, open(HERE / "cuts-euthyphro.json", "w"), ensure_ascii=False, indent=1)
for x in meta: print(x)
print(sum(x["tokens"] for x in meta), "tokens in", len(meta), "cuts")
