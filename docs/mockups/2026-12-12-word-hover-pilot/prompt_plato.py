"""Prompt v4 (Aristotle's word-hover track) for Plato, unchanged except for
two phrases that name Aristotle and Bekker. The worked examples stay
Aristotle's (NE I.2), so nothing in the Apology gets its answer from them.

  python3 -I prompt_plato.py > prompt-ap17.txt
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from prompt_v4 import INSTRUCTIONS as V4
from prompt_v2 import prompt as _p2, INSTRUCTIONS as V2  # noqa: F401

SWAPS = [
    ("You are aligning Aristotle's Greek", "You are aligning Plato's Greek"),
    ("Every Greek token has an id (column, Bekker line, token number).",
     "Every Greek token has an id (Stephanus page and section, line, token number)."),
    ("WORKED EXAMPLES (NE I.2, Rackham, as ruled by the editor; for illustration):",
     "WORKED EXAMPLES (from Aristotle, NE I.2, Rackham, as ruled by the editor; for illustration):"),
]
INSTRUCTIONS = V4
for old, new in SWAPS:
    assert old in INSTRUCTIONS, old
    INSTRUCTIONS = INSTRUCTIONS.replace(old, new)


def prompt(d, title):
    return _p2(d, title).replace(V2, INSTRUCTIONS, 1)


if __name__ == "__main__":
    here = Path(__file__).parent
    print(prompt(json.loads((here / "ap17.json").read_text()), "Plato, Apology 17a1–18a6"))
