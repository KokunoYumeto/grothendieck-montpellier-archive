# Book VI.B · Derivators

[Text · 3,078 pages](TOME.pdf) · [On Hexagon: 2612.02990](https://hexagonmath.org/2612.02990) · [Series index](../../../INDEX.md#the-tomes)

*The Pursuit of Stacks*, Book VI, Tome B. Sixty-seven chapters with complete proofs on Grothendieck's manuscript on derivators (chiefly cotes 157 and 158, with 105, 134 and 140) read against today's theory: excision and finite categorical models (disproving the manuscript's reverse-excision and total-asphericity claims), homotopy Kan extensions and coherent open–closed decompositions, recognition criteria and Cisinski localizers, sphere monoids and sequential presentation, primary infinite loop spaces and stable adjunction strings, locally constant coefficients, and the fixed-derivator relative Theorem A. This is a working version, unfinished.

This folder holds the finalized Hexagon deposit [hexagon:2612.02990](https://hexagonmath.org/2612.02990) (committed 16 December 2026; title page dated 15 December 2026). Compared with the 15 December draft (3,220 pages), it removes `SOURCE_FINDINGS_APPENDIX.tex` and findings on results the tome does not use; those entries are catalogued as rows `T6-*` in [KokunoYumeto/mathematical-errata](https://github.com/KokunoYumeto/mathematical-errata). The earlier working version of 15 December 2026, including the 3,249-page reader's edition with passages from the Montpellier manuscripts (`TOME_WITH_HIS_TEXT.pdf`) and the run's `code/` and `records/`, stays in [its own folder](../WORKING_VERSION_20261215/); the writing runs' builds are in the other folders of `series/tomes/TOME_VI_B/`.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the text and proofs in December 2026, from earlier research of GPT-6 Astra and of Claude Fable 5.2 (Anthropic) at effort max (whose papers on Hexagon are cited where used) and material assembled by Claude Opus 5.5 (Anthropic) at effort max. Claude Opus 5.5 (Anthropic) at effort max and Gemini 4 Neon (Google) at extra high effort prepared its editorial instructions; Claude Opus 5.5 at effort max edited the tome for publication on 16 December 2026 (front matter, bibliography and wording, inside statements and proofs as well). No human expert has checked the mathematics; none of it is formalized. The book credits the original authors of cited results and cites Grothendieck's manuscripts by cote and scan in the [Montpellier archive](https://grothendieck.umontpellier.fr/archives-grothendieck/).

Our mathematical text is dedicated to the public domain under CC0 1.0. Rights in Grothendieck's manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material.

## Sources and checks

The master file is [TOME.tex](TOME.tex) together with `tome_part01.tex`, `tome_part02.tex`, `tome_part03.tex`, `TOME_references.bib`, `series.sty`, `hislayer.sty`, `resultslibrary.sty`, `seriesnat.bst`, and the single-pass cross-reference files (`tome-onepass.sty` and `tome-frozen-{aux,bbl,out,toc}.tex`) used for the Hexagon pdfLaTeX build. `TOME.pdf` (3,078 pages) was compiled from these files with MiKTeX pdfLaTeX without shell escape (`overfull_max_pt` 1.95 pt, 0 undefined references, 0 missing characters).
