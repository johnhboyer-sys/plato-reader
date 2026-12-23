# Deploy status

## Current
- **2026-12-23 (54th deploy): search titles, author record, About page (#140)**
  — app build (`cd app && PUBLIC_SHOW_PRIVATE=0 PUBLIC_DATA_ROOT=https://plato-data.johnhboyer.com npm run build`,
  Node 22.23.5) at main `2042e5abe1`, with `build/dist` fetched from R2 by the bucket record (7,554 of 7,591 keys;
  the build makes the rest), each MD5 checked against its ETag. John: "Do it all", then "Great" to putting it on all the sites.
  Reading-page titles open with "Plato", work pages end in "(Free)", the home page's record names the author, and
  `/about` is new.
  Gate: link integrity **0 broken**; verify-rebuild all passed, lemma slugs byte-identical (5,345); 5482 pages
  against 5481 live; 0 data files to upload. Worker version `0f8d6c27`; tag `deploy/2026-12-23` at `2042e5abe1`.
  Live-verified: every work page and 20 lexicon entries byte-identical to the build (two served the old copy for
  about a minute after the deploy); a word click on `/Republic/book/1/` opens its entry, no console errors in Chrome.
- **2026-11-23 (53rd deploy): lexicon sort; lemma-accents review fixes**
  — app build (`cd app && PUBLIC_SHOW_PRIVATE=0 PUBLIC_DATA_ROOT=https://plato-data.johnhboyer.com npm run build`,
  Node 22) in a fresh worktree at main `efdf26fb6c` (PRs #137, #138), with `build/dist` fetched from R2 by the
  bucket record (7,554 keys; `lemma-accents.json` and each work's `rows.json` left out, since the build makes
  them). John: "Merge", then "Let's go".
  **Lexicon (#138).** The index gains A–Ω / By count buttons (`?sort=count`).
  **Search (#137, port of aristotle-reader #238).** `greekFold` reads ᾽ as an elision; `formKey` groups it with
  ’; a lemma index without `meta.json` fails the build.
  Gate: link integrity **0 broken** (5,483 / 674,185 / 301,374); verify-rebuild all passed, lemma slugs
  byte-identical (5,345) against the data address; 0 data files to upload (the rebuilt `lemma-accents.json`
  matches R2). Worker version `6796f9ce`; tag `deploy/2026-11-23` at `efdf26fb6c`.
  Live-verified: `/`, `/search/`, `/lemma/` 200; `/data/lemma-accents.json` 302 to the data address; `/lemma/`
  carries the A–Ω and By count buttons; `_astro/Search.D8O4vdH0.js` and `_astro/search.Dk2DcyRU.js` on live are
  byte-identical to the build.
- **2026-11-19 (52nd deploy): Cloudflare cutover; lemma accents (#126)**
  — app build (`cd app && PUBLIC_SHOW_PRIVATE=0 PUBLIC_DATA_ROOT=https://plato-data.johnhboyer.com npm run build`,
  Node 22.23.1) in the `intelligent-curran-f4c120` worktree at main `007434fe38` (PRs #126, #127) plus the
  custom-domain route, with `build/dist` equal to live's `data/` (gh-pages `c8e0f4fc`). John: "Do it",
  "Merge", and he deleted the GitHub CNAME himself.
  **Hosting (#127, port of aristotle-reader #222/#223).** The app is the Worker `plato-reader`, the data is
  the R2 bucket `plato-reader-data` (7,591 objects, seeded through `npm run deploy:cloudflare`) at
  `plato-data.johnhboyer.com`. The last gh-pages commit is `c8e0f4fc`; pushing there no longer reaches
  readers. Recipe and checks: `docs/cloudflare.md`.
  **Search (#126).** A typed accented word narrows a lemma search to its own headwords (αὐτή: 21,140 → 8,195
  hits); `data/lemma-accents.json` is new.
  Gate: link integrity **0 broken** (5,483 / 674,185 / 301,374); verify-rebuild all passed, lemma slugs
  byte-identical (5,345) against the data address; 0 data files to upload. Worker version `ec99fb26`.
  Live-verified: `server: cloudflare`; `sw.js` names the data address; `/data/lemma-accents.json` 302 to it;
  `/search/?g=αὐτή` "5018 sections · 8195 hits" with 179 requests to the data address and none to the
  site's `/data/`; the word popup and LSJ entry load.
- **2026-11-18 (51st deploy): search lemma fixes**
  — app-only build (`cd app && PUBLIC_SHOW_PRIVATE=0 npm run build`, Node 22.23.1) in the
  `plato-reader-lemma-fixes` worktree at main `7bd25c5046` (PR #124), with `build/dist` a copy of live's
  `data/` (gh-pages `17a1f8e03f`; corpus unchanged since the 50th); gh-pages `17a1f8e03f` → `c8e0f4fc`.
  John: "Merge all four", then "Deploy all four".
  **Search (#124, the patch of aristotle-reader #214).** A lemma key in a URL that is a fold, not a headword
  key, resolves to its headwords; a typed accented headword narrows a lemma phrase (τί μήν no longer pulls in
  μείς and μής); a URL load overtaken by a newer search drops its result. `app/vitest.config.ts` gains
  `fs.allow: ['..']`, as `astro.config` has, so app tests can load shared code that reaches the glossary.
  Codex GPT-6.1-Sol reviewed. CI green.
  Gate: link integrity **0 broken** (5,483 / 674,185 / 301,374); verify-rebuild: all checks passed (no
  `--live-slugs`, app-only). Deploy diff: 121 files, the `_astro` bundles (8 A, 10 D, 7 R) and the 96 pages
  naming them; no data. Dangling references to the 17 removed bundles: 0 (with a positive control: the new
  Search bundle is found).
  Live-verified (Playwright, service workers blocked): τί μήν, phrase, by form: "202 sections · 202 hits",
  and no μηνός, μῆνα, or μηνῶν on the page.
- **2026-11-17 (50th deploy): rows on Burnet's marks for six more works; the search row table**
  — full build via `scripts/build-public.mjs` (Node 22.23.1, the worktree's `pipeline/.venv`) in the
  `intelligent-curran-f4c120` worktree (its own `build/`) from a tree with zero diff to main `d27ba79eee`
  (PRs #120–#122); gh-pages `c4056ae633` → `17a1f8e03f`. John: "Merge and deploy", then "Go live".
  **Spine mode (#120, #122).** Charmides, Lovers, Lysis, Euthydemus, Protagoras and Parmenides cut their rows
  on Burnet's marks, so the English sits with its Greek (misplaced English, `tools/measure_row_drift.py`:
  Euthydemus 10.4% → 1.8%, Lysis 8.6% → 3.3%, Protagoras 6.1% → 1.0%, Parmenides 5.1% → 2.6%). Parmenides
  matches 1171/1207 marks, exactly at stage7's 97% gate. Speaker labels and the Stephanus-letter review are
  not in this deploy.
  **Row table (#121).** `data/<work>/rows.json`: page 1 of a search reads only its own books.
  Reviewed cross-family by Codex GPT-6.1-Sol (#122: two findings fixed, two accepted). CI green.
  Gate: link integrity **0 broken** (5,483 / 674,185 / 301,374); verify-rebuild vs live: all checks passed,
  lemma slugs byte-identical (5,345), all 11 Jowett compare columns intact. Deploy diff: 154 files (data for
  the six works, 36 `rows.json`, renamed scripts).
  Live-verified: Pages built `17a1f8e03f`; live Euthydemus has 636 rows and "good birth and talents" sits on
  its Greek at 279b; `search-page1.mjs --base https://plato.johnhboyer.com`: ἀρετή or virtue page 1 reads
  6 books, 11.72 MB (2.33 MB gzipped), down from 51 books.
- **2026-11-16 (49th deploy): share cards, one per work**
  — full build via `scripts/build-public.mjs` (Node 22.23.1, the worktree's `pipeline/.venv`) in the
  `intelligent-curran-f4c120` worktree from a tree with zero diff to main `753b5b48fb` (PR #118); gh-pages
  `df582a6f2d` → `c4056ae633`. John: "Make og cards for every work page", "C", then "Yep" to deploy.
  **Share cards (#118).** `og/<Work>.jpg` for all 36 works, design C: the opening words carved across the
  card, the Greek and English titles under them, "ΠΛΑΤΩΝ · Plato Reader" and the address at the foot. The
  work's landing and book pages name it in `og:image` and `twitter:image`; other pages keep
  `og-default.png`. Drawn by `app/scripts/make-og-cards.mjs` from the built landing pages; record and
  hashes in `app/src/data/og-cards.json`. Codex GPT-6.1-Sol: one test finding fixed, final pass clean. CI green.
  Gate: link integrity **0 broken** (5,483 / 674,185 / 301,374); verify-rebuild vs live: all checks passed,
  slugs byte-identical (5,345); og-cards test 4/4 with the built data. Deploy diff: 128 files (36 cards, 92 pages).
  Live-verified: Pages built `c4056ae633`; Crito, Republic, Apology, Alcibiades I and Letters name their own
  card on the landing and book 1 pages, each live card's sha256 matches the record; home keeps `og-default.png`.
- **2026-11-16 (48th deploy): the new search, counted by Stephanus section; "the same line" cut**
  — full data build via `scripts/build-public.mjs` (Node 22.23.1, the worktree's `pipeline/.venv` from `uv`),
  in the `intelligent-curran-f4c120` worktree (its own `build/`) from a tree with zero diff to main
  `21c2330b04` (PRs #111–#116); gh-pages `ee102552de` → `df582a6f2d`. John: "Rebuild", then "Deploy".
  **Search port (#115).** Aristotle's new search on Plato's look: hits counted by Stephanus section (stage 6
  writes `chapter_bounds`, one per section, and an empty `eng-chapters.json`; preflight and stage 2 check
  them), a new search opens on and/or, a "Spoken by" row under In, the /advanced guide rewritten.
  **"The same line" cut (#116).** John: "Cut same line." The proximity distance is words or the same section;
  an old `cu=line` link opens on words. Codex found that same section with speakers kept apart crossed
  speakers; fixed in the PR.
  Reviewed cross-family by Codex GPT-6.1-Sol (#115: six findings fixed; #116: two findings, one fixed, one
  accepted — "same section" needs `chapter_bounds`, which preflight requires; final pass clean). CI green.
  Gate: link integrity **0 broken** (5,483 / 674,185 / 301,374); verify-rebuild vs live: all checks passed,
  lemma slugs **byte-identical** (5,345); all 36 works carry one bound per section. Deploy diff: 222 files.
  Live-verified: Pages built `df582a6f2d`; headless Chromium on the live site: ἀρετή 611 hits in 475
  sections (baseline unchanged); ἀρετή near ψυχή in the same section 101, with speakers kept apart 88; an
  old same-line link opens on words (37, as words). Known, not new: `/data/lemma-map/v.json` 404s on a
  Greek search (also on the 47th deploy).
- **2026-11-11 (47th deploy): the search sidebar and phone design, search PRs 5–9, count fixes, part of speech by Smyth**
  — full data build via `scripts/build-public.mjs` (Node 22.23.1, the worktree's `pipeline/.venv` from `uv`),
  in `../plato-reader-audit` (its own `build/` clone) from a tree with zero diff to main `db8a21b4d3`
  (PRs #86–#109); gh-pages `128b7d70d6` → `ee102552de`. John: "after merge, redeploy".
  **Search (#86–#106).** Sidebar and phone design (#86–#91); part of speech in the grammar grid and
  facets (#97–#99); the popup's class line and dimmed less-likely readings (#100); word suggestions, Greek
  keyboard and case-exact switch (#101, #102); Where else, Compare works, lemma statistics, vocabulary pages
  (#103); saved searches (#104); running-text search (#105); per-match counts for running text (#106).
  **Count fixes (#107, #108).** From a 52-query count audit against an independent counter: every
  multi-word search counts once per match, a phrase hit is one row, a proximity match is one row across a
  section, accent/case-exact counts come after filtering, running text never crosses a book (John's
  rulings). The whole-section view carries a match on into the next section (John's 2B).
  **Part of speech (#109).** John's rulings of 2026-11-11: Smyth decides the particles (§2769–3003 and the
  §2163 list; δέ, γάρ, καί, ἀλλά and others adverb and conjunction; οὖν conjunction; μέν particle); 50
  lemmata in `pos_table.json`. The word card says "numeral adverb" for δίς, τρίς, τετράκις, πεντάκις,
  δεκάκις, and uses the Oxford comma for three classes.
  Reviewed cross-family per PR (Grok or Codex GPT-6.1-Sol; #107–#109 by Codex, all findings fixed, final
  passes clean), as reported in the building sessions. CI green on every PR; #109's first runs stuck in
  GitHub's Actions outage of 2026-11-11 and a fresh run passed.
  Gate: link integrity **0 broken** (5,483 / 674,182 / 301,370); verify-rebuild vs live: all checks passed,
  lemma slugs **byte-identical** (5,345). Deploy diff: 10,495 files.
  Live-verified: Pages built `ee102552de`; headless Chromium on the live site: Critias δίς card "numeral
  adverb", πλήν "adverb, preposition, and conjunction"; part-of-speech search in Critias puts δέ under
  conjunction (59) and adverb (34), μέν under particle only, as on the dev build.
- **2026-11-09 (46th deploy): Jowett's section letters**
  — full data build via `scripts/build-public.mjs` (Node 22.23.1, main checkout's `pipeline/.venv`),
  from main `208401a559` (PRs #83, #84); gh-pages `7cf2b741ae` → `128b7d70d6`.
  **Reader (#83, #84).** In Both view the Jowett column now carries the raised Stephanus letters, styled
  approximate (italic, faded, "(approximate)" tooltip), reversing the 2026-08-05 letter-free rule (John).
  Placement: `align_sections.py`, a port of aristotle-reader's Ross-against-Rackham aligner, matches each
  Loeb section start to Jowett's words inside the aligned turn and writes `alt.es` (3,622 letters across 12
  works); the reader falls back to proportional projection when a row's section list differs. Gold sample
  (`pipeline/tools/section_gold`, Grok-marked, held-out half): within 30 chars 85% vs 51% proportional.
  Reviewed cross-family: Codex GPT-6.1-Sol on #83 (one finding, fixed) and on #84 twice (four findings,
  fixed; then a comment nit, fixed), as reported in the building session (not posted on GitHub). CI green.
  TLG export redone (no build was left on disk): Diogenes.app is now 4.7.2, which has `-y` natively; it
  ignored the scratch prefs file, so the corpus came in through `TLG_DIR` (CLAUDE.md recipe updated).
  Gate: link integrity **0 broken** (5,446 / 444,564 / 301,370); verify-rebuild vs live: all checks passed,
  lemma slugs **byte-identical** (5,345). Every book file of all 36 works compared with the live copy:
  identical except `alt.jowett.es` in the 21 Jowett book files. Deploy diff: 5,470 files (21 data, 4
  hashed assets, the rest HTML pointing at the new assets).
  Live-verified: Pages built `128b7d70d6`; headless Chromium on the live site, Both view with Jowett:
  Euthyphro 70/70 and Republic I 136/136 letters at their matched offsets, all approximate, no page errors.
- **2026-10-28 (45th deploy): Jowett's Republic, lexicon fixes (variants, names, ethnic pages), hero ΤΑ**
  — full data build via `scripts/build-public.mjs` (Node 22.23.1, `pipeline/.venv` from `uv sync`), from
  main `b38243d129` (PRs #74–#80); gh-pages `4298a26680` → `7cf2b741ae`.
  **Home (#74).** ΤΑ in the hero inscription a shade lighter, so it reads ΑΠΑΝΤΑ ΤΑ.
  **Compare (#75, #78).** Jowett's Republic as a paragraph-aligned compare column (4,201/4,222 rows);
  #78 adds a Φαίνεται stock-reply cue that fixes drift at 333b–c.
  **Lexicon (#76, #77, #79, #80).** LSJ fallbacks for variant, compound and Ionic lemmata (no-entry pages
  200 → names only), junk 1–2-letter glosses gone, Socrates' 229 tokens off σωκρατέω; 4,808 Ast links;
  capitalized names filed under the name (Ζεύς 156 → 411, Γλαύκων 14 → 91, Θρασύμαχος and Ὅμηρος on
  their own pages); John's rulings, guided by Ast's headwords: ethnic adjectives, μάλιστα and τηλικοῦτος
  keep their own pages (the city's LSJ entry shown with "LSJ treats … under …"), place adverbs, compounds,
  aorists and οὑτωσί stay folded, διανοέομαι heads its page.
  Reviewed cross-family: Codex GPT-6.1-Sol passes on #75–#80, as reported by the sessions that built them
  (not posted on GitHub); no review on record for #74. CI green on all seven.
  Gate: link integrity **0 broken** (5,446 / 444,564 / 301,370); verify-rebuild vs live: all checks passed
  except lemma slugs, by John's sign-off — **53 removed, 53 added, 81 re-keyed** (5,345 slugs either side).
  Deploy diff: 6,558 files.
  Live-verified: Pages built `7cf2b741ae`; live `_index.json` byte-identical to the build; /lemma/
  lakedaimonios, malista, thrasymachos (Θρασύμαχος), glaukon, dianoeomai serve 200, glaux 404 as
  intended; Lakedaimonios shows the LSJ-treats label; hero ΤΑ carries `mut`; Republic book 1 carries Jowett.
- **2026-10-28 (44th deploy): the β in the Beta Code tab stays lower case**
  — app-only build (Node 22.23.1, `PUBLIC_SHOW_PRIVATE=0`), from main `dda524c9df` (PR #72);
  gh-pages `1afa9dd058` → `4298a26680`. Data unchanged.
  **Search (#72).** The tab row is set in capitals, so the 41st's toggle read "Β BETA CODE", the capital
  beta looking like a Latin B (caught in the promo screenshots). The β span keeps its case.
  Reviewed cross-family: Codex GPT-6.1-Sol (medium), no findings. CI green.
  Gate: link integrity **0 broken** (5,446 / 444,718 / 301,526); verify-rebuild vs live all checks passed.
  Deploy diff: 4 files.
  Live-verified: Pages built `4298a26680`; the tab reads "β BETA CODE" at 1280 and 390px; the Beta Code
  toggle check passes on live.
- **2026-10-28 (43rd deploy): the word popup links each word to its Ast entry on Lexeis**
  — app-only build (Node 22.23.1, `PUBLIC_SHOW_PRIVATE=0`), from main `545c821bb4` (PR #70);
  gh-pages `400823b6c1` → `1afa9dd058`. Corpus data unchanged; `lemmata.json` gains an optional field.
  **Popup (#70).** John: the Ast links in the popup as well as on the lexicon pages. `build-lemmata`
  writes the word's Lexeis headword into `lemmata.json` as an optional `ast`; the popup, which already
  loads that manifest for "Appears N× across Plato", shows **Ast, *Lexicon Platonicum* ↗** on its own
  line beneath it. Same 4,719 words as the lemma pages; no new fetch. Rare words with no lemma page
  (σπηλαιώδης) get no link, though Lexeis has many of them — a wider table is a possible follow-up.
  Reviewed cross-family: Codex GPT-6.1-Sol (medium), no findings. Shared tests 825; CI green.
  Gate: link integrity **0 broken** (5,446 / 444,718 / 301,526); verify-rebuild vs live all checks passed.
  Deploy diff: 5,448 files.
  Live-verified: Pages built `1afa9dd058`; in headless Chromium (light at 1280px, dark at 390px)
  λέγεις, σπήλαιον and ἄνδρες each show the link to the right Lexeis entry on its own line, no page
  errors; the 41st's Beta Code check and the 39th's popup glosses still pass.

## Previous
- **2026-10-27 (42nd deploy): lemma pages link to Ast's Lexicon Platonicum on Lexeis**
  — app-only build (Node 22.23.1, `PUBLIC_SHOW_PRIVATE=0`), from main `23d6255ae3` (PR #69);
  gh-pages `ce24be40e0` → `400823b6c1`.
  **Lemma pages (#69).** John's option A from the Ast research (`docs/ast-lexicon-platonicum-research.md`
  on `claude/ast-lexicon-research`): Ast's *Lexicon Platonicum* (1835–38) as digitized by Lexeis
  (Cornell, J. Rusten) has no public data release and no licence, so the site links rather than
  copies. `app/lexeis-ast.json` maps our LSJ key to the Lexeis headword, built by
  `scripts/build-lexeis-ast.mjs` from a committed headword list; neither build nor site fetches
  lexeis.org. Exact Beta Code matches only, capitals agreeing; Lexeis homographs left out. 4,719 of the
  5,345 lemma pages carry **Ast, *Lexicon Platonicum* ↗**; Texts & Licences credits Lexeis. John is
  writing to Rusten about the data and a licence.
  Reviewed cross-family: Codex GPT-6.1-Sol (medium) found wrong-word links (καλλίας "tame ape" →
  Καλλίας; φαρμάκεια → φαρμακεία) from case folding and accent-blind matching; both removed, re-check
  no findings. CI green.
  Gate: link integrity **0 broken**; verify-rebuild vs live all checks passed.
  Deploy diff: 5,348 files.
  Live-verified: Pages built `400823b6c1`; `/lemma/arete/` links to Lexeis' ἀρετή, `/lemma/kallias/`
  has no link, Texts & Licences carries the credit; the popup glosses still pass.
- **2026-10-27 (41st deploy): a β Beta Code toggle in search turns Beta Code into Greek as you type**
  — app-only build (Node 22.23.1, `PUBLIC_SHOW_PRIVATE=0`), from main `7a5029df5d` (PR #67);
  gh-pages `2b63cf84f7` → `ce24be40e0`. Data unchanged.
  **Search (#67).** Ported from the Greek Drama Reader and Grammata (`liveGreek`): with the toggle on,
  the Greek box converts Beta Code as you type (a)reth/ → ἀρετή), caret kept, marks in any order, final
  sigma automatic, an IME converting on commit, undo left alone. Off on every visit; shown on the Greek
  and Both tabs, it converts the Greek box only (the English box is never rewritten); on a phone it
  takes its own row. A `*` after a letter stays the search wildcard (log*os → λογ*ος); at a word's
  start it is the Beta Code capital. Known limit: pasting bare marks before letters can leave the caret
  one letter late.
  Implemented by Grok; reviewed and finished by Claude (Both tab, phone row). Codex GPT-6.1-Sol
  (medium) found the wildcard bug (log*os → λογΟς), fixed test-first; its re-check: no findings.
  Shared tests 823; CI green.
  Gate: link integrity **0 broken** (5,446 / 444,718 / 301,526); verify-rebuild vs live all checks passed.
  Deploy diff: 66 files (87 + / 87 −).
  Live-verified: Pages built `ce24be40e0`; in headless Chromium at 1280 and 390px with real keystrokes,
  a)reth/ → ἀρετή, a mid-word edit keeps the caret, log*os → λογ*ος and searches 2,607 hits, the
  English box stays as typed on Both, no toggle on English, no clipped tab, no page errors; the 40th's
  footer check and the 39th's popup check still pass.
- **2026-10-27 (40th deploy): the footer links the Homer and Greek Drama readers; the reader header drops Support**
  — app-only build (Node 22.23.1, `PUBLIC_SHOW_PRIVATE=0`), from main `142caa69f7` (PR #65);
  gh-pages `8bf44168a7` → `2b63cf84f7`. Data unchanged.
  **Footer (#65).** The Aristotle, Homer (https://homer.johnhboyer.com/) and Greek Drama
  (https://greekdrama.johnhboyer.com/) readers take their own row; Texts & Licences, Support, the
  feedback button and the byline keep one row beneath at 1280px (John). **Reader header (#65).** The
  Support link leaves the reader header ("I don't want to be pushy" — John); the site nav keeps it.
  The `.header-support` CSS stays: it sits in shared selector lists and now matches nothing.
  Reviewed cross-family: Codex GPT-6.1-Sol (medium), no findings on either commit. Shared tests 808;
  CI green.
  Gate: link integrity **0 broken** (5,446 / 444,718 / 301,526); verify-rebuild vs live all checks passed.
  Deploy diff: 5,445 files (the footer on every other page; the header's Support link on reader pages).
  Live-verified: Pages built `2b63cf84f7`; on home, a lemma page and Texts & Licences at 1280 and 390px
  the sister readers sit above the rest with no horizontal overflow and the nav keeps Support; the
  Phaedo reader header has no Support at either width; the 39th's popup check still passes.
- **2026-10-27 (39th deploy): the word popup keeps the first gloss on a shared LSJ card**
  — app-only build (Node 22.23.1, `PUBLIC_SHOW_PRIVATE=0`), from main `028081b106` (PR #63);
  gh-pages `887d05ffc1` → `8bf44168a7`. Data unchanged from the 38th.
  **Popup (#63).** The popup gives each LSJ entry one card, and homographs that name one entry share it
  (λέγω's three on `le/gw`, ἄν's two on `a)/n`). A later exact gloss used to overwrite an earlier one, so
  the card showed its last homograph's gloss and hid #61's fixes on 62 forms. The first non-empty exact
  gloss now wins; a later one only fills a blank. λέγεις, λέγειν, ἔλεγεν read "say, speak; call, mean";
  ἄν "modal particle"; ἵππω (Phaedrus) "horse". Known limit: λέξει's λέγω card reads "lay, lay to
  sleep" until the homograph table ranks λέγω (C) first there.
  Reviewed cross-family: Codex GPT-6.1-Sol (medium), no findings. Shared tests 808; CI green.
  Gate: link integrity **0 broken** (5,446 / 444,718 / 301,526); verify-rebuild vs live all checks
  passed, slug set byte-identical (5,345).
  Deploy diff: 57 files (the Reader chunk and the line in each of the 56 reader pages that loads it).
  Live-verified: Pages built `8bf44168a7`; the popup check passes on live for λέγεις, λέγειν, ἔλεγεν,
  ἂν and ἵππω (it failed on all five against the 38th build); before the push, the full suite against
  the 38th live site differed only in the Laws VI ἂν card.
- **2026-10-27 (38th deploy): homographs filed under the right word; junk glosses fixed**
  — data+app build (Node 22.23.1) via `scripts/build-public.mjs`, from main `407aefa389` (PRs #60, #61);
  gh-pages `65133363e6` → `887d05ffc1`. Built in the redesign worktree, as the 37th was.
  **Homographs (#60).** 316 new entries in `morphology_overrides.json` (75 → 391) for forms whose
  readings are all Attic, which `rank_parses` cannot separate. Morpheus lists readings alphabetically
  and the first decides the lemma page, so ὦ had gone to εἰμί, ὅτι to ὅστις, οἶμαι to οἴμη, λέγω to
  λέγος. 133 entries re-judged from aristotle-reader's table, 183 of Plato's own; each cites a passage.
  22,407 tokens move across 302 lemmata (ὦ 4 → 3,369; λέγω 4,412 → 5,630; λέγος 1,057 → 2).
  **Glosses (#61).** The table now replaces glosses as well (aristotle-reader's `gloss` /
  `other_glosses` loader, ported): 201 junk glosses fixed (ὁ "the following" → "the", οὐ "u" → "not",
  ἄν "he came" → "modal particle", μή "will" → "not"), and 11 prepositions, with ὡς and ὥστε, list
  their main senses (John's ruling of 27 October). 574 entries in all.
  Reviewed cross-family: Grok read all 316 homograph entries and the 31 distinct gloss changes; Codex
  GPT-6.1-Sol (medium) read the loader. CI green.
  Gate: link integrity **0 broken** (5,446 / 444,718 / 301,526); verify-rebuild vs live all checks
  passed with `--allow-removed-slugs` (John's sign-off of #60 and #61): 5,345 lemma pages vs 5,426,
  **86 removed, 5 added, no live address names a different word**; the rebuild left
  `app/lemma-slugs.json` unchanged; shared tests 806.
  Deploy diff: 659 files (955 + / 6,301 −). The 86 lemma pages fell below the minimum count once their
  misfiled tokens moved (λέγος, οἴμη, ἀνδρίς…); their pages and data files are deleted and their slugs
  stay reserved, so the old URLs 404. Added: `protos`, `zoon`, `apeiros-2`, `pistos-2`, `haplos-2`.
  Live-verified: Pages built `887d05ffc1` (61 s); ten sample files byte-identical to the local build
  (`sw.js`, the lemma index, two works' analyses, three lemma pages, home, the Phaedo reader, the
  sitemap); `/data/lemmata/_index.json` lists 5,345; four removed pages 404 and the five added 200;
  home, the Phaedo reader, Greek and English search, a lemma page and Phrases render with no page
  errors, and the 404 page renders (Chrome logs only its own 404 status); against the local build, all 22 checks identical (reader content on 8 works, 20/20
  word clicks, the lexicon, 10/10 search URLs, Phrases).
  Known: the word popup gives each LSJ entry one card, and a card showed its LAST homograph's gloss, so
  ≈58 λέγω forms still read "gather, pick up" and ἄν reads "if (= ἐάν)" (62 forms in all). #63 fixes
  it, for the 39th deploy.
- **2026-10-27 (37th deploy): the Stoichedon in Kyanos redesign; the search port; Attic-first lemmas with fixed slugs**
  — data+app build (Node 22.23.1) via `scripts/build-public.mjs`, from main `e818174388` (PRs #54–#59);
  gh-pages `9b173636a4` → `65133363e6`. Built in the redesign worktree, with its own build clone and a
  pipeline environment made as CI makes it (`uv sync`, Python 3.12.13; the main checkout's
  `pipeline/.venv` is gone). Its tree is main's (both `0f096362b7`).
  **Redesign (#55).** The whole site in the chosen "Stoichedon in Kyanos" design and its house rules:
  self-hosted Gentium Book Plus and Geologica; the Kyanos palette by day and night; a one-row reader
  header; the stoichedon grid on the home and work pages; the lexicon, lemma, Phrases, Support, 404 and
  Texts and licences pages to the "More pages" mockups; print option A; the search page to the "Search
  features" tab. John's decisions of 27 October: a jumped-to line takes a 2px blue rule (the off-palette
  tint is gone); the first-visit tip is gone; the service worker holds each cache write open
  (`event.waitUntil`, ported from homer-reader, test first) and its cache goes v2 → v3, since the search
  index format changed.
  **Search port (#54, #56).** Aristotle-reader's newer search: wildcards, English any form and exact
  phrases, every translation searched (Lamb and Jowett stacked), corpus shards (stage 9), the Single
  lemma picker, notices, the whole search in the address bar. #56 fixes the six defects a review of #54
  found, and the narrower ones its own four review rounds found.
  **Phrases (#57).** The work filter asks only for occurrence files that exist; it had failed on ξ's
  four- and five-word files, on live too.
  **Lemmas (#59, #58).** Readings Morpheus marks only for non-Attic dialects now rank after the Attic
  ones, with 75 checked exceptions: 8,609 tokens change lemma (ἀρετή 347 → 611, ψυχή 638 → 971;
  ἀρετάω, ψυχάζω and σεύω are gone). Slugs are pinned (`app/lemma-slugs.json`) so a homonym cannot
  take a live address; the rebuild's 40 new pins are committed.
  Reviewed cross-family: Codex GPT-6.1-Sol on every PR and every fix round; Grok on the lemma Greek.
  Gate: link integrity **0 broken** (5,527 / 452,170 / 306,791); verify-rebuild vs live all checks
  passed with `--allow-removed-slugs` (John, decision 2A): 5,426 lemma pages vs 5,473, **87 removed,
  40 added, no live address names a different word**; Jowett compare coverage 93.5–99.6%; shared tests
  806; CI green.
  Deploy diff: 7,454 files (53,329 + / 68,832 −), the 87 lemma pages deleted.
  Live-verified: Pages built `65133363e6`; `sw.js` is v3 with `waitUntil`; `/data/lemmata/_index.json`
  lists 5,426; `/lemma/arete/` shows 611, `/lemma/aretao/` 404, `/lemma/teichion/` and `/lemma/teos-2/`
  200; home, the Phaedo reader, Greek and English search, a lemma page, Phrases and the 404 page render
  the redesign with no page errors; against the local build, reader content identical on 8 works and
  20/20 word clicks identical.
  Not in this deploy: #60 (homograph overrides) and #61 (gloss fixes), for a later one.
- **2026-10-21 (36th deploy): the site moves to plato.johnhboyer.com; footer links to the new addresses**
  — app-only build (Node 22.23.1, `PUBLIC_SHOW_PRIVATE=0`), from main `bf50c585ec` (PR #52);
  gh-pages `cf5eec1bfc` → `9b173636`. Corpus untouched, so no corpus rebuild and no `--live-slugs`.
  **Address (#52).** The site now serves at the root of https://plato.johnhboyer.com (John,
  2026-10-21; the same move Homer made the same day). Hosting stays on GitHub Pages; Cloudflare
  holds only the DNS record (CNAME `plato` → `johnhboyer-sys.github.io`, DNS only). `site` is the
  new origin and `base` is `/`; `app/public/CNAME` keeps the domain on every deploy; robots.txt,
  `check-links.mjs`, the `--live-slugs` URL in `build-public.mjs` and the screenshot scripts follow.
  Every `BASE_URL` join already strips the trailing slash, so a root base emits no `//` paths.
  Old `johnhboyer-sys.github.io/plato-reader/…` URLs return 301 to the new domain, which upgrades
  to HTTPS.
  **Footer (#52).** "Also: The Aristotle Reader" → https://aristotle.johnhboyer.com/; "Site by
  John H. Boyer" → https://johnhboyer.com/ (homepage and /attribution/), not x.com.
  **Outside this repo.** johnhboyer.com's Plato card links to the new address (Worker version
  `a2edd5f3`); the sitemap is submitted under the `johnhboyer.com` Domain property in Search
  Console (first read "Couldn't fetch", as Homer's was before it turned to Success).
  Reviewed cross-family: Codex GPT-6.1-Sol (medium) — no findings. CI green.
  Gate: link integrity **0 broken** (5,574 / 445,666 / 316,111); no `//` URLs in any HTML or JS
  bundle; `CNAME` in `dist`.
  Deploy diff: 5,593 files (every page's canonical and asset paths).
  Live-verified: Pages domain set, certificate approved, HTTPS enforced; `/`, `/attribution/`,
  `/data/lemmata/_index.json`, `/robots.txt` 200; canonical and footer hrefs correct; the Apology
  reader renders 8,749 tokens, a token click loads `lsj-heads`, `lemmata` and `analyses` from
  `/data/`; no failed requests, no console errors; service worker scope `https://plato.johnhboyer.com/`.
- **2026-09-29 (35th deploy): Hippias Major 294a–297a and Laws IV 713c–718d pins; Hippias Major 297a note; landing cast keyed on `narrator`**
  — data+app build (Node 22.23.1) via `scripts/build-public.mjs`, from main `7e6eb32e6c` (PRs #50, #51);
  gh-pages `93823d655f` → `cf5eec1bfc`.
  **Hippias Major (#51).** Pins ran two turns late 294a–297a from two causes that cancelled out: a
  Perseus error at 295e ("It is.Soc, Then are we right …", split into two turns) and Fowler following
  Apelt at 294a (his "Which?" / "That which makes them appear beautiful" answer to nothing in Burnet,
  who brackets πότερα). At 297a Fowler's English leaves out ΣΩ. Οὐκοῦν ἄλλο τι τὸ γιγνόμενον, ἄλλο δὲ
  τὸ ποιοῦν; ΙΠ. Ναί. (his Greek, p. 394, prints them); as at Cratylus 398c a bracketed editorial note
  says so, here as its own unlabelled Socrates turn so the pairing lands "The cause, then" on 297a8.
  **Laws IV (#51).** 713c–718d paired an exchange early: at 718c Burnet's Athenian asks himself ἔστιν δὲ
  δὴ τὰ τοιαῦτα ἐν τίνι μάλιστα σχήματι κείμενα; where Bury gives the question to Clinias. New patch
  markup `rend="unpaired"` (PATCHES.md) marks a translator's turn the OCT has no turn for; stage1 gives
  it the never-pair flag page-break reopenings carry. Left as is: Laws 713b8, where Bury gives Clinias'
  line to Megillus.
  **Landing (#50).** The cast list was hidden by a majority-`sub` guess, which Euthydemus straddled
  (0.482 → 0.505 after #47); it now keys on works.ts `narrator`. Shown/hidden unchanged for all 36.
  Reviewed cross-family: Codex GPT-6-Sol (medium) — #50 and #51 no findings; the 297a note two
  (pairing test, U+037E in PATCHES.md), both fixed.
  Gate: 36/36 stage2 PASS; preflight ok; link integrity **0 broken** (5,574 / 445,666 / 316,111);
  verify-rebuild vs the 34th deploy's live data all checks passed, lemma slugs byte-identical to live,
  **row counts changed only in Laws** (Hippias Major's net zero); pytest 301.
  Deploy diff: **126 M, 0 A / 0 D, no bundle change** — Hippias Major (4 data + reader page), Laws book 4
  (2 data + reader page), `/advanced/` (English phrases 187,795 → 187,808), 117 English phrase-index files.
  Live-verified: routes 200; live data has the 295e split, the 294a unpaired rows, the 297a note and
  "The cause, then" on 297a8, Laws 715d7/715e2/718c7 pins; headless reader renders both pages with the
  new lines, Euthydemus landing without a cast; 0 console or page errors.
- **2026-09-29 (34th deploy): Cratylus 398c note; Gorgias and Laws X self-dialogues get one row per dash turn**
  — data+app build (Node 22.23.1) via `scripts/build-public.mjs`, from main `986d0d22c0` (PRs #48, #49);
  gh-pages `2ed724e1a4` → `93823d655f`.
  **Cratylus 398c (#48).** Not a Perseus drop: Fowler's Greek (Loeb VI p. 56) prints ΣΩ. Οὐκ οἶσθα ὅτι
  ἡμίθεοι οἱ ἥρωες; / ΕΡΜ. Τί οὖν; but his English (p. 57) leaves them out. At John's request a bracketed
  editorial note ends Hermogenes' turn saying so. The note is indexed as English (two new phrases).
  **Dash turns (#49), John's ruling: where the Greek prints distinct dash turns, each gets its own row.**
  Gorgias 506c–507b (Socrates argues both sides; 26 dashes) and Laws X 893b–894b (the Athenian; 10) had
  their English run together inside one speech. Markup-only TEI patches wrap each imagined question or
  answer in an unlabelled `<said who="-">` (PATCHES.md); no English character changes (404 and 1,591
  chunks identical). Gorgias pairing 1081 → 1107/1107; Jowett matched unchanged (1078), his one
  rendering stays on the Socrates row that opens each speech.
  Reviewed cross-family: Codex GPT-6-Sol (medium) — #48 two findings fixed; #49 Gorgias 7/8 (test did
  not guard the Greek pairing; fixed), Laws 6/6.
  Gate: 36/36 stage2 PASS; link integrity **0 broken** (5,574 / 445,666 / 316,111); verify-rebuild all
  checks passed, lemma slugs byte-identical to live; **row counts vs the 33rd deploy changed only in
  Gorgias and Laws**; pytest 296.
  Deploy diff: **137 M, 0 A / 0 D** — Cratylus, Gorgias, Laws book 10 data + their 3 reader pages,
  `/advanced/` (English phrase count 187,793 → 187,795), 124 English phrase-index files.
  Live-verified: routes 200; live data has 26 Gorgias and 10 Laws X dash rows and the Cratylus note;
  headless reader shows consecutive dash turns in separate rows; 0 console or page errors.
  **Correction to the 33rd entry:** Cratylus 398c11–12 is not a Perseus drop (see above).
  **Scan note:** of Greek turns with no English pair, none is dropped text; Alcibiades I 115d/133c are
  Burnet `< >` supplements Lamb does not translate, Phaedrus 234c an unlabelled Perseus turn.

- **2026-09-29 (33rd deploy): Cratylus 391b–c restored, and dialogue-flow pins no longer drift at Perseus page breaks**
  — data+app build (Node 22.23.1) via `scripts/build-public.mjs`, from main `8f6562abf8` (PR #46, with
  PR #47 folded in); gh-pages `e4c04d4d1e` → `2ed724e1a4`.
  **Cratylus 391b–c.** Perseus dropped Fowler's words from "They are the sophists," to "who reject the
  Truth", losing the rest of Socrates' speech and all but the end of Hermogenes' reply. Restored in the
  vendored TEI from the Loeb (Plato VI, 1926, p. 33, checked against the page image in
  classical-philosophy-reader `aa88d49`); recorded in `sources/perseus-eng/PATCHES.md`. The 391c
  milestone moved to the Greek incipit (σου Καλλίας), and the reply is its own `<said>`, so it is a real
  Hermogenes turn. Regression test on the real TEI.
  **Pin drift (#47).** Perseus reopens a speech across a page break as a new `<said>` (`rend="merge"`,
  misspelt, or unmarked at a page div); name-only pairing tied and broke late, so dialogue-flow `g`
  pins ran 2–3 turns behind the Greek in Alcibiades I (from 104d), Philebus (37a–67b), Cratylus
  (384a–398c) and Laws 6/8/11. Stage 1 flags the reopenings, `pair_book` skips them, `_lcs_pairs`
  breaks ties by section distance.
  Reviewed cross-family: Codex GPT-6-Sol (medium) on each PR — #46 all 8 checks PASS, one test-coverage
  risk fixed; #47 one finding (narration opening a page div), fixed.
  Gate: 36/36 stage2 PASS; link integrity **0 broken** (5,574 / 445,666 / 316,111); verify-rebuild all
  checks passed, lemma slug set byte-identical to live (5,473); **row counts vs the live data changed
  only in Alcibiades1, Cratylus, Euthydemus, Laws, Phaedrus, Philebus, Protagoras** (Lysis moved pins,
  not counts); Jowett matched counts unchanged except Cratylus 758 → 759; pytest 291.
  Deploy diff: **160 M, 0 A / 0 D** — 24 data files in those works plus Lysis, 123 English phrase-index
  files (the restored words; Greek form/lemma indexes untouched), 13 HTML pages.
  **Visible side effect:** the Euthydemus landing page no longer shows a cast list. #47 folded six
  page-break reopenings, which took its share of narrated (`sub`) turns from 0.482 to 0.505, past the
  0.5 line `Landing.astro` uses to spot a framed narration. It is now treated like Symposium and
  Phaedo; the old list showed only the Crito/Socrates frame.
  Live-verified: 11 routes 200; Cratylus 391c live data carries the restored words and the Hermogenes
  turn at offset 253, pinned 391c5 with Jowett alt; reader renders both; 0 console or page errors.
  **Follow-ups:** Perseus seems to drop Fowler's exchange at Cratylus 398c11–12 (Οὐκ οἶσθα ὅτι
  ἡμίθεοι οἱ ἥρωες; / Τί οὖν;) — needs the Loeb page. Earlier follow-ups unchanged.
- **2026-09-17 (32nd deploy): Astro 7, and the grammata rule that has been dropped since August**
  — app-only build (Node 22.23.1), from main `85a6d79208` (PR #45); gh-pages `73b4173f3` → `e4c04d4d1e`.
  `astro` ^6.4.6 → ^7.3.3 and `@astrojs/svelte` ^8.1.2 → ^9.0.1, which brings Vite 8. Two of its
  defaults changed what we ship, both silently. **Astro 7 compresses HTML as `'jsx'`**, which strips
  the whitespace between inline elements — measured, not guessed: built with the default, all 5,573
  pages lose it ("Home›Alcibiades I", "PlatoThe doubled square"). Pinned back to `compressHTML: true`.
  **Vite 8 minifies CSS with Lightning CSS, not esbuild**, and Lightning *fails* the build on a defect
  esbuild only warned about: a comment naming the grammata prefixes as `.t8-*/.gt8-*` closed itself at
  that `*/`, so the rest of the sentence became the head of the next selector and browsers dropped the
  whole `.grammata-mount` rule. It had been dropped since 2026-08-31 — **the dictionary popup ships
  with our theme tokens for the first time since August** (live: `--grammata-fg=#171a1c`,
  `--grammata-accent=#1f6f7a`). `shared/__tests__/css-comments.test.ts` now guards it with a scanner
  that knows strings from comments (verified four ways: the original defect fails it, an unterminated
  comment fails it, a quoted `"*/"` does not, the sheet passes). Lightning also discards a duplicate
  declaration, so the `80vh` fallback in front of `80dvh` stopped reaching the stylesheet; removed from
  source too, where it was only pretending — the shipped CSS is byte-identical without it, and `dvh`
  has been everywhere since 2022.
  **Rode along, merged but never deployed:** PR #43 and #44 (HTML sanitizer, betacode) in `shared/lib`.
  Reviewed cross-family: Codex Sol (`gpt-5.6-sol`, medium) — SHIP WITH FIXES, 2 MEDIUM + 4 LOW. Both
  MEDIUMs fixed: the comment test was a regex that passed an unterminated comment and would trip over
  a quoted `*/` (rewritten as a scanner), and the CSS equivalence argument rested on a selector-set
  comparison (replaced with the computed-style gate below). Two LOWs fixed (test path from
  `import.meta.url`), two answered by evidence (sw/manifest/robots/sitemaps byte-identical to
  production; the dvh floor stated in the source comment).
  **Equivalence gate — worth repeating for the next framework bump.** Build the branch, build a
  baseline worktree at the merge-base with the same CSS fix applied, compare. Raw HTML diffs are
  useless (every page differs on scope hashes alone); compare the **tag-stripped visible text**, which
  is the class of defect `compressHTML` caused. Results: 5,573 pages both sides, **0 differences in
  visible text**; 95 pages differ only in the amount of inter-tag whitespace and there is no `<pre>`
  in the output. Then, in a real browser at three viewports over 14 representative pages — **42 renders,
  99,285 elements** compared on DOM structure (count, tag, attributes) and **every computed style
  property**: 231 differences, all in two inert classes (48 generated `astro-island uid=`; 183
  `background-position: 0% 0% → 0px 0px`, confirmed inert because **no** button or link carries a
  background-image), **0 unclassified**. Colors need canonicalizing first or the comparison drowns:
  Lightning rewrites `rgba(31,111,122,.08)` as `#1f6f7a14`, whose alpha quantizes to 0.0784, and those
  live in `:root` custom properties that every element inherits.
  Gate: 5,573 pages, link integrity **0 broken** (5,574 / 445,666 / 316,111), verify-rebuild all checks
  passed (lemma slug set byte-identical to live, 5,473 slugs), shared 503 tests, svelte-check 853 files
  0 errors, all on Node 22 — what `ci.yml` deploys with.
  Deploy diff: **5,573 M, 26 A / 33 D — all `_astro` bundles, 0 data files.**
  Live-verified: 13 routes 200; reader 8,749 tokens / 57 turn rows; popup gloss (Ὅτι × ὅστις); theme
  toggle; English search 12 pages; betacode `logos` 50 pages; Crito 96 overlay rows; Republic 136 ticks;
  **0 console or page errors**.
  **Follow-ups:** unchanged from the 31st deploy — deduce speakers inside the reported dialogues; the
  seven letters that open mid-section; Phaedo 117e/118a and the Symposium rubric labels.
- **2026-09-08 (31st deploy): Spoken-by search filter, per-letter Letters navigation, "proper name" glosses, command-palette a11y**
  — app-only build (Node 22.23.1), from main `8ab3aa1c4` (PR #42); gh-pages `49db872f9` → `73b4173f3`.
  PR #42 came from a remote session (app-only: the filter reads the `turn_bounds` stage 6 already
  writes into `offsets.json`). Reviewed on the laptop against the real corpus (record:
  `docs/speaker-filter-review-2026-09-08.md`): Grok 4.6 static read, SHIP WITH FIXES, 7 findings;
  functional pass added 3. The one that mattered: the filter credited every word of a reported
  dialogue to its narrator — Phaedo's 34 labels are the Echecrates/Phaedo frame, the Symposium's
  5 are Apollodorus and his companion — so *only Socrates* returned nothing from either and *anyone
  but Socrates* returned Socrates at 82b as "Phaedo"; Parmenides (1027/1027 dash turns unlabelled),
  Lysis (297/297), Euthydemus, Protagoras the same from the other side. **John's ruling: exclude
  the reported dialogues for now; deducing who says what inside them comes later.** `works.ts`
  `narrator` on those six, `search.ts` `attributable()` gating all three filtered engines, no chips
  for them, named apart in the note, the panel and `/advanced`. Also fixed: the roster made one
  nameless chip of 2,003 unlabelled dash turns across six works; the "left out" note under-reported;
  a phrase's tail took the next turn's speaker (all three engines); `build-public.mjs` now runs
  `verify-rebuild.mjs --live-slugs`. Second Grok pass on the fixes: 1 MEDIUM (combo engine) +
  2 LOW, applied. Codex was inside its 5-hour window both times. shared 412 → 418 tests,
  svelte-check 0. Gate: build 5,573 pages, link integrity **0 broken** (5,574 / 440,193 / 316,111),
  verify-rebuild all checks passed (slug set byte-identical to live).
  Deploy diff: **5,573 M, 6 A / 6 D, 5 R — every page for the rehashed bundles (Search,
  CommandPalette, Reader, Phrases, BekkerJump), 0 data files.** Destination: worktree of the
  fetched `origin/gh-pages` (guarded), removed after. Live-verified (Pages build "built" 21:21Z):
  `/` `/search/` `/advanced/` `/Letters/` `/Letters/book/1/` `/Phaedo/book/1/` `/Republic/book/1/`
  `/lemma/logos/` `/phrases/` 200; `/advanced/` carries the "reported dialogues" sentence, the
  Letters landing lists Letter XIII, the Letters outline renders its 13 groups, the new Search
  bundle serves. Real-corpus numbers for ἀρετή after the fixes: 611 unfiltered, 188 only
  Socrates, 215 anyone but; 43 named chips, no nameless one.
  Housekeeping the same day: the parked `plato-adv-search` worktree (`claude/speaker-column`,
  the earlier speaker-column design, superseded by this) got a WIP snapshot commit `1c9868f8c`,
  was pushed to origin as an archive, and the worktree and local branch were removed.
  **Follow-ups:** deduce speakers inside the reported dialogues so the filter can admit them;
  the seven letters that open mid-section (310b, 315a, 321c, 322c, 323d, 357d, 359c) list their
  shared section under the later letter; Phaedo 117e/118a cuts and the Symposium rubric labels
  from the 30th deploy's list.

- **2026-09-08 (30th deploy): spine mode for Phaedo, Symposium, Timaeus, Critias, Menexenus, Epinomis, Clitophon — a row per Burnet paragraph, frame turns pinned**
  — data + app build (Node 22.23.1), from main `64811f74e` (PR #40); gh-pages `25955e8d` → `49db872f9`.
  The seven narrated works that also carry TLG speaker labels (Phaedo's Echecrates/Phaedo frame,
  Timaeus' hand-offs, the Menexenus/Epinomis/Clitophon exchanges) now cut their rows on Burnet's
  marks like the Republic, with the labelled Greek turns paired to the translation's `<said>`
  turns and PINNED as labelled rows inside the spine (`turns.build_para_flow`, manifest
  `greek.paragraphs.spine`); marks between two pins match only the English between them, and a
  mark left unmatched at a section's end is DEFERRED into the next section. Six new Perseus Greek
  donors vendored (positions only). Verified per `docs/spine-mode-handoff.md` on the laptop: every
  donor mark located; matched **Phaedo 591/592, Symposium 236/236, Timaeus 53/53, Critias 12/12,
  Menexenus 10/10, Epinomis 15/15, Clitophon 2/2**; Republic **4221/4234** (was 4156), 4,222 rows.
  Seven defects found in verification and fixed on the branch with failing-first tests: pin
  stretches keep the section's coordinates (Menexenus 249d opened a row on "the Milesian."); a
  vocative ὦ-name is never the speaker (Symposium 177d, and 21 cuts moved to the paragraph's true
  start across Phaedo, Symposium, Republic); a deferral survives a markless next section, stops at
  the section's last match (two false Republic matches removed), goes only to the next Greek
  section, and is not cleared by an English-only column; scoring windows and cues stop at the pin;
  the gate's grace scales (`spine_grace`, Clitophon must match 2/2). Pipeline tests 256 → 284, gold
  set green. Reviewed cross-family: Codex Sol (xhigh), two static+fixture passes — SHIP WITH FIXES
  (2 MEDIUM reproduced, applied), then 1 MEDIUM (applied); its LOW on `_GK_THIRD`'s infinitive
  branch measured (fires on one Republic head, 619b, a real attribution) and left. Reader checked
  functionally in the dev server (Phaedo frame rows and re-entries, Symposium rubrics as embedded
  blocks, Timaeus 27b–d).
  Full gate (`build-public.mjs`): preflight ok, shared LSJ 12,097 entries / 62,787 keys ok,
  link integrity **0 broken** (5,574 / 440,180 / 316,088). Deploy diff: **124 files modified,
  0 A / 0 D**, no bundle change — the seven works' data + manifests + search meta + book pages,
  `data/Republic` (11) + `Republic/book` (10), `data/reports` (6); every other dialogue's
  `book-NN.json` (Laws 12, Meno, Sophist, …) differs ONLY in the inert `speech`/`speech-end`
  English markers the 28th deploy's walker added (text and turnFlow identical — most works had not
  been rebuilt since), each with its book page's one embedded-prop line. Destination: a worktree
  of the fetched `origin/gh-pages` (guarded: remote `plato-reader`, branch `gh-pages`), removed
  after. Live-verified (Pages build "built" 19:57Z): `/` and `/<work>/book/1/` for all seven,
  `/Republic/book/1/` `/Republic/book/6/` `/search/` `/lemma/logos/` `/phrases/` 200; live
  `book-01.json` rows Phaedo 625 (34 labelled), Symposium 241 (5), Timaeus 94 (41), Critias 17 (5),
  Menexenus 43 (33), Epinomis 43 (28), Clitophon 6 (4), **0 null-display `et`**; Menexenus 249d
  opens "There, Menexenus, you have the oration", Symposium 177d "No one, Eryximachus, said
  Socrates". Gotcha: `gh pr merge --delete-branch` also deletes the local branch.
  **Follow-ups (docs/spine-mode-handoff.md, "Laptop results"):** Phaedo 117e/118a cut one
  sentence late (aligner weights: ratio term, speech-kind candidate); the English walker keeps 4 of
  Lamb's 10 Symposium rubric labels; a stray `>` in the Perseus Lamb TEI prints at 205e; Lysis,
  Parmenides, Protagoras, Euthydemus stay on the dialogue flow on purpose.

- **2026-09-06 (29th deploy): narrated works lose the bare em-dash that Perseus's per-section said reopenings printed**
  — data + app build (Node 22.23.1), from main `d86fd6fce` (PR #41); gh-pages `c5df8dde` → `25955e8d`.
  The Republic spine handoff's item 3. Perseus wraps a narrated book in the narrator's `<said>` and
  reopens it at every Stephanus section as `<said rend="merge">`; the English walker files each as
  an unlabeled turn, and the reader printed every one as a bare em-dash before the paragraph:
  **234 in the Republic, 24 in Charmides (one before the book's first word), 1 in Apology.**
  `build_para_flow` now keeps only labeled embedded turns (`turns.py`, 7 lines + docstring);
  the walker is untouched because the same merge saids sit in the 31 turn-flow dialogues (~770),
  where dropping them would reshape English turn pairing. Failing-first test; pipeline tests
  255 → 256. Republic, Charmides, Apology rebuilt + stage8: across the 12 book files, segments and
  rows identical apart from the dropped markers (Apology's live data also lacked PR #39's inert
  speech markers). Link integrity **0 broken** (5,574 / 440,180 / 316,088). Reviewed cross-family:
  Grok static read, SHIP, 0 should-fix, 1 nit (docstring) applied; findings on the PR.
  Deploy diff: 24 files modified, 0 A / 0 D, no bundle change — `data/Republic` (10),
  `Republic/book` (10), Charmides and Apology data + book page. Destination: the `--depth 1`
  clone failed twice on a GitHub-side connection reset mid-pack, so the incremental commit was
  made on a worktree of the locally fetched `origin/gh-pages` (same tree, guarded: remote
  `plato-reader`, branch `gh-pages`), removed after. Live-verified (Pages build "built" 20:13Z):
  live `book-01.json` Republic 484 rows / Charmides 91 / Apology 57, **0 unlabeled `et`** in each;
  `/` `/Republic/book/1/` `/Republic/book/7/` `/Charmides/book/1/` `/Apology/book/1/` 200;
  /search/=200 /lemma/logos/=200.
  Gotcha: a bare `python3 urllib` live check fails on the system Python's missing CA store —
  use curl.
  **Follow-up (another session):** unchanged from the 28th — Phaedo/Symposium hybrid spine;
  read a page of Protagoras, Euthydemus, Lysis before touching them.

- **2026-09-04 (28th deploy): the Republic reads one paragraph per speaker turn, both columns**
  — data + app build (Node 22.23.1), from main `dae2148c4` (PR #39); gh-pages `a9d6b7bb` → `c5df8dde`.
  John: Glaucon's replies sat in the same paragraph as Socrates' questions. The sources, not the
  pipeline: the TLG export carries no paragraphing; Perseus' Burnet TEI (vendored, positions only)
  marks **4,234** paragraphs, one per turn, all located; Shorey's Loeb runs a whole exchange into
  one paragraph (**199** breaks in 278 pages), so rows cut on the English breaks glued them (375
  rows for the work). Rulings: **Burnet governs** (a row = one Burnet paragraph on both sides, no
  invented Greek breaks) and **no quotation marks, all ten books** (book 7's literal “ ” stripped;
  the other nine were already bare). `manifests/Republic.yaml` `greek.paragraphs.spine: true`; the
  English walker records top-level spoken runs as `speech`/`speech-end` markers (inert elsewhere);
  new `para_align.py` matches each mark to an English cut per Stephanus section (monotone DP over
  speech starts, lead-in pull-backs, paragraph marks and sentence starts; scored by a gloss bridge
  — Greek tokens → LSJ gloss bag → TF-IDF cosine — inquit and short-reply cues, position, length;
  a section's opening marks may cut in the tail of the previous English chunk because Perseus
  places Shorey's milestone later than Burnet's; sentence candidates suppressed only inside a
  short, fully-seen quotation). Unmatched marks merge into the previous row; stage7 gates at 97%
  and writes `build/stage7/para-align-<work>.json`.
  **Republic: 4,157 rows; 4156/4234 marks matched (98.2%); 26 rows open mid-sentence, 19 of them
  Shorey's own joined clauses.** 51-case hand-checked gold set runs against the real build, three
  known misses pinned (337c/2, 332c/1, 333b/0 — each one sentence late inside the right turn).
  Emitted `analyses.json` byte-identical. Pipeline tests 173 → 255; shared 365. stage8 re-run;
  Euthyphro's Jowett overlay re-applied. Link integrity **0 broken** (5,574 / 440,180 / 316,088).
  Reviewed cross-family: Grok 4.6, two static passes — 5 should-fix in the first (straddling `<q>`
  pairing, walker close/reopen at milestones, οὐδαμῶς/"no" prefix hit, κεφαλ stem collision,
  ἦν δʼ ἐγώ folding), all applied with failing-first tests; second pass SHIP, 0 findings.
  Deploy diff: 32 files modified, 0 A / 0 D, no bundle change — `data/Republic` (12),
  `Republic/book` (10), `data/reports` (6), Charmides and Euthyphro data + book page (inert
  speech markers). Destination guarded (remote `plato-reader`, branch `gh-pages`, fresh
  `--depth 1` clone, removed after). Live-verified ≈70 s after push: `/` `/Republic/book/1/`
  `/Republic/book/7/` `/search/` `/lemma/logos/` 200; live `book-01.json` 484 rows, 328a opens
  "Do you mean to say, interposed Adeimantus,".
  **Pre-existing, noted:** the em-dash lead-in before "Do you mean to say" (22 in book 1) comes
  from Perseus' per-page `<said rend="merge">` events and is on the live site unchanged.
  **Follow-up (another session):** Phaedo (92 rows / 303 sections) and Symposium (56 / 257) need
  a hybrid — frame turns from the TLG labels, Burnet marks inside each narrated turn; Perseus
  grc2 for tlg004 has 592 marks (not vendored). Protagoras, Euthydemus, Lysis carry inner labels
  and already cut per turn; not verified on a page.
- **2026-09-03 (27th deploy): the lemma pages mount grammata's T8 entry**
  — app-only build (Node 22.23.1), from main `aa71db5bf` (PR #38); gh-pages `c130b982` → `a9d6b7bb`.
  Ported from aristotle-reader PR #109 (John, 2026-09-03: "Port the T8 lemma pages to plato and
  homer"). `LemmaPage.astro` no longer renders the LSJ shards at build time; each `/lemma/<slug>/`
  page carries `<div class="grammata-mount" data-key=…>` and a page script that imports
  `https://grammata.pages.dev/t8/lookup.js` and calls `lookup('', el, { lang: 'grc', key })` — the
  popup's contract from the 26th deploy (never vendored, pinned, cache-busted or styled). The site
  renders no LSJ entry locally now; `app/src/lib/html.ts` re-exports the sanitizer alone, and the
  forms-block code in `shared/lib/html.ts` has no consumer on this site.
  Build 5,573 pages in 15 s (the shard rendering was the rest). Link integrity **0 broken** (5,574 /
  440,180 / 316,088). Security tests 2. PR checks app/shared/pipeline green. Reviewed cross-family:
  Grok 4.6, SHIP, no findings (scripts byte-identical to homer's port; built page has one module
  script, generic stripped, no `lsj-forms`; no CSP; the service worker passes cross-origin GETs).
  Deploy diff: 5,473 files, all `lemma/*/index.html` (every lemma with an LSJ key; the one without
  is untouched), 0 A / 0 D, no bundle change. Destination guarded (remote `plato-reader`, branch
  `gh-pages`, fresh `--depth 1` clone). Live-verified ≈90 s after push: `/` `/search/`
  `/lemma/aatos/` `/lemma/logos/` 200; both lemma pages carry the mount and the lookup URL and no
  `lsj-forms`.
- **2026-09-01 (26th deploy): the LSJ forms block reads as forms, and grammata serves the entry**
  — app-only build (Node 22.23.1), from main `33a873269` (PRs #33, #34, #35, #36, #37);
  gh-pages `a9e96758` → `c130b9826`.
  Reported from a screenshot of λέγεται: the inflected-forms block at the head of an LSJ entry
  did not read as forms. **Four separate defects turned out to live in one code path**
  (`buildFormsBlock`, `shared/lib/html.ts`), each only visible once the previous one was gone —
  the `.lsj-cit::before` forced newline landing between a label and its form, stranding
  "fut."/"aor."/"Ep." at line ends (**~1,800 entries**, #33); a headword's **quantity mark** read
  as the first form, so the table opened on the lemma itself and ἀπατάω put "[ᾰπ]" where
  "impf. ἠπάτων" belonged (**61**, #34); the **headword standing as its own first label**, which a
  length threshold could never catch because "ἀγωνίζομαι, fut." is short (**921 → 51**, #35); and
  **cross-references** — LSJ's "ἕλη, ἡ, = εἵλη" says this word IS that word — tabulated as
  inflected forms (**30**, #36). Across all 12,097 entries: **0 senses lost, 0 characters lost,
  0 unbalanced tags.** Two traps are recorded in the code because both cost a sister repo a round:
  never cut the block at `(` (a parenthesis there opens an etymology and eats ἀδελφός's bracket),
  and never use a length test for a quantity mark (ὕβρις marks quantity in forty characters,
  ἦν is a genuine form in two). These now surface on the **lemma pages**, which is where
  `renderLsjEntry` still runs.
  **#37 hands the popup's dictionary entry to grammata's deployed widget**, so one grammata deploy
  updates every reader site, and the entry is no longer rendered per repo. The widget is passed the
  **LSJ key, never the surface form**: εἰσὶ re-analyses to ἵημι, εἰμί and εἶμι, so a card reading
  εἰμί would open a different verb. Cards key on the **dictionary entry** rather than the Morpheus
  lemma, so no card names two entries and none opens nothing — for λέγω that collapses four cards,
  three of them identical, down to two. The entry opens under the card **tapped**, so a reader who
  wanted only the parse fetches nothing. Attic is the unmarked default and never printed (ruling
  2026-08-30); the cut is on Attic's *presence*, so "(attic)" alone stays silent and "(epic ionic)"
  does not. New `data/lsj-heads.json` (**12,097 entries, 362 homograph letters**) replaces a
  multi-megabyte letter-shard fetch per lookup — ε alone is 6.7 MB — with one small manifest whose
  builder **refuses to write when a key has no shard entry** rather than printing the gap and
  exiting 0.
  **Verified in a real browser against the built `dist`, never the dev server** — a component
  `<style>` block ships nowhere, which is how `.lemma-link` went unstyled in production while every
  local check passed. On the live site: εἰσὶν opens εἰμί (sum), **no LSJ shard requested**, the
  widget renders `rgb(233,228,221)` on `rgb(16,20,21)` under the dark theme, and a phone in
  landscape keeps full-size type with nothing truncated. Caught and fixed there: the card printed
  **"λέγω(B)"** — Svelte trims whitespace at the start of an element's content, so the space in the
  markup had compiled away; no test and no entry-HTML audit could see it, because the defect was in
  the card face rather than the entry.
  **Known and deliberately not chased:** 51 entries still open their first label with the headword
  (45 where a parenthesis sits where the label belongs, 5 with no comma to cut at, and μεταστρέφω,
  where the last-comma heuristic picks a comma mid-form); κάτειμι's quantity mark still opens its
  table and is correct as-is, since `[κάτε]ιτι` is an epigraphic restoration inside a real form.
  Separately measured this round: where two LSJ keys print the same headword with no homograph
  letter, the reader gets **cards identical in head, gloss and parses** and cannot tell which to
  tap — 1,150 token keys (0.94%), worst ὅς at 689. **Pre-existing and reduced by this deploy**
  (lemma-keying gave 1,344), so it is logged, not fixed here.
  Tests shared 365 / app 2. Gates: 5,574 pages · 440,180 links / 320,197 anchors / 0 broken ·
  33 `@shared` imports / 0 broken. Deploy diff 5,580 files: seven bundles rehashed 1:1, the
  stylesheet href on every page, one new data file, and **no data churn**.

- **2026-08-21 (25th deploy): the Stephanus numbers come back to the single-column printouts**
  — app-only CSS, built from main `018058b01` (PR #31); gh-pages `43b694bf` → `a9e96758`.
  Reported from a printed English-only view: the pages carried no citation anywhere on them.
  The section tokens are margin furniture positioned OUTSIDE their column box — `.sect-num`
  right-anchored past the prose edge, `.eng-tick` and the Greek-only `.sect-tick` at
  `left:-2.6rem` — and on screen they hang in the slack of the centred column (`max-width:42rem`
  + `margin:0 auto`). The print sheet reclaims exactly that slack
  (`.view-english .english-col { max-width:none; margin:0 }`), so every token fell off the
  printable page and was silently clipped. Nothing failed; the numbers were simply not there,
  and **Greek-only lost its ticks the same way**. The fix pads the flow in print rather than
  moving the markers, so each token keeps the line its section actually opens on, mid-paragraph
  starts included. Width measured, not guessed: `.eng-tick`'s overhang is a fixed 2.6rem while
  `.sect-num`'s is em-relative and tracks the Text-size slider (2.0rem at the 75% stop, 3.36rem
  at 140%), so `--sect-gutter` takes the max of the two, with slack over the measurement because
  `.sect-num` is set in `var(--font-ui)` — system-ui, a different face and different digit widths
  on every platform. **Compare mode** is the same view with a second column whose tokens hang into
  the grid gap, too narrow for a 4-char token (they printed over the left column's last words); it
  reuses the same width so the two cannot drift. Tokens pinned to the print ink `#7a7264` as
  `.line-num` / `.bk-num` already are — `--text-light` is a pale grey under the dark theme and
  would wash out on white stock — and the hover wash and highlight ring, which survive a click
  until the next mouseleave, are reset: screen affordances, not paper. Scoped to `.stephanus`
  throughout, since a Bekker work's English gutter sits inside `.overlay-prose`'s own padding and
  already printed correctly. Verified by rendering fixture pages through Chromium's own print path
  and measuring the placed glyphs in the PDFs and as DOM rects under print emulation: **0 of 14
  tokens on the page before, all of them after** — inside the page margin, clear of the text, on
  the baseline of the line they mark — at all three Text-size stops, in English-only, Greek-only
  and compare; Both view unchanged. Layout cannot be measured under happy-dom, so
  `print-stephanus.test.ts` asserts the rules' scope and the invariant that the gutter is never
  narrower than the overhang it holds (the approach `greek-reflow.test.ts` already uses).
  Tests shared 347 / app 2 · svelte-check 0. Gates: 5,574 pages · 440,180 links / 320,197 anchors /
  0 broken. Deploy diff 5,574 files, one bundle rehash
  (`global.B_ISRMoN.css` → `global.Cya-34aH.css`) and one changed line per page — the stylesheet
  href — so 5,574 insertions against 5,574 deletions, with no data churn.

- **2026-08-19 (24th deploy): the LSJ sense hierarchy, and one quotation per line**
  — app-only build (Node 22), from main `66ce8f561` (PR #30); gh-pages `a4a4db9f8` → `43b694bf`.
  Ported from aristotle-reader, which shipped the same work earlier the same night.
  LSJ divides a word's senses A → I → 1 → a, and that division is the argument of the entry.
  The sanitizer dropped every sense wrapper, so the stylesheet's `.lsj-sense` rules matched
  nothing: **7,609 entries** read as one wall of prose. Restoring the wrappers is not enough on
  its own — depth is stored absolutely and an entry need not start at level 1, so **348 entries**
  had their real sections drawn as sub-senses, and **1,610** more sat a step too deep because
  they skip a rank outright. `renderLsjEntry` (now `shared/lib/html.ts`, re-exported by
  `app/src/lib/html.ts` **by relative path** — the `@shared` alias is configured for the Astro
  build only and breaks under vitest and plain Node) stamps `data-depth`, the ranks THAT entry
  uses compressed onto 1..n, and the stylesheet indents and grades off that. `data-level` stays
  in the markup, so anything keyed on it keeps working. Quotations take one line each, the break
  inserted BEFORE the citation so LSJ's own semicolon stays at the end of the line it closes —
  a rendered break, never punctuation. A contents list is published for **1,444 entries**, only
  where it is a real division (two numbered sections under one parent, covering the entry, no
  repeated numbers). **The word popup was injecting shard HTML RAW, with no sanitizer at all**;
  it goes through the shared renderer now, so this is a security tightening as well.
  Accessibility: sense numbers inherit the entry size (never shrunk), the deepest numbers clear
  4.5:1 on both grounds in both themes, and on a phone in landscape the contents list is capped
  and scrolls inside itself rather than filling the screen.
  Tests shared 339 / app 2. Deploy diff 5,577 files, one bundle rehash, **0 dangling references**
  (checked against a positive control — a bare `grep --include` under zsh fails to glob and
  reports a clean 0 without ever running). Reviewed by Sol across all three sibling ports: LSJ
  logic byte-identical to aristotle's by SHA-256, real-data probes zero on every failure mode.
  Its one real finding — the homonym separator (`.lsj-entry + .lsj-entry`) dropped because the
  stylesheet block was extracted one rule too low, which would let two headwords run together —
  was fixed before the deploy.
- **2026-08-18 (23rd deploy): narrated works cut on Burnet's own paragraphs; the Greek stops printing one OCT line per display line**
  — full corpus rebuild, built from main `046086aa0` (PRs #27/#28/#29); gh-pages `425bed572` → `a4a4db9f8`.
  Three defects, reported from Republic V. **(1)** Both view rendered one OCT source line per display
  line. An OCT line runs ~57 characters and the Greek column holds fewer, so half of them wrapped to a
  one-word orphan — 944 of Republic V's 1,413 lines at a 746px window, 2,357 display lines to set 1,413
  lines of text — and the English column sat under ~19,000px of blank slack waiting for the Greek. The
  reflow that fixes it had shipped in the 5th deploy scoped to `@media (max-width: 680px)`, so only
  phones ever got it; promoted to the base sheet, screen-only, and scoped to `.stephanus` so the shared
  sheet can't carry it into a line-cited or verse repo (in a verse scheme the line IS the citation, and
  `hasUserFacingLines` reports false there for the opposite reason — do not scope by that flag).
  Republic V document height 66,191 → 45,308px at 820px wide. **(2)** `build_para_flow` anchored each
  narrated row's Greek on a whole Stephanus section, because the TLG carries no paragraphing; when
  Shorey's paragraph began mid-section the anchor rounded to a section edge, so at 450a the row's Greek
  still had 470 characters of the previous paragraph to run after its English had finished. Now cut on
  **Burnet's own paragraph marks**, imported as POSITIONS ONLY from a vendored Perseus Greek TEI
  (`sources/perseus-grc`, CC BY-SA 4.0, same pinned commit as the English — the displayed Greek is
  still the TLG spine, this is not an edition swap): 4,858 of 4,863 marks located (99.9%), unplaceable
  ones dropped rather than guessed, those rows keeping a proportional estimate. Measured on
  correspondence rather than balance — rows opening a speech on both sides at once went 167 → 202 of
  747 corpus-wide. **(3)** Twenty lines printed a word twice where an OCT siglum sits inside it
  (`ἔπει<τα>`): the token surface is the bare word, `indexOf` missed, and the fallback printed a
  phantom. Fixed, plus a bug found by audit in that fix (a bracket closing mid-word left the counter
  positive and swallowed the next phrase-level closer), plus leftmost token binding — 0 of 71,699 lines
  render differently under the old and new matcher. Same round fixed aristotle-reader (23 lines, PRs
  #84/#86), and guarded homer-reader and classical-philosophy-reader, which have the code but no
  triggering data. Gates: preflight ok · shared LSJ keys resolve · 5,573 pages · 440,180 links and
  316,088 anchors checked, 0 broken.
- **2026-08-14 (22nd deploy): the phone-landscape reader, pared down — and the Stephanus jump given a route again**
  — app-only CSS, built from main `0a8f07e03` (PR #26); gh-pages `270066b55` → `425bed57`.
  The short-landscape block (`orientation: landscape` + `max-height: 500px`) already collapsed the
  header labels and dropped the nav row. Two things were left undone, one of them a dead end for
  the reader. **The nav row it drops is where the Stephanus jump lives**, and the block's own
  comment claimed the Contents menu carried it — untrue: `@media (min-width: 681px)` hides the
  drawer's jump / Search / Lexicon band *and* its Help row on the grounds that the header carries
  them, so on any phone in landscape wider than 680px (every one but an SE) the jump was reachable
  from nowhere in the reader. **This shipped that way in the 21st deploy and earlier.** Re-shown
  here, which is what makes the existing comment honest. The specificity is load-bearing: the
  landscape block sits ~350 lines ABOVE the 681px rule, so at equal specificity that rule wins on
  source order and the re-show silently does nothing — it did exactly that when first written bare;
  the `.toc-sidebar` prefixes are what make it land. Second, `.reader-controls` (sticky citation +
  translation picker + view toggle + print) was still shown, 42px of a 430px screen; dropped, with
  its controls re-homed in the ⚙ Settings sidebar exactly as a portrait phone does. Also: ⌘K hint
  dropped, "Home ›" dropped, work switcher capped so a long title ellipsizes instead of shoving the
  icons off, the ? hidden with the drawer's Help row re-shown in its place, the drawer's repeated
  work title and explanatory sublines dropped (buying the outline ~52px), 40px touch targets held.
  **Chrome 98px → 55px; first line of Greek y=160 → y=80.** Type size deliberately untouched — the
  portrait block cuts it for a 375px column, landscape has 932px of width and no such squeeze, and
  the reader this was built for is vision impaired.
  Ported from aristotle-reader (its 2026-08-13 deploy), which had the same two gaps; the same port
  went to classical-philosophy-reader, which is not deployed anywhere yet.
  Gates: 5,574 pages · 440,180 links · 316,088 anchors · **0 broken**; shared vitest **291 passed**.
  Deploy diff: 5,574 files — one CSS rehash (`global.DJsXZVeF → BDCbNBqF`) propagated to every
  page's `<link>`, **0 data files changed**, 0 dangling references to the removed hash.
  Verified at 932×430 and 667×375 (SE landscape, where the portrait block co-applies — one row, no
  horizontal overflow), 430×932 portrait and 1280×800 desktop; desktop and portrait measure
  identical to before.
- **2026-08-05 (21st deploy): English-view Stephanus margin tokens can no longer overlap the prose**
  — app-only CSS fix, built from main `b840ab515` (PR #25); gh-pages `6caeeebaf` → `270066b55`.
  John's phone screenshot (Laches, English-only, enlarged text) showed "178a"/"178b" painted over
  the opening words. `.sect-num` sat in a fixed-width box while its font is em-relative (tracks the
  Text-size slider): content wider than the box overflows RIGHTWARD into the prose (text-align
  can't right-align content wider than its box). Second route to the same overlap: text-indent
  inherits, so inside a `.turn-cont` (1.1em) the tick's own line box carried ~19px of phantom
  indent. Fixes: token right-anchored just outside the prose edge with auto width (grows leftward
  into the margin), `text-indent: 0`, and the phone's English-view gutter now scales with
  `--fs-english` so grown tokens fit instead of clipping at the viewport edge (Both view keeps the
  fixed gutter — its ticks are rem-sized). Verified headless at 390px/1280px × default/1.45 text:
  115/115 Laches tokens, 0 prose overlaps, 0 viewport clips; Both-view letter/hover suite 16/16;
  5,573 pages · 440,180 links / 0 broken.
- **2026-08-05 (20th deploy): section-letter alignment cues + Plato's own Stripe donate link** —
  app-only (data untouched; `app/public/data` symlink unchanged), built from main `9831ac956`
  (PR #24, which also carried the ross→secondary slot rename); gh-pages `6bee760cf` → `6caeeebaf`.
  Visitor feedback round: (1) the Greek/English correspondence was hard to spot at section
  boundaries — Both view now sets a small raised section letter (the "d" of 178d) in the English
  prose at each measured `es` offset, in the gutter ticks' own voice so it reads as a citation
  cue, not a footnote (John's ruling: raised letter over §/‖/·, "classy and not obnoxious");
  hovering or tapping either the gutter token or the letter highlights both start points (faint
  wash on the section's opening Greek line, accent ring on the letter — point cues only, a
  whole-section wash draft was rejected as shouting). Primary translation only; overlay (Jowett)
  columns and English-/Greek-only views unchanged; letters aria-hidden and excluded from copy.
  (2) The donate button opened the ARISTOTLE checkout — `support.ts` still carried the Stripe
  Payment Link copied at bootstrap; it now holds the Plato reader's own link (John created the
  Payment Link and uploaded a 512×512 Cardo-Π + wordmark icon to Stripe branding). Help modal
  gained a "Pair the Greek and English" entry. Gates: 5,573 pages · 440,180 links / 316,088
  anchors / 0 broken · 290 shared vitest · 16 headless functional checks (Laches 115/115 letters
  at data offsets, two-way hover; Republic/Apology para flows 1:1 letters:ticks; compare column
  clean; all four support surfaces on the new link, old link absent from dist).
- **2026-07-29 (19th deploy): Stephanus citations anchored to the line they label** — data + app
  (all 56 `book-*.json` gained `es` offsets; the CSS/JS bundle rehashed, so all 5,474 lemma pages
  changed too). John reported an illegible smudge where `182b` should be in Laches (Jowett,
  English-only). It was five citations painted on top of each other: the reader drew one gutter
  tick per Stephanus section a turn spanned, but every tick was absolutely positioned at the row's
  top-left coordinate. Long speeches stacked them — Laches 181e–182d printed 5, Timaeus' monologue
  304, Phaedo 145 — affecting 1,173 rows corpus-wide and 67.9% of narrated paragraph rows. Greek
  and Both views were never affected (their ticks hang off individual Greek lines). Fix (PR #22):
  `turns.py` records where each section begins inside a turn's English (`es: [{o, c}]`, omitted
  when empty for back-compat), and the reader feeds those into `flowParts`/`attachTicks` — the
  offset-anchored gutter machinery the Bekker numbers already use, with `n` widened to
  `number | string`. Each section is now cited ONCE, at its transition, as a printed edition does,
  rather than repeated on every row inside it. Overlay translations (Jowett) are aligned
  turn-by-turn only, so no measured offset exists: new `shared/lib/sect-ticks.ts` projects each
  offset proportionally and snaps it to a sentence boundary (word-boundary fallback past 25% of
  average section length), marked `real: false` and rendered through the pre-existing
  `.approx` italic/faded style. Anchors untouched — the English tick was already decorative
  (`aria-hidden`, no id) and the Greek `.sect-tick` keeps sole ownership of `col-{token}`, so deep
  links, scroll-spy, outline nav and resume are unaffected. Three bugs found by measuring rather
  than reasoning, all of which presented as silently MISSING citations: a section start inside a
  slice's stripped leading whitespace got a negative offset and vanished (now clamps to 0);
  `speakers.ts` has two row-merge paths and only one carried `es`, dropping 27 of Laches' 115
  ticks including 182a–d, which live on a folded `sub`; and the overlay path referenced only
  `row.english`, so a row whose text is entirely folded projected nothing. Corpus result: 8,552
  English sections, 8,552 ticked, 0 missing, 0 double-ticked, offsets strictly increasing in every
  holder; max ticks on one holder 9 (was 304). Browser-measured placement (happy-dom has no
  layout): Laches Loeb 115/115 and Jowett 115/115 with 0 stacked and 0 inversions, Both view 0
  inline with 115 `col-` anchors intact, mobile 375px nothing clipped; Timaeus 364 ticks 0 stacked
  246px min gap; Republic III para-flow 156 ticks 0 stacked 476px. Built from main `79e0e7112` via
  `scripts/build-public.mjs`. gh-pages `3cdcf299f` → `6bee760cf`. Gates: preflight ok · shared LSJ
  keys all resolve · 5,573 pages · 440,180 links / 316,088 anchors / 0 broken · 290 vitest · 163
  pytest · `lemmata/_index.json` **byte-identical** to the 18th deploy (5,473 slugs, 0 added, 0
  removed — the gloss-neutrality invariant). Also documented two silent build gotchas this rebuild
  exposed: `plato_pipeline all` is stages 1–7 per work, so it never runs the corpus-wide `stage8`
  (leaving `/phrases` with no data) and it DESTROYS the `alt` overlay payload `align_turns.py`
  injects post-stage7 (blanking compare mode for all 11 Jowett works). Reviewed but not
  eyeballed pre-merge: John merged on the gate evidence; label density in English-only view is
  now materially sparser than before, which is the intended print convention but a change he may
  want to revisit.
- **2026-07-29 (18th deploy): word-popup rework — word-to-word jumps, click-not-press close,
  non-modal panel** — app only (corpus data byte-identical to the 17th deploy; only the CSS/JS
  bundle hashes changed). A user reading Gorgias reported that with the dictionary panel open,
  clicking another Greek word closed the panel instead of switching, and closing snapped the page.
  Root causes: a transparent full-page `.popup-backdrop` swallowed every click; `focus()` on close
  scrolled the old word into view against the reader's scroll pin; and the lookup ran once at
  mount, so in-place switches would have shown stale data. Fix (PR #19): backdrop removed, close
  on window click outside the panel (a click on a `.tok` swaps the analysis in place), lookup
  reactive on `token.k` with a request-id guard, `focus({ preventScroll: true })` on mount and
  destroy. Follow-up (PR #20, from a GPT-5.6-Sol adversarial review of the
  classical-philosophy-reader port + a fresh Codex xhigh review here): close on completed click
  not pointerdown (touch pans / selection drags / right-clicks don't dismiss), `aria-modal` and
  the Tab trap dropped (panel is genuinely non-modal), and overlay arbitration (clicks in the
  command palette / footnote popup / settings / help / Bekker note / copy-cite button no longer
  close the word panel behind them). Known-accepted: A→B swaps restore focus to the pre-open
  element on close. Same defect existed in aristotle-reader, homer-reader, and
  classical-philosophy-reader (identical WordPopup) — ported in their own sessions. Built from
  main `d58d84c10` via `scripts/build-public.mjs`. gh-pages `d7a50ca11` → `3cdcf299f`. Gates:
  preflight ok · shared LSJ keys all resolve · 5,573 pages · 440,180 links / 316,088 anchors /
  0 broken · 269 vitest (incl. new word-popup regression suite) · headless functional gate
  (swap-in-place, pan-stays-open, click-closes, scroll delta 0).
- **2026-07-28 (17th deploy): advanced search — phrase index, grammar filter, Phrases page** —
  data + app. Ported the Aristotle reader's advanced-search machinery (phrase inversion index,
  grammar-column filtering, corpus-wide `/phrases` browser) and added an `/advanced` search panel
  plus nav links; new per-work `search/grammar-col.bin` + `search/grammar-dict.json` +
  `search/offsets.json` and corpus-wide `data/ngrams/*` phrase/n-gram indexes. Speaker-column
  scoping for search/n-grams landed alongside it (31/36 works have speaker data; picker degrades
  gracefully elsewhere). PR #18, Codex-reviewed (xhigh reasoning) across three rounds — grammar-
  filter correctness, phrase-index divergence, and a speaker-integrity floor-assertion fix — plus
  a pipeline turn-count fix (13,941→13,955 turns). Built from main `d0fef4a73` via
  `scripts/build-public.mjs`. gh-pages `f6998cd81` → `d7a50ca11`. Gates: preflight ok · shared LSJ
  62,787/62,787 keys resolve (12,097 entries / 24 shards) · 5,573 pages · 440,180 links / 316,088
  anchors / 0 broken · 305 vitest (pre-deploy, PR review) · 36/36 pipeline gates. Live-verified
  (`/phrases/`, `/advanced/`, home all 200).
- **2026-07-26 (16th deploy): word-popup glosses no longer truncated** — data only (every work's
  `analyses.json` + all lemma pages; no app source changed, so no bundle rehash). A user reported the
  popup gloss reading as broken English: πολιτικῶν showed *of, for*, ἐπιμεληθῆναι showed *take*. Cause
  was upstream, not our parser — the gloss is field 3 of Diogenes' `greek-analyses.txt`, and Perseus'
  short-def generator kept only the FIRST italic run of LSJ sense A (`<i>of, for</i>, or <i>relating to
  citizens</i>`). Since we already ship the full `grc.lsj.xml`, stage5 `derive_short_def` rejoins the
  leading italic run (connective tails only, stopping at the first `foreign`/`bibl`/`cit`/`gramGrp`) and
  emits `build/stage5/short_defs.json`; stage7 `merge_short_def` swaps it in only when the shipped gloss
  is a word-boundary PREFIX of the derived def, so a complete gloss is never touched and none is ever
  blanked. Two guards from an adversarial pass over all 116,470 LSJ entries: reject a def ending on a
  bare article (LSJ's "of or belonging to a ⟨untagged Greek noun⟩" — 21 keys), and reject rather than
  SLICE a def over 100 chars (single continuous clauses; slicing would re-create the truncation). One
  trap the rebuild exposed and `resolve_parses` fixes: the rewrite must run AFTER `filter_parses`, which
  spots a spurious LSJ-less reading by its gloss duplicating a resolved sibling's — merging first
  retained 257 junk readings, some becoming a token's primary analysis and shifting 3 lemma slugs +
  2 bogus lexicon pages. Effect: 1,361 distinct (lemma, gloss) pairs repaired (10.5%), 23,997 of
  233,381 analysis rows — ποιέω *make* → *make and do* (1,149 rows), δίκαιος → *observant of custom or
  rule*, ἐκεῖνος → *the person there, that person or thing*, σοφός → *skilled in any handicraft or art,
  clever*. Tests: 136 pytest + 202 shared vitest (`svelte-check` couldn't run — its npx cache lacks the
  `typescript` peer; no frontend file touched). Built from main `4684b0d49` (PR #17) via
  `scripts/build-public.mjs` (Node 22.23.1, `pipeline/.venv`). gh-pages `937da3f10` → `f6998cd81`
  (1,380 files). Gates: preflight ok · 5,571 pages · 429,118 links / 316,079 anchors / 0 broken — link
  and anchor counts identical to the 15th deploy, and the built lemma slug set byte-identical to live
  (5,472), i.e. only gloss text moved. Live-verified: Euthyphro `politikw=n` = "of, for, or relating to
  citizens", `e)pimelhqh=nai` = "take care of, have charge or management of", Republic ποιέω = "make and
  do", and `/lemma/politikos/` `<title>` carries the full definition. Still upstream-broken and out of
  scope: ~27% of lemmata ship no gloss at all (mostly proper names), plus ~50 Morpheus glosses that
  themselves end on a bare article ("to be a", "member of the"). Same passthrough exists in
  aristotle-reader, homer-reader, classical-philosophy-reader — port tracked separately.
- **2026-07-13 (15th deploy): lexicon shows Greek for proper-noun lemmata (was raw Beta Code)** —
  build-script + data (205 lemma pages + the word-popup manifest rebuilt; no app-bundle rehash — no app
  source changed). A user spotted `*plataio/s` in the lexicon list. `build-lemmata.mjs` set the headword
  as `lsjHead(key) ?? lemmaBeta`, so lemmata with no LSJ dictionary entry — proper nouns (Πλαταιός,
  Πρωταγόρας, Κρίτων, Σιμμίας, Θουκυδίδης, Θεμιστοκλῆς, Ξέρξης, Ζήνων, …) plus a few rare words, 205 in
  all — fell back to raw Beta Code instead of being converted. The reader's WordPopup already converts
  this same fallback via `betaToGreek`; `build-lemmata` now uses the SAME canonical converter (imported
  from `shared/lib/betacode.ts` under `node --experimental-strip-types`, so there's one source of truth,
  not a duplicated table). Added a betacode test for the capital proper-noun / word-final-sigma case
  (`*plataio/s` → Πλαταιός). Built from main `c1d764416` via `scripts/build-public.mjs` (Node 22.23.1,
  `pipeline/.venv`). gh-pages `0ec6ec55f` → `937da3f10`. Gates: preflight ok · 5,571 pages · 429,118
  links / 316,079 anchors / 0 broken. Live-verified: `data/lemmata.json` `*plataio/s` head = Πλαταιός;
  0 raw-Beta-Code heads remain (was 205).
- **2026-07-13 (14th deploy): adversarial review round — 15 fixes + new Cardo Π app icon** —
  data + app (search-index format change → every work's `meta.json` rebuilt; Laws turn-flow change;
  CSS/JS bundles rehashed → all 5,571 pages). Codex (gpt-5.6-sol) whole-site adversarial review; every
  finding fixed and live-verified. Corpus: Laws V/X/XI/XII prepend the unlabeled opening speech to the
  first Greek turn (the Greek opening pairs with its OWN translation, not the continuation — `turns.py`;
  the test that locked in the bug was replaced + paragraph-shift regressions added); Theaetetus compare
  maps Jowett `EUCLID`→`Eucleides` so the 11 frame turns align (`align.json`), and `align_turns` now
  WARNS on recurring dropped speaker labels; search stores the FULL English chunk in `meta.json` (was
  `[:500]`) so exact-phrase search + English occurrence counts no longer miss text past the cut
  (`stage6_search.py`; client counts/render one instance per occurrence — `search.ts`, `Search.svelte`).
  A11y/UX: Greek tokens keyboard-accessible (roving tabindex + Enter/Space); word sidebar drops to a
  bottom sheet in compare mode ≤1100px so the three columns keep full width (was crushed to ~35–85px);
  TOC + Settings drawers get `inert`-when-closed + focus trap + focus restore; `--text-light` darkened to
  meet WCAG AA (4.5:1) in both themes; `prefers-reduced-motion` gates the Svelte fly/fade transitions;
  compare can't select the same translation on both sides; missing compare cells carry a screen-reader
  label; the `SearchAction` `?q=` JSON-LD is now honored by the UI; SW cache `v1`→`v2`; rejected
  columns/analyses promises are evicted (`data.ts`). App icon (finding 15): real maskable PWA icons —
  capital **Π in Cardo**, the site's own Greek reading face, on the teal field — replacing the geometric
  "Stonehenge" placeholder (`icon-192/512-maskable.png`, `apple-touch-icon.png`, `favicon.svg/png`).
  Tests: 118 pytest + 201 shared vitest pass; svelte-check clean. Built from main `ef6d543a0` via
  `scripts/build-public.mjs` (Node 22.23.1, `pipeline/.venv`). gh-pages `8202c4d7a` → `0ec6ec55f`. Gates:
  preflight ok · 5,571 pages · 429,118 links / 316,079 anchors / 0 broken. Live-verified: Laws V 726a
  pairs with "Let everyone who has just heard…" (leadE gone); Theaetetus 11/11 Eucleides frame turns
  carry Jowett text; Clitophon 406a search head full (960 chars, "shall avail" at 832); Cardo Π maskable
  icon HTTP 200.
- **2026-07-13 (13th deploy): word sidebar uses the page margin, not the text's width** —
  app-only (0 data change; only the global CSS bundle rehashed → all 5,570 pages reference it). A user
  reported that clicking a Greek word (which opens the LSJ/lexicon sidebar) shrank the reading text into
  very tight columns. The panel is already a `position:fixed` overlay; the shrink came solely from
  `.reader-body.word-open { padding-right: … }`, applied INSIDE the centred `max-width:1080px` measure,
  so it inset the columns unconditionally — even on wide screens where the panel already sat over empty
  margin. Fix (`global.css`): above ~1800px no rule at all (text stays put, panel overlays the right
  margin); 681–1800px reserve the panel's strip as a **right margin** so `margin-left:auto` keeps the
  widest measure that still clears the panel, sliding text left and narrowing only when the viewport
  can't hold both; ≤680px unchanged (bottom sheet, rule gated `min-width:681`). Because the reserve is on
  `.reader-body` — the shared box that caps every column layout — it applies uniformly to Greek-only,
  Both (2-col), and 3-column translation compare (the rightmost compare column clears the panel too);
  the panel only opens from a Greek token, so English-only views never raise it. Built from main
  `cfd7020ee` (PR #16) via `scripts/build-public.mjs` (Node 22.23.1, `pipeline/.venv`). gh-pages
  `88517454f` → `8202c4d7a`. Gates: preflight ok · 62,786 LSJ keys resolve · 5,571 pages · 429,118
  links / 316,079 anchors / 0 broken. Live-verified across widths (1400/1600/1920) in Both and 3-col
  compare: no shrink ≥1800px, panel never covers text, no horizontal overflow. **A matching fix should
  be ported to aristotle-reader — see `docs/word-sidebar-margin-fix-handoff.md`.**
- **2026-07-13 (12th deploy): search-results CSV keeps its links clickable** —
  app-only (0 data change; only the Search island bundle rehashed → `search/index.html` + the bundle,
  2 files). A user reported the export CSV "splits the links across the columns" in iPad Excel. The CSV
  is RFC-4180 valid — the comma-laden English snippet is double-quoted — but iPad Excel / Numbers don't
  reliably honour quoted fields, so each snippet's internal commas split the row, and since every
  snippet has a different comma count the URL landed in a *different* column per row (Greek-only exports
  were unaffected: KWIC tokens carry no commas). Fix (`Search.svelte exportCsv`): emit the **URL before
  the Snippet**, Snippet last — URLs never contain a comma, so under any parser the link sits in one
  fixed clean column and stays clickable; only the trailing snippet can spill (harmless). New order:
  `Work, Book, Chapter, Citation, Language, URL, Snippet`. Built from main `4b5b4e922` (PR #15) via
  `scripts/build-public.mjs` (Node 22.23.1, `pipeline/.venv`). gh-pages `951d05b95` → `88517454f`.
  Gates: preflight ok · 62,786 LSJ keys resolve · 5,571 pages · 429,118 links / 316,079 anchors / 0
  broken. Live-verified (URL in a fixed column, full link intact, under a quote-ignoring parse).
- **2026-07-13 (11th deploy): 10 more Jowett dialogues in turn-by-turn compare** —
  Crito, Gorgias, Meno, Laches, Ion, Cratylus, Phaedrus, Sophist, Philebus, Theaetetus added as a
  turn-aligned Jowett second voice via `align_turns.py` (93.9–99.5% row coverage; per-work reports in
  `data/<work>/align-jowett.json`). Meno needs `speaker_map` BOY→Meno's Boy. Deferred to a future
  paragraph-level (embedding) aligner: narrated/monologue works (Phaedo, Symposium, Protagoras,
  Euthydemus, Lysis, Charmides, Timaeus, Critias, Apology), turn-granularity mismatches (Statesman,
  Laws), and Parmenides (no reference speaker attribution). Data delta (10× `book-01.json` +
  `align-jowett.json`) plus the `works.ts` registry adds, which rehash the reader island bundle — so
  every work landing+reader page changed; the lemma/citation pages (which don't embed the reader) did
  not. Built from main `7ef7b8195` via `scripts/build-public.mjs` (Node 22.23.1, `pipeline/.venv`).
  gh-pages `48960e9a1` → `951d05b95`. Gates: preflight ok · 62,786 LSJ keys resolve · 5,571 pages ·
  429,118 links / 316,079 anchors / 0 broken.
- **2026-07-13 (10th deploy): search results render for Stephanus works + darker/thicker English column** —
  app/shared + one committed data delta. Two X-feedback fixes plus the first shipping of the Jowett
  Euthyphro compare. (1) **Search rendered zero results** despite showing a hit/page count ("19 pages,
  none load"): Plato ships an empty `chapters.json` (it's cited by Stephanus page+section, outline in
  `sections.json`), but `Search.svelte`'s group builder — inherited from Aristotle — only read
  `chapters.json`, so every hit was dropped while the index-derived counts still displayed. `buildGroups`
  now dispatches on citation scheme: Stephanus works group hits by Stephanus page from `sections.json`
  (header "Stephanus 18 · 18a–18e"), Bekker/Busse keep `chapters.json`. Reproduced (369 instances / 0
  groups) and verified fixed live (29 groups / 7 books). (2) **English column read thin/light next to the
  Greek** — it was coloured `--text-mid` (muted grey) while Greek inherits full `--text`, and EB Garamond
  400 is lighter than Cardo 400; now full `--text` + weight 500 (500 added to the EB Garamond font
  requests in every page head). Data delta: **Jowett Euthyphro** turn-compare (`book-01.json` +
  `align-jowett.json`) — committed in `533486a57` after the 9th deploy, so this is its first deploy; no
  other work's data changed (the 10 in-progress Jowett translations were stashed for a clean
  origin/main build). Built from main `98b56d1c5` (PR #14) via `scripts/build-public.mjs` (Node
  22.23.1, `pipeline/.venv`). gh-pages `00d157330` → `48960e9a1`. Gates: preflight ok · shared LSJ keys
  all resolve · 5,571 pages · 429,098 links / 316,079 anchors / 0 broken. Live-verified (search renders;
  English weight 500, colour parity with Greek).
- **2026-07-13 (9th deploy): mobile-landscape header cleanup + balanced portrait bar** —
  app/shared only (corpus data byte-identical to the 8th deploy; only the CSS bundle + the
  5,570 HTML pages that reference it changed, 0 data JSON). All the round's complaints traced to
  reading **in landscape on a phone**, where the viewport clears the 680px portrait breakpoint and
  inherited the full desktop header. Fix: detect a phone-shaped viewport by *height*, not width —
  `@media (orientation: landscape) and (max-height: 500px)` (a landscape phone is <~430px tall;
  tablets/desktop are ≥768px, and width can't tell them apart since a landscape phone is 740–930px
  wide). There the buttons go icon-only and the whole nav row (Stephanus jump · Books · Pages) is
  dropped — navigation lives in the Contents (☰) sidebar, which already carries the same jump +
  full outline. Portrait: restored the balanced two-row bar (a one-row experiment felt cramped) and
  added the **⌘K badge** to the Search button (Plato binds Cmd/Ctrl+K via the command palette but
  never surfaced it in the port; gives the left group weight to read as balanced — matches the
  Aristotle reader). Codex-review fixes: a short phone also ≤680px wide (iPhone SE landscape,
  667×375) matched both media queries and the portrait two-row split won on source order — added
  `.page-header`-descendant one-row overrides that win by specificity; and the ⌘K badge rewrites to
  "Ctrl K" off macOS. Desktop/tablets unchanged. Built from main `a843cc6d7` (PR #13, Codex-reviewed)
  via `scripts/build-public.mjs` (Node 22.23.1, `pipeline/.venv`). gh-pages `16344e167` → `00d157330`.
  Gates: preflight ok · shared LSJ keys all resolve · 5,570 pages · 429,096 links / 316,079 anchors /
  0 broken.
- **2026-07-12 (8th deploy): dramatis personae + turn-flow section-split merge + label/colour refinements** —
  app/shared only (corpus data byte-identical to 6th/7th). (1) **Dramatis personae** — each direct
  dialogue's landing page gets a "Speakers" cast list, every name in the same `--spk-*` hue the reader
  assigns it; shown for 24 dialogues, suppressed for the 12 framed/narrated/monologue works (their real
  cast lives in embedded narration — deferred editorial). Slot logic shared via `shared/lib/speaker-colors`
  (`assignSpeakerSlots` + whole-work `collectDisplayOrder` roster, passed into Reader by ReaderShell so a
  speaker's colour is stable across a multi-book work AND matches the cast — fixes a Codex-found Laws bk12
  divergence) (PR #11). (2) **Turn-flow section-split merge** (`speakers.ts buildFlowRows`): when one
  speaker's speech continues across a Stephanus section boundary, the Greek-bearing residual carrying a
  same-speaker folded `sub` (same printed display) now merges into that row — Greek appended, tick inline,
  sub folded as a continuation paragraph — so the Greek stays beside the English it translates (Meno 70c
  was ~8 lines off) instead of a new row with a repeated label. A differing display (rubric like "The
  Speech of Pausanias") or speaker keeps its own row; para flows untouched; no text dropped (verified all
  36 dialogue works). (3) **Redundant-label suppression** — pure unit-tested `labelSuppression()` drops a
  lead-in/sub label repeating the same display, keeps rubric headings, resets on em-dash turns (both edge
  cases were Codex findings). (4) **Speaker colours ON by default** (opt-out remembered). (5) **Mobile
  Stephanus tick centered** in Both view (was left-pinned <680px). Built from main `3d41f5d7` (PRs #11/#12,
  each Codex-reviewed — merge clean, 2 label bugs found+fixed) via `scripts/build-public.mjs` (Node
  22.23.1, `pipeline/.venv`; the deploy build was recycled mid-astro by the env after preflight+LSJ passed,
  so the astro build was re-run standalone against the validated `build/dist`). gh-pages `d7e0e147` →
  `16344e16`. Gates: preflight ok · shared LSJ keys all resolve · 5,570 pages · 429,096 links / 316,079
  anchors / 0 broken · 196 vitest · svelte-check 0.
- **2026-07-12 (7th deploy): reader features from aristotle-reader + speaker colours + companion link** —
  three merged PRs, app/shared only (corpus data byte-identical to the 6th deploy):
  (1) **Command Palette (⌘K)** — a global launcher (Stephanus page → jump, work name → open+resume,
  Greek → lemma, else → corpus search), ported from aristotle-reader and reusing Plato's own
  scheme-aware `citation.ts`; also added the `?g=`/`?e=` search handoff to Search.svelte (PR #8).
  (2) **PWA / offline** — `manifest.webmanifest` + cache-as-you-read `sw.js` + `offline.html`;
  service-worker cache namespaced under `plato-reader-` so it never wipes the sibling
  aristotle-reader's cache on the shared `github.io` origin (Codex-review fix; PR #8).
  (3) **Speaker-name colouring** — Settings ▸ Speakers ▸ "Color speaker names" (multi-speaker
  dialogues only, off by default): each speaker's NAME (English lead-in + Greek siglum, never the
  prose) gets one of eight complementary `--spk-*` hues, per-name-hashed with in-book collision
  avoidance; light + dark tuned, print neutral (PR #9). (4) **Companion link** to
  https://johnhboyer-sys.github.io/aristotle-reader/ in the home footer (PR #10). Built from main
  `5ae1ada3` via `scripts/build-public.mjs` (Node 22.23.1, `pipeline/.venv`). gh-pages
  `bebbdf41` → `d7e0e147`. Gates: preflight ok · shared LSJ keys all resolve · 5,570 pages ·
  429,096 links / 316,079 anchors / 0 broken · 175 vitest · svelte-check 0. Each PR Codex-reviewed
  (PR #8 SW findings fixed). Investigated the aristotle Endnote-sidebar port and dropped it as
  inert for Plato (no work enables footnotes; no footnote data emitted).
- **2026-07-12 (6th deploy): post-launch fix round 1** — English paragraphs restored corpus-wide
  (walker was flattening Perseus `<p>` + para-milestones; 36/36 works now carry markers);
  narrated works (Republic, Apology, Charmides, Letters, Lovers) render as paragraph-anchored
  prose flow (`turnFlow.kind:"para"`) with center-gutter ticks instead of per-section blocks;
  orphan-turn fix (empty-slice drop + column-grouped residual folding + section-anchored
  English-only groups) — blank-English rows 288/274/291/679 → 0 in Lysis/Protagoras/Euthydemus/
  Parmenides (incl. 37 phantom Ceph. rows) and 0 corpus-wide; Laws unlabeled book-openers
  paired via leadE-attach with `Ath.` labels borrowed from Bury's own display forms (8 books);
  first-baseline alignment unified (deleted .ross-prose line-height:1.75; Both-view shared
  strut; slider un-frozen); Stephanus gutter widened to 3.5rem via --seg-gap (ticks were
  centered — gutter was too narrow for 4-char tokens); collapsible one-row Pages nav
  (tablet header 211px → 149px; prompted by Timothy Kearns's tweet). Built from main
  `85c77e9e` (PRs #5/#6/#7, each Codex terra-reviewed); gh-pages `619f9dbe` → `bebbdf41`.
  Gates: preflight ok · 5,570 pages · 423,526 links / 316,079 anchors / 0 broken ·
  117 pytest / 165 vitest · turn stats byte-identical to pre-change snapshot except the
  4 intended works.
- **2026-07-11 (5th deploy): mobile Greek reflow + same-speaker residual merge** — phones keep parallel columns but Greek reflows as prose per turn (ticks re-anchored to the column, edge padding added); unpaired English continuations by the same speaker merge into their speech's row (1,888 absorbed corpus-wide). Built from 8e9c1be7.
- **2026-07-11 (4th deploy): mobile Both view back to PARALLEL columns** (John reversed the stacking — turn rows re-level at every speaker change; the within-turn gap on long speeches is accepted; Greek mobile reflow is the candidate refinement if it's ever wanted).
- **2026-07-11 (3rd deploy): home nav redesign** — "Start here" featured row (Apology, Republic, Symposium, Meno, Phaedo, Gorgias) + six thematic shelves replacing the tetralogies (John: too inside-baseball); period notes on work landing pages; built from main f25f3a8a, links 0 broken, live-verified.
- **2026-07-11 (2nd deploy): mobile turn-row stacking fix** — app-only rebuild, incremental gh-pages commit. Phones now stack each turn (Greek block → its English) instead of squeezed side-by-side columns.
- **Live at https://johnhboyer-sys.github.io/plato-reader/ since 2026-07-11** (initial publication).
- gh-pages branch, single deploy commit built from main `5f45f94` via `scripts/build-public.mjs` (Node 22.23.1, `pipeline/.venv` python — uv is absent on this machine).
- Contents: the full 36-work Thrasyllan canon, turn-flow reader (Tier 0 speaker alignment), Stephanus gutter ticks (center gutter in Both view), Aegean palette, lemma pages INCLUDED (183MB of the 510MB artifact; John approved shipping everything).
- Gates at deploy: preflight ok · shared LSJ 62,786/62,786 keys resolve (12,084 entries / 24 shards) · 5,570 pages · 423,520 links / 316,079 anchors / 0 broken · 86 pytest / 151 vitest / svelte-check 0.

## Deploy recipe (carried from aristotle-reader, adapted)
1. Deploy from **origin/main**, never local main.
2. `PATH="$HOME/.nvm/versions/node/v22.23.1/bin:$PATH" node scripts/build-public.mjs` — full gate; **never pipe it through tail** (masks the exit code — this bit us on the very first deploy attempt when a dangling preflight-fix commit had been dropped by a stacked-PR merge; always check `$?` directly).
   - **App-only change** (CSS/components, corpus untouched): skip the corpus rebuild and run
     `cd app && PUBLIC_SHOW_PRIVATE=0 npm run build` then `node scripts/check-links.mjs app/dist`.
     Set `PUBLIC_SHOW_PRIVATE=0` explicitly — `build-public.mjs` forces it so a public deploy can
     never carry the private translations, but a bare `npm run build` just inherits the shell, and
     `npm run dev` sets it to `1`. Stop the dev server first.
   - After the build, `node scripts/verify-rebuild.mjs --live-slugs https://plato.johnhboyer.com/data/lemmata/_index.json`
     — fails on a missing stage8 output, a wiped `alt` compare payload, a removed lemma slug, and
     (with `--baseline`) an unexpected row-count change. Skip `--live-slugs` for an app-only build.
3. Incremental commit on a gh-pages clone; **never re-init** the branch at this size.
   The clone is **disposable** — made at deploy time, deleted after (it costs ~730MB: a ~640MB
   working tree plus ~87MB of objects, and nothing between deploys reads it). So there is no
   standing clone to hunt for:
   ```sh
   git clone --depth 1 --branch gh-pages --single-branch \
     https://github.com/johnhboyer-sys/plato-reader.git ~/Developer/plato-reader-site
   rsync -a --delete --exclude .git app/dist/ ~/Developer/plato-reader-site/
   git -C ~/Developer/plato-reader-site add -A
   git -C ~/Developer/plato-reader-site commit -m "<what shipped> (Nth deploy)"
   git -C ~/Developer/plato-reader-site push origin gh-pages
   rm -rf ~/Developer/plato-reader-site
   ```
   `--depth 1` because 25 deploys of ~600MB snapshots is history no deploy needs; it still pushes
   normally, and a shallow clone is NOT a re-init — the branch and its history stay whole on the
   remote.
   - Guard the destination before rsyncing — `git -C <clone> remote get-url origin` must contain
     `plato-reader` and `branch --show-current` must print `gh-pages`. `~/Developer/homer-reader-site`
     is a DIFFERENT project's pages clone and matches a branch-only check.
   - Never paste a placeholder path. `rsync -a` CREATES its destination, so a literal
     `~/PATH/TO/gh-pages-clone` silently succeeded and copied 639MB into a directory named `PATH`
     (25th deploy). A placeholder that fails loudly beats one that quietly works.
4. Update this file with every deploy.

## Gotchas discovered on first deploy
- **Stacked PRs don't auto-retarget**: merging PR #1 (base main) does NOT retarget PR #2 (base = PR #1's branch); merging PR #2 then lands in the *branch*, not main. Retarget stacked PRs to main (`gh pr edit N --base main`) before merging, and verify with `git merge-base --is-ancestor <sha> origin/main` that every expected commit reached main.
- GH Pages auto-enabled on the first gh-pages push (the explicit enable API returned 409).

## Pending
- Post-launch refinement list: narrated-work alignment, dash-heavy dialogue tail (Parmenides/Lysis/Protagoras/Euthydemus), English-side gutter precision (Tier 1+), spuria appendix, per-letter Letters nav, Jowett overlays.
