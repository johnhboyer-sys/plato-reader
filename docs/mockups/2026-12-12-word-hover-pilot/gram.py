"""Read a section of Smyth, Goodwin's Moods and Tenses, or the Cambridge Grammar.

    python3 -I gram.py smyth 2050          # Smyth section, as plain text
    python3 -I gram.py gmt 836             # Goodwin, Moods and Tenses
    python3 -I gram.py cgcg 52.46          # CGCG section (from the OCR text)
    python3 -I gram.py find smyth "articular infinitive"   # search; also gmt, cgcg

Smyth and Goodwin come from the grammars repo ($GRAMMARS, default /home/user/grammars).
CGCG comes from $CGCG_TEXT (default /home/user/cgcg/cgcg-best.txt): John's copy, OCR'd,
kept outside git. Pages marked (tesseract) are weaker on short Greek words and arrows.
"""
import html, json, os, re, sys

G = os.environ.get("GRAMMARS", "/home/user/grammars")
C = os.environ.get("CGCG_TEXT", "/home/user/cgcg/cgcg-best.txt")


def plain(h):
    h = re.sub(r"<(br|/p|/tr|/li|/h\d)[^>]*>", "\n", h)
    return re.sub(r"\n{3,}", "\n\n", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def sections(work):
    with open(f"{G}/data/{'smyth' if work == 'smyth' else 'goodwin-gmt'}/sections.jsonl") as f:
        for line in f:
            yield json.loads(line)


def cgcg_sec(n):
    text = open(C).read()
    # a section starts at a line beginning "n " (e.g. "52.46 The participle")
    m = re.search(rf"(?m)^(?:\(?\d+\)?\s*)?{re.escape(n)}\.?\s", text)
    if not m:
        sys.exit(f"CGCG {n}: not found")
    nxt = re.search(r"(?m)^\d{1,2}\.\d{1,3}\.?\s", text[m.end():])
    body = text[m.start(): m.end() + (nxt.start() if nxt else 4000)]
    page = text.rfind("=== page", 0, m.start())
    return text[page: text.find("\n", page)] + "\n" + body.strip()


def main(a):
    if len(a) >= 2 and a[0] in ("smyth", "gmt"):
        for s in sections(a[0]):
            if str(s["n"]) == a[1]:
                print(f"{a[0]} {s['n']}: {' > '.join(s['path'])}\n\n{plain(s['html'])}")
                return
        sys.exit(f"{a[0]} {a[1]}: not found")
    if len(a) >= 2 and a[0] == "cgcg":
        print(cgcg_sec(a[1]))
        return
    if len(a) >= 3 and a[0] == "find":
        q = a[2].lower()
        if a[1] == "cgcg":
            page = ""
            for line in open(C):
                if line.startswith("=== page"):
                    page = line.strip()
                elif q in line.lower():
                    print(f"{page}: {line.strip()[:200]}")
        else:
            for s in sections(a[1]):
                t = plain(s["html"])
                i = t.lower().find(q)
                if i >= 0:
                    print(f"{a[1]} {s['n']} ({s['head']}): …{t[max(0, i - 80): i + 120]}…".replace("\n", " "))
        return
    sys.exit(__doc__)


main(sys.argv[1:])
