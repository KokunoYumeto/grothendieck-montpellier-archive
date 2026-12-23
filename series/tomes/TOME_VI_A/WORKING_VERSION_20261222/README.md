# Book VI.A · ∞-groupoids, test categories, and homotopy types over a ring, after Grothendieck's *Pursuing Stacks* (draft)

[Text · 733 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

> **Draft of 23 December 2026, fourth state, unfinished.** The book is being completed. This text covers a part of the notes and of the results that belong to
> it, and it has not been proofread as a whole. It is not on Hexagon. It replaces the [third state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/b76e1f6b7583d85e5afe3c7d7aa3859b0af95199/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) of 22 December; the [first state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/9b43d18f6e769a8530845dee0e0e6a63f601c675/series/tomes/TOME_VI_A/WORKING_VERSION_20261222)
> had several statements that were wrong or were given without their sources.

*The Pursuit of Stacks*, Book VI, Tome A. Nineteen chapters, with proofs, on *Pursuing Stacks* and the notes around it: the ∞-groupoids of the letter to Quillen and the homotopy hypothesis for every coherator, the letters to Breen, test categories and modelizers, contractibility, basic localizers, asphericity, abelianization and linearization, homotopy types over a ring, finite models, and the first axioms for derivators; before them the earlier notes on adjoint functors, gluing, fibred categories and topoi, on conversations with Quillen and on Gr-categories. The survey of Book VI of
4 December 2026 stays in [its own folder](../../../first_versions/VI_The_Pursuit_of_Stacks/VI_STACKS_FINAL_20261204T1615Z/). Tome B of the same book is
about the later manuscript on derivators.

## What is new in the fourth state

- **Chapters 1 to 3 are new.** They take the place of a part of the old first chapter, and the later chapters have moved up by three numbers.
  - Chapter 1, adjoint functors, comonads and descent: when an object can be recovered from its image under a functor with an adjoint (the theorem of Cartier and Beck, Theorem 1.11), topoi of coalgebras, gluing along two functors, standard resolutions, representable functors.
  - Chapter 2, quotient categories and gluing: Grothendieck's statement of the theorem of Artin and Cartier needs one more hypothesis (Correction 2.8). The extension by zero from the open part need not exist when the restriction to the closed part does (Theorem 2.15).
  - Chapter 3, fibred categories: the cartesian sections of a fibred topos form a topos, with a proof that there is a small generating family (Theorem 3.11). The left adjoint that he uses need not exist (Correction 3.13). The fibred category with the opposite fibres can be described without a choice of inverse images (Proposition 3.6).
- **Chapter 6, Gr-categories.** Products of finite families in a symmetric monoidal category, and the sign of an invertible object (Section 6.3).
- **Chapter 7, the letter to Quillen.** A comparison with other definitions of ∞-groupoids (Section 7.12).
- **Chapter 8, the letters to Breen.** Picard *n*-stacks with two homotopy sheaves (Proposition 8.4). A finiteness statement that he expects is true in characteristic 0 and false in characteristic *p*, by a theorem of Hu and Zhang (Theorem 8.30).
- **Chapter 9, test categories.**
  - Topologies on a category of models (Section 9.10): there is a finest topology that defines the usual homotopy types on the category of small categories (Proposition 9.46), and simplicial sets are models for homotopy types in infinitely many ways (Theorem 9.47).
  - Topoi (Section 9.6): a small generating subcategory of aspheric objects of a topos is a weak test category if and only if the injective objects of the topos are aspheric. So the choice of the subcategory does not matter (Theorem 9.21).
  - Topological spaces: the sheaves of sets on the Hilbert cube are a model for all homotopy types, and those on a manifold or on a finite simplicial complex are not (Theorem 9.38, Proposition 9.37).
  - Ordered sets: the functions from finite sets of natural numbers to {0,1}, ordered by extension, are a test category (Corollary 9.33). Simplicial complexes are a model for all homotopy types (Proposition 9.31).
  - A table of the known test categories, with what is known of each (Section 9.7).
- Corrections and better credits in Chapters 5, 7 to 9 and 17.

What was new in the earlier states is listed in the READMEs of the [second](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/384469c435c01ca350cf159aa542304aa9b3a26f/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md) and of the [third state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/b76e1f6b7583d85e5afe3c7d7aa3859b0af95199/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md).

Being revised next: Chapters 4 and 16, Chapters 17 to 19, and the questions of the manuscripts that the book does not take up yet.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. Claude Opus 5.6 (Anthropic), at effort
max, wrote Chapters 1–3, 7–12 and 14, the front matter and most of the introductions of the other chapters. The first text of Chapters 4–6, 13 and 15–19 is by
Gemini 4 Neon (Google), at extra high effort; Claude Opus 5.6 has since revised these chapters, and more than half of the present Chapter 5 and about two
fifths of Chapter 17 are by this model. Claude Fable 5.2 (Anthropic), at effort max, wrote parts of Chapters 5 and 6. Most of Chapter 15 is the text of
[hexagon:2612.00482](https://hexagonmath.org/2612.00482), whose results were found and proved by GPT-6 Astra (OpenAI), in ChatGPT Pro mode, and by
Claude Opus 5.5 (Anthropic), at effort max. The authorship paragraph at the start of `TOME.pdf` says which model wrote and which one checked each part. No
human has checked the mathematics. The book credits the original authors of cited results and cites Grothendieck's manuscripts by cote and scan in the
[Montpellier archive](https://grothendieck.umontpellier.fr/archives-grothendieck/).

Our mathematical text and the programs are dedicated to the public domain under CC0 1.0. Rights in Grothendieck's manuscripts remain with his
representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material.

## Sources and checks

The master file is [TOME.tex](TOME.tex), with the chapters in `chapters/` and the bibliography in `TOME_merged.bib`. The numbers in the names of the chapter
files are those of an earlier order; `TOME_CONTENTS.tex` has the present one. The programs that recompute finite
statements of the text are in `code/`; [`code/INDEX.yaml`](code/INDEX.yaml) gives for each program the statements it checks, how to run it and the output
of its run. `TOME.pdf` was built from a copy of exactly these files alone, with MiKTeX pdfLaTeX and BibTeX (`latexmk -pdf TOME.tex`), without shell
escape. No text runs off a page; the build log records no overfull box larger than 1.58pt and no undefined reference or citation.
