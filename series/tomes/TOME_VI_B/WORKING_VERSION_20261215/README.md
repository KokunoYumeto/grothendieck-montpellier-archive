# Book VI.B · Derivators

[Text · 3,220 pages](TOME.pdf) · [Reader’s edition · 3,249 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

Sixty-seven chapters on derivators, excision and finite categorical models, homotopy Kan extensions, coefficients, test categories, cofibrations and Grothendieck’s questions in the manuscript, and an appendix of findings in published sources. This is a working version, unfinished. The reader’s edition includes passages from the Montpellier manuscripts alongside the exposition.

This is the working version of 15 December 2026. It is made from the writing run's build at its checkpoint 7 of session C9, saved at 22:24 UTC on 14 December 2026, which is in [its own folder beside this one](../SERIES_BOOK_VI_C9_checkpoint_07_20261214T2224Z/) with the run's registers. The chapters are the run's text; the changes are listed below.

## What is changed from the run's build

- **The bibliography.** In one entry the run's checking notes and other working text (who read a source, against which copy, with which result) are taken out; the bibliographic data stays. Every changed field, with the text taken out and the text now printed, is in [`records/TOME_VI_B_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv`](records/TOME_VI_B_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv).
- **The title page** is the series' title page: book, title and subject, the producer, "No human review" and the date of this version. In the text edition it is followed by the series' front note, in the reader's edition by the run's note on the manuscript passages.
- **Addresses.** Addresses of copies of books put online by others are not printed: in two bibliography entries the address field goes and the note says so; in seven other places the address is replaced by "(the address of the copy read is not printed)". Every citation stays. The same phrase replaces such an address in two places in `code/`, in the programs that list the sources read.
- **A support file of the reader's edition.** `archive_links.lua`, which `archive.sty` loads by name, is added at the top of this folder: the archive books' Lua companion of `archive.sty`, the same file as [raw/clean_book/II/books/archive_links.lua](../../../../raw/clean_book/II/books/archive_links.lua). The run's own build loaded a version of it, as the audit line in its log shows, but its checkpoint package did not keep it. Without it the reader's edition builds with an error at every archive mark.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the mathematical exposition, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. Claude Opus 5.5 (Anthropic) at effort max made this working version: the changes above, the builds and the checks. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Sources and checks

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex), with the chapters in `chapters/`, the manuscript passages in `his/` where there are any, and the programs and data the proofs rest on in `code/`. Two data files of `code/` larger than 25 MiB are not here: `code/c6_four_by_four_transfer_independent/target_217_census.json` (46,606,650 bytes, SHA-256 `a735c2ec3d4dd0b6ad0937e21384cf91cccc944aa8d2f4b342c26cb29bf36f25`), `code/c6_four_state_four_rows/certificates.json` (32,069,289 bytes, SHA-256 `32c97425a39d1742b4dc00be8d8147aa0ba6af418c50fd1f46e918c990c249f0`). The two PDFs were built from exactly these files with MiKTeX LuaLaTeX, without shell escape (LuaLaTeX, BibTeX, then LuaLaTeX until the references settle; `TEXINPUTS=.;./tools//;`), and a second build from a copy of this folder alone gave the same page counts. [TOME.log](TOME.log) and [TOME_WITH_HIS_TEXT.log](TOME_WITH_HIS_TEXT.log) are their logs, with local folder names replaced.

Claude Opus 5.5 (Anthropic) at effort max measured every text line on every page of both PDFs (poppler’s `pdftotext -bbox-layout`) and looked at the title page, the first page of the bibliography and sample pages: no text runs past the text block or off the page. The build logs record no overfull box larger than 2pt, no undefined reference or citation and no Lua error. The document title of each PDF is the tome's title.
