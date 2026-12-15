# Brief: a grammar-based guide for word-hover aligners

Written 2026-12-15 for a fresh session. Read `HANDOFF-WORDHOVER.md` (repo root) first, then this.

## Goal

The aligner agents' first pass should be accurate enough that John reviews only the units flagged for him, not every passage in Plato. To get there, replace the rules we have been adding one ruling at a time with a standard the agents can check against: a short guide grounded in a grammar, a code checker, and a judge that looks only at flagged units.

The guide must be easy for an agent to follow and small enough that it does not crowd the aligner's context. A long prompt makes every run cost more and does not make it more accurate.

## John's Literal test (2026-12-15)

This is the rule the guide is built on. It replaces case-by-case reasoning about Literal and Loose.

- **Literal:** the English is within the normal range of renderings for that Greek form or construction, the kind a grammar lists.
- **Loose:** the English conveys the sense, but by a rendering outside that range.
- **Supplied:** the English has no Greek behind it.

His example: a participle with the article can be "that which is running", "the thing running" or "the one who is running". All are standard renderings, so the article, the generic noun or pronoun, and the relative clause are all Literal.

**What the categories are for.** Loose and Supplied exist for the reader who has no Greek. A word rendered by a whole phrase, such as an infinitive or a participle, should not lead that reader to think the Greek word means the phrase. The categories serve that purpose, and they can change if a better scheme serves it better.

## John's rulings are not the authority

John is a philosopher who reads Greek, not a classicist (his words, 2026-12-15). Some of his calls may be wrong: a rendering he ruled Loose may be standard, or one he ruled Literal may not be. Where Smyth, the Cambridge Grammar or another grammar disagrees with a ruling, set out the evidence and ask him. Do not defer to the ruling, and do not overrule it silently.

## Step 0: research before building

Do this first and report to John before drafting the table, since the answers may change everything after them.

1. **Prior work.** Find existing projects that align Greek (or Latin, or Hebrew) with a translation word by word, and see how they categorize the links. For each, find out:
   - what the categories are;
   - how they mark words with no counterpart and renderings that are not literal;
   - who uses it;
   - how well it works for a reader.

   Leads to check, not facts:
   - the Ugarit / iAligner translation-alignment work on ancient languages and any guidelines it published;
   - the Alpheios alignment editor and Perseids;
   - New Testament interlinears and reverse interlinears, including how they mark untranslated and supplied words;
   - Clear Bible's Macula data and STEPBible;
   - the King James convention of italics for supplied words.
2. **The categories.** Using what the research finds, judge whether Literal / Loose / Supplied is enough. Possible changes:
   - more categories;
   - a different axis, such as marking how a word is rendered (a phrase for one word, a change of voice, an idiom) instead of how far it strays;
   - leaving categories to the notes.

   Propose; John decides.
3. **Grammars.** Smyth, plus the Cambridge Grammar of Classical Greek (2019) if John supplies it, and Goodwin's *Moods and Tenses* for participles and infinitives.

## The plan we agreed on

Test each step and report to John at milestones.

1. **Construction table.** One line per construction: the standard English renderings, the call (Literal, Loose or Supplied), and the Smyth section. For example: "Article + participle: 'the one who…', 'that which…', 'the thing…' + relative clause: Literal (Smyth 2050)." Aim for 60–80 lines.
   - Two agents can draft it, splitting Smyth's syntax:
     - nouns, article, adjectives, pronouns, cases and prepositions;
     - verbs, participles, infinitives, moods, particles and clauses.
   - John's rulings go in as entries (list below). Where a grammar and a ruling disagree, ask John with the evidence; do not decide.
   - Write each entry as a self-contained unit with a stable id, so it can later become a page on Grammata. John is thinking of a short translator's grammar there, built from these entries, at the level of the Middle Liddell or Little Liddell beside Smyth. That site's design belongs in a Grammata session.
   - Include the unit rules that are not about Literal and Loose: joins, correlatives, idioms, omitted clauses, one English word in one unit, and note style. These are in `prompt_v6p.py`, changes 1–14.
