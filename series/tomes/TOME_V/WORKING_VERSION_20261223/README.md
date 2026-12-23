# Book V · Tame topology and finite figures: draft of 23 December 2026

[Text · 1,499 pages](TOME.pdf) · [On Hexagon: 2612.03195](https://hexagonmath.org/2612.03195) · [Companion · 22 pages](../../../companions/TOME_V_COMPANION/) · [Series index](../../../INDEX.md#the-tomes)

*The Crossing of Tame Country*, Book V. Sixty-six chapters with complete proofs on Grothendieck's tame topology and his geometry of forms (chiefly cotes 156-1 to 156-9 and 151): reconstruction of spaces from strata, tubes, neighborhoods and incidence data, descent in the sheaf $\infty$-topos, the normal restriction maps for the successor diagram of Grothendieck's tubes in sheaf topoi (the question raised in [hexagon:2611.00125](https://hexagonmath.org/2611.00125), Section 74), forward tameness and Hurewicz circle maps, period comparisons and CM horizontal jets, Masser's CM Eisenstein formula (factor of 3 in the exceptional case $D=3d^2$), McCord's weak equivalence for arbitrary posets, Jenča's existence conjecture, and Grothendieck's finite figures, magazines, ateliers, supports and *lieux*, and the four versions of his *Analysis situs*. This is a working version, unfinished.

**Draft of 23 December 2026.** It is newer than the version on Hexagon, [hexagon:2612.03195](https://hexagonmath.org/2612.03195), which stays as it is there, and it is not submitted for publication in this form. The finalized Hexagon deposit of 17 December 2026 (title page dated 15 December 2026) stays in [its own folder](../WORKING_VERSION_20261217/), and the working version of 15 December 2026, with the 1,628-page reader's edition with passages from the Montpellier manuscripts (`TOME_WITH_HIS_TEXT.pdf`) and the run's `code/` and `records/`, in [its folder](../WORKING_VERSION_20261215/); the writing runs' builds are in the other folders of `series/tomes/TOME_V/`. The 22-page companion in [series/companions/TOME_V_COMPANION/](../../../companions/TOME_V_COMPANION/) ([hexagon:2612.03221](https://hexagonmath.org/2612.03221)) gives the page numbers of the version of 17 December.

## What is new in this draft

This draft of 23 December 2026 (1,499 pages) replaces the version dated 15 December 2026.
- A single page, New findings, lists nine results for which we found no earlier source; where a part was known before, the page says so. It replaces a list of 73 items. The abstract is new.
- A new last chapter compares the four versions of Grothendieck's *Analysis situs*. The first version lacks an axiom, as a public repository of Lean proofs was the first to show; the second and the fourth are mirror images.
- A question the earlier version left open is answered: adding the final gluing axiom to the first version does not give least carriers (a model with eight figures, from the same repository). For the periods of abelian varieties a theorem announced in December 2026 is named from which the remaining equality would follow.
- 59 statements now say where they also appear in our own papers, with number and page. Credits to other authors were added.

## How far it is read

Claude Opus 5.6 made the changes of 23 December at effort high (it wrote the new chapter at effort max). A second run of the
same model at effort high read them: every proof of the new chapter, the counterexamples on the page New findings, and 30 of the 59 references to our own papers
in content. It did not follow all of the proof on undecidable cycles or of the one on eleven functors, read the 1986 notes in transcription only, and did
not check the announced theorem on periods. The other proofs of the book were not followed in this revision. No human has checked the mathematics.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the text and proofs in December 2026, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. Claude Opus 5.5 (Anthropic) at effort max and at effort high and Claude Fable 5.2 (Anthropic) at effort max edited it for publication on 15 and 16 December 2026 (front matter, bibliography and wording, inside statements and proofs as well). Claude Opus 5.6 (Anthropic) at effort high revised it on 23 December 2026: it named our earlier papers where their results occur, wrote the abstract and the page New findings anew after a search of the literature, answered a question that Chapter 38 had left open, and added Chapter 66, which it had written at effort max on 22 December. Several proofs rest on finite computations (programs kept in [WORKING_VERSION_20261215/code/](../WORKING_VERSION_20261215/code/)). No human expert has checked the mathematics; none of it is formalized. The book credits the original authors of cited results and cites Grothendieck's manuscripts by cote and scan in the [Montpellier archive](https://grothendieck.umontpellier.fr/archives-grothendieck/).

Our mathematical text is dedicated to the public domain under CC0 1.0. Rights in Grothendieck's manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material.

## Sources and checks

The master file is [TOME.tex](TOME.tex) together with `tome_part01.tex`, `TOME_references.bib`, `series.sty`, `hislayer.sty` and `seriesnat.bst`. `TOME.pdf` (1,499 pages) was compiled from these files with MiKTeX pdfLaTeX without shell escape (pdfLaTeX, BibTeX and three more pdfLaTeX passes): largest overfull box 1.57pt, no undefined references or citations, no missing characters.
