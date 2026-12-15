# Book III.A · The Galois action on the tower

[Text · 1,109 pages](TOME.pdf) · [Reader’s edition · 1,110 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

Fourteen chapters from arithmetic quotients and pro-two images through relative characters, complex multiplication and period identities, finite braid quotients and GT-shadows to relation IV and Lochak’s question, and an appendix of findings in published sources. This is a working version, unfinished. The reader’s edition adds an opening note.

This is the working version of 15 December 2026. It is made from the writing run's build at its checkpoint 10 of session C7, saved at 21:59 UTC on 14 December 2026, which is in [its own folder beside this one](../SERIES_BOOK_III_C7_checkpoint_10_20261214T2159Z/) with the run's registers. The chapters are the run's text; the changes are listed below.

## What is changed from the run's build

- **The bibliography.** In 49 entries the run's checking notes and other working text (who read a source, against which copy, with which result) are taken out, or its working terms put in plain words; the bibliographic data stays. Another 62 fields, not printed but holding such notes, go to the records. Notes that also state a finding about the source itself (an error or a misprint in it) were decided one by one; such findings stay printed. Three entries that cited the project's own unpublished material are rewritten to say what it is. Every changed field, with the text taken out and the text now printed, is in [`records/TOME_III_A_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv`](records/TOME_III_A_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv).
- **The title page** is the series' title page: book, title and subject, the producer, "No human review" and the date of this version. In the text edition it is followed by the series' front note, in the reader's edition by the run's note on the manuscript passages.
- **A support file of the reader's edition.** `archive_links.lua`, which `archive.sty` loads by name, is added at the top of this folder: the archive books' Lua companion of `archive.sty`, the same file as [raw/clean_book/II/books/archive_links.lua](../../../../raw/clean_book/II/books/archive_links.lua). The run's own build loaded a version of it, as the audit line in its log shows, but its checkpoint package did not keep it. Without it the reader's edition builds with an error at every archive mark.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the mathematical exposition, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. Claude Opus 5.5 (Anthropic) at effort max made this working version: the changes above, the builds and the checks. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Sources and checks

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex), with the chapters in `chapters/`, the manuscript passages in `his/` where there are any, and the programs and data the proofs rest on in `code/`. The two PDFs were built from exactly these files with MiKTeX LuaLaTeX, without shell escape (LuaLaTeX, BibTeX, then LuaLaTeX until the references settle; `TEXINPUTS=.;./tools//;`), and a second build from a copy of this folder alone gave the same page counts. [TOME.log](TOME.log) and [TOME_WITH_HIS_TEXT.log](TOME_WITH_HIS_TEXT.log) are their logs, with local folder names replaced.

Claude Opus 5.5 (Anthropic) at effort max measured every text line on every page of both PDFs (poppler’s `pdftotext -bbox-layout`) and looked at the title page, the first page of the bibliography and sample pages: no text runs past the text block or off the page. The build logs record no overfull box larger than 2pt, no undefined reference or citation and no Lua error. The document title of each PDF is the tome's title.
