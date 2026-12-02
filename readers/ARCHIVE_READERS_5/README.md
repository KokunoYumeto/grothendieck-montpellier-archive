# Archive readers, part 5

Readers of eleven sets of Alexander Grothendieck's notes kept at the Université de Montpellier (Archives Grothendieck), each in four
editions made from one annotated master per language: French and English, reading and full. The PDFs are in the release
[archive-readers-5](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/archive-readers-5). This folder
holds their LaTeX sources, the masters, the shared style, the build scripts and the records of the run.

## Which book to read

- **Reading edition** (`EN_reading`, `FR_lecture`): to read the mathematics.
  - Insertions are taken into the text and struck passages are left out.
  - A doubtful reading shows its first alternative under a faint dotted underline.
  - An illegible place prints as a small […].
- **Full edition** (`EN_full`, `FR_complet`): to check a reading.
  - Every alternative reading, deletion, insertion and marginal note of the manuscript is kept.
  - These stand in the text itself, and every page links to the archive's scan.

| Set | Cotes | Source pages | What it is (the archive's titles) |
|---|---|---:|---|
| AR34 | 34 | 203 | SGA 7 : notes manuscrites (s.d.) |
| AR-SGA-EGA | 21, 41, 102 | 52 | [Chapitre] 0 III : tapuscrit et copies de tapuscrit annotés (s.d.), notes manuscrites (s.d.), with cotes 41 and 102 |
| AR43 | 43 | 194 | Dualité des groupes. Jacobiennes généralisées etc : notes et copies de notes manuscrites (s.d.) |
| AR55 | 55 | 16 | Espaces analytiques : notes manuscrites (s.d.) |
| AR70 | 70 | 117 | Réalisations géométriques de structures combinatoires (n-polyèdres, n-hyperpolyèdres [2-polyèdres réguliers]…) (Vieilles rédactions) : notes manuscrites (s.d.) |
| AR77 | 77 | 157 | Quadriques affines, extensions quadratiques : notes manuscrites (s.d.) |
| AR83 | 83 | 213 | [Icosaèdres, bi-icosaèdres et algèbres d'Azumaya de rang 4] : notes manuscrites (1982-1983, 1986, s.d.) |
| AR109 | 109 | 34 | Tables [Corrections et préparation à l'édition] : notes manuscrites, copies de notes et de tapuscrit annotés (s.d., 1983-1984) |
| AR121 | 121 | 64 | Topologie modérée : notes manuscrites (s.d.), lettre (1974) |
| AR160 | 160 | 21 | Schémas [en] groupes : notes manuscrites (s.d.) |
| AR161-1 | 161-1 | 15 | Catégories : notes manuscrites (s.d.) |

The titles are the archive's own, as each book's title page gives them.

## How they were made

- **The French** is our AI transcription of the archive's scans. Most of it has been read a second time on the ink (GPT-6 Astra in
  ChatGPT Pro mode; GPT-6.2 Astra at reasoning effort max).
- **First readings:** 246 pages have had no second reading yet. Each is marked "first reading" beside its scan number.
- **The English** is AI-translated from the French (GPT-6.1 Sol and GPT-6.2 Sol at reasoning effort max).
- **The books** were made by GPT-6 Astra in ChatGPT Pro mode, in the run ARCHIVE_READERS_5 (2 December 2026). The same run:
  - translated the 246 first-reading pages;
  - brought the English of all 1,086 pages to one terminology (296 wording and term edits, 74 added term choices);
  - listed 462 places where the text looks misread (`SUSPECT_READINGS.tsv`), to be checked on the scans;
  - recorded 401 targeted mathematical check events (`CHECK_EVENTS.tsv`). These are checks and computations of single points, not
    a proof review of every statement.
- **No reading of the manuscript was decided again in this run.**

## Checks

- **Compilation:** all 44 books (7,588 pages) compile with no box more than 2 pt too wide and no missing character. Counted from the
  final build logs: 4 overfull boxes, the largest 0.4 pt.
- **Integrity:** every file of the run matches its SHA-256 in the run's manifest.
- **Front matter:** every edition carries the rights notice, the statement of who made what, and the guide to the books.
- **Looking at the pages:** we looked at rendered pages spread over the books.
- **The run's own review images** (2,876 pages) are not copied here.

**Records here:** `TERMS_CHANGED.tsv`, `TERMS_ADDED.tsv`, `EN_WRITTEN_HERE.tsv`, `SUSPECT_READINGS.tsv`, `CHECK_EVENTS.tsv`,
`REPORT.tsv` with `REPORT_EXCEPTIONS.md` (the supplied checker's output and every flag explained), `TYPESETTING.md`,
`OPEN_DECISIONS.md`, the per-book link tables, `style.tex`, `scripts/`, and the run's own README as `RUN_README.md`.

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
