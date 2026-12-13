# HANDOFF — word-by-word hover alignment (Plato pilot)

Track: Greek ↔ English word hover for Plato, starting with a pilot that tests aristotle-reader's method on a Plato passage. The method, John's rulings, and the review page come from aristotle-reader: read its `HANDOFF-WORDHOVER.md` and `docs/mockups/2026-11-18-word-hover/PROCESS.md` first. Do not edit that repo from here.

The pilot lives in `docs/mockups/2026-12-12-word-hover-pilot/`.

## State (2026-12-12)

- **Passage:** Apology 17a1–18a6, from Ὅτι μὲν ὑμεῖς to τἀληθῆ λέγειν. 314 Greek tokens, 441 words of Fowler (Loeb, 1914), the reader's primary translation. It is continuous speech, so it tests the method without speaker turns.
- **Cut:** `ap17.json`, made once by `prep.py` from the live `Apology/book-01.json`. It is committed: Fowler is public domain, and the Greek is already in `corpus/greek/`. Every alignment and correction points at its word numbers, so **never re-cut it**.
- **Prompt:** Aristotle's v4, unchanged except for three phrases (`prompt_plato.py`). Its worked examples are still Aristotle's NE I.2.
- **Aligners:** Opus 5.5 and Sonnet 5.5, run as subagents in the session (`out4s-ap17-*.json`). No Codex run and no Batch run, so nothing was spent outside the session.
- **Review page:** built by `build.py` into `page/index.html` (gitignored), from Aristotle's template with two changes: Stephanus references (`17a, line 3`) in the panel, and section labels in the gutters. Every unit starts at Opus's reading. Units where Opus and Sonnet differ are dotted.
- **Page:** private artifact https://claude.ai/artifact/JbucKyWgQprXDpKTv47H9s, with its database on (owner writes). 297 units from Opus. 53 are dotted, against Sonnet's 298 units. On NE I.3, Opus and Codex differed on 75 of 232.
- **Parse and gloss:** clicking a Greek word shows its readings at the bottom, from the live reader's `Apology/analyses.json`. `morph.mjs` makes `morph.json` with the reader's own Beta Code converter and popup helpers: one card per headword, less likely readings last. `build.py` embeds it, because the page cannot fetch. The readings always show in a bar at the bottom. In Correct mode the correction controls (brushes, Join/Split, the other buttons, the suggested readings) sit in a sidebar on the left, beside the Greek. John asked for that so the parse would not cover them and the buttons would be close to the words.
- **John began reviewing on 2026-12-12.** Snapshot before the parse republish: `john-db/*-2026-12-12.json` (20 corrections, 3 joins).
- **Prompt v5p (2026-12-13), John's aim:** a reader should be able to see why English has no Greek behind it, and why Greek has no English. Each unit now has a Supplied list (English the translator added from context to carry that unit), and a "why" note: what the supplied English does, or why the Greek is left out (μέν with its contrast unexpressed). English that serves no single Greek word goes in a top-level "free" list with its own note. Every English word must be accounted for, as every Greek token is. The Greek-side notes were added afterwards by a follow-up to the same two aligners (`prompt_v5p.py` says so). First runs (in git history): Opus 14 units with Supplied and 31 notes on unrendered Greek, Sonnet 16 and 30. The rerun is below.
- **The page's start reading is mixed:** Opus v4 up to 17b1.6, where John's in-order review stood on 2026-12-13 (48 of the first 62 tokens corrected), and Opus v5 after it. Nothing he passed over and accepted changed. All four runs can be picked under Alignment. Snapshot taken before that republish: `john-db/*-2026-12-13.json` (48 corrections, 8 unit rows).
- **What the page shows:** click a supplied English word to see its note at the bottom; a Greek word with no English shows "Not in the English: …" under its parse. In Correct mode the sidebar shows the unit's note, and the suggested readings carry Supplied words (dashed). "Free" words get a dashed faint underline under Unmatched: Show.
- **John's own notes (2026-12-13):** a note box under the suggested readings in the Correct sidebar. Save note (or Enter, or leaving the box) writes `notes/<token id>`: `{why, word, unit, at}`, one doc per member of the unit; an empty note deletes them. His note replaces the model's wherever the page shows notes in the Yours view. "Use model's note" copies the model's text in to edit. Snapshot `notes` along with `corrections` and `units` from now on. **Construction marks (same day):** in Correct mode, clicking English that renders no Greek opens it in the sidebar as "supplied by the construction"; more words can be added, a note written, and the stretch saved to `free/<id>`: `{e, why, words, at}`. English already claimed by a Greek word must first be taken off it (select the unit, click the word under its brush), then clicked again. Snapshot `free` too.
- **Pilot rerun (2026-12-13):** fresh Opus and Sonnet runs on the finished v5p prompt, notes in the prompt from the start (`out5s-ap17-*.json`; the first runs are in git history). Opus: 294 units, 17 with Supplied, 31 notes on unrendered Greek. Sonnet: 294, 16, 27. Neither used "free". Same prompt, different run: 42 tokens changed reading for Opus, 70 for Sonnet, so run-to-run noise is large. Scoring against John should weigh that.
- **Nothing is deployed**, and no site code has changed.

## Next

1. John reviews the page in Correct mode, as he did NE I.3.
2. When he is done, snapshot `corrections` and `units` into `john-db/` and score Opus and Sonnet against him, with Aristotle's I.3 scorer as the model.
3. Compare with Aristotle: are the error kinds the same? Does Fowler need rulings Ostwald did not (vocatives such as ὦ ἄνδρες Ἀθηναῖοι, the oath μὰ Δία, particles such as γε and δήπου)?
4. Prompt v5 (Supplied as its own label, more pair units) is planned on the Aristotle track. Test it here too when it exists.

## Watch out

- A word split by a line-end hyphen (ἀναισχυν-|τότατον) is one live token on its first line. `build.py` shows it whole there and drops the tail from the next line.
- Greek stops are U+0387 and U+037E.
- Before republishing the review page while John is mid-review, snapshot the database first.
