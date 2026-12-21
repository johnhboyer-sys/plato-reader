"""Prompt v7 (2026-12-15): the construction table in place of the rules added one ruling at a time.

What is new against v6p:
- Two levels (John, 2026-12-15): units are words (an article joined with its
  word, unless rendered as a possessive), or word groups with no English of their own; phrases group units, each unit keeping its own English, and own
  only English that renders the phrase as a whole.
- The calls are defined by John's Literal test and the Step 0 changes (Literal
  covers English that spells out the Greek form; Supplied is content from
  context, always with a note).
- Meaning (John, 2026-12-15, on ὑπακοῦσαι "let in", Crito 43a): English within a
  sense the LSJ or Ast lists is Literal, figurative and special senses included;
  Loose is the translator's own recasting. lex.py looks the word up.
- The rules are the construction table (construction-table.json, 85 entries,
  John's 22 decisions applied), carried as a compact index; in a session the
  aligner reads full entries with table.py and Smyth with gram.py.
- A "check" flag on a unit the aligner is unsure of, for the judge.
Examples come from the Apology; test on another passage.

    python3 -I prompt_v7.py cr43 > prompt-v7-cr43.txt
    python3 -I prompt_v7.py eu10                      # any prep_dialog.py cut
    python3 -I prompt_v7.py cr43 --batch              # no tool lines (a Batch run has no tools)
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import prompt_v6p as v6  # noqa: E402
from table import index  # noqa: E402

TOOLS = """In this session you can read more: `python3 -I table.py <id>` prints a table entry in full; `python3 -I gram.py smyth <N>` prints a Smyth section (also `gram.py gmt <N>` for Goodwin, `gram.py cgcg <N>` for the Cambridge Grammar, where its text is installed); `python3 -I lex.py <cut> <token id> --short` prints the word's LSJ, Middle Liddell and Ast entries and says which sense, if any, cites this passage. Before you mark a word's own English Loose because it seems far from the word's meaning, look the word up: a sense the lexicon lists makes it Literal. Read them for hard cases only; run them from docs/mockups/2026-12-12-word-hover-pilot/."""

