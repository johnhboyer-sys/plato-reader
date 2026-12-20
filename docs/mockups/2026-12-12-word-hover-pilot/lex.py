"""Look up a word in the LSJ, the Middle Liddell and Ast's Lexicon Platonicum, and say which
sense, if any, cites the passage being aligned.

    python3 -I lex.py cr43 43a6.1           # a token of a cut: its headword(s) from the reader's parse, passage Crito 43a
    python3 -I lex.py ὑπακούω Cri.43a        # a headword and a passage
    python3 -I lex.py ὑπακούω                # a headword alone
    add --short for the sense outline and the citing senses only (no full LSJ text)

Sources:
- LSJ and Middle Liddell: the packs in the grammars repo ($GRAMMARS, default /home/user/grammars,
  data/wordtool/grc-lsj.pack and grc-ml.pack), read with its own extract.py.
- Ast, Lexicon Platonicum (1835-38), digitized by Lexeis at Cornell: fetched one entry at a time
  from lexeis.org/plato/api/getEntry.php and cached in $LEX_CACHE (default ./lex-cache, gitignored).
  A small academic server: one request at a time, a pause before each, nothing fetched twice.

What counts (John, 2026-12-15): English within a sense the LSJ or Ast lists for the word is
Literal, figurative, special and extended senses included. Loose is the translator's own recasting.
An entry that files this very passage under a sense is the strongest evidence.
"""
import fcntl, html, json, os, re, sys, time, unicodedata, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
G = os.environ.get("GRAMMARS", "/home/user/grammars")
CACHE = Path(os.environ.get("LEX_CACHE", HERE / "lex-cache"))
sys.path.insert(0, f"{G}/scripts/wordtool")
CUTS = {"ap17": "Ap", "eu10": "Euthphr", "cr43": "Cri", "io530": "Ion", "eu2a": "Euthphr", "eu3c": "Euthphr", "eu4b": "Euthphr", "eu5b": "Euthphr", "eu6b": "Euthphr", "eu7b": "Euthphr", "eu8b": "Euthphr", "eu9b": "Euthphr", "eu10e": "Euthphr", "eu11e": "Euthphr", "eu12e": "Euthphr", "eu13e": "Euthphr", "eu14e": "Euthphr"}   # Lexeis and LSJ abbreviations agree


def plain(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def lsj(word, dataset):
    try:
        import extract
    except ImportError:
        return []
    return extract.get(dataset, word)


def ast(word):
    CACHE.mkdir(exist_ok=True)
    f = CACHE / (unicodedata.normalize("NFC", word) + ".json")
    if f.exists():
        return json.loads(f.read_text())
    with open(CACHE / ".lock", "w") as lock:   # one request at a time, across concurrent aligners
        fcntl.flock(lock, fcntl.LOCK_EX)
        if f.exists():
            return json.loads(f.read_text())
        return fetch_ast(word, f)


def fetch_ast(word, f):
    time.sleep(1.0)
    req = urllib.request.Request("https://lexeis.org/plato/api/getEntry.php",
                                 data=json.dumps({"searchQuery": word, "groupsAsNumbers": False}).encode(),
                                 headers={"Content-Type": "application/json", "User-Agent": "plato-reader-aligner (research)"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            body = r.read().decode()
        d = json.loads(body) if body.strip() else {}
    except Exception as e:
        return {"error": str(e)}
    if d.get("token"):
        f.write_text(json.dumps(d, ensure_ascii=False))
    return d


def ast_outline(d, cite):
    out, hits = [], []

    def walk(lst, depth):
        for x in lst:
            t = x.get("text") or {}
            refs = t.get("refList", [])
            label = f"{t.get('identifier', '')} {t.get('start', '').strip()}".strip()
            mine = [r for r in refs if cite and r["ref"].replace(".", "") == cite.replace(".", "")]
            line = "  " * depth + label + (f"  [{len(refs)} passages]" if refs else "")
            if mine:
                line += "  <-- cites this passage: " + mine[0]["note"].strip()
                hits.append(label)
            out.append(line)
            walk(x.get("subList", []), depth + 1)
    walk(d.get("fullDefinition") or [], 0)
    return out, hits


def lsj_cites(text, abbr, page):
    """Where the LSJ text cites the passage (e.g. 'Cri. 43a'), with what precedes it in that sense."""
    out = []
    for m in re.finditer(rf"\b{re.escape(abbr)}\.?\s*{page}\b", text):
        start = max(text.rfind(" I. ", 0, m.start()), text.rfind(" II. ", 0, m.start()), text.rfind(" III. ", 0, m.start()),
                    max((mm.start() for mm in re.finditer(r"\s\d\.\s", text[:m.start()])), default=0),
                    max((mm.start() for mm in re.finditer(r"\s[a-h]\.\s", text[:m.start()])), default=0))
        out.append(text[start: m.end()].strip())
    return out


def lookup(word, cite=None, short=False):
    abbr, page = (re.match(r"([A-Za-z0-9]+)\.?(\d+)\.?([a-e])", cite).groups()[:1] + (re.match(r"[A-Za-z0-9]+\.?(\d+\.?[a-e])", cite).group(1).replace(".", ""),)) if cite else (None, None)
    print(f"=== {word}" + (f"  (passage {abbr} {page})" if cite else ""))
    for ds, name in (("grc-lsj", "LSJ"), ("grc-ml", "Middle Liddell")):
        es = lsj(word, ds)
        if not es:
            print(f"{name}: no entry"); continue
        for e in es[:2]:
            t = plain(e["html"])
            if cite:
                for c in lsj_cites(t, abbr, page):
                    print(f"{name} cites this passage: …{c}")
            if not short or name == "Middle Liddell":
                print(f"{name}: {t}")
    d = ast(word)
    if not d or d.get("error") or not d.get("token"):
        print("Ast: no entry" + (f" ({d.get('error')})" if d and d.get("error") else ""))
        return
    print(f"Ast (Lexicon Platonicum, via Lexeis): {d['token']} — {d.get('shortDef', '')}; {(d.get('frequency') or {}).get('all', '?') if isinstance(d.get('frequency'), dict) else '?'} occurrences in Plato")
    lines, hits = ast_outline(d, f"{abbr}.{page[:-1]}.{page[-1]}" if cite else None)
    for l in lines:
        print("  " + l)
    if cite and not hits:
        print(f"  (Ast files {abbr} {page} under no sense)" if not any(o[0] == f"{abbr}.{page[:-1]}.{page[-1]}" for o in d.get("occurrences", []))
              else f"  (Ast lists {abbr} {page} among its occurrences but quotes it under no sense)")


def main(a):
    short = "--short" in a
    a = [x for x in a if x != "--short"]
    if not a:
        sys.exit(__doc__)
    if a[0] in CUTS and len(a) == 2:                      # a token of a cut
        morph = json.loads((HERE / (f"morph-{a[0]}.json" if (HERE / f"morph-{a[0]}.json").exists() else "morph.json")).read_text())   # the Apology's is morph.json
        heads = list(dict.fromkeys(c["h"] for c in morph.get(a[1], []) if not c.get("u"))) or \
            list(dict.fromkeys(c["h"] for c in morph.get(a[1], [])))
        if not heads:
            sys.exit(f"{a[0]} {a[1]}: no parse")
        cite = f"{CUTS[a[0]]}.{re.match(r'(\d+[a-e])', a[1]).group(1)}"
        for h in heads:
            lookup(h, cite, short)
    else:
        lookup(a[0], a[1] if len(a) > 1 else None, short)


if __name__ == "__main__":
    main(sys.argv[1:])
