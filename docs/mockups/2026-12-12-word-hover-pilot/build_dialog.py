"""Build a dialogue review page (the turn-based tests of prompt v6p) from
template.html and the aligner outputs. The page shows each turn's speaker on
both sides, mid-line where a turn starts mid-line; the labels are not tokens
or words.

  python3 -I build_dialog.py cr43    # Crito 43a-44b: writes page-cr43/index.html (gitignored)
  python3 -I build_dialog.py eu10    # Euthyphro 10a-e: page-eu10/
  python3 -I build_dialog.py io530   # Ion 530a-531b: page-io530/
  python3 -I build_dialog.py cr43 v7 # prompt v7: Opus with the judge's fixes as the base, Sonnet v7, Opus v7; phrases shown
  python3 -I build_dialog.py euth work  # whole Euthyphro (merge_work.py): Fable v7 as the base, Opus v7, Sonnet v7

With "work", a unit is dotted where any of the three readings differs from the base.

Every unit starts at BASE's reading. Dotted units are those where BASE and
OTHER disagree.
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build import greek_rows, clean_notes

HERE = Path(__file__).parent
BASE, OTHER = "Opus v6", "Sonnet v6"
CUTS = {
    "ap17": {"work": "Apology", "where": "Opening", "num": "", "title": "How you have been affected by my accusers",
             "bekker": "17a1–18a6", "translator": "H. N. Fowler, 1914", "scheme": "stephanus",
             "page": "Apology 17a–18a", "desc": "the opening of Plato's Apology"},
    "cr43": {"work": "Crito", "where": "Opening", "num": "", "title": "Crito at dawn: the ship and the dream",
             "bekker": "43a1–44b4", "translator": "H. N. Fowler, 1914", "scheme": "stephanus",
             "page": "Crito 43a–44b", "desc": "the opening of Plato's Crito"},
    "eu10": {"work": "Euthyphro", "where": "", "num": "", "title": "Loved because holy, or holy because loved?",
             "bekker": "10a1–10e8", "translator": "H. N. Fowler, 1914", "scheme": "stephanus",
             "page": "Euthyphro 10a–10e", "desc": "Plato's Euthyphro 10a–10e"},
    "euth": {"work": "Euthyphro", "where": "", "num": "", "title": "Euthyphro, the whole dialogue",
             "bekker": "2a1–16a3", "translator": "H. N. Fowler, 1914", "scheme": "stephanus",
             "page": "Euthyphro 2a–16a", "desc": "the whole of Plato's Euthyphro"},
    "io530": {"work": "Ion", "where": "Opening", "num": "", "title": "Ion back from Epidaurus: Homer and Hesiod",
              "bekker": "530a1–531b10", "translator": "W. R. M. Lamb, 1925", "scheme": "stephanus",
              "page": "Ion 530a–531b", "desc": "the opening of Plato's Ion"},
}


def V7(cut):
    """Articles joined with their word (John 2026-12-15): the Crito runs predate the rule, so join_articles.py
    made out7a/out7ja copies; later runs followed the rule themselves and are used as they are."""
    a = lambda joined, plain: joined if (HERE / joined).exists() else plain
    return {"Opus v7 + judge": a(f"out7ja-{cut}.json", f"out7j-{cut}.json"),
            "Sonnet v7": a(f"out7a-{cut}-claude-sonnet-5-5.json", f"out7-{cut}-claude-sonnet-5-5.json"),
            "Opus v7": a(f"out7a-{cut}-claude-opus-5-5.json", f"out7-{cut}-claude-opus-5-5.json")}


def WORK(cut):
    """The judged Fable run as the base once it exists, then the three raw runs."""
    j = HERE / f"out7j-{cut}-claude-fable-5-2.json"
    return ({"Fable v7 + judge": j.name} if j.exists() else {}) | \
        {f"{n} v7": f"out7-{cut}-claude-{m}.json" for n, m in (("Fable", "fable-5-2"), ("Opus", "opus-5-5"), ("Sonnet", "sonnet-5-5"))}


def build(cut, files=None, all_dots=False):
    C = CUTS[cut]
    HEAD = {k: v for k, v in C.items() if k not in ("page", "desc")}
    files = files or {"Opus v6": f"out6-{cut}-claude-opus-5-5.json", "Sonnet v6": f"out6-{cut}-claude-sonnet-5-5.json"}
    d = json.loads((HERE / f"{cut}.json").read_text())
    form = dict(d["greek"])
    got, sups, whys, free, phrases, judged = {}, {}, {}, {}, {}, {}
    for label, f in files.items():
        r = clean_notes(cut, label, json.loads((HERE / f).read_text()))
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
        pos = {g: i for i, (g, _) in enumerate(d["greek"])}
        phrases[label] = []
        for x in r.get("phrases") or []:   # prompt v7: two levels; a phrase's id is its first token
            g = sorted({k for k in x.get("g", []) if k in form}, key=pos.get)
            if g:
                phrases[label].append({"id": g[0], "g": g, "lit": sorted(set(x.get("lit") or [])), "loose": sorted(set(x.get("loose") or [])),
                                       "sup": sorted(set(x.get("sup") or [])), "why": x.get("why", ""), "kind": x.get("kind", "")})
        judged[label] = {k: x["judged"] for x in r.get("units") or [] if x.get("judged") for k in x["g"] if k in form}
    aligns = {label: {k: v for k, v in lit.items() if v} for label, (lit, _, _) in got.items()}
    groups = {label: [[[k], sorted(set(lit[k]) | set(loose[k]) | set(sups[label].get(k, [])))] for k in loose if loose[k] or sups[label].get(k)]
              for label, (lit, loose, _) in got.items()}
    labels = list(got)
    base = BASE if BASE in got else labels[0]
    other = OTHER if OTHER in got else (labels[1] if len(labels) > 1 else base)
    bl, bo, bunits = got[base]
    rivals = [got[l][:2] for l in labels if l != base] if all_dots else [got[other][:2]]
    unit_of = {k: u for u in bunits for k in u}
    todo, seen = [], set()
    for g, _ in d["greek"]:
        u = unit_of.get(g, (g,))
        if u in seen: continue
        seen.add(u)
        if not all(bl.get(k) == ol.get(k) and bo.get(k) == oo.get(k) for ol, oo in rivals for k in u) or any(judged[base].get(k) == "unsure" for k in u):
            todo.extend(u)
    rows = greek_rows(d)
    sps = {}
    for ln, o, lab in d.get("gturns", []):   # the Apology is one speech: no turns
        sps.setdefault(ln, []).append([o, lab])
    for r in rows:
        if r["id"] in sps:
            orig = d["lines"][r["id"]]                  # greek_rows may drop a hyphenated word's tail from the front
            shift = len(orig) - len(r["text"]) if orig.endswith(r["text"]) else 0
            r["sps"] = sorted([o - shift, lab] for o, lab in sps[r["id"]])
            assert all(0 <= o <= len(r["text"]) for o, _ in r["sps"]), (r["id"], r["sps"])
    order = [base] + [l for l in got if l != base]
    data = {"head": HEAD, "greek": rows, "english": d["english"], "paras": [], "eturns": d.get("eturns", []),
            "ticks": d["ticks"], "aligns": {l: aligns[l] for l in order}, "groups": {l: groups[l] for l in order},
            "units": [list(u) for u in bunits], "base": base, "sups": sups, "whys": whys, "free": free,
            "correct": {"todo": todo}, "morph": json.loads((HERE / (f"morph-{cut}.json" if (HERE / f"morph-{cut}.json").exists() else "morph.json")).read_text()),
            "phrases": {l: phrases[l] for l in order}, "judged": judged[base]}
    out = HERE / (f"page-{cut}" + ("-v7" if "Opus v7 + judge" in got else "")); out.mkdir(exist_ok=True)
    html = (HERE / "template.html").read_text().replace("<title>Word Hover, NE I.1</title>", f"<title>Alignment Review, {C['page']}</title>\n<meta name=\"claude:search\" content=\"A word-by-word alignment review page for {C['desc']}, a dialogue in short speaker turns: Greek on the left, an English translation on the right. Pointing at a word lights its partners in the other language; a correction mode lets the editor mark English words as literal, loose or supplied for each Greek word, group words into phrases, and saves each click.\">")
    (out / "index.html").write_text(html.replace("__DATA__", json.dumps(data, ensure_ascii=False)))
    for l in order:
        print(l, 'units with Supplied:', len({unit_of.get(k, (k,)) for k in sups[l]}), '· free entries:', len(free[l]))
    print({"units": len(seen), "dotted_units": len({unit_of.get(k, (k,)) for k in todo}), "dotted_tokens": len(todo)})


if __name__ == "__main__":
    a = sys.argv[2:]
    build(sys.argv[1], V7(sys.argv[1]) if a == ["v7"] else WORK(sys.argv[1]) if a == ["work"] else None, all_dots=a == ["work"])
