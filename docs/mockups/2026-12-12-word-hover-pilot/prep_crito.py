"""Cut the opening of the Crito (43a1-44b4, to Socrates' "ὦ Κρίτων." after the
dream) from the live book file, for the turn-based test of prompt v6p. John,
2026-12-14: test on a proper turn-based dialogue. Same translator as the
Apology (Fowler), 27 speaker turns.

  curl -s https://plato-data.johnhboyer.com/Crito/book-01.json -o crito.json
  python3 -I prep_crito.py crito.json        # writes cr43.json

As with ap17.json: run once, commit, never re-cut.

Same format as ap17.json, plus speaker turns:
  "gturns": [[line id, offset in the line, label]]   e.g. ["43a1", 0, "ΣΩ."]
  "eturns": [[offset in the English, display]]        e.g. [0, "Socrates."]
The labels are not tokens and not words: no alignment points at them.
"""
import json, re, sys

j = json.load(open(sys.argv[1]))
segs = {s["column"]: s for s in j["segments"]}
SECTIONS = ["43a", "43b", "43c", "43d", "44a", "44b"]
END = ("44b", 4)                       # last Greek line, kept whole
END_EN = "No, a clear one, at any rate, I think, Crito."

greek, lines, offs, gturns = [], {}, {}, []
for sec in SECTIONS:
    sp = {x["line"]: (x["offset"], x["label"]) for x in segs[sec].get("speakers", [])}
    for l in segs[sec]["greek"]:
        if sec == END[0] and l["n"] > END[1]:
            break
        ln = f"{sec}{l['n']}"
        lines[ln] = l["text"]
        if l["n"] in sp:
            gturns.append([ln, *sp[l["n"]]])
        for i, t in enumerate(l["tokens"]):
            greek.append([f"{ln}.{i}", t["t"]])
            offs[f"{ln}.{i}"] = t["o"]

english, ticks, eturns = "", [], []
for sec in SECTIONS:
    raw = segs[sec]["english"]["text"]
    text = raw.strip()
    lead = len(raw) - len(raw.lstrip())
    if sec == END[0]:
        text = text[:text.index(END_EN) + len(END_EN)]
    base = len(english) + (1 if english else 0)
    ticks.append([sec, base, True])
    for t in segs[sec]["english"]["turns"]:
        o = t["offset"] - lead
        if 0 <= o < len(text):
            eturns.append([base + o, t["display"]])
    english = (english + " " if english else "") + text
assert "[^" not in english and "\n" not in english, "markup left in English"
words = [m.group() for m in re.finditer(r"[A-Za-z’'-]+", english)]
assert len(gturns) == len(eturns), (len(gturns), len(eturns))
json.dump({"greek": greek, "lines": lines, "offs": offs, "english": english, "words": words, "ticks": ticks,
           "gturns": gturns, "eturns": eturns, "translator": "H. N. Fowler, 1914"},
          open("cr43.json", "w"), ensure_ascii=False, indent=1)
print(len(greek), "greek tokens;", len(words), "english words;", len(gturns), "turns")
for (ln, o, g), (eo, e) in zip(gturns, eturns):
    print(f"{g:5} {lines[ln][o:o + 30]:32} | {e:10} {english[eo:eo + 40]}")
