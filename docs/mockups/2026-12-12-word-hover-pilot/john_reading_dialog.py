"""John's reading of a dialogue cut, as the page's Yours view shows it: the
base reading (Opus v6, notes as in notes-<cut>.txt) with his joins and splits
(units), corrections and notes from a john-db-<cut> snapshot on top.

  python3 -I john_reading_dialog.py eu10 2026-12-15d    # writes john-eu10.json

Units follow the page: the base units, overridden by his units docs. A unit
any of whose tokens he saved takes his ruling ("src": "john"); the rest keep
the base reading ("src": "base"). His note wins over the base note; a unit he
saved without a note of his own shows no note on the page, so it has none here.
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build import clean_notes

HERE = Path(__file__).parent
cut, tag = sys.argv[1], sys.argv[2]
d = json.loads((HERE / f"{cut}.json").read_text())
ids = [g for g, _ in d["greek"]]
pos = {g: i for i, g in enumerate(ids)}
db = lambda c: {x["id"]: x["data"] for x in json.loads((HERE / f"john-db-{cut}/{c}-{tag}.json").read_text())}
corr, notes, uov = db("corrections"), {k: v["why"] for k, v in db("notes").items()}, db("units")
base = clean_notes(cut, "Opus v6", json.loads((HERE / f"out6-{cut}-claude-opus-5-5.json").read_text()))

unit, bl = {}, {}
for u in base["units"]:
    for k in u["g"]:
        unit[k] = tuple(u["g"]); bl[k] = u
for k, v in uov.items():
    u = tuple(x for x in v["u"] if x in pos)
    if k in pos and k in u: unit[k] = u

out, done = [], set()
for k in ids:
    if k in done: continue
    g = sorted(set(unit.get(k, (k,))), key=pos.get)
    done |= set(g)
    saved = [x for x in g if x in corr]
    if saved:
        c = corr[saved[0]]
        u = {"g": g, "lit": c["lit"], "loose": c["loose"], "sup": c["sup"],
             "why": next((notes[x] for x in g if x in notes), ""), "src": "john"}
        if len({json.dumps([corr[x]["lit"], corr[x]["loose"], corr[x]["sup"]]) for x in saved}) > 1: u["mixed"] = True
        if len(saved) < len(g): u["partly_saved"] = [x for x in g if x not in corr]
    else:
        lit, loose, sup = set(), set(), set()
        for x in g:
            lit |= set(bl[x]["lit"]); loose |= set(bl[x]["loose"]); sup |= set(bl[x].get("sup") or [])
        u = {"g": g, "lit": sorted(lit), "loose": sorted(loose - lit), "sup": sorted(sup - lit),
             "why": next((notes[x] for x in g if x in notes), next((bl[x]["why"] for x in g if bl[x].get("why")), "")), "src": "base"}
    out.append(u)
assert sorted(done, key=pos.get) == ids
(HERE / f"john-{cut}.json").write_text(json.dumps({"units": out, "free": base.get("free") or []}, ensure_ascii=False, indent=0))
print(len(out), "units;", sum(u["src"] == "john" for u in out), "saved by John;",
      sum(1 for u in out if u.get("mixed")), "mixed;", sum(1 for u in out if u.get("partly_saved")), "partly saved")
