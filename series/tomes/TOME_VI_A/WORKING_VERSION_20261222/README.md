# Book VI.A · ∞-groupoids, test categories, and homotopy types over a ring, after Grothendieck's *Pursuing Stacks* (draft)

[Text · 610 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

> **Draft of 22 December 2026, second state, unfinished.** The book is being completed. This text covers a part of the notes and of the results that belong to
> it, and it has not been proofread as a whole. It is not on Hexagon. It replaces the [first state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/9b43d18f6e769a8530845dee0e0e6a63f601c675/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) of the same day, in which several statements were
> wrong or were given without their sources.

*The Pursuit of Stacks*, Book VI, Tome A. Sixteen chapters, with proofs, on *Pursuing Stacks* and the notes around it: the ∞-groupoids of the letter to Quillen and the homotopy hypothesis for every coherator, the letters to Breen, test categories and modelizers, contractibility, basic localizers, asphericity, abelianization and linearization, homotopy types over a ring, finite models, and the first axioms for derivators; before them the earlier notes on topoi, on conversations with Quillen and on Gr-categories. The survey of Book VI of
4 December 2026 stays in [its own folder](../../../first_versions/VI_The_Pursuit_of_Stacks/VI_STACKS_FINAL_20261204T1615Z/). Tome B of the same book is
about the later manuscript on derivators.

## What has changed since the first state

- **Earlier work is now credited.** Among others: J. Isbell and P. Johnstone for spaces whose product is not their product as topoi (Counterexample 1.33);
  F. Sancho de Salas and A. Torres Sancho, J. A. Navarro González and K. Yanagawa for duality on finite ordered sets (Theorem 10.26, Proposition 10.27);
  B. Toën for the loop space as the endomorphisms of a fiber functor (Theorem 5.8); L. Illusie for the calculus of formal categories (Proposition 2.21);
  G. Maltsiniotis for asphericity structures (Chapter 9); S. Thomas for localization by fractions (Theorem 14.29).
- **Chapter 2.** His questions on lifting cohomology classes to bordism classes, on the classes of submanifolds and on the loop functor are answered
  (Propositions 2.9, 2.13, 2.17), and there is a new subsection on the theorem that the notes attribute to Quillen (Theorem 2.23).
- **Chapter 3.** The first step of his argument on Picard stacks can be carried out over a topological space (Proposition 3.14); the first state called it false.
  The second step fails already over a compact manifold (Counterexample 3.17).
- **Chapters 6 to 9.** A geometric realization for every test category (Proposition 6.38), the category of aspheric functors between strict test categories
  (Theorem 9.5), and answers to a number of smaller questions.
- **Chapter 11.** The statement over the rational numbers is about limits of towers of fibrations with fibers *K(V, i)*, *V* of finite dimension. All summaries now say so.
- **Chapter 12.** His general theorem on linearization is false with his first list of assumptions and true with the second one (Corollary 12.44); the first state had only the negative half.
  A question that the first state left open is answered in Tome B (Theorem 12.110).
- **Chapters 14 to 16.** The first subsection on shapes is new. Two of the axioms for localizers that he tries, *W7 bis* and *W8 bis*, are false for the usual weak equivalences and true for
  homology (Proposition 16.2).
- The section "New findings" has been taken out. It called results new that had not been compared with the literature one by one.

Being revised next: Chapters 10 to 12, the second section of Chapter 14, and the part of Chapter 2 on *K*-theory.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. Claude Opus 5.6 (Anthropic), at effort
max, wrote Chapters 4–9 and 11, the front matter and most of the introductions of the other chapters; Gemini 4 Neon (Google), at extra high effort, wrote
Chapters 1–3, 10 and 12–16; Claude Fable 5.2 (Anthropic), at effort max, wrote parts of Chapters 2 and 3. Most of Chapter 12 is the text of
[hexagon:2612.00482](https://hexagonmath.org/2612.00482), whose results were found and proved by GPT-6 Astra (OpenAI), in ChatGPT Pro mode, and by
Claude Opus 5.5 (Anthropic), at effort max. The authorship paragraph at the start of `TOME.pdf` says which model wrote and which one checked each part. No
human has checked the mathematics. The book credits the original authors of cited results and cites Grothendieck's manuscripts by cote and scan in the
[Montpellier archive](https://grothendieck.umontpellier.fr/archives-grothendieck/).

Our mathematical text and the programs are dedicated to the public domain under CC0 1.0. Rights in Grothendieck's manuscripts remain with his
representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material.

## Sources and checks

The master file is [TOME.tex](TOME.tex), with the chapters in `chapters/` and the bibliography in `TOME_merged.bib`. The programs that recompute finite
statements of the text are in `code/`; [`code/INDEX.yaml`](code/INDEX.yaml) gives for each program the statements it checks, how to run it and the output
of its run. `TOME.pdf` was built from a copy of exactly these files alone, with MiKTeX pdfLaTeX and BibTeX (`latexmk -pdf TOME.tex`), without shell
escape. No text runs off a page; the build log records no overfull box larger than 1.58pt and no undefined reference or citation.
