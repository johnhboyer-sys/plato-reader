"""Cut the opening of the Apology (17a1-18a6, to "τἀληθῆ λέγειν.") from the live
book file into numbered Greek tokens and numbered words of Fowler's translation.

  curl -s https://plato-data.johnhboyer.com/Apology/book-01.json -o book-01.json
  python3 -I prep.py book-01.json        # writes ap17.json

Run it once. Every saved alignment and every correction points at the word
numbers in ap17.json, which is committed, so never re-cut it.

Token ids are "<Stephanus page><section><line>.<token>", e.g. "17a1.0".
Offsets are the live tokens' own; a word split by a line-end hyphen is one
token on its first line. Ticks are the section starts in Fowler's English: [label, offset, true].
"""
import json, re, sys

j = json.load(open(sys.argv[1]))
segs = {s["column"]: s for s in j["segments"]}
SECTIONS = ["17a", "17b", "17c", "17d", "18a"]
END = ("18a", 6)                       # last Greek line, kept whole
END_EN = "an orator’s virtue is to speak the truth."

greek, lines, offs = [], {}, {}
for sec in SECTIONS:
    for l in segs[sec]["greek"]:
        if sec == END[0] and l["n"] > END[1]:
            break
        ln = f"{sec}{l['n']}"
        lines[ln] = l["text"]
        for i, t in enumerate(l["tokens"]):
            greek.append([f"{ln}.{i}", t["t"]])
            offs[f"{ln}.{i}"] = t["o"]

english, ticks = "", []
for sec in SECTIONS:
    text = segs[sec]["english"]["text"].strip()
    if sec == END[0]:
        text = text[:text.index(END_EN) + len(END_EN)]
    base = len(english) + (1 if english else 0)
    ticks.append([sec, base, True])
    english = (english + " " if english else "") + text
assert "[^" not in english and "\n" not in english, "markup left in English"
words = [m.group() for m in re.finditer(r"[A-Za-z’'-]+", english)]
json.dump({"greek": greek, "lines": lines, "offs": offs, "english": english, "words": words, "ticks": ticks,
           "translator": "H. N. Fowler, 1914"},
          open("ap17.json", "w"), ensure_ascii=False, indent=1)
print(len(greek), "greek tokens;", len(words), "english words;", len(ticks), "ticks")
print(english[:120], "…", english[-120:])
print([(t[0], english[t[1]:t[1] + 25]) for t in ticks])
