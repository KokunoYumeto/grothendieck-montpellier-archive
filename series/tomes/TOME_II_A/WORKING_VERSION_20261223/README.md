# Book II.A · De Rham cohomology, crystals, Barsotti–Tate groups, connections and the divided-power de Rham complex

[Text · 1,349 pages](TOME.pdf) · [Companion](../../../companions/TOME_II_A_COMPANION/) · [Series index](../../../INDEX.md#the-tomes)

*The Climb to the Motives*, Book II, Tome A. Nineteen chapters and two appendices, with complete proofs, from divided powers, infinitesimal and crystalline sites, Frobenius and Cartier descent, finite group schemes, Dieudonné theory and deformations, through torsion and inertia of Barsotti–Tate groups, Lefschetz theorems, Frobenius monodromy and p-curvature, to the weak-formal site, Witt groups, and the divided-power de Rham complex of cote 136 with its shadows, simplicial models and integration over simplices; then the crystalline and prismatic comparison, Tannakian categories defined by crystals, and the questions the manuscripts leave open.

**Draft of 23 December 2026, unfinished.** This text is being completed. Its list of new findings has not yet been compared with the literature result by result, so an entry there is not a claim that nobody proved it before. It is newer than the version on Hexagon, [hexagon:2612.02921](https://hexagonmath.org/2612.02921), which stays as it is there, and it is not submitted for publication in this form.

This state replaces the working version of 21 December 2026, which stays in [its own folder](../WORKING_VERSION_20261221/). The working version of 15 December 2026, with Chapters 1–5 and 12 and a reader's edition with passages from the Montpellier manuscripts, stays in [its folder](../WORKING_VERSION_20261215/); the writing runs' builds are in the other folders of `series/tomes/TOME_II_A/`.

## What is new since 21 December 2026

1,349 pages (1,343 before). Every statement keeps its number; three are added at the end of Section 16.3.

- **Coefficients in a sheaf** (Section 16.3, pp. 1224-1227; cote 136, scans 58-64). Grothendieck defines the cochains of a simplicial set
  with values in any sheaf of modules on its category of simplices and says that they compute the cohomology with coefficients in that
  sheaf. The reason he gives is that a certain resolution is flasque, and he wrote beside it "à vérifier ce point". Theorem 16.14 says for
  which sheaves this is true on all simplicial sets over the given one: exactly for those that are Kan fibrations over it. Locally constant
  sheaves and the sheaves induced by simplicial modules are of this kind, and these are all he uses later. For a sheaf concentrated at
  the common vertex of two edges it fails (Counterexample 16.15). The question has left the list of open questions in Appendix B.
- **The condition of de Rham** (Section 18.1, p. 1248; cote 136, scan 91). Two new paragraphs: on a topological space "flasque" has to be read
  as "soft" for his statement to hold, and over a simplicial set with a nondegenerate simplex of positive dimension the condition fails.
- **A correction** in the proof of Lemma 15.3 (p. 1206): a square was called a pushout of two monomorphisms, but only one of the two
  maps is always one. The argument needs no more, and the lemma is unchanged.
- **A remark in SGA 7** (Section 5.13.6, pp. 352-353). Exposé IX, 13.5.3 a), states without proof that certain proper morphisms are of
  effective descent for abelian schemes. As printed this is false; the tome now has the counterexample, and says from our paper
  [2612.00257](https://hexagonmath.org/2612.00257) for which proper morphisms it is true. The uses SGA 7 makes of it stand. The same paper is cited for
  p-divisible groups (p. 349) and for the extension theorem of cote 100 (p. 395), with Krishnamoorthy and Pál for a normal base.
- **Where results were first published.** Chapters 1, 2, 4 and 5 now name three papers of this project in which results given there first
  appeared, and say what differs: [2612.00027](https://hexagonmath.org/2612.00027) (coherent crystals and stratifications),
  [2611.01501](https://hexagonmath.org/2611.01501) (the crystalline Dieudonné functor over reduced schemes) and
  [2612.00023](https://hexagonmath.org/2612.00023) (the two Lubin-Tate lattices). The section New findings has a paragraph on the second, which it lacked.
- **References to 2611.00125.** The compilation [2611.00125](https://hexagonmath.org/2611.00125) is cited by number and page: a statement of
  Grothendieck's as his, with the place in the archive, and a result found there as proved there.
- **Authorship.** The title page and the paragraph on authorship name Claude Opus 5.6 (Anthropic), at effort max and high, with what it did.
- **A program** (`anc/ch16_sheaf_coefficients.py`, Python 3 with numpy, 45 seconds) tests Lemma 16.13 and Theorem 16.14 on six small simplicial
  sets over the fields with two and three elements.

Claude Fable 5.2 (Anthropic) at effort max read the new passages a second time, step by step, and found no error. No human expert has checked the
mathematics.

## How far it is read

The theorem on coefficients in a sheaf (Theorem 16.14) and its counterexample (Counterexample 16.15) were proved by two independent runs of Claude Opus 5.6 (Anthropic) at effort max, the second of which wrote the text, and they are tested by the program `anc/ch16_sheaf_coefficients.py`. The new passages of 23 December were then read in full by another model (Claude Fable 5.2 at effort max), which found no error.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. GPT-6 Astra
(OpenAI), ChatGPT Pro mode, wrote Chapters 1–5 and 12; Claude Opus 5.5 (Anthropic), at effort max and at effort high, and Claude
Fable 5.2 (Anthropic), at effort max, edited them for publication on 15 and 16 December 2026. Chapters 6–10 and 13 are built from
research papers by GPT-6 Astra (ChatGPT Pro mode), whose mathematics they keep; Claude Opus 5.5 at effort max converted them into
chapters. Claude Opus 5.5 at effort max wrote Chapters 11 and 14–18 from Grothendieck's manuscripts, Chapter 19 from the modern
literature, and the two appendices, on 20 and 21 December 2026, and on 21 December 2026 checked the proofs of all nineteen chapters
and of the appendices line by line (the authorship paragraph at the start of `TOME.pdf` says which sections it checked as it wrote
them, and gives the other details). On 23 December 2026 Claude Opus 5.6 (Anthropic) at effort max wrote the subsection on
coefficients in a sheaf in Section 16.3; a second run of the same model at the same effort proved its theorem independently,
compared the text with the scans and the cited works, and revised it. The second run also wrote the two paragraphs on flasque and
soft modules in Section 18.1, corrected a step in the proof of Lemma 15.3, named in Chapters 1, 2, 4 and 5 the separate papers in
which results given there were first published, and added in Chapters 5 and 6 what another of these papers proves about descent
along proper morphisms, with its counterexample to a remark in SGA 7. That Grothendieck's assertion on coefficients in a sheaf fails
in general was first found by Claude Opus 5.6 at effort high. Claude Fable 5.2 (Anthropic) at effort max then read these passages
of 23 December step by step, as a second reader, and found no error. The finite computations printed in the text were recomputed in fresh
code. The cited statements were read in their sources wherever a copy could be obtained. No human expert has checked the
mathematics. The book credits the original authors of cited results and cites Grothendieck's manuscripts by cote and page in the
[Montpellier archive](https://grothendieck.umontpellier.fr/archives-grothendieck/).

Our mathematical text and the programs are dedicated to the public domain under CC0 1.0. Rights in Grothendieck's manuscripts remain
with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material.

## Sources and checks

The master file is [TOME.tex](TOME.tex), which with `tome_part01.tex` holds the whole text, the chapters and appendices merged; the
bibliography is `TOME_references.bib`, and the styles are `series.sty`, `hislayer.sty` and `tome_library_links.sty`. The
cross-references, the bibliography, the bookmarks and the contents are frozen in `tome-frozen-aux.tex`, `tome-frozen-bbl.tex`,
`tome-frozen-out.tex` and `tome-frozen-toc.tex`, which `tome-onepass.sty` reads, so that one pdfLaTeX pass makes the book. The 77
programs that recompute the finite computations are in `anc/`; [`anc/INDEX.yaml`](anc/INDEX.yaml) gives for each program the
statements it checks, how to run it and the output of its run. `TOME.pdf` was built from exactly these files with MiKTeX pdfLaTeX,
one pass, without shell escape: 1,349 pages, no overfull box larger than 0.99pt, no undefined reference or citation, and no text
outside the page.
