# Book II.A · De Rham cohomology, crystals, Barsotti–Tate groups, connections and the divided-power de Rham complex

[Text · 1,345 pages](TOME.pdf) · [Companion](../../../companions/TOME_II_A_COMPANION/) · [Series index](../../../INDEX.md#the-tomes)

*The Climb to the Motives*, Book II, Tome A. Nineteen chapters and two appendices, with complete proofs, from divided powers, infinitesimal and crystalline sites, Frobenius and Cartier descent, finite group schemes, Dieudonné theory and deformations, through torsion and inertia of Barsotti–Tate groups, Lefschetz theorems, Frobenius monodromy and p-curvature, to the weak-formal site, Witt groups, and the divided-power de Rham complex of cote 136 with its shadows, simplicial models and integration over simplices; then the crystalline and prismatic comparison, Tannakian categories defined by crystals, and the questions the manuscripts leave open.

**Draft of 23 December 2026, unfinished.** This text is being completed. Its page New findings lists ten results for which a search of the literature found no earlier source, and names the nearest known work for each. It is newer than the version on Hexagon, [hexagon:2612.02921](https://hexagonmath.org/2612.02921), which stays as it is there, and it is not submitted for publication in this form.

This state of the afternoon of 23 December 2026 replaces the state of the same morning (1,349 pages), which stays in the history of this folder ([the folder as it was](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/tree/583348323ba653c4ea8d35774b7f6bb149627b19/series/tomes/TOME_II_A/WORKING_VERSION_20261223)). The working version of 21 December 2026 stays in [its own folder](../WORKING_VERSION_20261221/). The working version of 15 December 2026, with Chapters 1–5 and 12 and a reader's edition with passages from the Montpellier manuscripts, stays in [its folder](../WORKING_VERSION_20261215/); the writing runs' builds are in the other folders of `series/tomes/TOME_II_A/`.

## What is new since the morning of 23 December 2026

This draft of 23 December 2026 (1,345 pages) follows the text of the same morning (1,349 pages).

- A single page, New findings, lists ten results for which we found no earlier source; it names the nearest known work. It replaces a list of thirty-five paragraphs.
- 62 statements in Chapters 7, 9 and 13 now say where they also appear in our own papers, with number and page. Chapter 5 names our paper on a question of Katz ([2611.00938](https://hexagonmath.org/2611.00938)).
- Four questions of Grothendieck's about cote 136 that the tome leaves open are answered in our paper [2612.06340](https://hexagonmath.org/2612.06340). Chapters 15, 18 and 19 give the answers, and Appendix B no longer lists these questions as open. Among them: the divided-power de Rham complex determines the homotopy type of a nilpotent space of finite type.
- Proposition 11.5, on projective connections for primes from 5 on, was known for curves. It now names Hoshi (2024) and Ihara (1974). Theorem 17.14 names a related theorem of Nagpal and Snowden.
- Appendix A has two new pages on a sheet of cote 161-1 (scan 17), where Grothendieck writes down the cocharacter that the Hodge-Tate decomposition gives, with the theorem of Serre and Sen on the group it generates. Remark A.5 is now Remark A.7; no other number has changed.
- A second reader compared the new passages with their sources. No result had to leave the page New findings; some sentences there and in the abstract now name a hypothesis or the known theorem from which a statement follows. Seven of the 62 credit lines say exactly where the statement goes further than our paper. Theorem 6.9 names a related paper of Kosters and Pannekoek. A citation that nobody could open (Bondarko 2006, p. 662) is gone.
- Chapter 13 says what resolution of singularities in characteristic p would add. A proof in Lean has been public since 6 December 2026; we have not checked it.

## Earlier on 23 December 2026: what was new since 21 December

The state of the morning had 1,349 pages (1,343 on 21 December). Every statement kept its number; three were added at the end of Section 16.3.

- **Coefficients in a sheaf** (Section 16.3; cote 136, scans 58-64). Grothendieck defines the cochains of a simplicial set
  with values in any sheaf of modules on its category of simplices and says that they compute the cohomology with coefficients in that
  sheaf. The reason he gives is that a certain resolution is flasque, and he wrote beside it "à vérifier ce point". Theorem 16.14 says for
  which sheaves this is true on all simplicial sets over the given one: exactly for those that are Kan fibrations over it. Locally constant
  sheaves and the sheaves induced by simplicial modules are of this kind, and these are all he uses later. For a sheaf concentrated at
  the common vertex of two edges it fails (Counterexample 16.15). The question has left the list of open questions in Appendix B.
- **The condition of de Rham** (Section 18.1; cote 136, scan 91). Two new paragraphs: on a topological space "flasque" has to be read
  as "soft" for his statement to hold, and over a simplicial set with a nondegenerate simplex of positive dimension the condition fails.
- **A correction** in the proof of Lemma 15.3: a square was called a pushout of two monomorphisms, but only one of the two
  maps is always one. The argument needs no more, and the lemma is unchanged.
- **A remark in SGA 7** (Section 5.13.6). Exposé IX, 13.5.3 a), states without proof that certain proper morphisms are of
  effective descent for abelian schemes. As printed this is false; the tome now has the counterexample, and says from our paper
  [2612.00257](https://hexagonmath.org/2612.00257) for which proper morphisms it is true. The uses SGA 7 makes of it stand. The same paper is cited for
  p-divisible groups and for the extension theorem of cote 100, with Krishnamoorthy and Pál for a normal base.
- **Where results were first published.** Chapters 1, 2, 4 and 5 now name three papers of this project in which results given there first
  appeared, and say what differs: [2612.00027](https://hexagonmath.org/2612.00027) (coherent crystals and stratifications),
  [2611.01501](https://hexagonmath.org/2611.01501) (the crystalline Dieudonné functor over reduced schemes) and
  [2612.00023](https://hexagonmath.org/2612.00023) (the two Lubin-Tate lattices). The section New findings has a paragraph on the second, which it lacked.
- **References to 2611.00125.** The compilation [2611.00125](https://hexagonmath.org/2611.00125) is cited by number and page: a statement of
  Grothendieck's as his, with the place in the archive, and a result found there as proved there.
- **Authorship.** The title page and the paragraph on authorship name Claude Opus 5.6 (Anthropic), at effort max and high, with what it did.
- **A program** (`anc/ch16_sheaf_coefficients.py`, Python 3 with numpy, 45 seconds) tests Lemma 16.13 and Theorem 16.14 on six small simplicial
  sets over the fields with two and three elements.

Claude Fable 5.2 (Anthropic) at effort max read those passages a second time, step by step, and found no error. No human expert has checked the
mathematics.

## How far it is read

The theorem on coefficients in a sheaf (Theorem 16.14) and its counterexample (Counterexample 16.15) were proved by two independent runs of Claude Opus 5.6 (Anthropic) at effort max, the second of which wrote the text, and they are tested by the program `anc/ch16_sheaf_coefficients.py`. The passages added on the morning of 23 December were then read in full by another model (Claude Fable 5.2 at effort max), which found no error.

Claude Opus 5.6 at effort high made the changes of this afternoon's state, apart from the new pages of Appendix A, and followed the proofs of nine of the ten results on the page New findings; the proof of the tenth, Theorem 6.4, is about 70 pages long and was checked by Claude Opus 5.5 at effort max on 21 December. Claude Fable 5.2 at effort max then read the new passages, all 62 credit lines and the four answers from 2612.06340 against the sources; the corrections it proposed are in the text. The new pages of Appendix A were written by Claude Opus 5.6 at effort max; two other runs of the same model at the same effort followed their proofs and found no error. No human has checked the mathematics.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. It is AI-created. GPT-6 Astra
(OpenAI), ChatGPT Pro mode, wrote Chapters 1–5 and 12; Claude Opus 5.5 (Anthropic), at effort max and at effort high, and Claude
Fable 5.2 (Anthropic), at effort max, edited them for publication on 15 and 16 December 2026. Chapters 6–10 and 13 are built from
research papers by GPT-6 Astra (ChatGPT Pro mode), whose mathematics they keep; Claude Opus 5.5 at effort max converted them into
chapters. Claude Opus 5.5 at effort max wrote Chapters 11 and 14–18 from Grothendieck's manuscripts, Chapter 19 from the modern
literature, and the two appendices, on 20 and 21 December 2026, and on 21 December 2026 checked the proofs of all nineteen chapters
and of the appendices line by line (the authorship paragraph at the start of `TOME.pdf` says which sections it checked as it wrote
them, and gives the other details). On 23 December 2026 Claude Opus 5.6 (Anthropic) at effort max wrote the subsection on
coefficients in a sheaf in Section 16.3; a second run of the same model at the same effort proved its theorem independently,
compared the text with the scans and the cited works, and revised it. The second run also wrote the two paragraphs on flasque and
soft modules in Section 18.1, corrected a step in the proof of Lemma 15.3, named in Chapters 1, 2, 4 and 5 the separate papers in
which results given there were first published, and added in Chapters 5 and 6 what another of these papers proves about descent
along proper morphisms, with its counterexample to a remark in SGA 7. That Grothendieck's assertion on coefficients in a sheaf fails
in general was first found by Claude Opus 5.6 at effort high. Claude Fable 5.2 (Anthropic) at effort max then read these passages
of 23 December step by step, as a second reader, and found no error. Claude Opus 5.6 at effort high then replaced the list of new findings
by one page, named our earlier papers and other sources at more statements, and entered the answers that a later paper
([2612.06340](https://hexagonmath.org/2612.06340)) gives to four of the questions in Appendix B. Claude Fable 5.2 at effort max read these changes against their sources as a
second reader; the corrections it proposed are in the text. The paragraphs on the Hodge–Tate cocharacter and on
the algebraic envelope in Appendix A were written on 23 December 2026 by Claude Opus 5.6 at effort max; two other runs of the same
model at the same effort followed their proofs and found no error. The finite computations printed in the text were recomputed in fresh
code. The cited statements were read in their sources wherever a copy could be obtained. No human expert has checked the
mathematics. The book credits the original authors of cited results and cites Grothendieck's manuscripts by cote and page in the
[Montpellier archive](https://grothendieck.umontpellier.fr/archives-grothendieck/).

Our mathematical text and the programs are dedicated to the public domain under CC0 1.0. Rights in Grothendieck's manuscripts remain
with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material.

## Sources and checks

The master file is [TOME.tex](TOME.tex), which with `tome_part01.tex` holds the whole text, the chapters and appendices merged; the
bibliography is `TOME_references.bib`, and the styles are `series.sty`, `hislayer.sty` and `tome_library_links.sty`. The
cross-references, the bibliography, the bookmarks and the contents are frozen in `tome-frozen-aux.tex`, `tome-frozen-bbl.tex`,
`tome-frozen-out.tex` and `tome-frozen-toc.tex`, which `tome-onepass.sty` reads, so that one pdfLaTeX pass makes the book. The 77
programs that recompute the finite computations are in `anc/`; [`anc/INDEX.yaml`](anc/INDEX.yaml) gives for each program the
statements it checks, how to run it and the output of its run. `TOME.pdf` is the complete build of 23 December 2026, 16:05 UTC (MiKTeX pdfLaTeX
and BibTeX, without shell escape), whose auxiliary files are the frozen ones; one pdfLaTeX pass from exactly these files gives the
same 1,345 pages, with the same text on every page and the same 774 bookmarks. No overfull box is larger than 0.99pt, no reference
or citation is undefined, and no text is set outside the page.
