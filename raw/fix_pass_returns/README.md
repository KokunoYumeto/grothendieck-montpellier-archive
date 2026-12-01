# The fix pass: first readings with their doubtful places decided on the ink

Grothendieck's manuscripts, Université de Montpellier. Each page here started as a first reading of the page (our text of
record). A script listed the places where that reading may be wrong: what it marks as doubtful, what is struck or written in,
every formula with a small raised or lowered mark, rare words, and where another reading of the page differs. A model looked at
each listed place on the scan, at the scan's own resolution, and decided it; a script set the decisions into the text. The rest
of the page is the first reading as it was.

209 pages, 4,597 places decided, at 1,936 of them the text was changed, 808 left open with a doubt mark, 213 flagged because the ink's
reading cannot hold by the mathematics or the grammar. Run by GPT-6.2 Astra at reasoning effort max, over the web (ChatGPT Work) except where the table of
runs says local Codex. Transcribed and corrected by AI; a page is not checked by a person unless its check events say so.

Where another transcription of the page exists (Michel Hua's Commutator project), it was one of the readings compared, as a
witness, without saying whose it is; `INDEX.tsv` counts the places at which its reading is the one the ink shows.

| Notebook (cote) | Scans | Pages | Places decided | Text changed | Left open | Runs |
|---|---|---|---|---|---|---|
| 34 | 29–210 | 10 | 309 | 137 | 69 | FIXW01 |
| 43 | 5–208 | 114 | 2,165 | 1,125 | 417 | FIXA06, FIXA07, FIXA08, FIXA09, FIXA10, FIXA11, FIXA12, FIXA13, FIXA14, FIXA15, FIXA16, FIXA17 |
| 69 | 33–43 | 10 | 245 | 71 | 18 | FIXA118 |
| 70 | 4–13 | 10 | 178 | 66 | 24 | FIXB01 |
| 77 | 123–153 | 30 | 637 | 207 | 101 | FIXA86, FIXA87, FIXA88 |
| 78 | 126–130 | 5 | 74 | 35 | 22 | FIXA102 |
| 83 | 162–171 | 10 | 211 | 90 | 52 | FIXA73 |
| 161-2 | 4–27 | 20 | 778 | 205 | 105 | FIXA18, FIXA19 |

- `INDEX.tsv`: one row a page: notebook, scan, run, model and effort, how many places were decided and how, the page's checksum,
  its file.
- `RUNS.tsv`: one row a run.
- `<RUN>/pages/<cote>_scanNNN.tex`: the corrected page. `<RUN>/pages/<cote>_scanNNN/out/changes.tsv`: every place with the text
  before and after and what decided it; `flags.tsv`, `OPEN_DECISIONS.md`, `CHECK_EVENTS.tsv` beside it;
  `records/HOW_THE_RUN_WORKED.md`: what the run looked at.

Rights: the rights in the original work belong to its author or the author's representatives or heirs. Our transcription and
corrections were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any
right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this reproduces the original work,
so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for
educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open a GitHub
issue and we will take it down.
