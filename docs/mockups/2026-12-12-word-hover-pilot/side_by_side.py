"""Every Greek unit of the cut with each aligner's reading in words, for a
reviewer (human or agent) who should not have to read word numbers.

  python3 -I side_by_side.py [snapshot dir] > side.txt

For each unit (Opus's units; Sonnet's grouping is shown where it differs):
the Greek, its Stephanus line, then for Opus and Sonnet the Literal, Loose and
Supplied English and the note; then John's ruling where he has made one
(from the newest corrections snapshot in john-db/). Words not adjacent in the
English are joined with " … ". "free" entries close the listing.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
d = json.loads((HERE / "ap17.json").read_text())
W, form = d["words"], dict(d["greek"])
order = {g: i for i, (g, _) in enumerate(d["greek"])}
RUNS = {"Opus": "out5s-ap17-claude-opus-5-5.json", "Sonnet": "out5s-ap17-claude-sonnet-5-5.json"}


def words(ix):
    ix = sorted(set(ix)); out = []
    for n, i in enumerate(ix):
        if n and i != ix[n - 1] + 1: out.append("…")
        out.append(W[i])
    return " ".join(out) or "—"


runs = {}
for name, f in RUNS.items():
    r = json.loads((HERE / f).read_text())
    by = {}
    for u in r["units"]:
        for g in u["g"]: by[g] = u
    runs[name] = (r, by)
snap = sorted((HERE / "john-db").glob("corrections-*.json"))
john = {x["id"]: x["data"] for x in json.loads(snap[-1].read_text())} if snap else {}

print(f"Apology 17a1–18a6, Fowler. {len(d['greek'])} Greek tokens, {len(W)} English words.")
print("English:", d["english"], "\n")
seen = set()
for g, _ in d["greek"]:
    u = runs["Opus"][1][g]
    key = tuple(u["g"])
    if key in seen: continue
    seen.add(key)
    gs = sorted(u["g"], key=order.get)
    print(f"[{gs[0].split('.')[0]}] {' '.join(form[k] for k in gs)}   ({', '.join(gs)})")
    for name, (_, by) in runs.items():
        us = []
        for k in gs:
            if by[k] not in us: us.append(by[k])
        for x in us:
            grp = "" if sorted(x["g"], key=order.get) == gs else f"  [as unit: {' '.join(form[k] for k in sorted(x['g'], key=order.get))}]"
            print(f"   {name:6} lit: {words(x['lit'])} | loose: {words(x['loose'])} | sup: {words(x.get('sup', []))}"
                  + (f" | note: {x['why']}" if x.get("why") else "") + grp)
    js = [john[k] for k in gs if k in john]
    if js:
        j = js[0]
        print(f"   John   lit: {words(j['lit'])} | loose: {words(j['loose'])} | sup: {words(j.get('sup', []))}  [his ruling, unit {j.get('unit')}]")
for name, (r, _) in runs.items():
    for f in r.get("free") or []:
        print(f"FREE ({name}): {words(f['e'])} — {f.get('why')}")
