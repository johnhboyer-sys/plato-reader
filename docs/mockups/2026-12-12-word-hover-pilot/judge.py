"""Guide Step 4: a judge that looks only at flagged units.

    python3 -I judge.py prompt cr43 out7-cr43-claude-opus-5-5.json out7-cr43-claude-sonnet-5-5.json > judge-cr43.txt
    python3 -I judge.py apply cr43 out7-cr43-claude-opus-5-5.json judge-out-cr43.json   # -> out7j-cr43.json, judge-unsure-cr43.md
    python3 -I judge.py prompt eu2a out7-eu2a-claude-fable-5-2.json out7-eu2a-claude-opus-5-5.json out7-eu2a-claude-sonnet-5-5.json
        # two other runs: a unit is flagged when either differs; a Fable base writes judge-unsure-<cut>-fable.md

A unit is flagged when: the checker flags it (coverage flags aside); the aligner set "check";
the second run reads any of its tokens differently; or a token in it is a participle, an
infinitive or ἄν (constructions the table marks hard), by the reader's parse.
The judge sees each flagged unit of the base run with its Greek line, the English around it,
the other run's reading, and the flags, and returns a verdict per unit:
{"g": [...], "verdict": "keep" | "fix", "lit": [...], "loose": [...], "sup": [...], "why": "...",
 "reason": "table id / Smyth section", "sure": true | false}.
"apply" writes the base run with the fixes, and lists the units the judge was unsure of for John.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from check_align import check  # noqa: E402

STRUCT = {"greek-missing", "greek-twice", "greek-unknown", "eng-missing", "eng-unknown", "phrase-unknown", "phrase-split"}


def load(n):
    return json.loads((HERE / n).read_text())


def reading(run):
    """token -> (lit, loose, sup) of its unit, plus its phrases' own English."""
    r = {}
    for u in run.get("units") or []:
        for t in u["g"]:
            r[t] = (tuple(sorted(u.get("lit", []))), tuple(sorted(u.get("loose", []))), tuple(sorted(u.get("sup", []))))
    return r


def flagged(cut_name, base_f, other_fs):
    cut, base = load(f"{cut_name}.json"), load(base_f)
    others = [load(f) for f in other_fs]
    morph = load(f"morph-{cut_name}.json") if (HERE / f"morph-{cut_name}.json").exists() else load("morph.json")
    flags = check(cut, base)[0]
    why = {}
    for n, u in enumerate(base["units"]):
        key = "+".join(u["g"])
        w = []
        for c, where, m in flags:
            if c in STRUCT:
                continue
            if where == key or (where.startswith("word ") and key in m) or any(where == t for t in u["g"]):
                w.append(f"checker: {c} ({m})")
        if u.get("check"):
            w.append("aligner unsure")
        ra = reading(base)
        for o in others:
            rb = reading(o)
            if any(ra.get(t) != rb.get(t) for t in u["g"]):
                w.append("the other run differs" if len(others) == 1 else "another run differs")
        for t in u["g"]:
            for card in morph.get(t, [])[:1]:
                ps = " ".join(card.get("p", []))
                if " part " in f" {ps} " or "inf " in f"{ps} " or card.get("h") == "ἄν":
                    w.append(f"hard: {card.get('h')} {ps}".strip())
                    break
        if w:
            why[n] = sorted(set(w))
    return cut, base, others, why


def context(cut, toks, ix):
    lines = sorted({t.split(".")[0] for t in toks})
    g = " / ".join(f"{l}: {cut['lines'][l]}" for l in lines)
    words = cut["words"]
    lo, hi = (max(0, min(ix) - 12), min(len(words), max(ix) + 13)) if ix else (0, 0)
    return g, " ".join(f"{words[i]}[{i}]" for i in range(lo, hi))


