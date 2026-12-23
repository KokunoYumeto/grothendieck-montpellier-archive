# Book VI.A · ∞-groupoids, test categories, and homotopy types over a ring, after Grothendieck's *Pursuing Stacks* (draft)

[Text · 945 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

> **Draft of 23 December 2026, eleventh state, unfinished.** This text takes up the questions that we have found in the manuscripts of this book. Some
> proofs have been read only once (see below). It is not on Hexagon. It replaces the [tenth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/4b66895b0efa0320cc02ca82996aa14f12d669f9/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) of the
> same day; the [first state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/9b43d18f6e769a8530845dee0e0e6a63f601c675/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) had several statements that were wrong or were given without their sources.

*The Pursuit of Stacks*, Book VI, Tome A. Twenty-three chapters, with proofs, on *Pursuing Stacks* and the notes around it: the ∞-groupoids of the letter to Quillen and the homotopy hypothesis for every coherator, the letters to Breen, test categories and modelizers, contractibility, basic localizers, asphericity, abelianization and linearization, homotopy types over a ring, finite models, and the first axioms for derivators; before them the earlier notes on adjoint functors, gluing, fibered categories, kinds of structure, accessible categories and topoi, on conversations with Quillen and on Gr-categories. The survey of Book VI of
4 December 2026 stays in [its own folder](../../../first_versions/VI_The_Pursuit_of_Stacks/VI_STACKS_FINAL_20261204T1615Z/). Tome B of the same book is
about the later manuscript on derivators.

## What is new in the eleventh state

- **The text outside the proofs has been read through as a whole,** except for the three parts named below, and corrected at many places.
- **Two new statements in Chapter 19, on linearization.** The chapter asks whether the presheaves of modules on a test category, and other abelian categories with a tensor product, describe the complexes in non-negative degrees.
  - Grothendieck's four assumptions on scan 48 of cote 134-8 are not sufficient in general. They are sufficient if tensoring with the constant objects is exact (Proposition 19.29, Corollary 19.41).
  - If the tensor product commutes with colimits, the constant objects can have the wrong homology only in degrees at least 3, and degree 3 occurs (Proposition 19.28, Theorem 19.18).
- **An answer to a question of Argudín-Monroy.** In an abelian category with direct sums, Ext² from a direct sum need not embed in the product of the groups Ext² from its summands (Remark 19.31).
- **Added in Chapter 20.** All monomorphisms of Joyal's category Θ together form a weak test category.
- **Taken out.** Two notes on other subjects at the end of Chapter 8. The pages of the manuscripts on which they were based are treated in the revised versions of Tome I.A, which is in preparation, and of [Tome II.A](../../TOME_II_A/).
- **Corrections to the tenth state.**
  - Chapter 10, Section 10.8: Grothendieck's condition in the margin of scan 26 of cote 135 was given in a wrong form.
  - Chapter 11, Theorem 11.31: a lemma of Ara that is used in the proof has a gap; the text now says how one closes it.
  - Chapter 18, Section 18.2: linear maps on a completed algebra of divided powers have to be continuous for the product topology. The condition that was given is weaker.
  - Chapter 19, Example 19.48: direct sums are exact in the opposite of the category of vector spaces; the filtered colimits are not.
  - Chapter 12, table, scan 41: it is now said when the Azumaya algebras form a 2-stack.

The proofs of Chapter 7 and of Sections 12.10 and 23.6 have so far been read only in the session in which they were written. All other proofs have been checked in a second session, or by another model.

What was new in the earlier states is listed in the READMEs of the [second](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/384469c435c01ca350cf159aa542304aa9b3a26f/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [third](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/b76e1f6b7583d85e5afe3c7d7aa3859b0af95199/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [fourth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/f328786a756513281b0b7bde49fd8c6d8b7ffc36/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [fifth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/db51c25b454e69a4e51db942c1a73f8dad966b24/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [sixth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/995caf4c34480f46f67206ecb869867c5b92be6a/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [seventh](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/c704c29ca52d17eaff6616bbf46b42e6ebdc77c4/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [eighth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/9bec0d680d6c4c227661f383f072c8100ea693ba/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [ninth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/385e56da8c4012e753c3b65b6534973822b49d18/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md) and the [tenth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/4b66895b0efa0320cc02ca82996aa14f12d669f9/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md).

Next comes a second reading of the three parts named above.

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
