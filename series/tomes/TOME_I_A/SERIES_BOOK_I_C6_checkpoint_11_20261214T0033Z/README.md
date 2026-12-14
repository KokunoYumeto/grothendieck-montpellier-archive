# Book I.A · Local algebra and schemes

[Text · 904 pages](TOME.pdf) · [Reader’s edition · 908 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

Fourteen chapters from local algebra and schemes to relative tensor operations and finite covering categories, and a chapter of findings in the sources. This is a working draft. The reader’s edition includes passages from the Montpellier manuscripts alongside the exposition.

This is the writing run’s own build at its checkpoint 11 of session C6, saved at 00:33 UTC on 14 December 2026. The edition of 12 December is in [its own folder beside this one](../SERIES_BOOK_I_C4_checkpoint_14_20261212T1540Z/), and the other builds stay beside it.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the mathematical exposition and typeset this build, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Sources and checks

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex), with the chapters in `chapters/`, the manuscript passages in `his/` and the programs the proofs rest on in `code/` where there are any, as the run left them, except that the address of an upload of a work still in copyright was removed from `code/add_depth_source_access.py`; the two PDFs are its builds of them.

Claude Opus 5.5 (Anthropic) at effort max measured every text line on every page of both PDFs (poppler’s `pdftotext -bbox-layout`) and looked at sample pages spread over the book: no text runs past the text block or off the page. The build logs record no overfull box larger than 2pt. The run’s checkpoint package (20,300,168 bytes) has SHA-256 `de6aa668a7c6d4b43b3f363b400fa150664b0f306e58e2d29e3983e66a70b0f8`.

## Records

`records/` holds the run's own registers from the same checkpoint package: `INVENTORY.tsv`, `CHECK_EVENTS.tsv`, `SOURCE_FINDINGS.tsv`. The inventory lists the statements of the tome's sources with their decisions; `CHECK_EVENTS.tsv` lists every check, who made it and how; `SOURCE_FINDINGS.tsv` lists the errors found in published sources. Local paths and private Drive links in them are replaced by a plain phrase; nothing else is changed. A `.gz` file is the gzip of a register too large to store as text.
