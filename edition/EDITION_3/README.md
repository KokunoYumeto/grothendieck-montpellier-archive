# Edition 3 of the books (15 December 2026)

The release [edition-3](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-3) holds every book of the edition in all four forms: a French reading form (`FR_lecture`), a French full form (`FR_complet`), an English reading form (`EN_reading`) and an English full form (`EN_full`), 32 PDFs. Each is made from the newest text of its book, and its title page carries the date of that text.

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

- Book III: the doubtful word the run found on page 132/011 after its checkpoint 93 (recorded on 9 December 2026). Its two changes on page 144/003 were set in on 15 December and the four books compiled again with them (see `raw/clean_book/III/SOURCE.md`).
- Book V: the decisions of its run's checkpoints after 4 December (above).
- Book VI: 134 lines decided by two local Codex tasks (GPT-6.2 Astra at reasoning effort max, and at reasoning effort extra high) on 11 December 2026, which are in `raw/clean_book/VI/pages/`.
- Every book whose run stopped on 15 December (I, III, IV, V, VI): the listed places it had not decided keep their earlier reading with its doubt marks, and the pages it had not read again stay as first read. The README's table "Where the checking stands" gives the counts.

## Who made what

The French is AI-transcribed and AI-read against the scans, and the English is AI-translated, by the models each book's credits name with their settings (GPT-6 Astra in ChatGPT Pro mode and others). No human has checked the text against the manuscripts.

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
