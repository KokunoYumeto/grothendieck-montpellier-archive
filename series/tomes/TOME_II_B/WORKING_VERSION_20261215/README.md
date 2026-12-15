# Book II.B · Cycles and the standard conjectures

[Text · 1,507 pages](TOME.pdf) · [Reader’s edition · 1,513 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

Twenty-three chapters from cycles, correspondences and algebraic equivalence through Lefschetz operators, Picard–Albanese duality and pencils to ample variation and the standard conjectures, height pairings, local Chow groups and top cycles, and two appendices, the second of findings in published sources. This is a working version, unfinished. The reader’s edition includes passages from the Montpellier manuscripts alongside the exposition.

This is the working version of 15 December 2026. It is made from the writing run's build at its checkpoint 9 of session C7, saved at 22:53 UTC on 14 December 2026, which is in [its own folder beside this one](../SERIES_TOMES_ONLY_C7_checkpoint_09_20261214T2253Z/) with the run's registers. The chapters are the run's text; the changes are listed below.

## What is changed from the run's build

- **The bibliography.** In 565 entries the run's checking notes and other working text (who read a source, against which copy, with which result) are taken out, or its working terms put in plain words; the bibliographic data stays. Another 41 fields, not printed but holding such notes, go to the records. Notes that also state a finding about the source itself (an error or a misprint in it) were decided one by one; such findings stay printed. Every changed field, with the text taken out and the text now printed, is in [`records/TOME_II_B_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv`](records/TOME_II_B_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv).
- **The title page** is the series' title page: book, title and subject, the producer, "No human review" and the date of this version. In the text edition it is followed by the series' front note, in the reader's edition by the run's note on the manuscript passages.
- **Addresses.** Addresses of copies of books put online by others are not printed: in 14 bibliography entries the address field goes and the note says so; in nine other places the address is replaced by "(the address of the copy read is not printed)". Every citation stays.
- One sentence of the authorship page names the English SGA by what it is instead of by the repository's short name.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the mathematical exposition, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. Claude Opus 5.5 (Anthropic) at effort max made this working version: the changes above, the builds and the checks. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Sources and checks

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex), with the chapters in `chapters/`, the manuscript passages in `his/` where there are any, and the programs and data the proofs rest on in `code/`. The two PDFs were built from exactly these files with MiKTeX LuaLaTeX, without shell escape (LuaLaTeX, BibTeX, then LuaLaTeX until the references settle; `TEXINPUTS=.;./tools//;`), and a second build from a copy of this folder alone gave the same page counts. [TOME.log](TOME.log) and [TOME_WITH_HIS_TEXT.log](TOME_WITH_HIS_TEXT.log) are their logs, with local folder names replaced.

Claude Opus 5.5 (Anthropic) at effort max measured every text line on every page of both PDFs (poppler’s `pdftotext -bbox-layout`) and looked at the title page, the first page of the bibliography and sample pages: no text runs past the text block or off the page. The build logs record no overfull box larger than 2pt, no undefined reference or citation and no Lua error. The document title of each PDF is the tome's title.
