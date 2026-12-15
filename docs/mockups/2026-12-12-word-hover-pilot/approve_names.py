"""Proper names to approve for John on a review page (John, 2026-12-15: "save me clicks and
auto approve links of proper names").

    python3 -I approve_names.py cr43 out7ja-cr43.json john-db-cr43 2026-12-15b > names-writes.json

Picks the units, as the page's Yours view has them (base units with his joins), whose Greek is a
proper name (every word but an article has a capitalized headword in the reader's parse), whose
English is Literal only, and none of whose tokens he has saved. Prints ArtifactData batch writes
(corrections/<token>, marked "auto": "proper name") for review before they are sent. Snapshot the
store first and pass that snapshot's tag, so nothing he saved is overwritten.
"""
import datetime, json, sys
from pathlib import Path

HERE = Path(__file__).parent
cut, base_f, dbdir, tag = sys.argv[1:5]
c = json.loads((HERE / f"{cut}.json").read_text())
g, m = dict(c["greek"]), json.loads((HERE / f"morph-{cut}.json").read_text())
base = json.loads((HERE / base_f).read_text())
saved = {x["id"] for x in json.loads((HERE / dbdir / f"corrections-{tag}.json").read_text())}
uov = {x["id"]: x["data"]["u"] for x in json.loads((HERE / dbdir / f"units-{tag}.json").read_text())}
unit = {t: tuple(u["g"]) for u in base["units"] for t in u["g"]}
unit.update({k: tuple(u) for k, u in uov.items()})
bl = {t: u for u in base["units"] for t in u["g"]}
isname = lambda t: any((x.get("h") or " ")[0].isupper() for x in m.get(t, []))
isart = lambda t: (m.get(t) or [{}])[0].get("c") == "article"
at = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
writes, seen = [], set()
for t, _ in c["greek"]:
    U = unit.get(t, (t,))
    if U in seen:
        continue
    seen.add(U)
    core = [k for k in U if not isart(k)]
    if not core or not all(isname(k) for k in core) or any(k in saved for k in U):
        continue
    lit = sorted({i for k in U for i in bl[k]["lit"]})
    if not lit or any(bl[k]["loose"] or bl[k]["sup"] for k in U):
        continue
    for k in U:
        writes.append({"op": "set", "collection": "corrections", "doc_id": k,
                       "data": {"lit": lit, "loose": [], "sup": [], "word": g[k], "unit": "+".join(U), "at": at, "auto": "proper name"}})
print(json.dumps(writes, ensure_ascii=False))
print(f"{len(writes)} writes", file=sys.stderr)
