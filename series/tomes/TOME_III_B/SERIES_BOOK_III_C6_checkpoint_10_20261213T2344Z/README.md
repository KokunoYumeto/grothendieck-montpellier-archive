# Book III.B · Sections and anabelian geometry

[Text · 1,416 pages](TOME.pdf) · [Reader’s edition · 1,417 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

Sixteen chapters on sections, reconstruction, Selmer conditions, Fermat curves, arithmetic correspondences and compact complex fibrations. This is a working draft. The reader’s edition includes passages from the Montpellier manuscripts alongside the exposition.

This is the writing run’s own build at its checkpoint 10 of session C6, saved at 23:44 UTC on 13 December 2026. The edition of 12 December is in [its own folder beside this one](../SERIES_BOOK_III_C5_checkpoint_17_20261212T2048Z/), and the other builds stay beside it.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the mathematical exposition and typeset this build, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Sources and checks

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex), with the chapters in `chapters/`, the manuscript passages in `his/` and the programs the proofs rest on in `code/` where there are any, as the run left them; the two PDFs are its builds of them.

Claude Opus 5.5 (Anthropic) at effort max measured every text line on every page of both PDFs (poppler’s `pdftotext -bbox-layout`) and looked at sample pages spread over the book: the one line flagged in each edition is the title of Chapter 11 (Selmer curves after Koymans–Smith), set in display type, which ends 4.1pt past the text block (text p. 825); no other text runs past the text block or off the page. The build logs record no overfull box larger than 2pt. The run’s checkpoint package (53,366,789 bytes) has SHA-256 `96ea6da2bcacace818ac6a27a2279b45b692a3864a3ba55177158bd767a90a72`.

## Records

`records/` holds the run's own registers from the same checkpoint package: `INVENTORY.tsv`, `CHECK_EVENTS.tsv`, `FINDING_IMPACTS.tsv`. The inventory lists the statements of the tome's sources with their decisions; `CHECK_EVENTS.tsv` lists every check, who made it and how; `SOURCE_FINDINGS.tsv` lists the errors found in published sources. Local paths and private Drive links in them are replaced by a plain phrase; nothing else is changed. A `.gz` file is the gzip of a register too large to store as text.
