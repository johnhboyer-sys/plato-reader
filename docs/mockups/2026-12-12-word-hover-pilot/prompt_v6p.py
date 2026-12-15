"""Prompt v6p: v5p with John's rulings that the 2026-12-13 Smyth evaluation
(eval-ap17.md) found both models missing, and his two rulings of 2026-12-14.

Changes from v5p:
1. Units: a preposition with its whole object phrase (John, 2026-12-14);
   correlatives μέν … δέ, τε … καί, ἤ … ἤ as one unit taking the connective's
   English (his μὲν … δ' "but" at 17a1); ὦ with its vocative (his ὦ ἄνδρες "men").
2. Rule 2: only a finite verb's person ending makes a pronoun Literal; the
   subject English gives a participle or infinitive is Loose (his ὄντος, 17b1).
3. Rule 1 (John, 2026-12-14): an English "the" with no Greek article behind
   it is Loose ("the most shameless" for ἀναισχυντότατον).
4. Rule 2a: the "that" English puts before an infinitive after a verb of saying
   or thinking is Literal for the infinitive (John, 2026-12-14; Smyth 2016a).
5. Supplied is only for content with no Greek word behind it; English that
   spells out a word the Greek has is Loose (his "identity" for ἐμαυτοῦ, 17a3).
6. A note on a particle with no English gives its sense, not a label.
   For γε, its sense in context (Smyth 2821): "'at least'", "'at any rate'".
7. Idioms (John, 2026-12-14): one unit, except for words in them with their
   own English; a standard English equivalent is Literal; English that recasts
   the idiom with neighbouring words is Loose; every idiom gets a note with its
   literal sense, even when its lists are not empty.
8. Units (John, 2026-12-14, particle rulings): μήτε … μήτε, οὔτε … οὔτε and
   εἴτε … εἴτε join the correlatives; Smyth's particle combinations
   (καίτοι … γε, καὶ μέντοι καί) are one unit.
9. Resumptive constructions (John, 2026-12-14, on Euthyphro 10b: "it's an
   idiom thing ... the model note isn't bad, but it's not enough"): διότι … διὰ
   τοῦτο and the like fall under the idiom rule; the note on the part the
   English drops gives the literal sense of the whole, not only its function.
   Added after the Euthyphro and Ion runs, so those runs did not have it.
10. Note style (John, 2026-12-14, the common scholarly convention): Greek
   bare; its meaning in single quotes; the translator's English in double
   quotes; sc. for an understood word; (Smyth N).
11. Note prose (John, 2026-12-14, "deslop and destiltify all the model
   notes"): plain sentences that name the English word and say what it does,
   not bare tags such as "noun the Greek implies" or "emphasis not expressed".
   The v6 runs' notes were rewritten by hand in notes-<cut>.txt.
12. One English word, one unit (John, 2026-12-15, "it gets messy
   otherwise"): a subject the English supplies for two verbs is Supplied for
   the first verb only; a Greek word repeated where the English has it once
   gives the English word to the Greek word it stands beside, and the other
   gets a note.
13. Correlative adverbs (John, 2026-12-15, on Euthyphro 10c9 οὕτως ἔχει
   ὥσπερ): οὕτως … ὥσπερ is one unit (Smyth 2463); the verb between them is
   its own unit.
14. Omitted clauses and two-clause paraphrases (John, 2026-12-15, Euthyphro
   10d12-13): a clause the English leaves out entirely is one unit with one
   note; when one English word paraphrases two clauses, the Greek words it
   stands for are one unit, Loose.

Many examples come from Apology 17a1–18a6 itself, since the rulings were made
there. A run on that passage is no longer a fair test: test v6p on a passage
John has not reviewed.


  python3 -I prompt_v6p.py > prompt-v6p-ap17.txt
  python3 -I prompt_v6p.py cr43 > prompt-v6p-cr43.txt   # the Crito, with speaker labels
  python3 -I prompt_v6p.py eu10 > prompt-v6p-eu10.txt   # Euthyphro 10a-e (prep_dialog.py)
  python3 -I prompt_v6p.py io530 > prompt-v6p-io530.txt # Ion 530a-531b
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from prompt_v5p import INSTRUCTIONS as V5P
from prompt_v2 import prompt as _p2, INSTRUCTIONS as V2  # noqa: F401

SWAPS = [
    ("""WORK IN UNITS. A unit is usually one Greek token. Two kinds of unit join tokens:""",
     """WORK IN UNITS. A unit is usually one Greek token. These units join tokens:"""),
    ("""2. A pair whose meaning belongs to the pair, such as concessive εἰ … καί "although" (Smyth 2369, 2375).""",
     """2. A pair whose meaning belongs to the pair, such as concessive εἰ … καί "although" (Smyth 2369, 2375).
