"""Build the Crito review page (cr43.json, the turn-based test of prompt v6p)
from template.html and the aligner outputs. The page shows each turn's speaker
on both sides; the labels are not tokens or words.

  python3 -I build_crito.py        # writes page-cr43/index.html (gitignored)

Every unit starts at BASE's reading. Dotted units are those where BASE and
OTHER disagree.
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build import greek_rows

HERE = Path(__file__).parent
FILES = {"Opus v6": "out6-cr43-claude-opus-5-5.json", "Sonnet v6": "out6-cr43-claude-sonnet-5-5.json"}
BASE, OTHER = "Opus v6", "Sonnet v6"
HEAD = {"work": "Crito", "where": "Opening", "num": "", "title": "Crito at dawn: the ship and the dream",
        "bekker": "43a1–44b4", "translator": "H. N. Fowler, 1914", "scheme": "stephanus"}


def build(files=FILES):
    d = json.loads((HERE / "cr43.json").read_text())
    form = dict(d["greek"])
    got, sups, whys, free = {}, {}, {}, {}
    for label, f in files.items():
        r = json.loads((HERE / f).read_text())
        lit, loose, sup, why, units = {}, {}, {}, {}, []
        for x in r.get("units") or []:
            g = [k for k in x["g"] if k in form]
            if len(g) > 1: units.append(tuple(g))
            for k in g:
                lit[k] = sorted(set(x["lit"]))
                sup[k] = sorted(set(x.get("sup") or []) - set(x["lit"]))
                loose[k] = sorted(set(x["loose"]) - set(x["lit"]) - set(sup[k]))
                if x.get("why"): why[k] = x["why"]       # v6p: idioms keep a note even with English
        missing = [k for k in form if k not in lit]
        assert not missing, (label, "missing tokens", missing[:5])
        got[label] = (lit, loose, units)
        sups[label] = {k: v for k, v in sup.items() if v}
        whys[label] = why
        free[label] = [[sorted(set(f["e"])), f.get("why", "")] for f in r.get("free") or [] if f.get("e")]
    aligns = {label: {k: v for k, v in lit.items() if v} for label, (lit, _, _) in got.items()}
    groups = {label: [[[k], sorted(set(lit[k]) | set(loose[k]) | set(sups[label].get(k, [])))] for k in loose if loose[k] or sups[label].get(k)]
              for label, (lit, loose, _) in got.items()}
    base = BASE if BASE in got else next(iter(got))
    other = OTHER if OTHER in got else base
    bl, bo, bunits = got[base]
    ol, oo, _ = got[other]
    unit_of = {k: u for u in bunits for k in u}
    todo, seen = [], set()
    for g, _ in d["greek"]:
        u = unit_of.get(g, (g,))
        if u in seen: continue
        seen.add(u)
        if not all(bl.get(k) == ol.get(k) and bo.get(k) == oo.get(k) for k in u):
            todo.extend(u)
    rows = greek_rows(d)
    sp = {ln: lab for ln, o, lab in d["gturns"]}
    assert all(o == 0 for _, o, _ in d["gturns"]), "a Greek turn starts mid-line"
    for r in rows:
        if r["id"] in sp: r["sp"] = sp[r["id"]]
    order = [base] + [l for l in got if l != base]
    data = {"head": HEAD, "greek": rows, "english": d["english"], "paras": [], "eturns": d["eturns"],
            "ticks": d["ticks"], "aligns": {l: aligns[l] for l in order}, "groups": {l: groups[l] for l in order},
            "units": [list(u) for u in bunits], "base": base, "sups": sups, "whys": whys, "free": free,
            "correct": {"todo": todo}, "morph": json.loads((HERE / "morph-cr43.json").read_text())}
    out = HERE / "page-cr43"; out.mkdir(exist_ok=True)
    html = (HERE / "template.html").read_text().replace("<title>Word Hover, NE I.1</title>", "<title>Alignment Review, Crito 43a–44b</title>\n<meta name=\"claude:search\" content=\"A word-by-word alignment review page for the opening of Plato's Crito, a dialogue in short speaker turns: Greek on the left, an English translation on the right. Pointing at a word lights its partners in the other language; a correction mode lets the editor mark English words as literal, loose or supplied for each Greek word and saves each click.\">")
    (out / "index.html").write_text(html.replace("__DATA__", json.dumps(data, ensure_ascii=False)))
    for l in order:
        print(l, 'units with Supplied:', len({unit_of.get(k, (k,)) for k in sups[l]}), '· free entries:', len(free[l]))
    print({"units": len(seen), "dotted_units": len({unit_of.get(k, (k,)) for k in todo}), "dotted_tokens": len(todo)})


if __name__ == "__main__":
    build()
