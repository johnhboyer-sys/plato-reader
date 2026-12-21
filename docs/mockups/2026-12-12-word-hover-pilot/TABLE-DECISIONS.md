# Construction table: decisions for John

**Answered 2026-12-21** (from the Euthyphro judge pass):
- **27** ἕτερον (with ἐστί written or understood) "differ" is Literal: "I think differ is not loose (it's semantically equivalent) I guess. Bit arbitrary where the line gets drawn." An adjective with "be" given as one English verb keeps the sense in another word class, as in 26. Euthyphro 10a8 (twice), 10d13. His eu10 rows already have it Literal; the judged Fable base has it Literal; Opus and Sonnet had it Loose. Added to prompt v7's Literal examples.
- **28** A dative made the English subject of an impersonal expression is Literal where the lexicon gives that rendering, as with δοκεῖ μοι "I think": "the dative functioning as subject … depends on how commonly this is rendered that way"; then "Sure" to the ruling. Middle Liddell ἡδύς: οὔ μοι ἥδιόν ἐστι λέγειν "I had rather not say". Euthyphro 14e8 σοι "you", 14e9 ἔμοιγε "I" (the judged Fable base has both Literal; ἥδιον "like" stays Loose). `case-dat-to`; added to prompt v7's Literal examples.

**Answered 2026-12-16** (after the v7 rerun; the questions came from where both models and his rows differ). He took the recommendation on all four:
- **23** διὰ τοῦτο "for this reason", δι' ἄλλο τι "for some other reason": "reason" is Literal on the phrase, not Supplied (LSJ διά + acc. 'by reason of'). `prep-phrase`. Euthyphro 10b2, 10b3, 10d4 (twice), 10d5.
- **24** Euthyphro 10d10: Fowler's subject "that which is dear to the gods" is Loose on ἐστι, as `verb-person-ending` says for a noun subject; this replaces his 10d9 row (Supplied).
- **25** Euthyphro 10c6 γιγνόμενόν τί ἐστιν: τί takes "a thing" Literal ('something becoming'); "something" stays on πάσχον τι. `verb-periphrastic`.
- **26** Apology: his Literal rows stand for ἀτεχνῶς "utter", ξένως ἔχω "I am an … foreigner", δέομαι "I make request", δοκῶ "it seems", τὸν νοῦν προσέχειν "pay attention". Prompt v7's Literal definition now names English that keeps the sense in another word class, with these as examples.

23–25 written to his Euthyphro rows at his word (2026-12-16: "Three goes in. For 24, sure. Twenty-five, yes."): 15 corrections, note 10c6.6 rewritten, note 10c6.7 removed (it described "a thing" on ἐστιν). Snapshots `john-db-eu10/*-2026-12-16.json` before, `*-2026-12-16b.json` after; `john-eu10.json` rebuilt from the after snapshot.

