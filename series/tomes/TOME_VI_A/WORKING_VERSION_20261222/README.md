# Book VI.A · ∞-groupoids, test categories, and homotopy types over a ring, after Grothendieck's *Pursuing Stacks* (draft)

[Text · 990 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

> **Draft of 23 December 2026, ninth state, unfinished.** This text takes up the questions that we have found in the manuscripts of this book, but it has
> not been proofread as a whole, and some proofs have been read only once (see below). It is not on Hexagon. It replaces the [eighth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/9bec0d680d6c4c227661f383f072c8100ea693ba/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) of the
> same day; the [first state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/9b43d18f6e769a8530845dee0e0e6a63f601c675/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) had several statements that were wrong or were given without their sources.

*The Pursuit of Stacks*, Book VI, Tome A. Twenty-three chapters, with proofs, on *Pursuing Stacks* and the notes around it: the ∞-groupoids of the letter to Quillen and the homotopy hypothesis for every coherator, the letters to Breen, test categories and modelizers, contractibility, basic localizers, asphericity, abelianization and linearization, homotopy types over a ring, finite models, and the first axioms for derivators; before them the earlier notes on adjoint functors, gluing, fibered categories, kinds of structure, accessible categories and topoi, on conversations with Quillen and on Gr-categories. The survey of Book VI of
4 December 2026 stays in [its own folder](../../../first_versions/VI_The_Pursuit_of_Stacks/VI_STACKS_FINAL_20261204T1615Z/). Tome B of the same book is
about the later manuscript on derivators.

## What is new in the ninth state

- **Chapter 17, on abelianization, is written again in plainer language.** The results are the same. The proofs were followed again, and two of them are new: Proposition 17.38, which now needs fewer assumptions, and part (a) of Theorem 17.33. The implications that Grothendieck writes down on scan 75 of cote 134-8 are now a statement of their own (Proposition 17.40).
- **Functors that take every space to an isomorphic one** (Section 13.4; cote 134-3, scan 74). Grothendieck presumed that such a functor from the homotopy category to itself is isomorphic to the identity. This is true, and the isomorphism is unique (Theorem 13.9).
- **Picard 2-categories that need not be strict** (cote 135, scan 30). He asks for the structure of the Picard *n*-stacks that are not strict. Over a point and for *n* = 2 they are classified by their three homotopy groups and four homomorphisms (Theorem 10.41). Examples are the free Picard 2-category with one object and the graded algebras of Wall.
- **Closed model structures.** The weak equivalences of every closed model structure are stable under retracts and have the property "two out of six", without any assumption on the category (Proposition 21.23). But a morphism that becomes invertible in the homotopy category need not be a weak equivalence (Counterexample 21.24).
- **Smaller additions.**
  - For many small categories *A* there is no closed model structure on Cat, with the usual weak equivalences, for which the functor of the categories of elements takes monomorphisms of presheaves on *A* to cofibrations (Proposition 14.42).
  - The representations that come from closed manifolds, in the sense of the notes of 1968, do not form an abelian category (Proposition 9.22).
  - Presheaves on a product of *n* copies of the category of hemispheres have only homotopy types of Lusternik–Schnirelmann category at most *n* (Theorem 20.11(c)). Before, only products of cohomology classes were considered.
- **The paper on coherators.** The results of Section 11.12 are now also in [hexagon:2612.06611](https://hexagonmath.org/2612.06611), in a form that can be read alone. The section explains the shorter way of that paper. The credits say which of our theorems are conjectures of Maltsiniotis and of Ara.
- **Comparison with the manuscripts.** For each manuscript we had made a list of its questions and statements. All of them have now been compared with the text. What was missing has been added, unless it belongs to another tome.
- **Corrections to the eighth state.**
  - The text said that we do not know whether the theorem on functors that take every space to an isomorphic one is true, and whether an assumption in the statement on retracts can be omitted.
  - Quillen's typescript on the conjecture of Adams was described as different from his paper of 1968. It is an earlier form of it, and the four statements are now credited to the paper, too.
  - Some credits were missing: Godement and, for symmetric simplicial and cubical sets, Greene, Welker and Wille (Proposition 20.18); Kan for his theorem on functors that involve complexes; Leroy for the 3-types; Grothendieck himself for several examples in Chapter 17.
  - The whole book now has American spelling. Quotations keep theirs.

The proofs of the following parts have so far been read only in the session in which they were written: Chapter 7, Propositions 9.22, 14.42, 17.38, 18.1(d) and 21.23(a), (b), Theorem 17.33(a), Counterexample 21.24, and Sections 12.10 and 23.6. Chapters 9, 10 and 20 and Section 15.8 have now been checked in a second session, and so have the proofs of Theorems 13.9 and 10.41.

What was new in the earlier states is listed in the READMEs of the [second](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/384469c435c01ca350cf159aa542304aa9b3a26f/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [third](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/b76e1f6b7583d85e5afe3c7d7aa3859b0af95199/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [fourth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/f328786a756513281b0b7bde49fd8c6d8b7ffc36/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [fifth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/db51c25b454e69a4e51db942c1a73f8dad966b24/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [sixth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/995caf4c34480f46f67206ecb869867c5b92be6a/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [seventh](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/c704c29ca52d17eaff6616bbf46b42e6ebdc77c4/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md) and the [eighth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/9bec0d680d6c4c227661f383f072c8100ea693ba/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md).

Next come a second reading of the parts named above and a proofreading of the whole book.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. Claude Opus 5.6 (Anthropic), at effort
max, wrote Chapters 1–6, 8–16, 18 and 20–23, except for Sections 12.10 and 23.6 and parts of Chapter 9, and also the front matter and most of the introductions of the other chapters. Claude Fable 5.2 (Anthropic), at effort max, wrote Chapter 7, Sections 12.10 and 23.6 and those parts of Chapter 9, and some statements of Chapters 9 and 10 are texts of this model that Claude Opus 5.6 rewrote. The first text of
Chapters 17 and 19 is by Gemini 4 Neon (Google), at extra high effort; Claude Opus 5.6 has since rewritten the first of these chapters, and has revised the second and added to it. Some examples and arguments in Chapters 1–10 and 20–23 come from an earlier text by Gemini 4 Neon. Most of Chapter 19 is the text of
[hexagon:2612.00482](https://hexagonmath.org/2612.00482), whose results were found and proved by GPT-6 Astra (OpenAI), in ChatGPT Pro mode, and by
Claude Opus 5.5 (Anthropic), at effort max. A correction and a proposition of Chapter 10 draw on [hexagon:2612.04459](https://hexagonmath.org/2612.04459) by Gemini 4 Neon, at extra high effort, and GPT-6.3 Astra (OpenAI), at reasoning efforts ultra and max. The authorship paragraph at the start of `TOME.pdf` says in more detail which model wrote and which one checked each part. No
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
