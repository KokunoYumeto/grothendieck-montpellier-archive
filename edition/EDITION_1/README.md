# Les manuscrits de Montpellier / The Montpellier manuscripts: the edition by books, first release

Alexander Grothendieck's mathematical manuscripts kept at the Université de Montpellier, set as books by the parts of his programme
rather than cote by cote. This first release holds the texts of the 32 cotes whose readers were finished on 2 December 2026: seven
books, each in four forms. The PDFs are in the release [edition-1](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-1); this folder holds their sources,
the map, the macro standard and the build script.

## Which book to read

| File | Form | Read it to |
|---|---|---|
| `<K>_EN_reading.pdf` | English reading edition | read the mathematics in English: his insertions in place, his deletions left out, the likeliest reading at a doubtful word |
| `<K>_EN_full.pdf` | English full edition | see every alternative reading, deletion, insertion and marginal note at its place |
| `<K>_FR_lecture.pdf` | French reading edition | the same as the English reading edition, in his French |
| `<K>_FR_complet.pdf` | French full edition | the same as the English full edition, in his French |

`<K>` is the book: **I** Elements, continued: schemes, groups and cohomology; **II** Cohomology and motives; **III** The Long March:
Galois, Teichmüller and anabelian geometry; **IV** Maps and polyhedra; **V** Tame topology and the geometry of forms; **VI** Stacks
and derivators; **W** Workshop: early work, documents and other writings. The front door (D, the *Esquisse d'un programme*) has no
text in this release. A doubtful word carries a faint dotted underline, and every scan number, doubtful word and illegible place
links to the scan in the archive's viewer. *First reading* beside a scan number means the page has not yet been read a second time
against its scan. Each book's contents list the whole of its part: texts not yet in the edition are marked *to come*.
*La Longue Marche à travers la théorie de Galois* (cote 140) and *Les Dérivateurs* (cote 157) keep their own editions
([grothendieck-longue-marche](https://github.com/KokunoYumeto/grothendieck-longue-marche),
[grothendieck-derivateurs](https://github.com/KokunoYumeto/grothendieck-derivateurs)); the books point to them.

*Les manuscrits de Grothendieck, rangés en livres selon les parties de son programme. Chaque livre existe en quatre formes : édition
de lecture et édition complète, en français et en anglais. Les PDF sont dans la version* edition-1.

## What is in it

- **The map** (`MAP.csv`, `NAMES.csv`, `MAP_CHANGES.md`): 496 rows, every one of the 178 cotes and every text within a cote that has
  its own title sheet, page count or date, placed in a book and chapter, with its French and English title and the evidence for its
  place. It was first drawn on 12 November 2026 by Claude Fable 5.2 at effort max from the archive's titles, and redrawn on 2 December
  2026 by GPT-6 Astra (ChatGPT Pro mode) from the transcribed pages and our reading notes.
- **The books** (`books/`): the LaTeX master of each of the 28 PDFs, with its link and scale tables. 2,213 pages of the 32 cotes are
  in the body; 30 pages of printed matter by other hands are listed at the end of each book with their reasons.
- **The macro standard** (`archive.sty`, `archive_links.lua`, `edition-book.sty`, `MACROS.md`): every mark of the transcription
  defined once, printed in the reading or the full form by one switch.
- **The tools** (`build_edition.py`, `normalize.py`, `lint.py`, `archive_walker.py`, `mark_projection.py`, `reading_layout.py`,
  `tex_environment.py`, `scripts/`): `build_edition.py` makes every book, one book, one chapter or one cote from the page files of
  the transcription and the English layer of this repository (`raw/`), with `pages_changed/` laid over them.
- **The records**: `FIXES.tsv` (3,942 changes of markup, never of a reading), `NORMALIZED.tsv`, `STANDARD_TESTS.tsv`,
  `CHANGES_EN.tsv`, `TYPESETTING.md` (the build checks of every PDF), `OPEN_DECISIONS.md`, `CHECK_EVENTS.tsv`, and `ADVICE.md`
  (the advice on the standard, the map and the design that the run wrote first).

## Who made what

- The French transcription: AI-transcribed and AI-read against the scans. Each book's credits name, for the pages it holds, the
  reading each page comes from: first readings by GPT-6 Astra (ChatGPT Pro mode), GPT-6.2 Astra at reasoning effort max (ChatGPT
  Work) and GPT-6 Astra at reasoning effort max (Codex web); second readings by GPT-6 Astra (ChatGPT Pro mode), by GPT-6.2 Astra in
  Codex at reasoning effort max (some threads at ultra), and by Claude Opus 5.5 at effort max. Michel Hua's Commutator project was
  read as a witness in earlier passes and is not reproduced.
- The English: AI-translated, line by line, by GPT-6 Astra (ChatGPT Pro mode) in the readers runs of 2 December 2026, which also
  carried every later change of the French into it; Grothendieck's own English stands as he wrote it.
- This edition: the map, the standard, the repairs of markup and the books by GPT-6 Astra (ChatGPT Pro mode), run ARCHIVE_EDITION_1
  of 2-3 December 2026. Before publication Claude Opus 5.5 at effort max checked every build log (no box more than 2pt too wide,
  the largest 0.81pt; no missing character), measured how full the pages are (0 to 4 % of the pages of a book end above 60 % of
  the page, mostly wide tables set on a landscape page), checked the rights notice and credits of every book, and looked at runs of
  rendered pages.

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation,
corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by
copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work
reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of
that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold
rights in this work and object to its publication here, please open a GitHub issue and we will take it down.

## The readers cote by cote

The earlier readers (`readers/ARCHIVE_READERS_2` to `_6`) stay: they hold every cote whose readers are finished, also those not yet
in the edition. [readers/BY_BOOK.md](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/main/readers/BY_BOOK.md) places each of their texts in the edition's map.
