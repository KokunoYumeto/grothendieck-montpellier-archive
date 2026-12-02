# Archive readers, part 4

Readers of nine sets of Alexander Grothendieck's notes kept at the Université de Montpellier (Archives Grothendieck), each in four
editions made from one annotated master per language: French and English, reading and full. The PDFs are in the release
[archive-readers-4](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/archive-readers-4). This folder
holds their LaTeX sources, the masters, the shared style, the build scripts and the records of the run.

## Which book to read

- **Reading edition** (`EN_reading`, `FR_lecture`): to read the mathematics.
  - Insertions are taken into the text and struck passages are left out.
  - A doubtful reading shows its first alternative, with a faint dotted underline that links to the scan of its page.
- **Full edition** (`EN_full`, `FR_complet`): to check a reading.
  - Every alternative reading, deletion, insertion and marginal note of the manuscript is kept.
  - These stand in the text itself: deletions struck through, insertions between angle brackets, alternatives side by side.

| Set | Cotes | What it is |
|---|---|---|
| AR-EGA-PLANS | 26, 48 | EGA VI: plans, notations, open problems; the plan of EGA VII (handwritten notes) |
| AR36 | 36 | SGA 7, his part: handwritten notes and an annotated typescript |
| AR53 | 53 | Algebraic groups: handwritten notes, a letter (1973) |
| AR71 | 71 | Jordan's theorem: handwritten notes (1976) |
| AR75 | 75 | Course C4, DEA: handwritten notes, a letter (1978), typescript (1977–1978) |
| AR104 | 104 | Stacks (*Champs*) 1: copies of handwritten notes |
| AR141 | 141 | *Théorie de Kumer ? + note Alexandre (bi tenseur…)*, the archive's title: handwritten notes |
| AR39 | 39 | "Elementary" functions and structures (formal schemes, the preparation theorem): handwritten notes |
| AR151 | 151 | Stratified topos (1981): handwritten notes |

## How they were made

- **The French** is our AI transcription of the archive's scans, read a second time on the ink (GPT-6 Astra in ChatGPT Pro mode;
  GPT-6.2 Astra at reasoning effort max).
- **The English** is AI-translated from it (GPT-6.1 Sol and GPT-6.2 Sol at reasoning effort max).
- **The books** were made by GPT-6 Astra in ChatGPT Pro mode, in the run ARCHIVE_READERS_4 (2 December 2026). The same run:
  - brought the English of the 275 pages to one terminology (146 term and sign edits, 51 recorded term choices, 38 other fidelity
    edits);
  - translated 4 pages that are first readings, marked as such beside their scan number;
  - listed 184 places where the text looks misread (`SUSPECT_READINGS.tsv`), to be checked on the scans;
  - recorded 139 targeted mathematical check events (`CHECK_EVENTS.tsv`). These are checks and computations of single points, not
    a proof review of every statement.
- **No reading of the manuscript was decided again in this run.**

## Checks

- **Compilation:** all 36 books compile with no box more than 2 pt too wide and no missing character. Counted from the final build
  logs: 30 overfull boxes, the largest 0.04 pt.
- **Integrity:** every file of the run matches its SHA-256 in the run's manifest.
- **Front matter:** the masters carry the rights notice, the statement of who made what, and the guide to the books.
- **Looking at the pages:** we looked at rendered pages spread over the books. The run's own page-by-page review records are in its
  `qa/` and `review/` folders, which are not copied here.
- **Scaling:** no book is scaled as a whole. Wide diagrams keep the `\resizebox` their source page gives them, with factors from
  0.81 to 1.43 (`*.scales.tsv`).

**Records here:** `CHANGES_EN.tsv`, `TERMS_CHANGED.tsv`, `TERMS_ADDED.tsv`, `TRANSLATION_FIXES.tsv`, `EN_WRITTEN_HERE.tsv`,
`SUSPECT_READINGS.tsv`, `CHECK_EVENTS.tsv`, `REPORT.tsv` with `REPORT_EXCEPTIONS.md` and `.tsv` (the supplied checker's output and
every flag explained), `REVIEW_COVERAGE.tsv`, `TYPESETTING.md`, `OPEN_DECISIONS.md`, the per-book link and scale tables, `style.tex`,
`scripts/`, and the run's own README as `RUN_README.md`.

## Rebuilt on 2 December 2026

The run delivered books in which every scan began a new page, and full editions with an apparatus after each scan that repeated
every mark of the text. On 2 December 2026, about 19:30 UTC, the books were rebuilt by Claude Opus 5.5 at effort max
(`rebuild_readers_flow.py`) with two changes to the run's own sources, recorded at the end of `style.tex`:

- **The text flows:** a new scan starts a paragraph, not a page, and its number stays in the margin as the link to the scan.
- **No apparatus is printed in the full editions:** their marks stand in the text itself. The masters and the records keep
  every entry.

No word of the text changed.

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation,
corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright;
where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or
translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This
edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and
object to its publication here, please open a GitHub issue and we will take it down.
