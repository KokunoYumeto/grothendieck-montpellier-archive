# Book VI.A · ∞-groupoids, test categories, and homotopy types over a ring, after Grothendieck's *Pursuing Stacks* (draft)

[Text · 971 pages](TOME.pdf) · [Series index](../../../INDEX.md#the-tomes)

> **Draft of 23 December 2026, eighth state, unfinished.** The book is being completed. This text takes up most of the notes and results that belong to
> it, but not yet all of them, and it has not been proofread as a whole. It is not on Hexagon. It replaces the [seventh state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/c704c29ca52d17eaff6616bbf46b42e6ebdc77c4/series/tomes/TOME_VI_A/WORKING_VERSION_20261222) of the same day; the [first state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/9b43d18f6e769a8530845dee0e0e6a63f601c675/series/tomes/TOME_VI_A/WORKING_VERSION_20261222)
> had several statements that were wrong or were given without their sources.

*The Pursuit of Stacks*, Book VI, Tome A. Twenty-three chapters, with proofs, on *Pursuing Stacks* and the notes around it: the ∞-groupoids of the letter to Quillen and the homotopy hypothesis for every coherator, the letters to Breen, test categories and modelizers, contractibility, basic localizers, asphericity, abelianization and linearization, homotopy types over a ring, finite models, and the first axioms for derivators; before them the earlier notes on adjoint functors, gluing, fibred categories, kinds of structure, accessible categories and topoi, on conversations with Quillen and on Gr-categories. The survey of Book VI of
4 December 2026 stays in [its own folder](../../../first_versions/VI_The_Pursuit_of_Stacks/VI_STACKS_FINAL_20261204T1615Z/). Tome B of the same book is
about the later manuscript on derivators.

## What is new in the eighth state

- **Four chapters are new texts.**
  - Chapter 7, on classifying topoi (cote 161-2): topoi as kinds of structure, the topos that classifies objects and its subtopoi, kinds of rings, fields, typical properties of modules and algebras.
  - Chapter 9, on the notes of 1968 about conversations with Quillen (cotes 162-5 and 111). Every formal category is a groupoid (Proposition 9.22). How *m*-categories in *n*-categories are described by multiple simplicial sets, which Grothendieck wanted to ask Quillen (Proposition 9.9). A cohomology class modulo 2 on which all Steenrod operations of positive degree vanish need not come from a submanifold (Proposition 9.20). Quillen's typescript on the conjecture of Adams, and how the proof was completed.
  - Chapter 10, on Gr-categories and Picard stacks (cotes 103, 134-1 and 135). The Picard stacks with given invariants form a strict Picard 2-stack, as he says, but its description in the letter to Deligne of August 1974 has to be corrected in one place (Theorem 10.20). Which pairs of homomorphisms occur as the two symmetries of a Picard 2-category (Proposition 10.40). A simple obstruction in characteristic two (Proposition 10.28). His twelve points about *n*-stacks, each with the place where it is treated.
  - Chapter 20, on finite models (cote 134-5, scans 125–133). For which Eilenberg–Zilber categories all presheaves of finite presentation have finite homotopy types (Theorem 20.9), and which types one obtains from products of the categories of hemispheres, simplices and cubes (Theorem 20.11).
- **Section 11.12, on the category of elements of an ∞-groupoid.** In 2007 Maltsiniotis proposed to prove the homotopy hypothesis by means of four conjectures. The first two are true for every coherator (Theorems 11.78 and 11.76), and the third is false for every coherator (Theorem 11.82). The ∞-groupoids form a closed model category, as Grothendieck presumes in the letter (Theorem 11.81). The canonical topology on them gives the right homotopy types (Theorem 11.80).
- **Section 15.8, on the "inspiring assumption" for other basic localizers** (cote 134-5, scan 31). Grothendieck supposes that also for the homotopy categories of other localizers every equivalence with itself is isomorphic to the identity, in only one way. This is true for all localizers whose elements induce equivalences of the fundamental groupoids (Theorem 15.17), and it is false in general (Correction 15.18).
- **Smaller additions.** What the categories of local coefficients on a homotopy type know about it (cote 97, scan 17; end of Section 12.8). Homology with local coefficients (Section 11.11). Additions to Chapters 2, 4, 5 and 8. Two papers are now cited at their places: [hexagon:2612.06495](https://hexagonmath.org/2612.06495) on self-equivalences of homotopy categories and [hexagon:2612.06486](https://hexagonmath.org/2612.06486) on a conjecture of Arlin and Christensen.
- **Corrections to the seventh state.**
  - The chapter on finite models attributed statements to two theorems of a paper of 2026 that are not in it. They are due to Cisinski and Maltsiniotis and to Berger.
  - Guetta and Maltsiniotis had defined the homology of a weak ∞-category in 2024 and conjectured that it is the homology of its homotopy type. The section on homology did not say so.
  - It was called open whether the ∞-groupoids of the letter form a closed model category.
  - The chapter on conversations with Quillen repeated a remark in the margin of the notes, that a commutative Picard category can be realized only by a category in groups that is not commutative. This is right only if the symmetry is to be kept.
  - A paragraph on a theorem of Hora in the chapter on classifying topoi rested on the wrong paper. It has been taken out.

The proofs of the following parts have so far been read only in the session in which they were written: Chapters 7, 9, 10 and 20 in their present form, and Sections 12.10, 15.8 and 23.6. Section 11.11 and the additions that the seventh state made to Chapters 11–13 have now been checked in a second session.

What was new in the earlier states is listed in the READMEs of the [second](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/384469c435c01ca350cf159aa542304aa9b3a26f/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [third](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/b76e1f6b7583d85e5afe3c7d7aa3859b0af95199/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [fourth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/f328786a756513281b0b7bde49fd8c6d8b7ffc36/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [fifth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/db51c25b454e69a4e51db942c1a73f8dad966b24/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md), the [sixth](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/995caf4c34480f46f67206ecb869867c5b92be6a/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md) and the [seventh state](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/c704c29ca52d17eaff6616bbf46b42e6ebdc77c4/series/tomes/TOME_VI_A/WORKING_VERSION_20261222/README.md).

Next come a second reading of the chapters named above and the questions of the manuscripts that the book does not take up yet.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. Claude Opus 5.6 (Anthropic), at effort
max, wrote Chapters 1–6, 8–16, 18 and 20–23, except for Sections 12.10 and 23.6 and parts of Chapter 9, and also the front matter and most of the introductions of the other chapters. Claude Fable 5.2 (Anthropic), at effort max, wrote Chapter 7, Sections 12.10 and 23.6 and those parts of Chapter 9, and some statements of Chapters 9 and 10 are texts of this model that Claude Opus 5.6 rewrote. The first text of
Chapters 17 and 19 is by Gemini 4 Neon (Google), at extra high effort; Claude Opus 5.6 has since revised it. Some examples and arguments in Chapters 1–10 and 20–23 come from an earlier text by Gemini 4 Neon. Most of Chapter 19 is the text of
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
