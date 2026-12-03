# Archive readers, part 3

Readers of nine sets of Alexander Grothendieck's notes kept at the Université de Montpellier (Archives Grothendieck), each in four
editions made from one annotated master per language: French and English, reading and full. The PDFs are in the release
[archive-readers-3](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/archive-readers-3). This folder
holds their LaTeX sources, the masters, the shared style, the build scripts and the records of the run. The same texts are being set
book by book in the edition (`edition/`); [readers/BY_BOOK.md](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/main/readers/BY_BOOK.md)
places each of them in its map.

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
| AR37 | 37 | 92 | Rééditions SGA, EGA [SGA 4 à SGA 7, EGA I et EGA II] : tapuscrits et copies de tapuscrit annoté (s.d.), lettres (1967-1971, s.d.), notes manuscrites (s.d.). |
| AR78 | 78 | 129 | [Polygones réguliers et polynômes cyclotomiques] : notes manuscrites (s.d.). |
| AR79 | 79 | 293 | 2-polyèdres réguliers triangulés, et modules libres de rangs 2 sur les anneaux Λ = Z/nZ et Λ = Z : notes manuscrites (s.d.). |
| AR81 | 81 | 49 | Immersions du disque et de la circonférence : notes manuscrites (s.d.). |
| AR103 | 103 | 16 | Courrier [Correspondance sur la thèse de Sinh] : copies d'article annoté (1974), lettres (1974). |
| AR-STACKS | 105, 106, 107 | 89 | [Champs (stacks) 2] ; [Champs (stacks) 3] ; Closed models [notes postérieures à PS ?] : notes manuscrites (s.d.). |
| AR-QUILLEN | 111, 162-5 | 79 | Tapis de Quillen [notes du 10/09/1968] : copies de tapuscrit annoté (1968) ; Tapis de Quillen : tapuscrit et copies de tapuscrits (1968, s.d.), notes manuscrites (1968), tiré à part (1968). |
| AR134-1 | 134-1 | 5 | Lettres Breen 75,76 [correspondance avec Larry Breen, Pierre Deligne et Daniel Quillen] : lettres et copies de lettre (1974-1976, 1984). |
| AR161 | 161-2, 161-3, 161-4 | 173 | Algèbre universelle [ou catégories] ; Topos ; Introduction à géométrie algébrique : notes manuscrites (s.d.). |

The titles are the archive's own, as each book's title page gives them.

## How they were made

- **The French** is our AI transcription of the archive's scans. Most of it has been read a second time on the ink (GPT-6 Astra in
  ChatGPT Pro mode; GPT-6.2 Astra at reasoning effort max).
- **First readings:** 21 pages had no English when the run began; the run translated them. Pages not yet read a second time
  are marked "first reading" beside their scan number.
- **The English** is AI-translated from the French (GPT-6.1 Sol and GPT-6.2 Sol at reasoning effort max; GPT-6 Astra in ChatGPT Pro
  mode for the pages this run translated). Grothendieck's own English stands as he wrote it.
- **The books** were made by GPT-6 Astra in ChatGPT Pro mode, in the run ARCHIVE_READERS_3 (2 December 2026). The same run:
  - brought the English of all 925 pages to one terminology (577 wording and term edits, 60 added term choices);
  - listed 444 places where the text looks misread (`SUSPECT_READINGS.tsv`), to be checked on the scans;
  - recorded 357 targeted mathematical check events (`CHECK_EVENTS.tsv`). These are checks and computations of single points, not
    a proof review of every statement.
- **No reading of the manuscript was decided again in this run.**

## Checks

- **Compilation:** all 36 books (2,770 pages, as rebuilt) compile with no box more than 2 pt too wide and no missing character.
- **Integrity:** every one of the run's 4,209 files matches its SHA-256 in the run's manifest.
- **Front matter:** every edition carries the rights notice, the statement of who made what, and the guide to the books.
- **Looking at the pages:** we looked at runs of rendered pages. Pages that end early are those before a large drawing or table, a
  printer's banner, or the end of a text.

## Rebuilt on 3 December 2026

The run delivered books in which every scan began a new page, and full editions with an apparatus after each scan that repeated
every mark of the text. On 3 December 2026, about 09:00 UTC, the books were rebuilt by Claude Opus 5.5 at effort max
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
