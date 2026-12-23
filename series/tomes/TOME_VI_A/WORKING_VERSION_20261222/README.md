# Book VI.A · ∞-groupoids, test categories, and homotopy types over a ring, after Grothendieck's *Pursuing Stacks* (draft)

[Text · 819 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

> **Draft of 23 December 2026, sixth state, unfinished.** The book is being completed. This text covers a part of the notes and of the results that belong to
> it, and it has not been proofread as a whole. It is not on Hexagon. It replaces the [fifth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/db51c25b454e69a4e51db942c1a73f8dad966b24/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) of the same day; the [first state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/9b43d18f6e769a8530845dee0e0e6a63f601c675/series/tomes/TOME_VI_A/WORKING_VERSION_20261222)
> had several statements that were wrong or were given without their sources.

*The Pursuit of Stacks*, Book VI, Tome A. Twenty-one chapters, with proofs, on *Pursuing Stacks* and the notes around it: the ∞-groupoids of the letter to Quillen and the homotopy hypothesis for every coherator, the letters to Breen, test categories and modelizers, contractibility, basic localizers, asphericity, abelianization and linearization, homotopy types over a ring, finite models, and the first axioms for derivators; before them the earlier notes on adjoint functors, gluing, fibred categories, kinds of structure and topoi, on conversations with Quillen and on Gr-categories. The survey of Book VI of
4 December 2026 stays in [its own folder](../../../first_versions/VI_The_Pursuit_of_Stacks/VI_STACKS_FINAL_20261204T1615Z/). Tome B of the same book is
about the later manuscript on derivators.

## What is new in the sixth state

- **Two statements of the fifth state were wrong** (cote 115). They are corrected in Chapter 20.
  - The presheaves on a product A × B were said to be the same as the functors of two variables that commute with inverse limits in one variable and with direct limits in the other. There are no such functors (Correction 20.14); the other descriptions on his page are proved, for finitely many variables (Proposition 20.13).
  - The category of couples of Isbell, now called the Isbell envelope, was said not to be functorial. Every functor A → B extends to the envelopes (Proposition 20.16).
- **Chapter 4 is new: kinds of structure and prescribed limits**, after cotes 161-1, 161-2 and 161-3. The later chapters have moved up by one number.
  - For given limits and exactness conditions, every small category has a universal envelope in which they hold (Theorem 4.7). The proof carries out a construction that is missing in Grothendieck's notes. Without exactness conditions the category is a full subcategory of its envelope (Theorem 4.13).
  - Which categories represent a structure that is defined by data and axioms on given base objects, and which kinds of structure can be defined in this way (Theorems 4.18 and 4.23).
  - What a morphism between two theories does to the structures in sets and to the classifying topoi (Theorem 4.35), and when two categories with finite products have the same structures in sets (Proposition 4.36).
- **Chapter 20, presheaves, homotopy types, and duality:** the sections on duality, on linearization and on the mapping cone of a morphism of topoi are rewritten from cotes 112, 113, 115 and 116. Every local test category has the property that he asks for in cote 112: complexes with locally constant homology come from presheaves of modules (Theorem 20.20).
- **Chapter 10, the letters to Breen**, has two new parts.
  - Which *n*-categories consist of the functors from an *n*-groupoid to (*n* − 1)-groupoids (Theorem 10.15), and two topoi for which the locally constant stacks do not have this form (Remark 10.16, Counterexample 10.17).
  - Three constructions of cohomology: by resolutions, by coverings, and by stacks. How often one has to pass to a covering to obtain a stack from a presheaf (Proposition 10.3). The bounds in Verdier's theorem on hypercoverings of bounded type cannot be improved (Proposition 10.4). The direct image of stacks is the derived direct image (Proposition 10.5).
- **Chapter 16:** every finitely generated torsion-free nilpotent group is in a functorial way the group of integral points of a smooth affine group scheme over ℤ (Theorem 16.19). If the fibers are to be connected, this fails in class three (Theorem 16.20).
- **Chapter 17:** what the additive category of a small category remembers of its homotopy type if it is given with its diagonal (Theorem 17.118).

What was new in the earlier states is listed in the READMEs of the [second](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/384469c435c01ca350cf159aa542304aa9b3a26f/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [third](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/b76e1f6b7583d85e5afe3c7d7aa3859b0af95199/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [fourth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/f328786a756513281b0b7bde49fd8c6d8b7ffc36/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md) and the [fifth state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/db51c25b454e69a4e51db942c1a73f8dad966b24/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md).

Being revised next: Chapters 5, 18 and 21, and the questions of the manuscripts that the book does not take up yet.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. Claude Opus 5.6 (Anthropic), at effort
max, wrote Chapters 1–4, 6, 9–14, 16, 19 and 20, the front matter and most of the introductions of the other chapters. The first text of
Chapters 5, 7, 8, 15, 17, 18 and 21 is by Gemini 4 Neon (Google), at extra high effort; Claude Opus 5.6 has since revised these chapters, and more than half of the
present Chapter 7 is by this model. Some examples and arguments in Chapters 1–4, 6, 19 and 20 come from an earlier text by Gemini 4 Neon. Claude Fable 5.2 (Anthropic), at effort max, wrote parts of Chapters 7 and 8. Most of Chapter 17 is the text of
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
