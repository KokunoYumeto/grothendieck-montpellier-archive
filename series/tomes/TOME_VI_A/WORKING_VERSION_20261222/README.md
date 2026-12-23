# Book VI.A · ∞-groupoids, test categories, and homotopy types over a ring, after Grothendieck's *Pursuing Stacks* (draft)

[Text · 927 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

> **Draft of 23 December 2026, seventh state, unfinished.** The book is being completed. This text covers a part of the notes and of the results that belong to
> it, and it has not been proofread as a whole. It is not on Hexagon. It replaces the [sixth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/995caf4c34480f46f67206ecb869867c5b92be6a/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) of the same day; the [first state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/9b43d18f6e769a8530845dee0e0e6a63f601c675/series/tomes/TOME_VI_A/WORKING_VERSION_20261222)
> had several statements that were wrong or were given without their sources.

*The Pursuit of Stacks*, Book VI, Tome A. Twenty-three chapters, with proofs, on *Pursuing Stacks* and the notes around it: the ∞-groupoids of the letter to Quillen and the homotopy hypothesis for every coherator, the letters to Breen, test categories and modelizers, contractibility, basic localizers, asphericity, abelianization and linearization, homotopy types over a ring, finite models, and the first axioms for derivators; before them the earlier notes on adjoint functors, gluing, fibred categories, kinds of structure, accessible categories and topoi, on conversations with Quillen and on Gr-categories. The survey of Book VI of
4 December 2026 stays in [its own folder](../../../first_versions/VI_The_Pursuit_of_Stacks/VI_STACKS_FINAL_20261204T1615Z/). Tome B of the same book is
about the later manuscript on derivators.

## What is new in the seventh state

- **Three statements of the earlier states were wrong.** They are corrected.
  - Section 12.10 said that for singular schemes no complex of generalized Jacobians of the kind that Grothendieck asks for in his letter of July 1975 seems to be known. Milne constructed it in 1976 for every scheme of finite type over a field (Theorem 12.39).
  - Theorem 12.42, on the duality of curves, said that the higher direct images of a finite flat group scheme are representable by group schemes, also for an open curve. This is how it is stated in Milne's *Arithmetic Duality Theorems*, III, 11.1. It is false for the affine line and **Z**/*p* (Example 12.43). The theorem now has the form that Suzuki gave to it.
  - The last sentence of part (c) of Proposition 17.13 used that the faces of a polytope with triangular faces can be identified with standard simplices in a compatible way. This is not always possible (Counterexample 21.14).
- **Two new chapters.** Chapter 5 is about accessible categories (cote 161-2, scans 55–62). Chapter 8 is about topological spaces and topoi (cote 161-3, scans 24–27 and 35–55; cote 19, scans 77–82; cote 123, scan 40). It also answers a list of problems on topoi that Grothendieck wrote down.
- **Chapter 23, the beginnings of derivators**, is rewritten from cotes 105, 117, 118 and 134-5.
  - A remark of Grothendieck in the margin of cote 105, scan 52, was taken as right in the sixth state: that a cartesian square of homotopy types over a point is cocartesian only if one of its two corners is contractible. It is false, and the exact condition is in Proposition 23.12.
  - If two small categories with weak equivalences define the same theory of diagrams and this theory satisfies the axiom (Der 2), then the isomorphism comes from a functor between them (Theorem 23.18).
  - His axiom Hot 7 on gluing holds in every strong derivator (Theorem 23.23). His axiom Hot 6 is false (Correction 23.21), and Proposition 23.22 says when its conclusion holds.
  - For which basic localizers amalgamated sums of categories along a closed subcategory respect weak equivalences (Theorem 23.36). The local test categories are exactly the categories for which presheaves have the factorization on which his calculus of fractions rests (Theorem 23.39).
  - His chart of thirteen classes of functors: the inclusions that he puts in boxes hold for the usual weak equivalences and for no other basic localizer except the class of all functors (Theorem 23.29).
  - His proof that basic localizers are strongly saturated is complete. The sixth state said that it needs a repair.
- **New sections and passages.**
  - An introduction to Part Two: his plan of *Pursuing Stacks*, with sections, scans and dates, beside the chapters of this book; the three chapters that he did not write; what became of stacks and of tame topology.
  - Section 11.11, on the homology of an ∞-groupoid.
  - Section 12.10, on duality in characteristic *p*, is rewritten. Over an algebraically closed field it answers a remark of the letter on the length of the complex of generalized Jacobians (Proposition 12.41).
  - Section 10.6, on matrix algebras on a topos and gerbes (cote 161-3, scans 31–33).
  - In characteristic *p* a plane does not have enough equisingular partitions (Proposition 12.37). Which of the usual test categories have test functors between them (Proposition 13.44). Many smaller additions to Chapters 11–13, 17 and 18.
- **A page "New findings"** at the beginning names results that we did not find in the literature.
- **The chapters have new numbers.** Chapters 7 to 21 of the sixth state are now Chapters 9 to 23. Its Chapter 5, on classifying topoi, is now Chapter 7.

The proofs of the following new parts have so far been checked only by the model that wrote them: Sections 11.11, 12.10 and 23.6, and the additions of 23 December to Chapters 11–13. The proofs of the two new chapters and of Section 10.6 have been checked in a second session.

What was new in the earlier states is listed in the READMEs of the [second](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/384469c435c01ca350cf159aa542304aa9b3a26f/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [third](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/b76e1f6b7583d85e5afe3c7d7aa3859b0af95199/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [fourth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/f328786a756513281b0b7bde49fd8c6d8b7ffc36/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [fifth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/db51c25b454e69a4e51db942c1a73f8dad966b24/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md) and the [sixth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/995caf4c34480f46f67206ecb869867c5b92be6a/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md).

Being revised next: Chapters 7 and 20, and the questions of the manuscripts that the book does not take up yet.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. Claude Opus 5.6 (Anthropic), at effort
max, wrote Chapters 1–6, 8, 11–16, 18 and 21–23, except for Sections 12.10 and 23.6, and also the front matter and most of the introductions of the other chapters. The first text of
Chapters 7, 9, 10, 17, 19 and 20 is by Gemini 4 Neon (Google), at extra high effort; Claude Opus 5.6 has since revised it, and more than half of the
present Chapter 9 is by this model. Some examples and arguments in Chapters 1–6, 8 and 21–23 come from an earlier text by Gemini 4 Neon. Claude Fable 5.2 (Anthropic), at effort max, wrote Sections 12.10 and 23.6, with the use of earlier texts by Claude Opus 5.6 and Gemini 4 Neon, and parts of Chapters 9 and 10. Most of Chapter 19 is the text of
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
escape. No text runs off a page; the build log records no overfull box larger than 0.92pt and no undefined reference or citation.
