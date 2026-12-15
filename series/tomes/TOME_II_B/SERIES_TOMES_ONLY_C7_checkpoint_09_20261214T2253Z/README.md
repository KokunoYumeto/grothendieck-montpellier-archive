# Book II.B · Cycles and the standard conjectures

[Text · 1,572 pages](TOME.pdf) · [Reader’s edition · 1,576 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

Twenty-three chapters from cycles, correspondences and algebraic equivalence through Lefschetz operators, Picard–Albanese duality and pencils to ample variation and the standard conjectures, height pairings, local Chow groups and top cycles, and two appendices, the second of findings in published sources. This is a working draft. The reader’s edition includes passages from the Montpellier manuscripts alongside the exposition.

This is the writing run’s own build at its checkpoint 9 of session C7, saved at 22:53 UTC on 14 December 2026. The edition of 12 December is in [its own folder beside this one](../SERIES_TOMES_ONLY_C4_checkpoint_07_20261212T0150Z/), and the other builds stay beside it.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the mathematical exposition and typeset this build, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Sources and checks

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex), with the chapters in `chapters/`, the manuscript passages in `his/` and the programs the proofs rest on in `code/` where there are any, as the run left them, except that the address of an upload of a work still in copyright was removed from `TOME_references.bib`; the two PDFs are its builds of them.

Claude Opus 5.5 (Anthropic) at effort max measured every text line on every page of both PDFs (poppler’s `pdftotext -bbox-layout`) and looked at sample pages spread over the book: no text runs past the text block or off the page. The build logs record no overfull box larger than 2pt. The run’s checkpoint package (55,571,357 bytes) has SHA-256 `2b304cf1d01e5f5bf2f9a4c53a4c4b6b13ca195cf216c594f172e6b6c26d9e31`.

## Records

`records/` holds the run's own registers from the same checkpoint package: `INVENTORY.tsv.gz`, `CHECK_EVENTS.tsv`, `SOURCE_FINDINGS.tsv`, `GLOSSARY.tsv`, `STYLE.md`. The inventory lists the statements of the tome's sources with their decisions; `CHECK_EVENTS.tsv` lists every check, who made it and how; `SOURCE_FINDINGS.tsv` lists the errors found in published sources, `GLOSSARY.tsv` the tome's terms and notation and `STYLE.md` its conventions. Local paths and private Drive links in them are replaced by a plain phrase; nothing else is changed. A `.gz` file is the gzip of a register too large to store as text.
