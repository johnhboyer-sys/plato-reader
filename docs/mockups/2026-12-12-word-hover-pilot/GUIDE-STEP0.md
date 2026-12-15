# Guide, Step 0: prior work and the categories

2026-12-15. Research for `GUIDE-BRIEF.md` Step 0, before the construction table is drafted.

## 1. Prior work

| Project | Categories | No counterpart | Non-literal | Users |
|---|---|---|---|---|
| **Ugarit** (Palladino and Shamsian; JOHD 2023) | none; links are 1-1, 1-N, N-1, N-N | left unaligned | idioms and set phrases one N-N link | ML gold standards; also teaching |
| **Macken** (Dutch–English; LREC 2010) | Regular, Fuzzy, Null | Null | Fuzzy link round the paraphrase, Regular links inside it | ML gold standard |
| **LDC GALE** (Chinese–English; Li et al., LREC 2010) | semantic, function, grammatically inferred, contextually inferred, not translated | tagged by cause: needed by the grammar, or added from context | idioms one semantic link | ML training data |
| **Blinker** (Melamed 1998; Bible, English–French) | none; a "Not Translated" bar | test: "If the seemingly extraneous words were simply deleted … would the two verses become more similar in meaning?" | idioms linked whole | ML gold standard |
| **Och and Ney** (2003) | Sure, Possible | unlinked | — | ML evaluation |
| **Clear Bible** (Grape City data in Clear-Bible/Alignments) | target-word codes: a "assisted" (no Greek), m "morphology", d "dynamic", s "substitution", k "key word" | code a | code d | Bible translators |
| **KJV and NASB italics** | italics for supplied words | italics | unmarked | general readers |

Sources: Ugarit guidelines, `github.com/UgaritAlignment/Alignment-Gold-Standards` (`grc-eng/guidelines_grc-eng.pdf`, CC BY-SA); Yousef et al., LREC 2022, pp. 5894–5905; Macken, LREC 2010; Li et al., LREC 2010; Melamed, arXiv cmp-lg/9805004; Clear-Bible/Alignments `docs/formats.md`.

What could not be read: the Logos and Mounce reverse-interlinear conventions, the STEPBible tag files, and the Lambert et al. 2005 guidelines (paywalled; Ugarit restates their principles). I found no study, in any of these projects, of how well the marks work for a reader. Except for the Bible italics, every scheme was built to train or test machine aligners. The one reader-facing convention, italics, is a single binary mark, and has been criticised since the 18th century as applied unevenly.

### Ugarit, in more detail

It is the only published guide for Greek–English, and it was tested on Plato:

- Its English gold standard includes **Plato's Crito in Fowler**, from 43a1 (`grc-eng/text_grc_eng.txt`, lines 153 on). That overlaps our `cr43` cut. It gives an outside check on *which English goes with which Greek*, though not on our categories. CC BY-SA, so it can be used with credit.
- Agreement between its two annotators: 86%. Its sources of disagreement, by count: particles 166, "semantic" 150, articles 113, case renderings 66, verbs with prepositions 63, idioms 36, subjects 33. These are the same trouble spots as ours.
- The guide itself says it is "not project-specific" and that "language research, pedagogy … may need further tweaking."

