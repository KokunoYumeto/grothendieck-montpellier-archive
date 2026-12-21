# Edition 3 of the books (15 December 2026)

The release [edition-3](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-3) holds every book of the edition in all four forms: a French reading form (`FR_lecture`), a French full form (`FR_complet`), an English reading form (`EN_reading`) and an English full form (`EN_full`), 32 PDFs. Books D, II and W (the finished runs) are built from their final texts in `raw/clean_book/<book>/pages/`; for the five runs that stopped on 15 December (Books I, III, IV, V and VI), the PDFs below were compiled from the LaTeX masters saved by those runs (or, for Book V, kept unchanged from edition-2 of 4 December) and lag behind the newest per-page checkpoint texts in `raw/clean_book/<book>/pages/` (see *What these books do not hold yet* below). Each title page carries the date of its run's checkpoint or final text.

| Book | Text | Date on the title page | PDFs | Pages (FR reading, FR full, EN reading, EN full) |
|---|---|---|---|---|
| The front door: *Esquisse d'un programme* | its run's final | 4 December 2026 | edition-2's files | 59, 59, 56, 57 |
| Book I: Elements, continued: schemes, groups and cohomology | its run's checkpoint 93 | 9 December 2026 | compiled here | 1,217, 1,396, 1,221, 1,403 |
| Book II: Cohomology and motives | its run's final | 7 December 2026 | compiled here | 1,106, 1,240, 1,111, 1,256 |
| Book III: The Long March: Galois, Teichmüller and anabelian geometry | its run's checkpoint 93 | 9 December 2026 | compiled here | 1,410, 1,507, 1,421, 1,517 |
| Book IV: Maps and polyhedra | its run's checkpoint 66 | 9 December 2026 | compiled here | 968, 1,056, 976, 1,067 |
| Book V: Tame topology and the geometry of forms | READERS_V final | 4 December 2026 | edition-2's files | 686, 747, 688, 751 |
| Book VI: Stacks and derivators | its run's checkpoint 101 | 13 December 2026 | compiled here | 1,807, 1,938, 1,811, 1,943 |
| The workshop: early work, documents and other writings | its run's final, with the fixes below | 6 December 2026 | compiled here | 582, 620, 579, 621 |

## How it was made

- **Compiled here** (Claude Opus 5.5 at effort max, 15 December 2026; MiKTeX LuaLaTeX, no shell escape, no package installer): the LaTeX masters and style files each run wrote, three LuaLaTeX passes and more while the log asked for them. The one change made to these masters is the date line of the title page, set to the date of the book's text: the runs had left the date of their first build (4 or 5 December) there, and Book IV's title page also said "Working proof", which went with that line so that the eight books' title pages read alike. Masters, style files and build logs (local paths replaced) are in `raw/clean_book/<book>/books/`.
- **Edition-2's files** (Books D and V): the PDFs of the release edition-2, unchanged. Book D's text is final. Book V's PDFs are the text of 4 December: the 5,153 places its run decided after that are in `raw/clean_book/V/pages/` but not yet in these PDFs, because the builder of those PDFs needs working files of the edition-2 run that are not kept with its masters.
- **Book W's faults, fixed** (listed in its SOURCE.md before; every change in `raw/clean_book/W/books/W_TITLE_FIXES_20261215.tsv`): the four archive-title lines of cote 79 printed their LaTeX source and now print Λ = ℤ/nℤ and Λ = ℤ; 17 headings joined a Bourbaki draft, document or *Tribu* number to the word before it ("draft338") and now read "draft no. 338" in English and "rédaction no 338" in French, as the book writes such numbers elsewhere. A word-by-word comparison with edition-2's Book W shows no other change to the text.
- **Checks** of every PDF compiled here: the build log has no line more than 2 pt into the margin, no missing character, no error and no undefined reference, except one line of 2.5 pt on page 928 of Book III's English full form, which does not show on the page (MiKTeX also writes "Infinite glue shrinkage found in box being split" where a long table breaks across pages, a notice that changes nothing on the page); the title page, the rights and credits pages and sample pages were looked at.

## What these books do not hold yet

A direct page-by-page SHA-256 and content comparison against `raw/clean_book/<book>/pages/` confirms that Books II (`2,193/2,193` pages) and W (`1,039/1,039` pages) are completely synchronized with their finals, whereas the saved masters used to compile Edition 3 for all five stopped books lag behind the newest per-page texts in `raw/clean_book/<book>/pages/` (because the writing runs stopped regenerating `out/books/*.tex` before their final checkpoints):

- **Book I:** 414 French and 344 English pages in `raw/clean_book/I/pages/` (checkpoint 93; 2,072 resolved `\unsure` marks) differ from the saved checkpoint-93 masters compiled here.
- **Book III:** 1,213 French and 1,203 English pages in `raw/clean_book/III/pages/` (checkpoint 93; 5,700 resolved `\unsure` marks) differ from the saved masters compiled here, beyond the two changes on page 144/003 patched in on 15 December; page 132/011 (found after checkpoint 93) is also pending (see `raw/clean_book/III/SOURCE.md`).
- **Book IV:** 25 French and 26 English pages in `raw/clean_book/IV/pages/` (checkpoint 66) differ from the saved masters compiled here.
- **Book V:** the decisions of its run's checkpoints after 4 December (checkpoint 103: 470 French and 462 English SHA-changed pages, 5,153 listed-place decisions, 1,730 resolved `\unsure` marks, and all 84 first-reading pages read again in full) are in `raw/clean_book/V/pages/` but not yet in the edition-2 PDFs kept here.
- **Book VI:** 715 French and 721 English pages in `raw/clean_book/VI/pages/` (checkpoint 101 plus the 134 lines across 35 scan pairs / 70 files decided on 11 December 2026 by local Codex tasks `001_VI_P` and `003_VI_P`; 1,248 resolved `\unsure` marks) differ from the compiled masters, because checkpoint 101's saved `out/books/VI_*.tex` masters had been restored from checkpoint 63 without integrating later readings.
- **Every book whose run stopped on 15 December (I, III, IV, V, VI):** the listed places the run had not decided keep their earlier reading with its doubt marks, and the pages it had not read again stay as first read. The repository README's table "Where the checking stands" gives the counts; a unified rebuild from `raw/clean_book/<book>/pages/` is planned for Edition 4.

## Who made what

The French is AI-transcribed and AI-read against the scans, and the English is AI-translated, by the models each book's credits name with their settings (GPT-6 Astra in ChatGPT Pro mode and others). No human has checked the text against the manuscripts.

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
