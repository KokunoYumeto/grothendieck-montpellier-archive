# Book VI.A · ∞-groupoids, test categories, and homotopy types over a ring, after Grothendieck's *Pursuing Stacks* (draft)

[Text · 770 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

> **Draft of 23 December 2026, fifth state, unfinished.** The book is being completed. This text covers a part of the notes and of the results that belong to
> it, and it has not been proofread as a whole. It is not on Hexagon. It replaces the [fourth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/f328786a756513281b0b7bde49fd8c6d8b7ffc36/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) of the same day; the [first state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/9b43d18f6e769a8530845dee0e0e6a63f601c675/series/tomes/TOME_VI_A/WORKING_VERSION_20261222)
> had several statements that were wrong or were given without their sources.

*The Pursuit of Stacks*, Book VI, Tome A. Twenty chapters, with proofs, on *Pursuing Stacks* and the notes around it: the ∞-groupoids of the letter to Quillen and the homotopy hypothesis for every coherator, the letters to Breen, test categories and modelizers, contractibility, basic localizers, asphericity, abelianization and linearization, homotopy types over a ring, finite models, and the first axioms for derivators; before them the earlier notes on adjoint functors, gluing, fibred categories and topoi, on conversations with Quillen and on Gr-categories. The survey of Book VI of
4 December 2026 stays in [its own folder](../../../first_versions/VI_The_Pursuit_of_Stacks/VI_STACKS_FINAL_20261204T1615Z/). Tome B of the same book is
about the later manuscript on derivators.

## What is new in the fifth state

- **Chapter 5 is new: limits and products of topoi**, after cotes 161-2 and 161-3. The later chapters have moved up by one number.
  - Every small projective system of topoi has a limit (Theorem 5.5). The product of two topoi is described by functors in two variables, with a formula for the inverse images (Theorem 5.8).
  - Filtered limits of topoi of presheaves: Grothendieck doubts that they are again topoi of presheaves with essential projections, and the doubt is justified (Counterexample 5.10).
  - When is the topos of a product of spaces the product of the topoi? For discrete spaces this is so if and only if all but countably many of them are finite (Theorem 5.17).
- **Chapter 18, shapes, lifting properties, and fractions**, is rewritten from cotes 105, 106, 108 and 109.
  - Two properties of the weak equivalences that he constructs from cylinders, which he leaves open, can fail (Proposition 18.27, Correction 18.28).
  - Both of his definitions of a category of fractions for cofibrant objects give the localization, and their nerves are the spaces of maps (Theorem 18.39).
  - The list of questions of cote 108: base change can be tested on simplices (Theorem 18.41), and for a contractor the equivalence with small categories is lost if one inverts only the homotopisms (Proposition 18.44).
- **Chapter 19, presheaves, homotopy types, and duality:** the sections on presheaves on a product, on direct limits in the homotopy category and on total asphericity are rewritten from cotes 107 and 114. Simple diagrams have no direct or no inverse limit in the homotopy category (Proposition 19.6).
- **Chapter 10, test categories,** has a new section on the question which algebraic structures give all homotopy types (Section 10.11). For sets with operations that satisfy no axioms one needs an operation with at least two arguments, or two operations with one argument (Theorem 10.52). There is a similar criterion for finite systems of sets and maps (Theorem 10.54), and semigroups give all homotopy types (Proposition 10.56).

What was new in the earlier states is listed in the READMEs of the [second](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/384469c435c01ca350cf159aa542304aa9b3a26f/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [third](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/b76e1f6b7583d85e5afe3c7d7aa3859b0af95199/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md) and the [fourth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/f328786a756513281b0b7bde49fd8c6d8b7ffc36/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md).

Being revised next: Chapters 4 and 17, the rest of Chapter 19, Chapter 20, and the questions of the manuscripts that the book does not take up yet.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. Claude Opus 5.6 (Anthropic), at effort
max, wrote Chapters 1–3, 5, 8–13, 15 and 18, the front matter and most of the introductions of the other chapters. The first text of
Chapters 4, 6, 7, 14, 16, 17, 19 and 20 is by Gemini 4 Neon (Google), at extra high effort; Claude Opus 5.6 has since revised these chapters, and more than half of the
present Chapter 6 and about a third of Chapter 19 are by this model. Some examples and arguments in Chapters 1–3, 5 and 18 come from an earlier text by Gemini 4 Neon. Claude Fable 5.2 (Anthropic), at effort max, wrote parts of Chapters 6 and 7. Most of Chapter 16 is the text of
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
