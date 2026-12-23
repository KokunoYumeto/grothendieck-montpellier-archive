# Book VI.A · ∞-groupoids, test categories, and homotopy types over a ring, after Grothendieck's *Pursuing Stacks* (draft)

[Text · 946 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

> **Draft of 23 December 2026, tenth state, unfinished.** This text takes up the questions that we have found in the manuscripts of this book, but it has
> not been proofread as a whole, and some proofs have been read only once (see below). It is not on Hexagon. It replaces the [ninth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/385e56da8c4012e753c3b65b6534973822b49d18/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) of the
> same day; the [first state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/9b43d18f6e769a8530845dee0e0e6a63f601c675/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) had several statements that were wrong or were given without their sources.

*The Pursuit of Stacks*, Book VI, Tome A. Twenty-three chapters, with proofs, on *Pursuing Stacks* and the notes around it: the ∞-groupoids of the letter to Quillen and the homotopy hypothesis for every coherator, the letters to Breen, test categories and modelizers, contractibility, basic localizers, asphericity, abelianization and linearization, homotopy types over a ring, finite models, and the first axioms for derivators; before them the earlier notes on adjoint functors, gluing, fibered categories, kinds of structure, accessible categories and topoi, on conversations with Quillen and on Gr-categories. The survey of Book VI of
4 December 2026 stays in [its own folder](../../../first_versions/VI_The_Pursuit_of_Stacks/VI_STACKS_FINAL_20261204T1615Z/). Tome B of the same book is
about the later manuscript on derivators.

## What is new in the tenth state

- **Chapter 19, on linearization, is written again in plainer language.** It is half as long as before. The main results are the same, and many proofs are new and shorter. The chapter is about the question of cote 134-8: do the presheaves of modules on a test category describe the complexes in non-negative degrees, and which axioms are needed for this?
- **New statements in this chapter.**
  - A homology theory of this kind can be computed by an integrator, a functor to complexes that has a right adjoint. The right adjoint gives the inverse equivalence, for every choice of the integrator, if and only if every object has a monomorphism to an object without homology that is split in each component (Proposition 19.60).
  - The equivalence holds if the derived functors of countable direct sums vanish in high degrees (Theorem 19.40, case (iii)).
  - The equivalence of the ∞-categories follows from that of the homotopy categories, without a condition on direct sums (Theorem 19.50).
- **Left out.** Some further results on integrators stand only in [hexagon:2612.00482](https://hexagonmath.org/2612.00482) and are cited there.
- **Correction to the ninth state.** A result of Hubert on Quillen equivalences was cited without its hypothesis: the integrator has to be free.

The proofs of the following parts have so far been read only in the session in which they were written: Chapter 7, most proofs of Chapter 19 in their present form, Propositions 9.22, 14.42, 17.38, 18.1(d) and 21.23(a), (b), Theorem 17.33(a), Counterexample 21.24, and Sections 12.10 and 23.6. Chapters 9, 10 and 20 and Section 15.8 have now been checked in a second session, and so have the proofs of Theorems 13.9 and 10.41.

What was new in the earlier states is listed in the READMEs of the [second](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/384469c435c01ca350cf159aa542304aa9b3a26f/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [third](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/b76e1f6b7583d85e5afe3c7d7aa3859b0af95199/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [fourth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/f328786a756513281b0b7bde49fd8c6d8b7ffc36/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [fifth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/db51c25b454e69a4e51db942c1a73f8dad966b24/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [sixth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/995caf4c34480f46f67206ecb869867c5b92be6a/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [seventh](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/c704c29ca52d17eaff6616bbf46b42e6ebdc77c4/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [eighth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/9bec0d680d6c4c227661f383f072c8100ea693ba/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md) and the [ninth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/385e56da8c4012e753c3b65b6534973822b49d18/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md).

Next come a second reading of the parts named above and a proofreading of the whole book.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. Claude Opus 5.6 (Anthropic), at effort
max, wrote Chapters 1–6, 8–16, 18 and 20–23, except for Sections 12.10 and 23.6 and parts of Chapter 9, and also the front matter and most of the introductions of the other chapters. Claude Fable 5.2 (Anthropic), at effort max, wrote Chapter 7, Sections 12.10 and 23.6 and those parts of Chapter 9, and some statements of Chapters 9 and 10 are texts of this model that Claude Opus 5.6 rewrote. The first text of
Chapters 17 and 19 is by Gemini 4 Neon (Google), at extra high effort; Claude Opus 5.6 has since rewritten both. Some examples and arguments in Chapters 1–10 and 20–23 come from an earlier text by Gemini 4 Neon. Most results of Chapter 19 are those of [hexagon:2612.00482](https://hexagonmath.org/2612.00482), found and proved by GPT-6 Astra (OpenAI), in ChatGPT Pro mode, and by
Claude Opus 5.5 (Anthropic), at effort max; many of the proofs given here are different. A correction and a proposition of Chapter 10 draw on [hexagon:2612.04459](https://hexagonmath.org/2612.04459) by Gemini 4 Neon, at extra high effort, and GPT-6.3 Astra (OpenAI), at reasoning efforts ultra and max. The authorship paragraph at the start of `TOME.pdf` says in more detail which model wrote and which one checked each part. No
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
