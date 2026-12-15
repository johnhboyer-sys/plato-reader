"""Merge the two halves of the construction table and render it for reading.

    python3 -I merge_table.py      # table-nominal.json + table-verbal.json -> construction-table.json, CONSTRUCTION-TABLE.md

Stops on a malformed entry, a duplicate id, or a Smyth/Goodwin section that does
not exist. Prints the entries marked hard and those with a conflict for John.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
G = "/home/user/grammars/data"
KEYS = ["id", "construction", "example", "renderings", "level", "links", "smyth", "cgcg", "gmt", "hard", "john", "conflict", "check"]
CALLS = {"Literal", "Loose", "Supplied"}
AREAS = [("art", "Article"), ("adj", "Adjectives"), ("pron", "Pronouns"), ("noun", "Nouns"), ("case", "Cases"),
         ("prep", "Prepositions"), ("voc", "Address"), ("verb", "Verbs"), ("ptc", "Participles"), ("inf", "Infinitives"),
         ("an", "ἄν"), ("neg", "Negatives"), ("prt", "Particles"), ("cl", "Clauses"), ("idiom", "Idioms"), ("unit", "Unit rules")]


def nums(work):
    return {json.loads(l).get("n") for l in open(f"{G}/{work}/sections.jsonl")}


def main():
    entries, errs = [], []
    for name in ("table-nominal.json", "table-verbal.json"):
        p = HERE / name
        if not p.exists():
            sys.exit(f"{name}: missing")
        part = json.loads(p.read_text())
        if not part:
            sys.exit(f"{name}: empty")
        entries += part
    smyth, gmt = nums("smyth"), nums("goodwin-gmt")
    seen = set()
    for e in entries:
        i = e.get("id", "?")
        if set(e) != set(KEYS):
            errs.append(f"{i}: keys {sorted(set(e) ^ set(KEYS))}")
        if i in seen:
            errs.append(f"{i}: duplicate id")
        seen.add(i)
        if not re.fullmatch(r"[a-z]+(-[a-z0-9]+)+", i):
            errs.append(f"{i}: id not kebab-case with area prefix")
        if e.get("level") not in ("word", "phrase"):
            errs.append(f"{i}: level {e.get('level')}")
        for r in e.get("renderings", []):
            if r.get("call") not in CALLS:
                errs.append(f"{i}: call {r.get('call')} for {r.get('en')}")
        if not e.get("smyth") and not i.startswith("unit-"):  # unit rules are John's rulings, not grammar
            errs.append(f"{i}: no Smyth section")
        for n in e.get("smyth", []):
            if n not in smyth:
                errs.append(f"{i}: Smyth {n} does not exist")
        for n in e.get("gmt", []):
            if n not in gmt:
                errs.append(f"{i}: Goodwin {n} does not exist")
    if errs:
        sys.exit("\n".join(errs))

    order = {a: k for k, (a, _) in enumerate(AREAS)}
    entries.sort(key=lambda e: order.get(e["id"].split("-")[0], 99))
    (HERE / "construction-table.json").write_text(json.dumps(entries, ensure_ascii=False, indent=1) + "\n")

    out = ["# Construction table (draft)", "",
           "For the word-hover aligners. Call: **L** Literal, **Lo** Loose, **S** Supplied. "
           "Phrase: the words are grouped and each keeps its own English. "
           "Sections: Smyth (S), Cambridge Grammar (CGCG), Goodwin, *Moods and Tenses* (GMT). "
           "Built by `merge_table.py` from `table-nominal.json` and `table-verbal.json`; edit those, not this.", ""]
    ab = {"Literal": "L", "Loose": "Lo", "Supplied": "S"}
    for a, title in AREAS:
        group = [e for e in entries if e["id"].split("-")[0] == a]
        if not group:
            continue
        out += [f"## {title}", ""]
        for e in group:
            refs = "; ".join(x for x in [
                "S " + ", ".join(map(str, e["smyth"])),
                "CGCG " + ", ".join(e["cgcg"]) if e["cgcg"] else "",
                "GMT " + ", ".join(map(str, e["gmt"])) if e["gmt"] else ""] if x)
            flags = " · phrase" * (e["level"] == "phrase") + " · hard" * bool(e["hard"])
            out.append(f"**{e['construction']}** `{e['id']}`{flags}  ")
            out.append(f"{e['example']}: " + "; ".join(f"“{r['en']}” {ab[r['call']]}" for r in e["renderings"]) + f". ({refs})  ")
            out.append(f"Links: {e['links']}")
            if e["john"]:
                out.append(f"  \nJohn: {e['john']}")
            if e["check"]:
                out.append(f"  \nCheck: {e['check']}")
            if e["conflict"]:
                out.append(f"  \n**For John:** {e['conflict']}")
            out.append("")
    (HERE / "CONSTRUCTION-TABLE.md").write_text("\n".join(out))
    hard = [e["id"] for e in entries if e["hard"]]
    conf = [e for e in entries if e["conflict"]]
    print(f"{len(entries)} entries, {sum(e['level'] == 'phrase' for e in entries)} phrases, {len(hard)} hard, {len(conf)} conflicts")
    for e in conf:
        print(f"  {e['id']}: {e['conflict'][:160]}")


main()
