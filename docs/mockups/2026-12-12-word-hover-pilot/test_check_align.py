"""Each check in check_align.py, shown failing on a made-up case first, then a clean case passing.

    python3 -I test_check_align.py
"""
import copy, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # -I leaves the script folder off the path
from check_align import check

CUT = {"greek": [["1a1.0", "ὦ"], ["1a1.1", "ἄνδρες"], ["1a1.2", "ἆρα"], ["1a1.3", "λέγω"]],
       "words": ["men", "do", "I", "speak"]}
CLEAN = {"units": [
    {"g": ["1a1.0", "1a1.1"], "lit": [0], "loose": [], "sup": [], "why": ""},
    {"g": ["1a1.2"], "lit": [], "loose": [], "sup": [], "why": "ἆρα 'then' marks a question the English shows by word order."},
    {"g": ["1a1.3"], "lit": [2, 3], "loose": [1], "sup": [], "why": ""}], "free": []}


def codes(al, cut=CUT):
    return sorted({c for c, _, _ in check(cut, al)[0]})


def broken(fn):
    al = copy.deepcopy(CLEAN)
    fn(al)
    return al


def raises(al, cut=CUT):
    try:
        check(cut, al)
    except SystemExit:
        return True
    return False


cases = {
    "greek-missing": lambda a: a["units"].pop(),
    "greek-twice": lambda a: a["units"].append({"g": ["1a1.3"], "lit": [], "loose": [], "sup": [], "why": "x y z w"}),
    "greek-unknown": lambda a: a["units"][0]["g"].append("9z9.9"),
    "eng-twice": lambda a: a["units"][0]["lit"].append(2),
    "eng-missing": lambda a: a["units"][2]["loose"].clear(),
    "eng-unknown": lambda a: a["units"][0]["lit"].append(99),
    "silent": lambda a: a["units"][1].update(why=""),
    "sup-no-note": lambda a: a["units"][2].update(loose=[], sup=[1]),
    "free-no-note": lambda a: (a["units"][2]["loose"].clear(), a["free"].append({"e": [1], "why": ""})),
    "ara-english": lambda a: a["units"][1].update(lit=[1]) or a["units"][2]["loose"].clear(),
    "o-english": lambda a: (a["units"].__setitem__(0, {"g": ["1a1.0"], "lit": [0], "loose": [], "sup": [], "why": ""}),
                            a["units"].append({"g": ["1a1.1"], "lit": [], "loose": [], "sup": [], "why": "the address, rendered with ὦ"})),
    "note-greek-quoted": lambda a: a["units"][1].update(why="The particle \"ἆρα\" marks a question here."),
    "note-smyth": lambda a: a["units"][1].update(why="ἆρα 'then' marks a question (Smyth §2650)."),
    "note-tag": lambda a: a["units"][1].update(why="question particle"),
}

PH = copy.deepcopy(CLEAN)   # the ὦ ἄνδρες unit split into two units grouped by a phrase
PH["units"][0] = {"g": ["1a1.0"], "lit": [], "loose": [], "sup": [], "why": ""}
PH["units"].append({"g": ["1a1.1"], "lit": [0], "loose": [], "sup": [], "why": ""})
PH["phrases"] = [{"g": ["1a1.0", "1a1.1"], "kind": "voc-o", "lit": [], "loose": [], "sup": [], "why": "ὦ marks the address."}]
cases.update({
    "phrase-unknown": lambda a: a.setdefault("phrases", []).append({"g": ["9z9.9", "1a1.3"], "lit": [], "why": "a b c d"}),
    "phrase-split": lambda a: a.setdefault("phrases", []).append({"g": ["1a1.0", "1a1.3"], "lit": [], "why": "a b c d"}),
    "phrase-small": lambda a: a.setdefault("phrases", []).append({"g": ["1a1.3"], "lit": [], "why": "a b c d"}),
})
assert codes(PH) == [], ("clean two-level case", codes(PH))
ph_twice = copy.deepcopy(PH); ph_twice["phrases"][0]["lit"] = [0]
assert "eng-twice" in codes(ph_twice), "phrase English counted with unit English"
ph_silent = copy.deepcopy(PH); ph_silent["phrases"][0]["why"] = ""
assert "silent" in codes(ph_silent), "a wordless unit is silent when its phrase has no note"
assert codes(CLEAN) == [], codes(CLEAN)
for code, fn in cases.items():
    got = codes(broken(fn))
    assert code in got, (code, got)
# ἄρα 'then' (acute) may have English: no flag
CUT2 = {"greek": CUT["greek"][:2] + [["1a1.2", "ἄρα"]] + CUT["greek"][3:], "words": CUT["words"]}
al = broken(cases["ara-english"])
assert "ara-english" not in codes(al, CUT2), "ἄρα with English must not be flagged"
assert raises({"units": [], "free": []}), "empty alignment must stop"
assert raises(CLEAN, {"greek": [], "words": []}), "empty cut must stop"
print(f"all {len(cases)} checks (and 3 two-level cases) fail on their broken case; the clean case passes; empty input stops")
