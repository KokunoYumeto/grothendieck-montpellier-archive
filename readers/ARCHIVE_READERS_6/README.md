# Archive readers, part 6

Readers of ten sets of Alexander Grothendieck's notes kept at the Université de Montpellier (Archives Grothendieck), each in four
editions made from one annotated master per language: French and English, reading and full. The PDFs are in the release
[archive-readers-6](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/archive-readers-6). This folder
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
| AR147 | 147 | 189 | Structure à l'infini des Mg,ν [pages 1 à 90, dont table des matières] : notes manuscrites (s.d.). |
| AR129 | 129 | 111 | Notes séminaire Montréal (Delale, Labute, Hakim, Messing) : copies de tapuscrits annotés (s.d.), notes manuscrites (s.d.). |
| AR150 | 150 | 77 | Espaces stratifiés et voisinages côniques (ou : déploiement des espaces stratifiés) : notes manuscrites (s.d.). |
| AR63 | 63 | 90 | Formulaire courbes elliptiques : notes et copies de notes manuscrites (s.d.), tapuscrit (s.d.), copies d'articles (s.d.). |
| AR16 | 16 | 52 | Formalisme algébrique des correspondances et algèbres de Poincaré-Hodge (cf conjectures standard) : notes manuscrites (s.d.), tapuscrit annoté (s.d.), lettres (1966-1967). |
| AR145 | 145 | 36 | Printemps 81 (vieille rédaction) : notes manuscrites (s.d.). |
| AR143 | 143 | 31 | Paradigmes des courbes algébriques (version provisoire) : notes manuscrites (s.d.). |
| AR120 | 120 | 24 | Topologie modérée : notes manuscrites (s.d.). |
| AR-SGA7-PICARD | 35, 49, 97, 66 | 32 | Plan [SGA 7] ; Picard des schémas abéliens ; Classes de Chern des représentations : lettre (1966), notes manuscrites ; Problèmes : notes manuscrites (1964). |
| AR-ASPHERICITY | 114, 152, 162-6 | 16 | Asphéricité ; Catégorie des types de mots [dont arbres plans] ; [Documents isolés] : notes manuscrites (s.d.). |

The titles are the archive's own, as each book's title page gives them.

## How they were made

- **The French** is our AI transcription of the archive's scans. Most of it has been read a second time on the ink (GPT-6 Astra in
  ChatGPT Pro mode; GPT-6.2 Astra at reasoning effort max).
- **First readings:** 113 pages had no English when the run began; the run translated them. Pages not yet read a second time
  are marked "first reading" beside their scan number.
- **The English** is AI-translated from the French (GPT-6.1 Sol and GPT-6.2 Sol at reasoning effort max; GPT-6 Astra in ChatGPT Pro
  mode for the pages this run translated). Grothendieck's own English stands as he wrote it.
- **The books** were made by GPT-6 Astra in ChatGPT Pro mode, in the run ARCHIVE_READERS_6 (2 December 2026). The same run:
  - brought the English of all 658 pages to one terminology (369 wording and term edits, 45 added term choices);
  - listed 346 places where the text looks misread (`SUSPECT_READINGS.tsv`), to be checked on the scans;
  - recorded 256 targeted mathematical check events (`CHECK_EVENTS.tsv`). These are checks and computations of single points, not
    a proof review of every statement.
- **No reading of the manuscript was decided again in this run.**

## Checks

- **Compilation:** all 40 books (1,614 pages, as rebuilt) compile with no missing character; two boxes stick out by 2.6 and 2.8 pt (less than a millimetre, in one table at scan 150/005 of the two full editions of cote 150), every other box by less than 2 pt.
- **Integrity:** every one of the run's 3,000 files matches its SHA-256 in the run's manifest.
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
