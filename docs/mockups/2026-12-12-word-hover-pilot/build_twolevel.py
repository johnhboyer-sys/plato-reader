"""Two-level alignment mockup: phrase and word (John, 2026-12-15).

Apology 17a1-17a6 from john-ap17.json. Units he made of more than one word
become phrases, split here by hand into word links where a word has English
of its own. Writes twolevel.html.

    python3 -I build_twolevel.py
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
cut = json.loads((HERE / "ap17.json").read_text())
john = json.loads((HERE / "john-ap17.json").read_text())

LINES = ["17a1", "17a2", "17a3", "17a4", "17a5", "17a6"]
NWORDS = 74  # English words 0-73: "How ... deceived by me"

W = lambda g, lit=(), loose=(), sup=(), why="": dict(g=g, lit=list(lit), loose=list(loose), sup=list(sup), why=why)

# Phrases: the phrase's own English (plit/ploose) is English that renders the
# phrase as a whole and no single word in it.
PHRASES = [
    dict(kind="vocative", why="ὦ with the vocative: the address.",
         words=[W(["17a1.3"], why="ὦ marks the address; Fowler has no \"O\"."),
                W(["17a1.4"], lit=[2]), W(["17a1.5"], lit=[3, 4])]),
    dict(kind="correlatives", why="μέν … δέ (Smyth 2904) sets what he cannot know against what he does.",
         words=[W(["17a1.1"], why="μέν 'on the one hand' looks ahead to δ'; English leaves it unsaid."),
                W(["17a2.5"], lit=[15])]),
    dict(kind="preposition + object", why="ὑπό with the genitive of the agent (Smyth 1698).",
         words=[W(["17a1.7"], lit=[8]),
                W(["17a1.8"], why="The article goes with ἐμῶν κατηγόρων; English \"my\" does its work."),
                W(["17a2.0"], lit=[9]), W(["17a2.1"], lit=[10])]),
    dict(kind="idiom", plit=[17, 18, 19], why="καὶ αὐτός 'I myself too'; \"for my part\" is the English for it.",
         words=[W(["17a2.7"]), W(["17a2.8"])]),
    dict(kind="preposition + object", why="ὑπ' αὐτῶν 'by them', under their influence; left out, \"did they talk\" names them.",
         words=[W(["17a2.9"]), W(["17a2.10"])]),
    dict(kind="particles", why="καίτοι … γε 'and yet' (Smyth 2893).",
         words=[W(["17a3.6"], lit=[30, 31]),
                W(["17a4.1"], why="γε 'at least' stresses ἀληθές, 'true, at least'.")]),
    dict(kind="idiom", ploose=[32, 33, 34, 35],
         why="ὡς ἔπος εἰπεῖν 'so to speak' softens οὐδέν 'nothing': 'nothing, so to speak' becomes \"there is hardly a\".",
         words=[W(["17a4.2"]), W(["17a4.3"], lit=[36]), W(["17a4.4"]), W(["17a4.5"])]),
    dict(kind="partitive genitive", why="ἕν with the genitive of the whole, τῶν πολλῶν (Smyth 1306).",
         words=[W(["17a5.1"], lit=[50]), W(["17a5.3"], lit=[52]), W(["17a5.4"], lit=[51, 53])]),
    dict(kind="preposition + object", ploose=[58],
         why="ἐν ᾧ 'in which' (the lie in which they said); the English turns it into \"when\".",
         words=[W(["17a5.8"]), W(["17a5.9"])]),
    dict(kind="preposition + object", why="ὑπό with the genitive of the agent (Smyth 1698).",
         words=[W(["17a6.6"], lit=[72]), W(["17a6.7"], lit=[73])]),
]

greek = [(t, w) for t, w in cut["greek"] if t.split(".")[0] in LINES]
gtext = dict(greek)
in_phrase = {t for p in PHRASES for w in p["words"] for t in w["g"]}

units = []
for p in PHRASES:
    p.setdefault("plit", []); p.setdefault("ploose", []); p["g"] = [t for w in p["words"] for t in w["g"]]
    units.append(p)
for u in john["units"]:
    if not u["g"][0].split(".")[0] in LINES or set(u["g"]) & in_phrase:
        continue
    if len(u["g"]) > 1:
        sys.exit(f"multi-word unit not made a phrase: {[gtext[t] for t in u['g']]}")
    units.append(dict(kind="", why="", plit=[], ploose=[], g=u["g"],
                      words=[W(u["g"], u["lit"], u["loose"], u["sup"], u["why"])]))

# Checks: every Greek token once, every English word 0..NWORDS-1 once.
seen = [t for u in units for t in u["g"]]
assert sorted(seen) == sorted(t for t, _ in greek), set(t for t, _ in greek) ^ set(seen)
eng = [i for u in units for i in u["plit"] + u["ploose"] + [j for w in u["words"] for j in w["lit"] + w["loose"] + w["sup"]]]
dup = sorted({i for i in eng if eng.count(i) > 1}); miss = sorted(set(range(NWORDS)) - set(eng))
if dup or miss:
    sys.exit(f"English words twice: {dup}, in no unit: {miss}")

# English text up to "by me", split into words and the text between them.
text = cut["english"]
ms = list(re.finditer(r"[A-Za-z’'-]+", text))[:NWORDS]
assert [m.group() for m in ms] == cut["words"][:NWORDS]
etoks, pos = [], 0
for m in ms:
    etoks.append(text[pos:m.start()]); etoks.append(m.group()); pos = m.end()
etoks.append(".")

for t, w in greek:  # each token sits at its offset in the line text
    l = t.split(".")[0]
    assert cut["lines"][l][cut["offs"][t]:cut["offs"][t] + len(w)] == w, (t, w)
morph = json.loads((HERE / "morph.json").read_text())
data = dict(
    lines=[[l, cut["lines"][l], [[t, w, cut["offs"][t]] for t, w in greek if t.startswith(l + ".")]] for l in LINES],
    eng=etoks, units=units, morph={t: morph[t] for t, _ in greek if t in morph})
html = (HERE / "twolevel.template.html").read_text().replace("/*DATA*/null", json.dumps(data, ensure_ascii=False))
(HERE / "twolevel.html").write_text(html)
print(f"twolevel.html: {len(units)} units, {len(PHRASES)} phrases, {len(greek)} Greek tokens, {NWORDS} English words")
