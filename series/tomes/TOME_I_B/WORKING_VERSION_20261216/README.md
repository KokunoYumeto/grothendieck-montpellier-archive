# Book I.B · Group schemes, Picard schemes and abelian schemes

[Text · 94 pages](TOME.pdf) · [On Hexagon: 2612.01820](https://hexagonmath.org/2612.01820) · [Series index](../../../INDEX.md#the-tomes)

**Correction, 23 December 2026.** Grothendieck's question in FGA, exposé 236, Remarque 3.4, had been answered before, for every prime, by M. Raynaud (« p-torsion » du schéma de Picard, *Astérisque* 64 (1979), 87–148: Théorème 4.1.3, Remarque 4.1.4 and Section 4.3). The example in Chapter 3 (Theorem 3.4, p. 50) is therefore not the first. The [draft of 23 December 2026](../WORKING_VERSION_20261223/) says so and says what the example adds.

*Through the Trenches of the Elements*, Book I, Tome B. Four of twelve planned chapters, fifty statements with complete proofs: sharp bounds for Katz's divisibility question on invariant derivatives of one-dimensional formal groups (Chapter 1), cyclic displays and their Cartier duals (Chapter 2), marked deformations of the classical Igusa surface and their torsion Picard schemes (Chapter 3), and the minimum degree of a free rank-eight Heisenberg quotient (Chapter 4). A section *New findings* lists the new results with the pages of their proofs; the plan names the eight chapters still to be written. This is a working version, unfinished.

This folder holds the finalized Hexagon deposit [hexagon:2612.01820](https://hexagonmath.org/2612.01820) (committed 16 December 2026 at 00:50 UTC; title page dated 15 December 2026). Compared with the 15 December draft (96 pages), the 16 December proofread defines the Honda formal group where Chapter 1 first uses it and shortens or removes three working-check remarks. The earlier working version of 15 December 2026, including the 97-page reader's edition (`TOME_WITH_HIS_TEXT.pdf`, which adds an opening note only) and `code/` and `records/`, stays in [its own folder](../WORKING_VERSION_20261215/); the writing runs' builds are in the other folders of `series/tomes/TOME_I_B/`.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the text and proofs in December 2026, from material assembled by Claude Opus 5.5 (Anthropic) at effort max. Claude Opus 5.5 (Anthropic) at effort max and at effort high and Claude Fable 5.2 (Anthropic) at effort max edited it for publication on 15 December 2026 (removing references to working files and run records, ordering front matter and bibliography); on 16 December Claude Opus 5.5 at effort max added the Honda formal group definition and cleaned the three checking remarks. No human expert has checked the mathematics; none of it is formalized. The book credits the original authors of cited results and cites Grothendieck's manuscripts by cote and page in the [Montpellier archive](https://grothendieck.umontpellier.fr/archives-grothendieck/).

Our mathematical text is dedicated to the public domain under CC0 1.0. Rights in Grothendieck's manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material.

## Sources and checks

The master file is [TOME.tex](TOME.tex), with modular chapter sources in `chapters/`, front matter (`TOME_PREAMBLE.tex`, `PLAN_OF_TOME.tex`, `NEW_FINDINGS.tex`, `RESULTS_INDEX.tex`, `ADMITTED_CONTENT.tex`), `TOME_references.bib`, `series.sty`, and `hislayer.sty` (comment-stripped Hexagon publication sources). `TOME.pdf` (94 pages) was compiled from these files with MiKTeX pdfLaTeX and BibTeX without shell escape (`overfull_max_pt` 0.22 pt, 0 undefined references, 0 missing characters).