3. A preposition with its whole object phrase: ὑπ' ἐμοῦ, ἐν ἀγορᾷ, ὑπὸ τῶν ἐμῶν κατηγόρων "by my accusers". Where τε καί joins two objects of one preposition, τε καί stays a unit of its own.
4. Correlatives: μέν … δέ, τε … καί, ἤ … ἤ, μήτε … μήτε, οὔτε … οὔτε and εἴτε … εἴτε are one unit, and the unit takes the English of the connective ("but", "and", "or", "neither … nor", "whether … or"). A μέν with no δέ is a unit of its own. A demonstrative adverb and the relative it answers are one unit the same way: οὕτως … ὥσπερ 'thus … as', in English often "like" (Smyth 2463). A verb that stands between them is a unit of its own.
5. ὦ with its vocative: ὦ ἄνδρες "men".
6. An idiom, a phrase whose sense belongs to the phrase: ὀλίγου (sc. δεῖν) "almost", ἤ τι ἢ οὐδέν, καὶ δὴ καί, ὡς ἔπος εἰπεῖν. A word in it that has its own English stays a unit of its own: in "hardly a word" for ὡς ἔπος εἰπεῖν οὐδέν, ἔπος is "word", and ὡς … εἰπεῖν is the idiom unit.
7. A particle combination Smyth treats as one expression: καίτοι … γε "and yet" (Smyth 2893), καὶ μέντοι καί "and what is more" (2880), καὶ δὴ καί. Where a combination's last καί goes with the next word in English, as in καὶ πάνυ "urgently", decide by the combination first: καὶ μέντοι καί is one unit and πάνυ stands alone. Particles Smyth gives separate force stay separate: μὲν οὖν (2901), δ' οὖν after μέν … δέ, where οὖν gets a note (2959)."""),
    ("""When the unit has no English at all, say why the translation leaves it out""",
     """For an idiom, always give its literal sense, even when the unit has English: "ὀλίγου (sc. δεῖν) 'by a little', that is, 'almost'". A resumptive construction is an idiom too: in ὅτι νέος ἐστί, διὰ τοῦτο συγγνώμης τυγχάνει, rendered "he is pardoned because he is young", ὅτι keeps "because" and διὰ τοῦτο has no English, so the note on διὰ τοῦτο gives the literal sense of the whole: "'because he is young, for this reason he gets pardon': διὰ τοῦτο resumes the ὅτι clause; the English drops it". Saying what the word does is not enough; give the literal sense. Write every note in this style: Greek without quotation marks; its meaning in single quotation marks right after it, with no comma (διὰ τοῦτο 'for this reason'); the translator's own English in double quotation marks (the English has only "And"); a word the Greek leaves understood with sc. (ὀλίγου (sc. δεῖν)); Smyth as (Smyth 2650). Write each note as a short plain sentence that names the English word and says what it does ("ταῦτα 'these things' has no noun; the translator adds "deeds""), not as a bare tag ("noun the Greek implies", "agent supplied", "emphasis not expressed"). The page already shows when a word has no English, so "not expressed" or "left out" alone tells the reader nothing: give the word's meaning and what it does in the sentence. When the unit has no English at all, say why the translation leaves it out"""),
    ("""in a few words, in two cases.""", """in a few words, in three cases."""),
    ("""- "sup" (Supplied): English words with no Greek word behind them""",
     """- "sup" (Supplied): only English words with no Greek word behind them"""),
    ("""A word is in at most one of a unit's three lists.""",
     """An idiom's standard English equivalent is Literal: ὀλίγου "almost", καὶ αὐτός "for my part", ἤ τι ἢ οὐδέν "little or nothing" (Smyth 2856). English that carries the idiom only by recasting it together with neighbouring words is Loose: ὡς … εἰπεῖν "hardly", ἔχει … οὑτωσί "the fact is that".
English that spells out the sense of a Greek word that is there is Loose for that word, not Supplied: "my own identity" for ἐμαυτοῦ → "my own" Literal, "identity" Loose. When a particle has no English, its note gives the particle's sense ("but at any rate", "and moreover"; γε "at least", "at any rate"), not a label such as "connective" or "emphasis not expressed".
A word is in at most one of a unit's three lists, and in one unit only. When one English word serves two Greek words, link it once. A subject the English supplies for two verbs is Supplied for the first verb only: in "people say and believe it" for λέγεται καὶ πιστεύεται, "people" is Supplied for λέγεται and πιστεύεται has no Supplied. When the Greek repeats a word the English gives once, the English word goes to the Greek word it stands beside in the English, and the other gets no English and a note: in "if anyone speaks or hears" for ἐάν τις λέγῃ ἤ τις ἀκούῃ, "anyone" is Literal for the first τις, and the second τις notes that the English has "anyone" once.
A clause the translation leaves out entirely is one unit with one note: ὡς ἔοικε 'as it seems', dropped from the English, is one unit, not two. If any word of the clause has English, its words are units as usual. One omitted clause is one unit; a longer omission is split at its clauses.
When the translator paraphrases two clauses with one word, the Greek words that word stands for are one unit, and the word is Loose for it: for 'A is not B, nor B A' rendered "A and B are not identical", the two predicates are one unit with Loose "identical", and the note gives the two clauses."""),
    ("""the named subject is Loose for the verb (ἐστιν → Literal "is", Loose "the Good" in "the Good is the same").""",
     """the named subject is Loose for the verb (ἐστιν → Literal "is", Loose "the Good" in "the Good is the same"). Only a finite verb's person ending makes an English pronoun Literal. A participle or infinitive has none: the subject English gives it is Loose (ὄντος "I was" → "was" Literal, "I" Loose)."""),
    ("""1. Article as possessive: when the translator renders the article as "our", "its" and so on, that word is Literal for the unit (τῶν πρακτῶν → "our actions").""",
     """1. Article as possessive: when the translator renders the article as "our", "its" and so on, that word is Literal for the unit (τῶν πρακτῶν → "our actions"). An English "the" with no Greek article behind it is Loose for the unit it goes with: ἀναισχυντότατον "the most shameless" → "most shameless" Literal, "the" Loose; ἐν ἀγορᾷ "in the market place" → "the" Loose."""),
    ("""τοῦ σώματος "of the body" → Literal "of the body".""",
     """τοῦ σώματος "of the body" → Literal "of the body". The same holds for the "that" English puts before an infinitive after a verb of saying or thinking, where the infinitive stands for the finite verb of the statement: it is Literal for the infinitive (πιστεύω δίκαια εἶναι "I trust that what I say is just" → "that" and "is" Literal for εἶναι; the verb of saying or thinking takes no part of the clause)."""),
]
INSTRUCTIONS = V5P
for old, new in SWAPS:
    assert INSTRUCTIONS.count(old) == 1, old[:60]
    INSTRUCTIONS = INSTRUCTIONS.replace(old, new)


