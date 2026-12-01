# The fix pass: first readings with their doubtful places decided on the ink

Grothendieck's manuscripts, Université de Montpellier. Each page here started as a first reading of the page (our text of
record). A script listed the places where that reading may be wrong: what it marks as doubtful, what is struck or written in,
every formula with a small raised or lowered mark, rare words, and where another reading of the page differs. A model looked at
each listed place on the scan, at the scan's own resolution, and decided it; a script set the decisions into the text. The rest
of the page is the first reading as it was.

975 pages, 21,297 places decided, at 7,748 of them the text was changed, 3,879 left open with a doubt mark, 414 flagged because the ink's
reading cannot hold by the mathematics or the grammar. Run by GPT-6.2 Astra at reasoning effort max and GPT-6.2 Astra at reasoning effort max (the mathematics), GPT-6.2 Sol at reasoning effort max (the words), over the web (ChatGPT Work) except where the table of
runs says local Codex. Transcribed and corrected by AI; a page is not checked by a person unless its check events say so.

Where another transcription of the page exists (Michel Hua's Commutator project), it was one of the readings compared, as a
witness, without saying whose it is; `INDEX.tsv` counts the places at which its reading is the one the ink shows.

| Notebook (cote) | Scans | Pages | Places decided | Text changed | Left open | Runs |
|---|---|---|---|---|---|---|
| 34 | 18–210 | 174 | 4,502 | 1,651 | 612 | FIXS06, FIXS07, FIXS09, FIXS10, FIXS11, FIXS12, FIXS15, FIXS16, FIXS17, FIXS18, FIXS19, FIXS20, FIXS21, FIXS22, FIXW01, MT34A, QA08A, QA13A, WT34A |
| 43 | 5–208 | 114 | 2,165 | 1,125 | 417 | FIXA06, FIXA07, FIXA08, FIXA09, FIXA10, FIXA11, FIXA12, FIXA13, FIXA14, FIXA15, FIXA16, FIXA17 |
| 69 | 3–43 | 39 | 1,278 | 357 | 191 | FIXA115, FIXA116, FIXA117, FIXA118 |
| 70 | 4–122 | 61 | 1,080 | 522 | 258 | FIXB01, FIXB02, FIXB04 |
| 74 | 88–134 | 20 | 307 | 120 | 88 |  |
| 77 | 3–158 | 135 | 3,040 | 999 | 567 | FIXA75, FIXA76, FIXA77, FIXA78, FIXA79, FIXA80, FIXA81, FIXA82, FIXA83, FIXA84, FIXA86, FIXA87, FIXA88, FIXA89 |
| 78 | 2–130 | 88 | 1,670 | 526 | 313 | FIXA100, FIXA101, FIXA102, FIXA97, FIXA98, FIXA99 |
| 79 | 3–293 | 165 | 2,974 | 1,040 | 625 | FIXA30, FIXA31, FIXA32, FIXA33, FIXA34, FIXA35, FIXA36, FIXA37, FIXA38, FIXA39, FIXA40, FIXA41 |
| 83 | 3–171 | 139 | 2,947 | 1,009 | 581 | FIXA60, FIXA61, FIXA62, FIXA63, FIXA64, FIXA65, FIXA66, FIXA67, FIXA68, FIXA69, FIXA70, FIXA71, FIXA72, FIXA73 |
| 84 | 2–52 | 10 | 182 | 62 | 48 |  |
| 161-2 | 4–42 | 30 | 1,152 | 337 | 179 | FIXA18, FIXA19, FIXA20 |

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
