# Book IV · Combinatorial geometry: draft of 23 December 2026

[Text · 2,114 pages](TOME.pdf) · [On Hexagon: 2612.03003](https://hexagonmath.org/2612.03003) · [Companion · 23 pages](../../../companions/TOME_IV_COMPANION/) · [Series index](../../../INDEX.md#the-tomes)

*The Detour through Combinatorial Geometry*, Book IV. Fifty-three chapters and two appendices (*Finite sign quotients and polyhedral actions*; *Editorial glossary and notation*), with proofs, on Grothendieck's notes on figures (cotes 67 to 88, 91, 93, 94, 97, 119 and 154): the recognition of a cell complex from its flags, pairs of triangulations with the same vertices, regular polygons and polyhedra over rings and finite fields, vectors that belong to a basis and Farey complexes, arrangements of pseudolines, convolution on groups, conformal surgery on Riemann surfaces, three-point covers and the search for rational points, quadratic forms and quaternion algebras, connections and uniformization, three-nets and the lines on a cubic surface, and polygons with given areas. This is a working version, unfinished.

**Draft of 23 December 2026.** It revises the work in progress of 21 December 2026 (2,151 pages) that is on Hexagon as [hexagon:2612.03003](https://hexagonmath.org/2612.03003), which stays as it is there. The finalized text of 16 December 2026 (1,491 pages, title page dated 15 December 2026) stays in [its own folder](../WORKING_VERSION_20261216/), and the working version of 15 December 2026, with the 1,671-page reader's edition with passages from the Montpellier manuscripts (`TOME_WITH_HIS_TEXT.pdf`) and the run's `code/` and `records/`, in [its folder](../WORKING_VERSION_20261215/); the writing runs' builds are in the other folders of `series/tomes/TOME_IV/`. The 23-page companion in [series/companions/TOME_IV_COMPANION/](../../../companions/TOME_IV_COMPANION/) ([hexagon:2612.03233](https://hexagonmath.org/2612.03233)) gives the page numbers of the text of 16 December.

## What is new in this draft

This draft of 23 December 2026 (2,114 pages) replaces the version dated 21 December 2026 (2,151 pages), which is on Hexagon.
- A single page, New findings, lists nine results for which we found no earlier source; where a part was known before, the page says so. It replaces a list of 377 items. The abstract is new.
- 153 statements now say where they also appear in our own papers, with number and page.
- The test on four lines for arrangements of lines is credited to Gelfand, Rybnikov and Stone, whose theorem contains it; the book adds a direct proof and the answer to Grothendieck's question.
- Our own papers are cited in their current public versions. One withdrawn paper is no longer cited.
- The compilation [hexagon:2611.00125](https://hexagonmath.org/2611.00125) is cited by number and page.

## How far it is read

Claude Opus 5.6 made the changes of 23 December at effort high, and a second run of the same model at the same effort read them. For the nine results on
the page New findings it compared the page with the theorems, followed the proofs of three (units, Farey groups, polynomials) and tested two by program; it did not go through the other
proofs line by line. Of the 153 references to our own papers it checked every number and page and compared 47 in content. The other proofs of the book were not followed in this
revision. No human has checked the mathematics.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the core of the text and proofs in December 2026, from material assembled by Claude Opus 5.5 (Anthropic) at effort max, with corrections by Claude Opus 5.5 at effort max credited where they occur. GPT-6.3 Astra (OpenAI), in Codex, at reasoning effort max, wrote Chapters 50 and 51 and further sections with their programs, proved further results and edited the integrated text, up to 21 December 2026; the book's section Authorship says which. Claude Opus 5.5 (Anthropic) at effort max and at effort high and Claude Fable 5.2 (Anthropic) at effort max edited this text for publication on 15 and 16 December 2026 (front matter, bibliography and wording, inside statements and proofs as well); on 16 December Claude Opus 5.5 at effort max read the front matter whole and checked passages flagged by scripted searches. Claude Opus 5.6 (Anthropic) at effort high revised it on 23 December 2026: it wrote the abstract and the page New findings anew after a search of the literature, named our earlier papers at the statements that also appear in them, and changed references. One chapter uses as theorems the unrefereed statements of L. Alpöge and a collaborator (7 December 2026), and some results rest on cited AI-written preprints. Several proofs rest on finite computations, which the text describes. Lean proofs of three statements are public; the book names them. No human has checked the mathematics. The book credits the original authors of cited results and cites Grothendieck's manuscripts by cote and scan in the [Montpellier archive](https://grothendieck.umontpellier.fr/archives-grothendieck/).

Our mathematical text is dedicated to the public domain under CC0 1.0. Rights in Grothendieck's manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material.

## Sources and checks

The master file is [TOME.tex](TOME.tex) together with `tome_part01.tex`, `tome_part02.tex`, `TOME_references.bib`, `series.sty`, `hislayer.sty` and `seriesnat.bst`. `TOME.pdf` (2,114 pages) was compiled from these files with MiKTeX pdfLaTeX without shell escape (pdfLaTeX, BibTeX and three more pdfLaTeX passes): largest overfull box 0.69pt, no undefined references or citations, no missing characters.
