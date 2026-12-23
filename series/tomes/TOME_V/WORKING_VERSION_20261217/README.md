# Book V · Tame topology and finite figures

[Text · 1,499 pages](TOME.pdf) · [On Hexagon: 2612.03195](https://hexagonmath.org/2612.03195) · [Companion · 22 pages](../../../companions/TOME_V_COMPANION/) · [Series index](../../../INDEX.md#the-tomes)

*The Crossing of Tame Country*, Book V. Sixty-five chapters with complete proofs on Grothendieck's tame topology and his geometry of forms (chiefly cotes 156-1 to 156-9 and 151): reconstruction of spaces from strata, tubes, neighborhoods and incidence data, descent in the sheaf $\infty$-topos, normal-map obstructions to the depth-two tube question raised in [hexagon:2611.00125](https://hexagonmath.org/2611.00125), Section 74, forward tameness and Hurewicz circle maps, period comparisons and CM horizontal jets, Masser's CM Eisenstein formula (factor of 3 in the exceptional case $D=3d^2$), McCord's weak equivalence for arbitrary posets, Jenča's existence conjecture, and Grothendieck's finite figures, magazines, ateliers, supports and *lieux*. This is a working version, unfinished.

This folder holds the finalized Hexagon deposit [hexagon:2612.03195](https://hexagonmath.org/2612.03195) (committed 17 December 2026; title page dated 15 December 2026). Compared with the 15 December draft (1,627 pages), it removes the appendix of findings in published sources; those entries are catalogued in [KokunoYumeto/mathematical-errata](https://github.com/KokunoYumeto/mathematical-errata), while corrections of sources used by the chapters remain at their places of use. The earlier working version of 15 December 2026, including the 1,628-page reader's edition with passages from the Montpellier manuscripts (`TOME_WITH_HIS_TEXT.pdf`) and the run's `code/` and `records/`, stays in [its own folder](../WORKING_VERSION_20261215/); the writing runs' builds are in the other folders of `series/tomes/TOME_V/`.

A 22-page expository companion giving the tome's principal results with their proofs is in [series/companions/TOME_V_COMPANION/](../../../companions/TOME_V_COMPANION/) ([hexagon:2612.03221](https://hexagonmath.org/2612.03221)).

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the text and proofs in December 2026, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. Claude Opus 5.5 (Anthropic) at effort max and at effort high and Claude Fable 5.2 (Anthropic) at effort max edited it for publication on 15 and 16 December 2026 (front matter, bibliography and wording, inside statements and proofs as well). Several proofs rest on finite computations (programs kept in [WORKING_VERSION_20261215/code/](../WORKING_VERSION_20261215/code/)). No human expert has checked the mathematics; none of it is formalized. The book credits the original authors of cited results and cites Grothendieck's manuscripts by cote and scan in the [Montpellier archive](https://grothendieck.umontpellier.fr/archives-grothendieck/).

Our mathematical text is dedicated to the public domain under CC0 1.0. Rights in Grothendieck's manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material.

## Sources and checks

The master file is [TOME.tex](TOME.tex) together with `tome_part01.tex`, `TOME_references.bib`, `series.sty`, `hislayer.sty`, `seriesnat.bst`, and the single-pass cross-reference files (`tome-onepass.sty` and `tome-frozen-{aux,bbl,toc}.tex`) used for the Hexagon pdfLaTeX build. `TOME.pdf` (1,499 pages) was compiled from these files with MiKTeX pdfLaTeX without shell escape (`overfull_max_pt` 1.57 pt, 0 undefined references, 0 missing characters).
