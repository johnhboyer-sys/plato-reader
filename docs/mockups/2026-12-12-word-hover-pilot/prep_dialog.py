"""Cut a stretch of quick back-and-forth from a live book file, for the turn-based
test of prompt v6p. John, 2026-12-14: "run euthyphro", "and ion", "and some back
and forth". Same format as cr43.json (prep_crito.py), which stays as it is.

  curl -s https://plato-data.johnhboyer.com/Euthyphro/book-01.json -o euth.json
  curl -s https://plato-data.johnhboyer.com/Ion/book-01.json -o ion.json
  python3 -I prep_dialog.py eu10 euth.json      # writes eu10.json
  python3 -I prep_dialog.py io530 ion.json      # writes io530.json

As with ap17.json and cr43.json: run once, commit, never re-cut.

The English section breaks do not always fall where the Greek ones do (Fowler's
"We shall soon know more about this, my friend", Τάχ', ὠγαθέ, βέλτιον εἰσόμεθα, is
printed at the end of 9e), so the English span runs from START_EN to END_EN
across whole sections, and the Greek from the first line of the first Greek
section to END. Turns are paired in order over the whole span, and the speakers
must match.
"""
import json, re, sys

CUTS = {
    "eu10": {"title": "Plato, Euthyphro 10a1–10e8", "translator": "H. N. Fowler, 1914",
             "greek": ["10a", "10b", "10c", "10d", "10e"], "end": ("10e", 8),
             "english": ["9e", "10a", "10b", "10c", "10d", "10e"],
             "start_en": "We shall soon know more about this, my friend.", "end_en": "Very true.",
             "who": {"ΣΩ.": "Socrates", "ΕΥΘ.": "Euthyphro"}},
    "io530": {"title": "Plato, Ion 530a1–531b10", "translator": "W. R. M. Lamb, 1925",
              "greek": ["530a", "530b", "530c", "530d", "531a", "531b"], "end": ("531b", 10),
              "english": ["530a", "530b", "530c", "530d", "531a", "531b"],
              "start_en": "Welcome, Ion.", "end_en": "Of course.",
              "who": {"ΣΩ.": "Soc.", "ΙΩΝ.": "Ion."}},
}

name, src = sys.argv[1], sys.argv[2]
C = CUTS[name]
j = json.load(open(src))
segs = {s["column"]: s for s in j["segments"]}

greek, lines, offs, gturns = [], {}, {}, []
for sec in C["greek"]:
    sp = {}
    for x in segs[sec].get("speakers", []):
        sp.setdefault(x["line"], []).append((x["offset"], x["label"]))
    for l in segs[sec]["greek"]:
        if sec == C["end"][0] and l["n"] > C["end"][1]:
            break
        ln = f"{sec}{l['n']}"
        lines[ln] = l["text"]
        for o, lab in sp.get(l["n"], []):
            gturns.append([ln, o, lab])
        for i, t in enumerate(l["tokens"]):
            greek.append([f"{ln}.{i}", t["t"]])
            offs[f"{ln}.{i}"] = t["o"]

english, ticks, eturns = "", [], []
first, last = C["english"][0], C["english"][-1]
for sec in C["english"]:
    raw = segs[sec]["english"]["text"]
    lead = len(raw) - len(raw.lstrip())
    text = raw.strip()
    cut0 = 0
    if sec == first:
        cut0 = text.index(C["start_en"])
    end = len(text)
    if sec == last:
        end = text.index(C["end_en"], cut0) + len(C["end_en"])
    part = text[cut0:end]
    base = len(english) + (1 if english else 0)
    ticks.append([C["greek"][0] if sec == first else sec, base, True])
    for t in segs[sec]["english"].get("turns", []):
        o = t["offset"] - lead - cut0
        if 0 <= o < len(part):
            eturns.append([base + o, t["display"]])
    english = (english + " " if english else "") + part
assert "[^" not in english and "\n" not in english, "markup left in English"
# the first section's ticks: drop a duplicate label when the English span began inside the section before
ticks = [t for i, t in enumerate(ticks) if not (i and t[0] == ticks[0][0])]
words = [m.group() for m in re.finditer(r"[A-Za-z’'-]+", english)]

# a label printed after the last word of a line (Ion 531b9) goes to the start of the next line
ids = list(lines)
for t in gturns:
    if t[1] and not lines[t[0]][t[1]:].strip() and t[0] != ids[-1]:
        t[0], t[1] = ids[ids.index(t[0]) + 1], 0
norm = lambda lab: lab.lstrip("—")
assert len(gturns) == len(eturns), (len(gturns), len(eturns))
for (ln, o, g), (eo, e) in zip(gturns, eturns):
    assert C["who"][norm(g)].rstrip(".") in e, (ln, g, e)
json.dump({"greek": greek, "lines": lines, "offs": offs, "english": english, "words": words, "ticks": ticks,
           "gturns": gturns, "eturns": eturns, "translator": C["translator"], "title": C["title"]},
          open(f"{name}.json", "w"), ensure_ascii=False, indent=1)
print(name, len(greek), "greek tokens;", len(words), "english words;", len(gturns), "turns")
for (ln, o, g), (eo, e) in zip(gturns, eturns):
    print(f"{g:6} {lines[ln][o:o + 30]:32} | {e:10} {english[eo:eo + 40]}")