**Answered 2026-12-15** on the decisions page (https://claude.ai/artifact/7hQC6k29kmkAH8nj9ni7uY; answers copied to `john-decisions-2026-12-15/`). Applied to the table (`table-*.json`, each entry's `john` field). He followed the grammar on 1–7 and 10–12 and took the recommendation on 13–22, with three exceptions:
- **8** kept Loose: at Euthyphro 10c10 Fowler made the passive active, so "those" is the agent turned subject, not an omitted antecedent; "who" for ὧν 'by whom' is Loose too.
- **9** kept Supplied: no Greek form marks the object; who is heard comes from context. Note (sc. μου).
- **20** confirmed after an explanation (answers: words from the question Supplied with sc.; "Yes" for a repeated verb Literal).
- **22** done: his Apology rows fixed (snapshot `john-db/*-2026-12-15.json` before, `*-2026-12-15b.json` after; "with" stays on ῥήμασι, "would" on the first ἄν, "this" on τοῦτο, notes on the others).

The questions as put to him follow.

2026-12-15. From the draft table (`CONSTRUCTION-TABLE.md`, 85 entries). Each item gives the table entry, your ruling or row, and the grammar. Nothing here has changed your rows.

## A. The grammar lists the rendering; your rows have it Loose or Supplied

Under your Literal test each of these would become Literal. One yes can take them all, or strike the ones you want to keep.

1. **"which is" with article + adjective** (τὸ ὅσιον "that which is holy"; Euthyphro 10a2, 10d1, 10d12, 10d13, 10e5). CGCG 28.24 n.1: "a relative clause often conveys such senses well: τὰ ἀγαθά the things that are good". `art-subst-adj`
2. **"a thing (which)" for a neuter participle** (15 Euthyphro rows, 10a11–10c11). Smyth 2050a: "Substantives or relative clauses must often be used to translate such participles"; CGCG 28.25, 52.46. `art-subst-ptcp`, `ptc-substantive`
3. **A generic noun for an adjective or participle used as a noun** (λεγόμενα "things" 17c2, δίκαιον "a one" 18a2, τὰ πρότερα "ones" 10c9). Smyth 1130; CGCG 52.46 "the absent ones". A specific noun from context ("conduct", "case") stays Supplied. `adj-subst-noart`
4. **"that" with the articular infinitive** (τὸ … μὴ αἰσχυνθῆναι, 17b1). Smyth 2031 "the fact that the Peloponnesians did not come"; CGCG 51.38. `art-subst-inf`, `inf-articular`
5. **"that" with ἐᾶν after δέομαι** (18a3). Smyth 1991 "the king asks that you sail away". `inf-will`
6. **The subject of a participle or infinitive** (ὄντος "I", 17b1; εἶναι). Your ruling: Loose. Smyth 2054a and Goodwin 833 render such participles as clauses with a subject ("when he had said this"), and your infinitive "that" ruling reasons the same way. The v6p prompt also contradicts itself here: rule 2a's χρώμενοι "since they use" makes "they" Literal. `ptc-inf-subject`, `pron-subject`
7. **"that" with a participle of indirect discourse** (an extension of your "that" ruling). Smyth 2106: the participle has "the force of ὅτι with the indicative". `ptc-supp-discourse`
8. **"those" for a relative with no antecedent** (ὑπὸ ὧν, 10c10). Smyth 2509 "those whom I command". The voice change there may still make it Loose. `pron-rel`, `cl-relative`
9. **An object pronoun the Greek leaves out** ("me", ἀκηκόασι, 17c9): Supplied now. Smyth 1214: the pronoun "is often suppressed where English employs the pronoun". Literal, going with the verb. `pron-oblique`
10. **αὐτό "merely"** (18a3): Loose now. Smyth 1209b: "Just, merely: αὐτὰ τάδε merely this". `pron-autos`
11. **ἀλλ' "and"** (10e3.3): Loose now. Smyth 2781b: ἀλλ' οὐ after an affirmative "has the force of and not". `prt-connective`
12. **ἦ γάρ "are we not?"** (10e3.9): Loose now. Smyth 2865: ἦ γάρ alone in dialogue "= is it not so?". `prt-question`

## B. Judgment calls

13. **English "the" with no Greek article.** Your ruling: always Loose. Smyth 1128, 1141, 1150 and 1085: Greek drops the article on a definite noun after a preposition (ἐν ἀγορᾷ "in the market place"), on a predicate noun, and with a superlative, and English "the" is then a standard rendering. Your row ὑπὸ θεῶν πάντων "by all the gods" already has "the" Literal. Keep "always Loose", or Literal in those three cases? `art-the-no-greek`
14. **A passive rendered active.** Your rows: "one" Loose, the verb ("carries" for φέρεται) Literal. Smyth 1735 and CGCG 35.1 give only passive renderings, so by the test the verb is Loose too. Make the verb Loose? `verb-voice`
15. **ἐτύγχανον ὤν "were".** Your rows: "were" Literal for the pair. Smyth 2096a, Goodwin 887 and CGCG 52.11 always keep "happened to" or "by chance". Give "were" to ὤν and a note to ἐτύγχανον? `ptc-supp-tynchano`
16. **τῇδε "my"** (17c4): Literal now. Smyth 1242 gives ὅδε as "my" only in poetry. Loose? `pron-dem-attr`
17. **ἆρα.** Your rule: never English. Smyth 2650 also renders it "can it be that". Keep the rule even where a translator writes "can it be that"? `prt-question`
18. **ὃ βούλομαι λέγειν "what I am trying to say".** No grammar gives "try" for βούλομαι (Smyth 1992a). "am trying" is Literal only if the phrase is treated as an idiom ('what I mean'). Treat it as an idiom phrase? `idiom-boulomai`
19. **διότι … διὰ τοῦτο.** You ruled resumptive constructions idioms. Smyth 2240 and 2578b treat this as ordinary correlative syntax, like οὕτως … ὥσπερ. Relabel it a correlative phrase? The handling (grouped, note on the dropped part) is the same. `cl-resumptive`
20. **Answers in dialogue** (open since the Apology). Words the answer carries over from the question: Supplied with an sc. note, or Literal at phrase level? And "Yes" for a repeated verb or ἔγωγε (Smyth 2680). `idiom-answer`
21. **"a thing" with a predicate participle** (φερόμενόν ἐστιν "is a carried thing"). Literal as with the article (Smyth 2050a), or Loose? `verb-periphrastic`

## C. Your saved rows that break the one-word rule (a write needs your yes)

22. The checker (`check_align.py`) finds English words in two units in your rows: Apology 17c1 "with" (ῥήμασι and ὀνόμασιν), 17d4–5 "would", 18a4 "this"; Euthyphro 10e6–7 "we are agreed" (the unsaved units). "hardly" (17a4) is solved by two levels. Fix the three Apology rows by giving the word to the first Greek word and a note to the second?
