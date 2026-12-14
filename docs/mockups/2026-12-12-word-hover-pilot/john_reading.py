"""John's reading of Apology 17a1–18a6, as the Yours view shows it: his saved
corrections, joins and notes (a john-db snapshot) over the Revised reading for
the tokens he left as they were.

  python3 -I john_reading.py 2026-12-14b      # writes john-ap17.json

Each unit carries "src": "john" for a unit he saved, "revised" for one he left.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
tag = sys.argv[1]
d = json.loads((HERE / "ap17.json").read_text())
ids = [g for g, _ in d["greek"]]
pos = {g: i for i, g in enumerate(ids)}
corr = {x["id"]: x["data"] for x in json.loads((HERE / f"john-db/corrections-{tag}.json").read_text())}
notes = {x["id"]: x["data"]["why"] for x in json.loads((HERE / f"john-db/notes-{tag}.json").read_text())}
rev = json.loads((HERE / "out-rev-ap17.json").read_text())["units"]

units, done = [], set()
for k in ids:
    if k in done or k not in corr: continue
    c = corr[k]
    g = [x for x in c["unit"].split("+") if x in corr] or [k]
    done |= set(g)
    units.append({"g": sorted(g, key=pos.get), "lit": c["lit"], "loose": c["loose"], "sup": c["sup"],
                  "why": next((notes[x] for x in g if x in notes), ""), "src": "john"})
for u in rev:
    g = [k for k in u["g"] if k not in done]
    if not g: continue
    done |= set(g)
    units.append({**u, "g": g, "why": next((notes[x] for x in g if x in notes), u["why"]), "src": "revised"})
assert sorted(done, key=pos.get) == ids
units.sort(key=lambda u: pos[u["g"][0]])
(HERE / "john-ap17.json").write_text(json.dumps({"units": units, "free": []}, ensure_ascii=False, indent=0))
print(len(units), "units;", sum(u["src"] == "john" for u in units), "saved by John")