INSTRUCTIONS = """You are aligning Plato's Greek with one English translation, for a bilingual reader, many of whom have no Greek. When a reader points at a Greek word, the page shows the English that renders it and the phrase it belongs to; when they point at an English word, the Greek behind it. The marks must not lead a reader without Greek to think a Greek word means more, or other, than it does.

Every Greek token has an id (Stephanus page and section, line, token number). Every English word has a number.

TWO LEVELS.
- A unit is one Greek word, with two kinds of exception. (1) An article and its word are one unit ("the watchman" for ὁ … φύλαξ); an attributive standing between them (a genitive, a prepositional phrase) is a unit of its own. But an article the translator renders as a possessive ("your", "their") stays a word of its own, in a phrase with its noun, so the reader sees where the possessive comes from. (2) Words none of which has English of its own, which the English renders together: an idiom with no word-for-word English, a clause the English leaves out (one unit, one note), two predicates one English word paraphrases. Put every Greek token in exactly one unit, including tokens with no English. Do not stop before the last token.
- A phrase groups units that belong together for the reader: a preposition with its object, a noun phrase with an attributive inside it (ὁ τοῦ δεσμωτηρίου φύλαξ: units ὁ … φύλαξ and τοῦ δεσμωτηρίου), a possessive article with its noun, ὦ with its vocative, a correlative pair (μέν … δέ, τε … καί, οὔτε … οὔτε, οὕτως … ὥσπερ, διότι … διὰ τοῦτο), a particle combination (καίτοι … γε), an idiom, a partitive genitive, τυγχάνω or λανθάνω with its participle. Inside a phrase each unit keeps its own English. Only English that renders the phrase as a whole and no single word in it belongs to the phrase (in "there is hardly a word" for ὡς ἔπος εἰπεῖν οὐδέν, ἔπος keeps "word", and "there is hardly a" belongs to the phrase).

THE THREE CALLS, for each unit's English and each phrase's own English.
- "lit" (Literal): English within the normal range of renderings a grammar lists for that Greek form or construction, and within a sense the lexicon (LSJ, Ast's Lexicon Platonicum) lists for the word, figurative, special and extended senses included (ὑπακοῦσαι "let in" of a doorkeeper: LSJ II.1, Ast I, both citing Crito 43a). That includes English that spells out the Greek form: "I" from a person ending, "will" for a future, "have been" for a perfect passive, "of" for a genitive, "to" for a dative, "would" with ἄν; "that" and its subject for an infinitive or participle of indirect statement, an articular infinitive, or an infinitive after a verb of asking; the English subject of a participle or infinitive turned into a clause; "which is", "the one who", "a thing which" for an article with an adjective or participle; a generic noun ("thing", "one", "ones") for an adjective or participle used as a noun. It also includes English that keeps the sense in another word class or a standard idiom (John, 2026-12-16): an adverb as an adjective (ἀτεχνῶς "utter"), ἔχω with an adverb as "be" with a noun (ξένως ἔχω "I am a foreigner"), a verb as verb and noun (δέομαι "I make request"), personal δοκῶ as "it seems", τὸν νοῦν προσέχειν "pay attention", an adjective with the verb "be" as one verb (ἕτερά ἐστι "differ", John, 2026-12-21), a dative as the English subject where the lexicon gives it (οὐδὲν ἥδιον ἔμοιγε "I don't like": Middle Liddell ἡδύς, οὔ μοι ἥδιόν ἐστι λέγειν "I had rather not say"; John, 2026-12-21).
- "loose" (Loose): English that conveys the sense by a rendering outside those ranges, the translator's own recasting: a paraphrase, a different construction, a passive made active (the verb itself is Loose too, and the subject and object the English adds), English that recasts an idiom with neighbouring words.
- "sup" (Supplied): English with no Greek behind it, added from context: a specific noun ("conduct", "case"), a word carried over from another clause or from the question being answered, an object pronoun the Greek leaves out ("heard me"). Always give a note.
Every English word goes in exactly one place: one list of one unit, one list of one phrase, or "free" (English that serves no Greek word, with a note). When the Greek repeats a word the English gives once, the English goes to the first Greek word and the other gets a note. A subject the English supplies for two verbs goes with the first.

THE TABLE below lists the constructions: their standard renderings, each marked L (Literal), Lo (Loose) or S (Supplied), and how the words link. Follow it. Where a construction is not in it, apply the three calls above. Set "check": true on a unit when you are unsure of its call or its links; a reviewer will look at it.

NOTES ("why"). Write one for: a unit with no English (unless it sits in a phrase whose note explains it); anything Supplied; a phrase or idiom whose English is not word for word, giving its literal sense ("ὀλίγου (sc. δεῖν) 'by a little', that is, "almost""); a Loose rendering whose reason a reader would not see. ἆρα has no English, only a note, unless the translator writes a phrase a grammar lists for it ("can it be that"). Style: Greek without quotation marks; its meaning in single quotes right after it (διὰ τοῦτο 'for this reason'); the translator's English in double quotes; sc. for a word the Greek leaves understood; Smyth as (Smyth 2650). Each note is a short plain sentence that names the English word and says what it does ("ταῦτα 'these things' has no noun; the translator adds "deeds""), never a bare tag ("noun implied", "emphasis not expressed"). A particle's note gives its sense ("γε 'at least' stresses ἀληθές"), not a label.

EXAMPLE (Apology 17a1, Fowler): Ὅτι μὲν ὑμεῖς, ὦ ἄνδρες Ἀθηναῖοι, πεπόνθατε ὑπὸ τῶν ἐμῶν κατηγόρων, οὐκ οἶδα· ἐγὼ δ' … "How you, men of Athens, have been affected by my accusers, I do not know; but I …"
units: {"g":["17a1.6"],"lit":[5,6,7]} πεπόνθατε "have been affected"; {"g":["17a1.7"],"lit":[8]} ὑπὸ "by"; {"g":["17a1.8","17a2.1"],"lit":[10]} τῶν … κατηγόρων "accusers"; {"g":["17a2.0"],"lit":[9]} ἐμῶν "my"; {"g":["17a1.3"],"lit":[]} ὦ; {"g":["17a1.4"],"lit":[2]} ἄνδρες "men"; {"g":["17a1.5"],"lit":[3,4]} Ἀθηναῖοι "of Athens"; {"g":["17a1.1"],"lit":[],"why":"μέν 'on the one hand' looks ahead to δ'; the English leaves it unsaid."}; {"g":["17a2.5"],"lit":[15]} δ' "but".
phrases: {"g":["17a1.7","17a1.8","17a2.0","17a2.1"],"kind":"prep-phrase","why":"ὑπό with the genitive of the agent (Smyth 1698); ἐμῶν stands in attributive position between τῶν and κατηγόρων."}; {"g":["17a1.3","17a1.4","17a1.5"],"kind":"voc-o","why":"ὦ marks the address; Fowler has no "O"."}; {"g":["17a1.1","17a2.5"],"kind":"prt-men-de","why":"μέν … δέ sets what he cannot know against what he does."}.

Return JSON: {"units": [{"g": ["<greek id>", ...], "lit": [<english word numbers>], "loose": [...], "sup": [...], "why": "<note or empty>", "check": false}], "phrases": [{"g": ["<greek id>", ...], "kind": "<table id or a short name>", "lit": [...], "loose": [...], "sup": [...], "why": "<note or empty>"}], "free": [{"e": [<english word numbers>], "why": "<note>"}]}. Every Greek token in exactly one unit; a phrase's tokens are all the tokens of the units it groups; every English word in exactly one place."""


def prompt(d, title, tools=True):
    p = v6.prompt(d, title)
    assert p.count(v6.INSTRUCTIONS) == 1
    body = INSTRUCTIONS + "\n\n" + (TOOLS + "\n\n" if tools else "") + "<construction_table>\n" + index() + "\n</construction_table>"
    return p.replace(v6.INSTRUCTIONS, body, 1)


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    cut = a[0] if a else "cr43"
    d = json.loads((HERE / f"{cut}.json").read_text())
    title = d.get("title") or {"cr43": "Plato, Crito 43a1–44b4", "ap17": "Plato, Apology 17a1–18a6"}[cut]
    print(prompt(d, title, tools="--batch" not in sys.argv))