TURNS = """This passage is a dialogue. In <greek_lines> and <english_text> each speaker's turn starts with a label in brackets, such as [ΣΩ.] and [Socrates.]. The labels are not tokens or words: align nothing to them."""


def prompt(d, title):
    """With speaker turns (cr43.json), the Greek lines and the English text show
    each turn's label in brackets; the token and word lists stay unlabelled, so
    word numbers do not change."""
    p = _p2(d, title).replace(V2, INSTRUCTIONS, 1)
    if not d.get("gturns"):
        return p
    sp = {}
    for ln, o, lab in d["gturns"]:
        sp.setdefault(ln, []).append((o, lab))

    def labelled(ln, v):                 # a label at its offset; a turn can start mid-line (the Ion)
        for o, lab in sorted(sp.get(ln, []), reverse=True):
            v = v[:o] + f"[{lab.lstrip('—')}] " + v[o:]
        return v
    old_g = "\n".join(f"{k}: {v}" for k, v in d["lines"].items())
    new_g = "\n".join(f"{k}: {labelled(k, v)}" for k, v in d["lines"].items())
    e, out, at = d["english"], [], 0
    for o, lab in d["eturns"]:
        out += [e[at:o], f"[{lab}] "]; at = o
    new_e = "".join(out + [e[at:]])
    assert p.count(old_g) == 1 and p.count(f"<english_text>\n{e}\n") == 1
    p = p.replace(old_g, new_g).replace(f"<english_text>\n{e}\n", f"<english_text>\n{new_e}\n")
    return p.replace(INSTRUCTIONS, INSTRUCTIONS + "\n\n" + TURNS, 1)


if __name__ == "__main__":
    here = Path(__file__).parent
    if sys.argv[1:] == ["cr43"]:
        print(prompt(json.loads((here / "cr43.json").read_text()), "Plato, Crito 43a1–44b4"))
    elif sys.argv[1:]:                   # a prep_dialog.py cut: eu10, io530
        d = json.loads((here / f"{sys.argv[1]}.json").read_text())
        print(prompt(d, d["title"]))
    else:
        print(prompt(json.loads((here / "ap17.json").read_text()), "Plato, Apology 17a1–18a6"))
