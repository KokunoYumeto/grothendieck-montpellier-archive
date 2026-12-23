# Book I.B · Group schemes, Picard schemes and abelian schemes

[Text · 96 pages](TOME.pdf) · [Reader’s edition · 97 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

**Correction, 23 December 2026.** Grothendieck's question in FGA, exposé 236, Remarque 3.4, had been answered before, for every prime, by M. Raynaud (« p-torsion » du schéma de Picard, *Astérisque* 64 (1979), 87–148: Théorème 4.1.3, Remarque 4.1.4 and Section 4.3). The example in Chapter 3 (Theorem 3.4, p. 51 of the text) is therefore not the first. The [draft of 23 December 2026](../WORKING_VERSION_20261223/) says so and says what the example adds.

Four chapters on invariant derivatives and Katz’s divisibility question, cyclic displays, deformations of classical Igusa surfaces and a free rank-eight quotient. This is a working version, unfinished. The reader’s edition adds an opening note.

This is the working version of 15 December 2026. It is made from the writing run's build at its checkpoint 7 of session C7, saved at 20:54 UTC on 14 December 2026, which is in [its own folder beside this one](../SERIES_BOOK_I_C7_checkpoint_07_20261214T2054Z/) with the run's registers. The chapters are the run's text; the changes are listed below.

## What is changed from the run's build

- **The bibliography.** In 37 entries the run's checking notes and other working text (who read a source, against which copy, with which result) are taken out; the bibliographic data stays. Another 37 fields, not printed but holding such notes, go to the records. Every changed field, with the text taken out and the text now printed, is in [`records/TOME_I_B_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv`](records/TOME_I_B_BIBLIOGRAPHY_NOTES_REMOVED_20261215.tsv).
- **The title page** is the series' title page: book, title and subject, the producer, "No human review" and the date of this version. In the text edition it is followed by the series' front note, in the reader's edition by the run's note on the manuscript passages.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the mathematical exposition, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. Claude Opus 5.5 (Anthropic) at effort max made this working version: the changes above, the builds and the checks. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Sources and checks

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex), with the chapters in `chapters/`, the manuscript passages in `his/` where there are any, and the programs and data the proofs rest on in `code/`. The two PDFs were built from exactly these files with MiKTeX LuaLaTeX, without shell escape (LuaLaTeX, BibTeX, then LuaLaTeX until the references settle; `TEXINPUTS=.;./tools//;`), and a second build from a copy of this folder alone gave the same page counts. [TOME.log](TOME.log) and [TOME_WITH_HIS_TEXT.log](TOME_WITH_HIS_TEXT.log) are their logs, with local folder names replaced.

Claude Opus 5.5 (Anthropic) at effort max measured every text line on every page of both PDFs (poppler’s `pdftotext -bbox-layout`) and looked at the title page, the first page of the bibliography and sample pages: no text runs past the text block or off the page. The build logs record no overfull box larger than 2pt, no undefined reference or citation and no Lua error. The document title of each PDF is the tome's title.
