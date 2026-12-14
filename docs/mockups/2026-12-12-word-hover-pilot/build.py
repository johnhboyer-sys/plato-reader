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
FILES = {"Revised": "out-rev-ap17.json", "Opus v5": "out5s-ap17-claude-opus-5-5.json", "Sonnet v5": "out5s-ap17-claude-sonnet-5-5.json",
         "Opus v4": "out4s-ap17-claude-opus-5-5.json", "Sonnet v4": "out4s-ap17-claude-sonnet-5-5.json"}
# The page's starting reading, "Opus 5.5": John reviewed in order from the v4
# reading and had reached 17b1.6 on 2026-12-13 (48 of the first 62 tokens
# corrected). Up to there the start stays Opus v4, so no unit he passed over
# and accepted changes; after it, Opus v5. v5's notes on Greek the English
# leaves out are shown throughout, since they change no ruling.
# Since 2026-12-14 the page starts from "Revised" (revise.py): Opus 5.5 with the
# Smyth evaluation's readings, John's own rulings, and prepositions joined to
# their object phrases. Dotted units are where Revised differs from Opus 5.5.
BASE, MERGED, OLD, NEW, FRONTIER = "Revised", "Opus 5.5", ("Opus v4", "Sonnet v4"), ("Opus v5", "Sonnet v5"), "17b1.6"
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
        for t in out:                                    # an opening bracket or quote: the live offset points at it, the word follows
            if text[t[1]:t[1] + len(t[0])] != t[0] and text[t[1]:t[1] + 1] in "[⟨\"“‘(" and text[t[1] + 1:t[1] + 1 + len(t[0])] == t[0]:
                t[1] += 1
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


def clean_notes(cut, label, r):
    """Put the plain-English rewrites in notes-<cut>.txt in place of a model's
    notes (2026-12-14). A label the file covers must have a rewrite for every
    note and a note for every rewrite. The raw output is not changed."""
    p = HERE / f"notes-{cut}.txt"
    if not p.exists():
        return r
    rows = [l.split(" | ", 2) for l in p.read_text().splitlines() if l.strip() and not l.startswith("#")]
    assert all(len(x) == 3 for x in rows), (cut, "a line without two ' | '")
    mine = [(k, n) for lab, k, n in rows if lab == label]
    if not mine:
        return r
    new = dict(mine)
    assert len(new) == len(mine), (cut, label, "a unit given twice")
    r = json.loads(json.dumps(r))
    seen = set()
    for x, k in [(x, "+".join(x["g"])) for x in r.get("units") or []] + [(f, "free:" + "+".join(map(str, f["e"]))) for f in r.get("free") or []]:
        if x.get("why"):
            assert k in new, (cut, label, "no rewrite for", k)
            x["why"] = new[k]; seen.add(k)
    assert seen == set(new), (cut, label, "rewrites with no note", sorted(set(new) - seen))
    return r


def build():
    d = json.loads((HERE / "ap17.json").read_text())
    form = dict(d["greek"])
    got, sups, whys, free = {}, {}, {}, {}
    for label, f in FILES.items():
        r = clean_notes("ap17", label, json.loads((HERE / f).read_text()))
        lit, loose, sup, why, units = {}, {}, {}, {}, []
        for x in r.get("units") or []:
            g = [k for k in x["g"] if k in form]
            if len(g) > 1: units.append(tuple(g))
            for k in g:
                lit[k] = sorted(set(x["lit"]))
                sup[k] = sorted(set(x.get("sup") or []) - set(x["lit"]))
                loose[k] = sorted(set(x["loose"]) - set(x["lit"]) - set(sup[k]))
                if x.get("why") and (label == BASE or sup[k] or not (lit[k] or loose[k])): why[k] = x["why"]
        missing = [k for k in form if k not in lit]
        assert not missing, (label, "missing tokens", missing[:5])
        got[label] = (lit, loose, units)
        sups[label] = {k: v for k, v in sup.items() if v}
        whys[label] = why
        free[label] = [[sorted(set(f["e"])), f.get("why", "")] for f in r.get("free") or [] if f.get("e")]
    pos = {g: i for i, (g, _) in enumerate(d["greek"])}
    old = lambda k: pos[k] <= pos[FRONTIER]
    (o4l, o4o, o4u), (o5l, o5o, o5u) = got[OLD[0]], got[NEW[0]]
    blit = {k: (o4l if old(k) else o5l)[k] for k in form}
    bloose = {k: (o4o if old(k) else o5o)[k] for k in form}
    bunits_ = [u for u in o4u if all(old(k) for k in u)] + [u for u in o5u if not any(old(k) for k in u)]
    got[MERGED] = (blit, bloose, bunits_)
    sups[MERGED] = {k: v for k, v in sups[NEW[0]].items() if not old(k)}
    whys[MERGED] = {k: v for k, v in whys[NEW[0]].items() if not old(k) or not (blit[k] or bloose[k])}
    free[MERGED] = free[NEW[0]]
    aligns = {label: {k: v for k, v in lit.items() if v} for label, (lit, _, _) in got.items()}
    groups = {label: [[[k], sorted(set(lit[k]) | set(loose[k]) | set(sups[label].get(k, [])))] for k in loose if loose[k] or sups[label].get(k)]
              for label, (lit, loose, _) in got.items()}
    bl, bo, bunits = got[BASE]
    ol, oo, _ = got[MERGED]
    unit_of = {k: u for u in bunits for k in u}
    todo, seen = [], set()
    for g, _ in d["greek"]:
        u = unit_of.get(g, (g,))
        if u in seen: continue
        seen.add(u)
        if not all(bl.get(k) == ol.get(k) and bo.get(k) == oo.get(k) for k in u):
            todo.extend(u)
    order = [BASE, MERGED] + [l for l in FILES if l != BASE]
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
