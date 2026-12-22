# Book II.A · De Rham cohomology, crystals, Barsotti–Tate groups, connections and the divided-power de Rham complex

[Text · 1,343 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

*The Climb to the Motives*, Book II, Tome A. Nineteen chapters and two appendices, with complete proofs, from divided powers, infinitesimal and crystalline sites, Frobenius and Cartier descent, finite group schemes, Dieudonné theory and deformations, through torsion and inertia of Barsotti–Tate groups, Lefschetz theorems, Frobenius monodromy and p-curvature, to the weak-formal site, Witt groups, and the divided-power de Rham complex of cote 136 with its shadows, simplicial models and integration over simplices; then the crystalline and prismatic comparison, Tannakian categories defined by crystals, and the questions the manuscripts leave open. This is a working version.

**Unfinished.** This text is being completed. Its list of new findings has not yet been compared with the literature result by result, so an entry there is not a claim that nobody proved it before. It is not submitted for publication in this form (22 December 2026).

This is the working version of 21 December 2026, the text prepared as version 3 of
[hexagon:2612.02921](https://hexagonmath.org/2612.02921) (version 1 there is an earlier form). The working version of 15 December 2026,
with Chapters 1–5 and 12 and a reader's edition with passages from the Montpellier manuscripts, stays in
[its own folder](../WORKING_VERSION_20261215/); the writing runs' builds are in the other folders of `series/tomes/TOME_II_A/`.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. GPT-6 Astra
(OpenAI), ChatGPT Pro mode, wrote Chapters 1–5 and 12; Claude Opus 5.5 (Anthropic), at effort max and at effort high, and Claude
Fable 5.2 (Anthropic), at effort max, edited them for publication on 15 and 16 December 2026. Chapters 6–10 and 13 are built from
research papers by GPT-6 Astra (ChatGPT Pro mode), whose mathematics they keep; Claude Opus 5.5 at effort max converted them into
chapters. Claude Opus 5.5 at effort max wrote Chapters 11 and 14–18 from Grothendieck's manuscripts, Chapter 19 from the modern
literature, and the two appendices, on 20 and 21 December 2026, and on 21 December 2026 checked the proofs of all nineteen chapters
and of the appendices line by line (the authorship paragraph at the start of `TOME.pdf` says which sections it checked as it wrote
them, and gives the other details). The finite computations printed in the text were recomputed in fresh code. The cited statements
were read in their sources wherever a copy could be obtained. No human expert has checked the mathematics. The book credits the
original authors of cited results and cites Grothendieck's manuscripts by cote and page in the
[Montpellier archive](https://grothendieck.umontpellier.fr/archives-grothendieck/).

Our mathematical text and the programs are dedicated to the public domain under CC0 1.0. Rights in Grothendieck's manuscripts remain
with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material.

## Sources and checks

The master file is [TOME.tex](TOME.tex), with the chapters and appendices in `chapters/` and the bibliography in
`TOME_references.bib`. The programs that recompute the finite computations are in `code/`; [`code/INDEX.yaml`](code/INDEX.yaml) gives
for each program the statements it checks, how to run it and the output of its run. `TOME.pdf` was built from a copy of exactly these
files alone, with MiKTeX pdfLaTeX and BibTeX (`latexmk -pdf TOME.tex`), without shell escape. Every text line on every page was
measured: no text runs off the page. The build log records no overfull box larger than 0.99pt and no undefined reference or citation.
