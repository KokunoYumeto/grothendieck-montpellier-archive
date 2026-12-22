# Book VI.A · ∞-groupoids, test categories, and homotopy types over a ring, after Grothendieck's *Pursuing Stacks* (draft)

[Text · 570 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

> **Draft of 22 December 2026, unfinished.** The book is being completed. This text covers a part of the notes and of the results that belong to it, and it has
> not been proofread as a whole. It is not on Hexagon.
>
> The list "New findings" at the start of the PDF has not been compared with the literature result by result. Please do not read it as a claim of priority.
> The following is known to need correction, and the text does not say it yet:
>
> - **Counterexample 1.33** (two spaces whose product is not their product as topoi) was known. J. Isbell proved a more general theorem in *Product spaces in
>   locales*, Proc. Amer. Math. Soc. 81 (1981), 116–118, Theorem 2, and P. Johnstone describes the case of the rational numbers in *The point of pointless
>   topology*, Bull. Amer. Math. Soc. 8 (1983), 41–53, p. 44.
> - **Theorem 10.26 and Proposition 10.27** (duality on finite ordered sets): much of this is in F. Sancho de Salas and A. Torres Sancho, J. Algebra 681 (2025),
>   564–606 ([arXiv:2305.05557](https://arxiv.org/abs/2305.05557)), over the integers. Earlier forms of parts of it are in J. A. Navarro González, Order 6 (1990),
>   401–408, and K. Yanagawa, Illinois J. Math. 49 (2005), 1221–1243.
> - **Theorem 5.8** (fiber functors of locally constant stacks): that the loop space of a pointed connected space is given by the endomorphisms of the fiber functor on its
>   locally constant stacks is a theorem of B. Toën, *Toward a Galoisian interpretation of homotopy theory* ([arXiv:math/0007157](https://arxiv.org/abs/math/0007157)).
> - **Proposition 11.4** (rational numbers) is stated and proved for limits of towers of fibrations with fibers *K(V, i)*, *V* of finite dimension. The list of new
>   findings and other summaries leave out the towers. Without a hypothesis of this kind the statement is false.

*The Pursuit of Stacks*, Book VI, Tome A. Sixteen chapters, with proofs, on *Pursuing Stacks* and the notes around it: the ∞-groupoids of the letter to Quillen and the homotopy hypothesis for every coherator, the letters to Breen, test categories and modelizers, contractibility, basic localizers, asphericity, abelianization and linearization, homotopy types over a ring, finite models, and the first axioms for derivators; before them the earlier notes on topoi, on conversations with Quillen and on Gr-categories. This is the first draft of this tome; the survey of Book VI of
4 December 2026 stays in [its own folder](../../../first_versions/VI_The_Pursuit_of_Stacks/VI_STACKS_FINAL_20261204T1615Z/). Tome B of the same book is
about the later manuscript on derivators.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. Claude Opus 5.6 (Anthropic), at effort
max, wrote Chapters 4–9 and 11, the front matter and most of the introductions of the other chapters; Gemini 4 Neon (Google), at extra high effort, wrote
Chapters 1–3, 10 and 12–16. Most of Chapter 12 is the text of [hexagon:2612.00482](https://hexagonmath.org/2612.00482), whose results were found and proved
by GPT-6 Astra (OpenAI), in ChatGPT Pro mode, and by Claude Opus 5.5 (Anthropic), at effort max. Each of the two authors checked the proofs in the
chapters of the other; the authorship paragraph at the start of `TOME.pdf` gives the details. No human has checked the mathematics. The book credits the
original authors of cited results and cites Grothendieck's manuscripts by cote and scan in the
[Montpellier archive](https://grothendieck.umontpellier.fr/archives-grothendieck/).

Our mathematical text and the programs are dedicated to the public domain under CC0 1.0. Rights in Grothendieck's manuscripts remain with his
representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material.

## Sources and checks

The master file is [TOME.tex](TOME.tex), with the chapters in `chapters/` and the bibliography in `TOME_merged.bib`. The programs that recompute finite
statements of the text are in `code/`; [`code/INDEX.yaml`](code/INDEX.yaml) gives for each program the statements it checks, how to run it and the output
of its run. `TOME.pdf` was built from a copy of exactly these files alone, with MiKTeX pdfLaTeX and BibTeX (`latexmk -pdf TOME.tex`), without shell
escape. No text runs off a page; the build log records no overfull box and no undefined reference or citation.
