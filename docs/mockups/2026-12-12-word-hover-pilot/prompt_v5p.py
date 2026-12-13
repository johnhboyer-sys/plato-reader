"""Prompt v5p: the Plato prompt (v4, prompt_plato.py) with English accounted for
as fully as the Greek. John, 2026-12-13: aligners should mark English that
matches no Greek and that they judge supplied by context, and say what it is
doing, as Greek with no English is already marked.

Changes from v4:
1. A third list per unit, "sup" (Supplied): English with no Greek word of its
   own that the translator added to carry this unit. Since 2026-11-19 John marks
   these Supplied on the review page (his rulings 5 and 6, once Loose).
2. A note per unit, "why", for the reader: what the supplied English does, or,
   for Greek the translation leaves out, why it is left out (John: a μέν … δέ
   contrast the English does not express). In the first v5p runs (2026-12-13,
   in git history) these were added by a follow-up to the same two aligners;
   the rerun the same day had them in the prompt from the start.
3. Rule 7 reversed: every English word is accounted for. English that serves
   no single unit goes in a top-level "free" list, each entry with its own note.
4. Rules 4 and 9 send supplied content to Supplied, not Loose. Rule 2 (a named
   implied subject is Loose) is John's ruling and stays.

  python3 -I prompt_v5p.py > prompt-v5p-ap17.txt
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from prompt_plato import INSTRUCTIONS as V4P
from prompt_v2 import prompt as _p2, INSTRUCTIONS as V2  # noqa: F401

SWAPS = [
    ("""FOR EACH UNIT give two lists of English word numbers:
- "lit" (Literal): English words that themselves mean what the Greek means, word for word.
- "loose" (Loose): English words that render the unit only as part of a construction or frame the translator built around it.""",
     """FOR EACH UNIT give three lists of English word numbers, and a note:
- "lit" (Literal): English words that themselves mean what the Greek means, word for word.
- "loose" (Loose): English words that render the unit only as part of a construction or frame the translator built around it.
- "sup" (Supplied): English words with no Greek word behind them that the translator added from context to carry this unit: a noun the Greek leaves implied ("thing", "men"), a word or phrase carried over from an earlier clause, a frame such as "it achieves" or "some people".
- "why": a note for the reader, in a few words, in two cases. When "sup" is not empty, say what the supplied English does, such as "noun the Greek implies", "verb carried over from the previous clause", "frame for the comparison". When the unit has no English at all, say why the translation leaves it out, such as "contrast with the δέ clause not expressed in English", "connective; the English runs the sentences together", "emphasis carried only by word order". Otherwise "".
A word is in at most one of a unit's three lists."""),
    ("""4. Words the Greek leaves understood: where the English spells out or repeats something the Greek states only once or leaves unstated (a noun, a subject, a phrase carried over from the previous clause), that English is Loose for the Greek word it restates, or for the predicate whose unstated subject it is.""",
     """4. Words the Greek leaves understood: where the English spells out or repeats something the Greek states only once or leaves unstated (a noun, a phrase carried over from the previous clause), that English is Supplied for the Greek word it restates or serves. A named subject the Greek leaves unstated stays Loose for its verb (rule 2)."""),
    ("""6. A Greek word with no counterpart in the English (often μέν, δέ, γάρ, τε, οὖν, δή) gets two empty lists.
7. Do not link English the translator added that restates nothing in the Greek.""",
     """6. A Greek word with no counterpart in the English (often μέν, δέ, γάρ, τε, οὖν, δή) gets three empty lists.
7. Account for every English word, as you account for every Greek token. Each English word must be Literal, Loose or Supplied for at least one unit, or appear in the top-level "free" list. Use "free" only for English the translator supplied that serves no single unit, such as a connective of his own between clauses or a frame around a whole sentence; give each entry its own "why". Do not force a word into a unit it does not serve."""),
    ("""9. Shared frames: when the translator supplies or repeats one piece of English for several Greek words, it is Loose for each of them.""",
     """9. Shared frames: when the translator supplies or repeats one piece of English for several Greek words, it is Supplied for each of them."""),
    ("""→ "thing" is Loose for καλὸν and for ἡδύ""", """→ "thing" is Supplied for καλὸν and for ἡδύ"""),
    ("""→ "to help" is Loose for φίλῳ and for πολίτῃ""", """→ "to help" is Supplied for φίλῳ and for πολίτῃ"""),
    ("""→ "men" is Loose for both infinitives.""", """→ "men" is Supplied for both infinitives."""),
    ("""WORKED EXAMPLES (from Aristotle, NE I.2, Rackham, as ruled by the editor; for illustration):""",
     """WORKED EXAMPLES (from Aristotle, NE I.2, Rackham, as ruled by the editor before Supplied was a separate mark; for illustration):"""),
    ("""Return JSON: {"units": [{"g": ["<greek id>", ...], "lit": [<english word numbers>], "loose": [<english word numbers>]}]}, one entry per unit, every Greek token in exactly one entry.""",
     """Return JSON: {"units": [{"g": ["<greek id>", ...], "lit": [<english word numbers>], "loose": [<english word numbers>], "sup": [<english word numbers>], "why": "<note or empty>"}], "free": [{"e": [<english word numbers>], "why": "<note>"}]}, one entry per unit, every Greek token in exactly one entry, and every English word in some unit or in "free"."""),
]
INSTRUCTIONS = V4P
for old, new in SWAPS:
    assert old in INSTRUCTIONS, old[:60]
    INSTRUCTIONS = INSTRUCTIONS.replace(old, new)


def prompt(d, title):
    return _p2(d, title).replace(V2, INSTRUCTIONS, 1)


if __name__ == "__main__":
    here = Path(__file__).parent
    print(prompt(json.loads((here / "ap17.json").read_text()), "Plato, Apology 17a1–18a6"))
