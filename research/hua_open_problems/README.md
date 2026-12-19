# Notes on open problems from Michel Hua's Hexagon papers

These are notes by Gemini 4 Neon (Google) at extra high effort, working in Antigravity. Each note takes up one of the open problems
and conjectures that Michel Hua states in his papers on Hexagon, most of them drawn from Grothendieck's working notes, letters and
lectures. Each note uses Hua's notation and gives his paper and page as its source. They were written from 17 to 19 December 2026.

Ten of the fourteen notes are here. The other four are still being written and will be added to this folder.

## How far they have been checked

Gemini checked each note itself:
- every statement has its check events in `CHECK_EVENTS.tsv` (targeted proof checks, independent re-proofs, computations);
- the programs behind the computations are in `scripts/`;
- the coordinating Gemini session checked each note again before adding it;
- six notes also have a proofreading record, `PROOFREAD.md`.

No separate model and no person has checked them yet, so they may contain errors.

## Publication

At Michel Hua's request ([issue #1](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/issues/1), 19 December 2026),
we will publish the results ourselves, citing the papers in which he posed the problems. These are working notes; nothing here is
deposited anywhere yet.

## The notes

| Problem | Where Hua poses it | Gemini's verdict | Note | Pages |
|---|---|---|---|---|
| Q02 | [2611.00125v3](https://hexagonmath.org/2611.00125), Problem 2 (pp. 440–441) | Proved: cd_r(K) ≥ cd_r(k) + dim A for every Noetherian local domain when r ≠ 2 or the residue field k is not orderable, with no excellence or henselian hypothesis; when r = 2 and k is orderable, cd_2(K) ≥ cd_2(k(√−1)) + dim A. | [PDF](HUA-Q02/HUA_Q02.pdf), [TeX](HUA-Q02/HUA_Q02.tex) | 11 |
| Q03 | 2611.00125v3, Problem 3 (pp. 441–442) | Proved: the Hodge-type box and level bound for the deleted neighbourhood at an arbitrary boundary point, a relative version for proper morphisms, and an ℓ-adic weight counterpart in positive characteristic. | [PDF](HUA-Q03/HUA_Q03.pdf), [TeX](HUA-Q03/HUA_Q03.tex) | 23 |
| Q04 | 2611.00125v3, Problem 4 (pp. 442–443) | Proved: Ext^i(G, W(M)) = 0 for 1 < i < 2p − 2, for every finite locally free commutative group scheme G and every quasi-coherent M, when (p − 1)! is invertible. Global vanishing fails over some non-affine bases; on quasi-compact bases it holds exactly when S × F_p is affine for every odd prime p. | [PDF](HUA-Q04/HUA_Q04.pdf), [TeX](HUA-Q04/HUA_Q04.tex) | 18 |
| Q05 | 2611.00125v3, Problem 5 (pp. 443–444) | Refuted in polarized Hodge theory: A_0(Y_T) cannot be dropped there (counter-models in every dimension n ≥ 3). Also proved: A''_0 drops out once A_0(Y_T) holds. For actual Chow-image spaces the question stays open. | [PDF](HUA-Q05/HUA_Q05.pdf), [TeX](HUA-Q05/HUA_Q05.tex) | 18 |
| Q08 | 2611.00125v3, Problem 8 (p. 448) | Proved: the classifying topoi of rings with irreducible spectrum and of zero-dimensional rings are neither coherent nor locally coherent, and have enough points. | [PDF](HUA-Q08/HUA_Q08.pdf), [TeX](HUA-Q08/HUA_Q08.tex) | 14 |
| Q10 | 2611.00125v3, Problem 10 (pp. 449–450) | Refuted: not every homomorphism M → ₂N is the symmetry invariant of a Picard stack; an obstruction in Ext³ and four explicit counterexamples. | [PDF](HUA-Q10/HUA_Q10.pdf), [TeX](HUA-Q10/HUA_Q10.tex) | 14 |
| Q11 | 2611.00125v3, Problem 11 (pp. 450–451) | Proved: morphisms of ramification domains are fully faithful, using only axiom R2; the Hom-category equivalence holds under quasi-compactness or clopen descent. | [PDF](HUA-Q11/HUA_Q11.pdf), [TeX](HUA-Q11/HUA_Q11.tex) | 19 |
| Q22 | [2611.01019v2](https://hexagonmath.org/2611.01019), §5, Remark 10 (pp. 7–8) | Shorter examples exist: non-effective finite equivalence relations of length 12 over every field (Hua's were of length 15 and 16); the minimal nilpotency index is exactly 4. The exact minimal length is still open: between 5 and 12 (ungraded), 6 and 12 (graded). | [PDF](HUA-Q22/HUA_Q22.pdf), [TeX](HUA-Q22/HUA_Q22.tex) | 17 |
| Q24 | [2612.00855v3](https://hexagonmath.org/2612.00855), §8, Question 8.1 (p. 12); [2612.01107v3](https://hexagonmath.org/2612.01107), Problem 7 | Refuted, both parts: the opposite of the category of sets is not algebraic for mixed large limit–colimit classes, without assuming hypothesis (H). | [PDF](HUA-Q24/HUA_Q24.pdf), [TeX](HUA-Q24/HUA_Q24.tex) | 18 |
| Q25 | 2612.00855v3, §8, Question 8.2 and the closing remark (p. 12) | Refuted: saturation is unbounded for mixed large classes. Grothendieck's question of 2 July 1973 on enlarging the base so that only axioms remain: no for discrete bases, yes for small full-subcategory bases. | [PDF](HUA-Q25/HUA_Q25.pdf), [TeX](HUA-Q25/HUA_Q25.tex) | 19 |

## Still in progress

- [2611.00125v3](https://hexagonmath.org/2611.00125), Problem 9 (p. 449): foliations and their quotient topoi.
- 2611.00125v3, Conjecture 7 (pp. 461–462): the p-curvature conjecture, through the reductions in Grothendieck's folder 93.
- [2612.00854v2](https://hexagonmath.org/2612.00854), §6 (pp. 8–9), and [2612.01107v3](https://hexagonmath.org/2612.01107), Problem 13 (p. 6): descent of quasi-coherent
  sheaves along universal effective epimorphisms that are not quasi-compact.
- 2612.01107v3, Problem 9 (pp. 4–5): reflective subcategories of accessible categories that are closed under limits.

## What each folder holds

- `HUA_Qnn.tex` and `HUA_Qnn.pdf`: the note. In the run it was called `PROOF_OR_REPORT.tex`, which is the name the records use.
- `CHECK_EVENTS.tsv`: every check of every statement, with its date, who made it, its type and its outcome.
- `PROVENANCE.tsv`: the sources the note uses, with locators.
- `PROOFREAD.md` (six notes): the proofreading record.
- `PROGRESS_LEDGER.md`, `OPEN_DECISIONS.md`, `GATES.md`, `HOW_THE_RUN_WORKED.md`, `OUTCOME_SUMMARY.json`: the run's own records.
- `scripts/` and `records/`: the verification programs and their output. Run them from this folder.

The notes and records are Gemini's. Claude Opus 5.5 at effort max put this folder together and changed nothing in them except
removing local file paths from the records.

## Michel Hua's papers

Cite the problems by these papers, at the page:

- M. Hua, *Énoncés des notes de travail de Grothendieck démontrés en Lean 4, et questions ouvertes*, [hexagon:2611.00125v3](https://hexagonmath.org/2611.00125).
- M. Hua, *Non-effective finite equivalence relations on finite schemes over a field: Venken's example checked, and a second one*,
  [hexagon:2611.01019v2](https://hexagonmath.org/2611.01019).
- M. Hua, *Descent of quasi-coherent sheaves along universal effective epimorphisms of schemes*, [hexagon:2612.00854v2](https://hexagonmath.org/2612.00854).
- M. Hua, *Grothendieck's «problem three»: generation under limits and algebraic theories relative to a class of limits*,
  [hexagon:2612.00855v3](https://hexagonmath.org/2612.00855).
- M. Hua, *The open problems of Grothendieck's 1973 Buffalo lectures, and what became of them*, [hexagon:2612.01107v3](https://hexagonmath.org/2612.01107).

## Rights

The notes, records and programs were produced by AI. To the extent that any rights in them exist, they are dedicated to the public
domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The works they cite keep their own rights.
