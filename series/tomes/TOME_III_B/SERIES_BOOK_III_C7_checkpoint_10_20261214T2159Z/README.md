# Book III.B · Sections and anabelian geometry

[Text · 1,520 pages](TOME.pdf) · [Reader’s edition · 1,522 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

Thirty chapters on sections, effective points, Kummer completions, reconstruction from topoi, Selmer sections and finite tests, cubic and quartic descent, Fermat sections, arithmetic correspondences and compact complex fibrations, and an appendix of findings in published sources. This is a working draft. The reader’s edition includes passages from the Montpellier manuscripts alongside the exposition.

This is the writing run’s own build at its checkpoint 10 of session C7, saved at 21:59 UTC on 14 December 2026. The edition of 12 December is in [its own folder beside this one](../SERIES_BOOK_III_C5_checkpoint_17_20261212T2048Z/), and the other builds stay beside it.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the mathematical exposition and typeset this build, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Sources and checks

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex), with the chapters in `chapters/`, the manuscript passages in `his/` and the programs the proofs rest on in `code/` where there are any, as the run left them; the two PDFs are its builds of them.

Claude Opus 5.5 (Anthropic) at effort max measured every text line on every page of both PDFs (poppler’s `pdftotext -bbox-layout`) and looked at sample pages spread over the book: no text runs past the text block or off the page. The build logs record no overfull box larger than 2pt. The run’s checkpoint package (63,991,900 bytes) has SHA-256 `c67caa57ff89f9a50c74b55d5a93d9f7bfadfaccc06768ad566d8acd33bb537d`.

## Records

`records/` holds the run's own registers from the same checkpoint package: `INVENTORY.tsv`, `CHECK_EVENTS.tsv`, `SOURCE_FINDINGS.tsv`, `FINDING_IMPACTS.tsv`, `GLOSSARY.tsv`, `STYLE.md`. The inventory lists the statements of the tome's sources with their decisions; `CHECK_EVENTS.tsv` lists every check, who made it and how; `SOURCE_FINDINGS.tsv` lists the errors found in published sources, `GLOSSARY.tsv` the tome's terms and notation and `STYLE.md` its conventions. Local paths and private Drive links in them are replaced by a plain phrase; nothing else is changed. A `.gz` file is the gzip of a register too large to store as text.
