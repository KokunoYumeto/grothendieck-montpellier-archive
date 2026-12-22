# Book VI.A · ∞-groupoids, test categories, and homotopy types over a ring, after Grothendieck's *Pursuing Stacks* (draft)

[Text · 667 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

> **Draft of 22 December 2026, third state, unfinished.** The book is being completed. This text covers a part of the notes and of the results that belong to
> it, and it has not been proofread as a whole. It is not on Hexagon. It replaces the [second state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/384469c435c01ca350cf159aa542304aa9b3a26f/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) of the same day; the [first state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/9b43d18f6e769a8530845dee0e0e6a63f601c675/series/tomes/TOME_VI_A/WORKING_VERSION_20261222)
> had several statements that were wrong or were given without their sources.

*The Pursuit of Stacks*, Book VI, Tome A. Sixteen chapters, with proofs, on *Pursuing Stacks* and the notes around it: the ∞-groupoids of the letter to Quillen and the homotopy hypothesis for every coherator, the letters to Breen, test categories and modelizers, contractibility, basic localizers, asphericity, abelianization and linearization, homotopy types over a ring, finite models, and the first axioms for derivators; before them the earlier notes on topoi, on conversations with Quillen and on Gr-categories. The survey of Book VI of
4 December 2026 stays in [its own folder](../../../first_versions/VI_The_Pursuit_of_Stacks/VI_STACKS_FINAL_20261204T1615Z/). Tome B of the same book is
about the later manuscript on derivators.

## What is new in the third state

- **Chapter 2, the notes of 1968.**
  A criterion for homotopy equivalences of topoi by means of the derived category of complexes with locally constant cohomology, with all implications (Theorem 2.7), and the coefficient rings for which it holds (Proposition 2.9).
  The groups *K<sub>i</sub>* of a category with a tensor product and of a derived category (Propositions 2.14 and 2.17).
  Abelian groups in *n*-categories (Theorem 2.11).
  A complete proof of Quillen's theorem on formal categories and de Rham complexes (Theorem 2.30), its form for modules with a connection (Theorem 2.32), and the answer to a question of Illusie: the de Rham differential of a formal category always has square zero (Theorem 2.29).
- **Chapter 4, the letter to Quillen.**
  The category of a coherator determines the globes, the arities and the generating operations, as Grothendieck first says and then doubts (Proposition 4.27).
  The two definitions of a category with an associative product, by products of two or of *n* factors, give categories that are not equivalent (Proposition 4.61).
- **Chapters 10 to 12** follow the order of the manuscript more closely, and more of its questions are answered.
  New in Chapter 11: his formula for the cohomology of a bundle is false for Z/2, and it becomes true with derived functors (Proposition 11.3); the free modules on a simplicial sheaf, with a conjecture of Illusie of 1971 (Theorem 11.40).
  New in Chapter 12: every test category is a homological test category in the sense of M. Hubert (Corollary 12.76).
- **Chapter 14, categories of shapes.** The polytopes for which one combinatorial shape is enough (Theorems 14.5, 14.9 and 14.12), and which of these families give weak test categories: only the simplices (Proposition 14.14).
- Corrections in Chapters 6 to 9, 11 and 14, among them the invariant of a torsor over a simplicial set (Proposition 11.29).

The changes from the first to the second state are listed in the [README of the second state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/384469c435c01ca350cf159aa542304aa9b3a26f/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md).

Being revised next: Chapters 1 and 13, the later sections of Chapters 14 to 16, and the questions of the manuscripts that the book does not take up yet.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. Claude Opus 5.6 (Anthropic), at effort
max, wrote Chapters 4–9 and 11, the front matter and most of the introductions of the other chapters. The first text of Chapters 1–3, 10 and 12–16 is by
Gemini 4 Neon (Google), at extra high effort; Claude Opus 5.6 has since revised these chapters, and more than half of the present Chapter 2 and about two
fifths of Chapter 14 are by this model. Claude Fable 5.2 (Anthropic), at effort max, wrote parts of Chapters 2 and 3. Most of Chapter 12 is the text of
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
