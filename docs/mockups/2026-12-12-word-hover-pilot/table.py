"""The construction table, for aligners: a compact index for the prompt, and full entries on demand.

    python3 -I table.py art-subst-adj        # one entry in full (renderings, links, sections, John's ruling)
    python3 -I table.py --index              # the compact index the v7 prompt carries
    python3 -I table.py --find "participle"  # entries whose construction or links mention a phrase
"""
import json, re, sys
from pathlib import Path

T = json.loads((Path(__file__).parent / "construction-table.json").read_text())
AB = {"Literal": "L", "Loose": "Lo", "Supplied": "S"}


def first_sentence(s):
    m = re.match(r"(.+?[.;])(\s|$)", s)
    return m.group(1) if m else s


def index_line(e):
    r = "; ".join(f"{AB[x['call']]} {x['en']}" for x in e["renderings"])
    s = f"[{e['id']}] {e['construction']}{' (phrase)' if e['level'] == 'phrase' else ''}: {r}. {first_sentence(e['links'])}"
    return s + (f" (Smyth {', '.join(map(str, e['smyth'][:2]))})" if e["smyth"] else "")


def full(e):
    out = [f"[{e['id']}] {e['construction']} — {e['level']}{', hard' if e['hard'] else ''}", f"Example: {e['example']}"]
    out += [f"  {x['call']}: {x['en']}" for x in e["renderings"]]
    out += [f"Links: {e['links']}"]
    refs = [f"Smyth {', '.join(map(str, e['smyth']))}" if e["smyth"] else "", f"CGCG {', '.join(e['cgcg'])}" if e["cgcg"] else "",
            f"Goodwin {', '.join(map(str, e['gmt']))}" if e["gmt"] else ""]
    out += ["Sections: " + "; ".join(x for x in refs if x)]
    if e["john"]:
        out.append(f"Ruling: {e['john']}")
    if e["check"]:
        out.append(f"Check: {e['check']}")
    return "\n".join(out)


def index():
    return "\n".join(index_line(e) for e in T)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--index"]:
        print(index())
    elif len(a) == 2 and a[0] == "--find":
        q = a[1].lower()
        for e in T:
            if q in (e["construction"] + " " + e["links"]).lower():
                print(index_line(e))
    elif len(a) == 1:
        hit = [e for e in T if e["id"] == a[0]]
        sys.exit(full(hit[0]) if not hit else print(full(hit[0])))
    else:
        sys.exit(__doc__)
