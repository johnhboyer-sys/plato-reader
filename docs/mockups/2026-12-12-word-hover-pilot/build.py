"""Build the Apology review page from template.html, the cut (ap17.json) and the
aligner outputs. A copy of aristotle-reader's word-hover review page
(docs/mockups/2026-11-18-word-hover/build.py, review_from), with Stephanus ids.

  python3 -I build.py        # writes page/index.html (gitignored)

Every unit starts at BASE's reading. Dotted units are those where BASE and the
next aligner disagree; John checks every word regardless.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
# Prompt v5p (2026-12-13) adds Supplied, a note on what it does, and "free" English.
FILES = {"Opus v5": "out5s-ap17-claude-opus-5-5.json", "Sonnet v5": "out5s-ap17-claude-sonnet-5-5.json",
         "Opus v4": "out4s-ap17-claude-opus-5-5.json", "Sonnet v4": "out4s-ap17-claude-sonnet-5-5.json"}
BASE = "Opus v5"
HEAD = {"work": "Apology", "where": "Opening", "num": "", "title": "Socrates’ preface: how he will speak",
        "bekker": "17a1–18a6", "translator": "H. N. Fowler, 1914", "scheme": "stephanus"}


def greek_rows(d):
    """One row per line. A word split by a line-end hyphen is shown whole on its
    first line, and its tail is taken off the next line."""
    by_line = {}
    for g, f in d["greek"]:
        by_line.setdefault(g.split(".")[0], []).append((g, f, d["offs"][g]))
    rows, prev = [], None
    for ln, toks in by_line.items():
        text = d["lines"][ln]
        out = [[f, o, int(g.split(".")[1])] for g, f, o in toks]
        if prev and prev["text"].endswith("-"):          # tail of the last word on the line before
            cut = out[0][1]
            text = text[cut:]
            for t in out: t[1] -= cut
        last = out[-1]
        if text[last[1]:last[1] + len(last[0])] != last[0]:
            assert text.endswith("-"), (ln, last)
            text = text[:last[1]] + last[0]
        for f, o, _ in out:
            assert text[o:o + len(f)] == f, (ln, f, o)
        sec = ln.rstrip("0123456789")
        row = {"id": ln, "label": sec if ln == sec + "1" else "", "text": text, "toks": out}
        rows.append(row); prev = row
    return rows


def build():
    d = json.loads((HERE / "ap17.json").read_text())
    form = dict(d["greek"])
    got, sups, whys, free = {}, {}, {}, {}
    for label, f in FILES.items():
        r = json.loads((HERE / f).read_text())
        lit, loose, sup, why, units = {}, {}, {}, {}, []
        for x in r.get("units") or []:
            g = [k for k in x["g"] if k in form]
            if len(g) > 1: units.append(tuple(g))
            for k in g:
                lit[k] = sorted(set(x["lit"]))
                sup[k] = sorted(set(x.get("sup") or []) - set(x["lit"]))
                loose[k] = sorted(set(x["loose"]) - set(x["lit"]) - set(sup[k]))
                if x.get("why") and (sup[k] or not (lit[k] or loose[k])): why[k] = x["why"]
        missing = [k for k in form if k not in lit]
        assert not missing, (label, "missing tokens", missing[:5])
        got[label] = (lit, loose, units)
        sups[label] = {k: v for k, v in sup.items() if v}
        whys[label] = why
        free[label] = [[sorted(set(f["e"])), f.get("why", "")] for f in r.get("free") or [] if f.get("e")]
    aligns = {label: {k: v for k, v in lit.items() if v} for label, (lit, _, _) in got.items()}
    groups = {label: [[[k], sorted(set(lit[k]) | set(loose[k]) | set(sups[label].get(k, [])))] for k in loose if loose[k] or sups[label].get(k)]
              for label, (lit, loose, _) in got.items()}
    bl, bo, bunits = got[BASE]
    other = next(l for l in FILES if l != BASE)
    ol, oo, _ = got[other]
    unit_of = {k: u for u in bunits for k in u}
    todo, seen = [], set()
    for g, _ in d["greek"]:
        u = unit_of.get(g, (g,))
        if u in seen: continue
        seen.add(u)
        if not all(bl.get(k) == ol.get(k) and bo.get(k) == oo.get(k) for k in u):
            todo.extend(u)
    order = [BASE] + [l for l in FILES if l != BASE]
    data = {"head": HEAD, "greek": greek_rows(d), "english": d["english"], "paras": [],
            "ticks": d["ticks"], "aligns": {l: aligns[l] for l in order}, "groups": {l: groups[l] for l in order},
            "units": [list(u) for u in bunits], "base": BASE, "sups": sups, "whys": whys, "free": free, "correct": {"todo": todo}, "morph": json.loads((HERE / "morph.json").read_text())}
    out = HERE / "page"; out.mkdir(exist_ok=True)
    html = (HERE / "template.html").read_text().replace("<title>Word Hover, NE I.1</title>", "<title>Alignment Review, Apology 17a–18a</title>\n<meta name=\"claude:search\" content=\"A word-by-word alignment review page for the opening of Plato's Apology: Greek on the left, an English translation on the right. Pointing at a word lights its partners in the other language; a correction mode lets the editor mark English words as literal, loose or supplied for each Greek word and saves each click.\">")
    (out / "index.html").write_text(html.replace("__DATA__", json.dumps(data, ensure_ascii=False)))
    for l in order:
        print(l, 'units with Supplied:', len({unit_of.get(k, (k,)) for k in sups[l]}), '· free entries:', len(free[l]))
    print({"units": len(seen), "dotted_units": len({unit_of.get(k, (k,)) for k in todo}), "dotted_tokens": len(todo)})


if __name__ == "__main__":
    build()
