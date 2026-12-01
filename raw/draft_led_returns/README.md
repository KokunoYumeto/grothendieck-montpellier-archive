# Draft-led second readings: a first reading checked line by line against the scan

Grothendieck's manuscripts, Université de Montpellier. For each page here a model (GPT-6.2 Astra at reasoning effort max, local
Codex, 1 December 2026) had the scan and our first reading of the page, read the page against it line by line, and recorded every
decision with what it saw in the ink. 365 pages, 8,248 decisions; 319 pages were changed. Transcribed and corrected by AI; no page is
checked by a person.

| Notebook (cote) | Scans | Pages | Decisions | Pages changed |
|---|---|---|---|---|
| 2 | 17–32 | 14 | 274 | 12 |
| 31 | 18–32 | 15 | 203 | 7 |
| 33 | 34–126 | 20 | 204 | 9 |
| 134-8 | 43–87 | 29 | 661 | 27 |
| 138 | 90–133 | 29 | 682 | 28 |
| 144 | 18–184 | 87 | 1,702 | 72 |
| 146 | 17–123 | 55 | 1,509 | 53 |
| 147 | 138–177 | 27 | 652 | 27 |
| 154 | 18–164 | 64 | 1,725 | 64 |
| 155 | 2–11 | 10 | 82 | 5 |
| 159 | 19–34 | 15 | 554 | 15 |

- `INDEX.tsv`: one row a page. `RUNS.tsv`: one row a run.
- `<RUN>/pages/<cote>_scanNNN.tex`: the page. `<RUN>/decisions.tsv`: every decision with the earlier reading, the reading now and
  the ink; `coverage.tsv`, `flags.tsv` beside it.
- A sample of 14 changed formulas was looked at on the close-ups the runs kept (Claude Opus 5.5 at effort max): the reading now
  fits the ink at all 14.

Rights: the rights in the original work belong to its author or the author's representatives or heirs. Our transcription and
corrections were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any
right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this reproduces the original work,
so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for
educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open a GitHub
issue and we will take it down.