Where its rules agree with John's rulings:
- a repeated word is aligned once (John's "one English word, one unit");
- an English pronoun subject goes with the Greek verb, an English noun subject the Greek lacks is left out;
- the article goes with a substantival participle (οἱ καλούμενοι "who are called");
- correlatives (μέν … δέ, οὔτε … οὔτε) are one link when they work as a pair;
- a passive rendered as an active is still aligned.

Where they differ:
- **Prepositional phrases:** "Every component … is aligned separately." John ruled a preposition and its object phrase one unit.
- **τε καί** rendered by one word: only καί is aligned, τε left out. Ours keeps τε καί one unit.
- **ὦ** is aligned only when the English has "O". John ruled ὦ goes with its vocative.
- **Case:** an English preposition that renders a case ("of heart" for θυμοῦ) goes with the noun. Our scores show this is where the models still miss.

## 2. Is Literal / Loose / Supplied the right scheme?

**Keep the three.** Macken's Regular / Fuzzy / Null is the same split, reached on its own and with good agreement (kappa 0.7–0.9). KJV italics are our Supplied, the one mark readers already know. No project I found uses more categories for the rendering itself.

Three changes to propose:

1. **Literal covers English that spells out the Greek form.** LDC's "grammatically inferred" and Clear's "m (morphology)" are words with no Greek word behind them but with a Greek ending: "I" from the person ending, "of" for a genitive, "will" for a future, "that" before an infinitive of saying. Under John's test these are within the standard range, so Literal. This is already where his rulings point (the infinitive "that", Smyth 2016a).
2. **Supplied means content added from context**, LDC's "contextually inferred" (Fowler's "conduct", "that which is dear to the gods"). Every Supplied word gets a note; the checker can enforce that.
3. **Confidence goes on a separate field, not in the categories.** Och and Ney's Sure / Possible, and ClearAligner's created / approved / needsReview, record how sure the alignment is. That is what the dotted units already show: Ugarit itself makes Sure = both annotators agree. A field such as `agreed / flagged / judged / John` would drive the judge step and the review without a fourth category for the reader.

Considered and not proposed:
- **Marking *how* a word is rendered** (phrase for one word, change of voice, idiom) as categories. No project does this, and it would lower agreement. It belongs in the note. The scorer can still tag Loose units by kind.
- **Macken's two levels** (Fuzzy round a paraphrase, Regular inside). John's idiom ruling already does this: one unit, except words in it with their own English.

## 3. Grammars

- **Smyth** and **Goodwin, *Moods and Tenses*** are in the `grammars` repo as section files (`data/smyth/sections.jsonl`, `data/goodwin-gmt/sections.jsonl`), with a construction-to-Smyth table from the Perseus treebank guidelines (`data/smyth/constructions.json`, CC BY-SA). Faster than `smyth.py`, which reads the website.
- **Cambridge Grammar** (2019): John's copy is a scan with an English-only OCR layer, so the Greek in that layer is garbage. Two OCRs, both in this container and outside git:
  - **History Genie** (John's, 2026-12-15; `.docx`, text at `/home/user/cgcg/hg/cgcg-hg.txt`): clean on 734 of 856 pages, including short words (οἱ, αἱ, οἵ τε), arrows (→26.16) and tables. On 122 pages it wrote the Greek as LaTeX and lost information: breathings became accents (ἡ as `\acute{\eta}`) and some letters dropped.
  - **Tesseract** (`grc+eng`, 300 dpi; `/home/user/cgcg/ocr/pNNN.txt`): long Greek good; short Greek words often read as Latin letters (οἱ as "oi"), arrows lost or read as "4".
  - **Merged:** `/home/user/cgcg/cgcg-best.txt`, History Genie's page where it is clean, Tesseract's for the 122 LaTeX pages; each page headed `=== page N (source)`. Check short Greek words and cross-references on a Tesseract page against the image.

  Cite it by section. It lists the range of renderings John's test needs, for example:
  - 52.46: οἱ ἀπόντες "the absent ones, absentees, those who are/were absent".
  - 28.24 and note 1: τὸ ἀγαθόν "the good thing, goodness"; τὰ ἀγαθά "the things that are good"; "a relative clause often conveys such senses well". This supports making "which is" and "thing" Literal in the rows the brief lists.

## Decided

- **John, 2026-12-15:** keep Literal / Loose / Supplied, with the three changes in section 2.

## Questions for John

1. Prepositional phrases: Ugarit splits them; you joined them. Keep your ruling?
2. Use the Ugarit Crito as an outside check on links in the fair test?