2. **Smyth as a lookup.** The aligner gets the table in its prompt. For a hard case it runs `python3 -I smyth.py N` and reads only that section. The table tells it which sections to read. This works for session runs only: a Batch run has no tools, so there the table must stand alone.
3. **Checker in code.** No model cost. It should flag:
   - an English word in two units;
   - an English word in no unit;
   - a unit with no English and no note;
   - ἆρα with English;
   - notes not in the house style (Greek bare, its meaning in single quotes, the translator's words in double quotes, sc., Smyth as (Smyth N));
   - anything else the table makes checkable.

   Write the failing case first for each check, and make the checker say so when it examined nothing (aristotle-reader `CLAUDE.md`, "A gate that compares a thing to itself").
4. **Judge on flagged units only.** Judging every unit roughly doubles the cost for little gain. The judge sees:
   - checker flags;
   - units where Opus and Sonnet disagree (on the Apology, agreement mostly meant a right answer: `eval-ap17.md`);
   - units whose construction the table marks as hard.

   It checks them against the table and Smyth and marks each one fixed or unsure. John reviews only those.
5. **Fair test before scaling.** The Apology and Euthyphro shaped the rules, so they flatter any test. Use the Ion once John has reviewed it, or a fresh passage. Compare the aligner alone with the aligner plus judge, for accuracy and cost.
   - The bar proposed for scaling up: Sonnet at least 85% Literal-exact and at most 5% of units with a wrong word Literal.
   - There is no dialog scorer yet. Write one from `score_ap17.py`.

## John's rulings to carry over

The rulings are in `HANDOFF-WORDHOVER.md` and in `prompt_v6p.py`, changes 1–14. Since that prompt was written, John also ruled (2026-12-15):

- ἆρα always gets a note and no English. Where the Greek has no verb (10b11 ἆρα κατάδηλον, "Is it clear"), "Is it" is Supplied for κατάδηλον (sc. ἐστί).
- Prefatory γάρ (Smyth 2808) gets a note. Fowler's "Just" in "Just consider" is Supplied for ἐννόησον.
- ὃ βούλομαι λέγειν "what I am trying to say": "am trying" is Literal, the standard English for 'what I mean'.

## Rows the Literal test may reverse

Do not change John's rows. List these for him with the table entry that decides each.

- **Article + adjective, "which is" Loose:** Euthyphro 10a2.2+3, 10d1.4–6, 10d12.2+3, 10d13.0+1, and "is" at 10e5.0+3. Under the test, "that which is holy" is probably a standard rendering (Smyth 1023, 1153), so "which is" would be Literal.
- **Participle with "a thing" Loose:** Euthyphro 10a11.0+1, 10b1.4+5, 10b2.0, 10b4.1+2, 10b4.7+8, 10b7.3, 10b8.7, 10b9.1, 10b10.2, 10b10.5, 10b11.2, 10c3.4, 10c4.1, 10c10.1, 10c11.1. A neuter participle as "a thing which…" is standard (Smyth 2050a), so it would be Literal.
- **Noun for a neuter or substantive form, Supplied:** Apology 17c2.1 λεγόμενα "things", Apology 18a2.1 δίκαιον "a one", Euthyphro 10c9.6 τὰ πρότερα "ones". These would probably be Literal (Smyth 1023).
- **10c6:** "a thing" is Supplied for ἐστιν (10c6.7). It may belong to γιγνόμενον (10c6.5) instead, as at 10c3.4 πάσχον "a thing which undergoes".
- **Likely to stay as they are:**
  - "one" for a passive made active stays Loose. The active voice is outside the standard range for a passive.
  - "of" before a gerund stays Loose (10a6, "we speak of being carried").
  - "in a state of" for γιγνόμενον stays Loose (10c2.3, 10c3.0).
  - Concessive γεγονώς "although" (Apology 17d2.7) stays Literal (Smyth 2066).

## Where things are

All paths are in `docs/mockups/2026-12-12-word-hover-pilot/` unless noted.

- **Grammar.**
  - `smyth.py` reads Smyth from John's grammata site (grammata.pages.dev) and caches pages in `$SMYTH_CACHE` (default `./smyth-cache`, gitignored). Use `--toc` for the contents and `--find "phrase"` to search cached chapters.
  - John may supply a newer grammar, such as the Cambridge Grammar of Classical Greek (2019). Use it the way scholarship does: draw on it, summarize it, quote short passages, and cite its sections (John, 2026-12-15). Do not commit the book itself or long runs of its text; keep a local copy outside git or gitignored.
- **Passages (cuts):**
  - `ap17.json` (Apology 17a1–18a6);
  - `eu10.json` (Euthyphro 10a–e);
  - `io530.json` (Ion 530a–531b);
  - `cr43.json` (Crito, cut but never run).

  Never re-cut a passage: every alignment points at its word numbers. Parses are in `morph*.json`.
- **Prompts:** `prompt_v6p.py` (current; `python3 -I prompt_v6p.py eu10` prints the prompt for a passage). Older versions: `prompt_v5p.py`, `prompt_v4.py`, `prompt_plato.py`.
- **Runs:**
  - `out6-{eu10,io530}-claude-{opus,sonnet}-5-5.json` (v6p);
  - `out4s-`, `out5s-ap17-*` (Apology, older prompts).

  The v6 run notes were rewritten by hand in `notes-<cut>.txt` and swapped in at build time by `build.clean_notes`.
- **John's gold:**
  - Apology: `john-ap17.json` (from `john_reading.py`), complete.
  - Euthyphro: `john-eu10.json`, from `python3 -I john_reading_dialog.py eu10 <snapshot tag>`. 285 units, 269 saved by John. The unsaved units are 10e5.8–10e7.2.
  - Ion: not yet reviewed.
  - Database snapshots: `john-db/` (Apology) and `john-db-eu10/` (latest tag 2026-12-15h).
- **Review pages:** `build.py` (Apology) and `build_dialog.py <cut>` build `page*/index.html` from `template.html`. They are published as private claude.ai artifacts whose database holds John's corrections:
  - Apology: slug 8e8b1120-888e-4a51-b975-d8a91ef56902;
  - Euthyphro: a934f066-eca0-46ef-9c93-6457522232aa;
  - Ion: ed19aa4a-5096-4acb-867d-fc7ace1fa968.

  The database layout is in `HANDOFF-WORDHOVER.md`.
- **Scoring:** `score_ap17.py` (Apology only), `scores-ap17.json`. Smyth evaluation of the Apology runs: `eval-ap17.md`.
- **aristotle-reader** has the parent method (`HANDOFF-WORDHOVER.md` and `docs/mockups/2026-11-18-word-hover/PROCESS.md` there). Read it if useful, but do not edit that repo from here. A guide that works for Plato should later serve Aristotle too.

## Limits

- The database rows are John's data.
  - Snapshot the store before any write.
  - Write only at his word.
  - Use ifVersion on an existing doc.
- No Batch API runs without John's yes: they cost money. Subagent runs in the session are fine within reason.
- Nothing is deployed from this work, and no site code changes.
- Commit and push to the session's `claude/` branch.
- Write notes and docs in plain, short prose. John follows Orwell's rules and cuts LLM register on sight.
