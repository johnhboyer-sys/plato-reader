"""Smyth's Greek Grammar from John's grammata site, for agents checking alignments.

  python3 -I smyth.py 2369          # the text of §2369 (and its lettered notes)
  python3 -I smyth.py 2369 2375     # several sections
  python3 -I smyth.py --toc         # the table of contents, with section ranges
  python3 -I smyth.py --find "μέν"  # sections in the cached chapters that mention a phrase

Pages are cached in $SMYTH_CACHE (default: ./smyth-cache, gitignored). Each page
on grammata.pages.dev/smyth/N carries N's whole chapter, every section in an
<article data-n="…">.
"""
import html, os, re, sys, urllib.request
from pathlib import Path

CACHE = Path(os.environ.get("SMYTH_CACHE", Path(__file__).parent / "smyth-cache"))
CACHE.mkdir(exist_ok=True)


def page(n):
    for f in CACHE.glob("*.html"):
        if f'data-n="{n}"' in f.read_text():
            return f.read_text()
    url = f"https://grammata.pages.dev/smyth/{n}/"
    h = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "word-hover-pilot"}), timeout=60).read().decode()
    (CACHE / f"{n}.html").write_text(h)
    return h


def text(s):
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    s = re.sub(r"<(br|p|div|li)[^>]*>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    s = re.sub(r"[ \t]+", " ", s)
    return re.sub(r"\n\s*\n+", "\n", s).replace(" Copy ", " ").strip()


def section(n):
    h = page(n)
    m = re.search(rf'<article class="reader-section[^"]*" data-n="{n}"', h)
    if not m:
        return f"§{n}: not found"
    end = h.find('<article class="reader-section', m.end())
    return text(h[m.start(): end if end > 0 else len(h)])


def toc():
    h = page(1)
    i, j = h.find("Contents"), h.find('<main')
    flat = text(h[i:j]).replace("\n", " ")
    return "\n".join(f"{t.strip()} §{r}" for t, r in re.findall(r"([^§]+?)\s*§(\d+(?:–\d+)?)", flat))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--toc"]:
        print(toc())
    elif a[:1] == ["--find"]:
        for f in sorted(CACHE.glob("*.html")):
            for m in re.finditer(r'<article class="reader-section[^"]*" data-n="(\d+)"(.*?)(?=<article class="reader-section|$)', f.read_text(), re.S):
                if a[1] in m.group(2):
                    print(f"§{m.group(1)}:", text(m.group(2))[:200].replace("\n", " "))
    else:
        for n in a:
            print(section(n)); print("-" * 60)