def prompt(cut_name, base_f, other_fs):
    cut, base, others, why = flagged(cut_name, base_f, other_fs)
    form = dict(cut["greek"])
    rbs = [reading(o) for o in others]
    items = []
    for n, w in why.items():
        u = base["units"][n]
        ix = u.get("lit", []) + u.get("loose", []) + u.get("sup", []) + [i for rb in rbs for t in u["g"] for x in rb.get(t, ()) for i in x]
        if not ix:  # no English either way: centre on the neighbours' English
            near = [i for v in reading(base).values() for x in v for i in x]
            ix = near[:1]
        g, e = context(cut, u["g"], ix)
        oth = [{t: dict(zip(("lit", "loose", "sup"), rb[t])) for t in u["g"] if t in rb} for rb in rbs]
        items.append(f"### {' '.join(form[t] for t in u['g'])}  {u['g']}\nWhy flagged: {'; '.join(w)}\nGreek: {g}\nEnglish: {e}\n"
                     f"This run: lit {u.get('lit', [])}, loose {u.get('loose', [])}, sup {u.get('sup', [])}, why \"{u.get('why', '')}\"\n"
                     + "\n".join(f"Other run{'' if len(oth) == 1 else ' ' + str(j + 1)} (by token): {json.dumps(o, ensure_ascii=False)}" for j, o in enumerate(oth)))
    head = f"""You are the judge for a word-by-word Greek–English alignment of {cut.get('title', cut_name)} ({cut.get('translator', '')}). An aligner marked each Greek unit's English as Literal (within the normal range of renderings a grammar lists for that form or construction, including English that spells out the form), Loose (the sense, by a rendering outside that range, including a passive made active) or Supplied (no Greek behind it, from context; always with a note). The units below were flagged for a second look. For each, decide against the construction table and the grammar, not against the other run: the other run is a second opinion and is often wrong too.

Work in /home/user/plato-reader/docs/mockups/2026-12-12-word-hover-pilot/. Read the table index with `python3 -I table.py --index`, full entries with `python3 -I table.py <id>`, Smyth with `python3 -I gram.py smyth <N>`, Goodwin with `gram.py gmt <N>`, and the lexicon with `python3 -I lex.py {cut_name} <token id> --short` (LSJ, Middle Liddell and Ast's Lexicon Platonicum; it says which sense, if any, cites this passage). English word numbers are in brackets after each word.

Meaning counts as well as grammar: English within a sense the LSJ or Ast lists for the word is Literal, figurative, special and extended senses included; Loose is the translator's own recasting. For every unit whose English is Loose because of the word's meaning (not because of voice or construction), look the word up before you keep it Loose, and say in "reason" what the entry gives (e.g. "LSJ II.1, Ast I cite Cri. 43a"). Cite an entry only if you read it with lex.py.

Rules you must keep: every English word in one place only (if you move a word, say where it came from); notes in the house style (Greek bare, its meaning in single quotes, the translator's words in double quotes, sc., (Smyth N)), a short plain sentence, never a bare tag; ἆρα has no English unless the translator writes a listed phrase.

Return JSON only: {{"verdicts": [{{"g": [<the unit's ids>], "verdict": "keep" or "fix", "lit": [...], "loose": [...], "sup": [...], "why": "...", "reason": "<table id and/or Smyth section, one line>", "sure": true or false}}]}}, one per unit below. For "keep", copy the unit's lists and note. Set "sure": false when the table and grammar do not settle it; a person will review those.

{len(items)} flagged units of {len(base['units'])}:
"""
    return head + "\n\n".join(items)


def apply(cut_name, base_f, verdict_f):
    cut, base = load(f"{cut_name}.json"), load(base_f)
    vs = load(verdict_f)["verdicts"]
    by = {"+".join(v["g"]): v for v in vs}
    out, fixed, unsure = json.loads(json.dumps(base)), 0, []
    for u in out["units"]:
        v = by.get("+".join(u["g"]))
        if not v:
            continue
        if v["verdict"] == "fix":
            for k in ("lit", "loose", "sup", "why"):
                u[k] = v[k]
            fixed += 1
        u["judged"] = "sure" if v.get("sure") else "unsure"
        if not v.get("sure"):
            unsure.append(v)
    name = base_f.replace("out7-", "out7j-").replace("-claude-opus-5-5", "").replace("-claude-sonnet-5-5", "")
    (HERE / name).write_text(json.dumps(out, ensure_ascii=False, indent=1))
    form, W = dict(cut["greek"]), cut["words"]
    md = [f"# Judge: units left for John ({cut_name})", "", f"{len(vs)} units judged, {fixed} fixed, {len(unsure)} unsure.", ""]
    for v in unsure:
        en = lambda L: " ".join(f"\"{W[i]}\"" for i in L) or "none"
        md.append(f"- **{' '.join(form[t] for t in v['g'])}** ({'+'.join(v['g'])}): Literal {en(v['lit'])}; Loose {en(v['loose'])}; Supplied {en(v['sup'])}. {v.get('why', '')} — {v.get('reason', '')}")
    (HERE / f"judge-unsure-{cut_name}{'-fable' if 'fable' in base_f else ''}.md").write_text("\n".join(md) + "\n")
    flags = check(cut, out)[0]
    print(f"{name}: {len(vs)} judged, {fixed} fixed, {len(unsure)} unsure; checker after: {len(flags)} flags")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "prompt":
        print(prompt(a[1], a[2], a[3:]))
    elif len(a) == 4 and a[0] == "apply":
        apply(a[1], a[2], a[3])
    else:
        sys.exit(__doc__)
