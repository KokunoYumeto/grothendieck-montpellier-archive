# Book IV · Combinatorial geometry

[Text · 1,668 pages](TOME.pdf) · [Reader’s edition · 1,671 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

Fifty chapters from finite flags, regular figures and quadratic algebras through polygonal regions, three-nets, cubic configurations and quadratic bundles to Grothendieck’s cubic lines, regular polygons, stellar powers and conics, and two appendices, the second of findings in published sources. This is a working version, unfinished. The reader’s edition includes passages from the Montpellier manuscripts alongside the exposition.

This is the working version of 15 December 2026. It is made from the writing run's build at its checkpoint 9 of session C8, saved at 00:33 UTC on 15 December 2026, which is in [its own folder beside this one](../SERIES_BOOK_IV_C8_checkpoint_09_20261215T0033Z/) with the run's registers. The chapters are the run's text; the changes are listed below.

## What is changed from the run's build

- **The bibliography.** In 151 entries the run's checking notes and other working text (who read a source, against which copy, with which result) are taken out, or its working terms put in plain words; the bibliographic data stays. Notes that also state a finding about the source itself (an error or a misprint in it) were decided one by one; such findings stay printed. Three entries that cited the project's own unpublished material are rewritten to say what it is. Every changed field, with the text taken out and the text now printed, is in [`records/TOME_IV_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv`](records/TOME_IV_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv).
- **The title page** is the series' title page: book, title and subject, the producer, "No human review" and the date of this version. In the text edition it is followed by the series' front note, in the reader's edition by the run's note on the manuscript passages.
- **Addresses.** Addresses of copies of books put online by others are not printed: in four bibliography entries the address field goes and the note says so. Every citation stays.
- **A support file of the reader's edition.** `archive_links.lua` at the top of this folder is a copy of the run's own `code/archive_links.lua`, placed where `archive.sty` looks for it. Without it the reader's edition builds with an error at every archive mark.
- The entry for the reading notes K78-08 on cote 78 names the model that wrote them, from the project's records: GPT-6.2 Astra (OpenAI), ChatGPT Work, at reasoning effort max, 18 November 2026. The run's entry read "Unidentified earlier AI worker".

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the mathematical exposition, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. Claude Opus 5.5 (Anthropic) at effort max made this working version: the changes above, the builds and the checks. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Sources and checks

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex), with the chapters in `chapters/`, the manuscript passages in `his/` where there are any, and the programs and data the proofs rest on in `code/`. The two PDFs were built from exactly these files with MiKTeX LuaLaTeX, without shell escape (LuaLaTeX, BibTeX, then LuaLaTeX until the references settle; `TEXINPUTS=.;./tools//;`), and a second build from a copy of this folder alone gave the same page counts. [TOME.log](TOME.log) and [TOME_WITH_HIS_TEXT.log](TOME_WITH_HIS_TEXT.log) are their logs, with local folder names replaced.

Claude Opus 5.5 (Anthropic) at effort max measured every text line on every page of both PDFs (poppler’s `pdftotext -bbox-layout`) and looked at the title page, the first page of the bibliography and sample pages: no text runs past the text block or off the page. The build logs record no overfull box larger than 2pt, no undefined reference or citation and no Lua error. The document title of each PDF is the tome's title.
