# Fair test of prompt v7 on the Crito (2026-12-15)

Crito 43a1–44b4, Fowler (`cr43.json`, cut 2026-12-14, never run before). No ruling came from it, and the v7 prompt's examples are from the Apology.

## The gold

Ugarit's expert gold standard (Palladino, Shamsian et al., JOHD 2023; CC BY-SA) aligns Fowler's Crito from 43a1. `ugarit_crito.py` maps it onto our cut: all 369 Greek tokens, 476 of 477 English words, 385 sure links (both annotators) and 504 sure-or-possible. It has no Literal/Loose/Supplied, so it tests **where** the English goes, not the calls. Its conventions differ from ours in places (it links whole groups to whole groups, e.g. οὐκ ἤγειρον "refrained from waking"); that costs both prompts alike.

Measures (`score_links.py`): precision against sure-or-possible, recall against sure, and alignment error rate (AER; lower is better).

## Results

| run | Literal links: prec / rec / AER | Literal + Loose: prec / rec / AER |
|---|---|---|
| v6p Opus | 0.756 / 0.862 / 0.197 | 0.698 / 0.943 / 0.208 |
| v6p Sonnet | 0.730 / 0.899 / 0.200 | 0.671 / 0.922 / 0.233 |
| **v7 Opus** | 0.916 / 0.764 / 0.164 | 0.819 / 0.894 / **0.148** |
| **v7 Sonnet** | 0.959 / 0.681 / 0.198 | 0.827 / 0.896 / **0.143** |
| v7 Opus + judge | 0.912 / 0.771 / 0.161 | 0.825 / 0.888 / 0.147 |

- v7 cuts the error by about a third for both models (Literal + Loose). Most of the gain is precision: v6p's multi-word units linked every word in them to every English word; v7's word-level units with phrases do not. So this measures two levels as much as the table.
- Opus and Sonnet agree more under v7: Literal 86% of tokens (v6p 77%), all three lists 76% (72%).
- Sonnet under v7 marks more as Loose (Literal recall 0.68), so Sonnet's calls, not its links, are the thing to watch.
- Checker: 0 flags on all four runs (each aligner fixed coverage before handing in).
- Judge: flagged 108 of 358 units (other run differs 84, participle/infinitive/ἄν 32, aligner unsure 14); kept 89, fixed 19, unsure 25 (`judge-unsure-cr43.md`). Its fixes are calls and placements (τεθνάναι "die" Loose: 'be dead'; a dative's "to" to the dative word); they leave the link score where it was, as expected.
- Cost, in tokens a subagent used: v6p 121k (Opus) and 132k (Sonnet); v7 134k and 158k; the judge 156k. The table makes a run 10–20% dearer; the judge costs about one more run.

## What it cannot tell yet

Whether the calls are right. That needs John's reading of this passage (or of the Ion). The scaling bar (Sonnet at least 85% Literal-exact units, at most 5% wrong word Literal) is a measure of calls, so it is not scored here.

Files: `out6-cr43-*`, `out7-cr43-*` (runs), `judge-cr43.txt`, `judge-out-cr43.json`, `out7j-cr43.json` (Opus with the judge's fixes), `judge-unsure-cr43.md` (25 units for John).
