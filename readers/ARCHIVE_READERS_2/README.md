# Archive readers, part 2

Readers of eight sets of Alexander Grothendieck's notes kept at the Université de Montpellier (Archives Grothendieck), each in four
editions made from one annotated master: French and English, reading and full. The PDFs are in the release
[archive-readers-2](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/archive-readers-2); this folder holds
their LaTeX sources, the masters, the build scripts and the records of the run.

## Which book to read

- **Reading edition** (`EN_reading`, `FR_lecture`): to read the mathematics. The best reading as plain text; a doubtful word has a faint
  dotted underline that opens the scan of its page; an illegible place prints as a small [...].
- **Full edition** (`EN_full`, `FR_complet`): to check a reading. Every doubt, deletion, insertion and alternative reading of the
  manuscript is kept in the text itself (struck, between angle brackets, or as alternatives), with a link to the archive's scan of every page.

| Set | Cotes | What it is |
|---|---|---|
| AR13 | 13 | Groupe de Galois motivique: notes, letter (1965) |
| AR12 | 12 | Généralités (sous-groupes de Galois motiviques) (1964?) |
| AR10 | 10 | Catégories tensorielles: notes and typescripts |
| AR149 | 149 | Around *La Longue Marche à travers la théorie de Galois*, pages 1 to 67 |
| AR148 | 148 | Teichmüller (1983) |
| AR142 | 142 | Action de Galois sur Teichmüller |
| AR156-3 | 156-3 | Chapter III, Réseaux via découpages (8 June 1986) |
| AR156-45 | 156-4, 156-5 | Chapters IV (Analysis situs, first draft) and V (Algèbre des figures) (June 1986) |

## How they were made

The French is our AI transcription of the archive's scans, read a second time on the ink (GPT-6 Astra in ChatGPT Pro mode; GPT-6.2
Astra and GPT-6.2 Sol at reasoning effort max). The English is AI-translated from it (GPT-6.1 Sol and GPT-6.2 Sol at reasoning effort
max). The books were made by GPT-6 Astra in ChatGPT Pro mode in the run ARCHIVE_READERS_2 (2 December 2026), which also brought the English
of 35 cotes up to date with their French line by line (4,548 changes), unified the terminology (645 changes, 74 added terms), translated 34
pages and listed 655 places where the text looks misread (`SUSPECT_READINGS.tsv`; they are being checked on the scans). No reading of the
manuscript was decided again in the run.

Checks: every book compiles with no box more than 2 pt too wide and no missing character (counted from the build logs); the run viewed
1,115 page layouts, and we looked at a sample spread over the books. Every page of the full editions links to the archive's scan.

Records here: `CHANGES_EN.tsv`, `TERMS_CHANGED.tsv`, `TERMS_ADDED.tsv`, `SUSPECT_READINGS.tsv`, `EN_WRITTEN_HERE.tsv`,
`CHECK_EVENTS.tsv`, `TYPESETTING.md`, the per-book link and scan tables, and `scripts/`. Rows and files that touch the units redacted on 19
November 2026 (cotes 15, 68, 72, 74, 136, 146, 155) are not in this copy.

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
where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates
the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is
published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its
publication here, please open a GitHub issue and we will take it down.
