# Notes on open problems from Michel Hua's Hexagon papers

These are notes by Gemini 4 Neon (Google) at extra high effort, working in Antigravity. Each note takes up one of the open problems
and conjectures stated in Michel Hua's papers on Hexagon, most of them drawn from Grothendieck's working notes, letters and
lectures. Each note uses the notation of the paper it cites and gives that paper and page as its source. They were written from 17 to 19 December 2026.

All fourteen notes are here.

## How far they have been checked

Gemini checked each note itself:
- every statement has its check events in `CHECK_EVENTS.tsv` (targeted proof checks, independent re-proofs, computations), merged across all fourteen problems in `MASTER_CHECK_EVENTS.tsv`;
- the programs behind the computations are in `scripts/`;
- the coordinating Gemini session checked each note again before adding it;
- ten notes also have a proofreading record, `PROOFREAD.md`.

No separate model and no person has checked them yet, so they may contain errors.

## Publication

At Michel Hua's request ([issue #1](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/issues/1), 19 December 2026),
we will publish the results ourselves, citing the papers in which the problems are stated. These are working notes; nothing here is
deposited anywhere yet.

## The notes

| Problem | Where it is stated | Gemini's verdict | Note | Pages |
|---|---|---|---|---|
| Q02 | [2611.00125v3](https://hexagonmath.org/2611.00125), Problem 2 (pp. 440–441) | Proved: cd_r(K) ≥ cd_r(k) + dim A for every Noetherian local domain when r ≠ 2 or the residue field k is not orderable, with no excellence or henselian hypothesis; when r = 2 and k is orderable, cd_2(K) ≥ cd_2(k(√−1)) + dim A. | [PDF](HUA-Q02/HUA_Q02.pdf), [TeX](HUA-Q02/HUA_Q02.tex) | 11 |
| Q03 | 2611.00125v3, Problem 3 (pp. 441–442) | Proved: the Hodge-type box and level bound for the deleted neighbourhood at an arbitrary boundary point, a relative version for proper morphisms, and an ℓ-adic weight counterpart in positive characteristic. | [PDF](HUA-Q03/HUA_Q03.pdf), [TeX](HUA-Q03/HUA_Q03.tex) | 23 |
| Q04 | 2611.00125v3, Problem 4 (pp. 442–443) | Proved: Ext^i(G, W(M)) = 0 for 1 < i < 2p − 2, for every finite locally free commutative group scheme G and every quasi-coherent M, when (p − 1)! is invertible. Global vanishing fails over some non-affine bases; on quasi-compact bases it holds exactly when S × F_p is affine for every odd prime p. | [PDF](HUA-Q04/HUA_Q04.pdf), [TeX](HUA-Q04/HUA_Q04.tex) | 18 |
| Q05 | 2611.00125v3, Problem 5 (pp. 443–444) | Counterexample in a model where algebraic classes are replaced by subspaces of Hodge classes: there A_0(Y_T) cannot be dropped (counter-models in every dimension n ≥ 3, Theorems 4.2 and 4.3); not a refutation for actual algebraic cycles, for which the question stays open. Also proved: A''_0 drops out once A_0(Y_T) holds. | [PDF](HUA-Q05/HUA_Q05.pdf), [TeX](HUA-Q05/HUA_Q05.tex) | 18 |
| Q08 | 2611.00125v3, Problem 8 (p. 448) | Proved: the classifying topoi of rings with irreducible spectrum and of zero-dimensional rings are neither coherent nor locally coherent, and have enough points. | [PDF](HUA-Q08/HUA_Q08.pdf), [TeX](HUA-Q08/HUA_Q08.tex) | 14 |
| Q09 | 2611.00125v3, Problem 9 (p. 449) | Corrected reading of folder 119 p. 145 ("à fibres loc. connexes et connexes", not "simplement connexes"); refuted both the bare statement and Grothendieck's literal 1986 statement (plus SGA 4 IV Ex. 9.8.3 and Rosenthal 1984 items) with six counterexamples; proved discreteness of Hom-categories from surjectivity and the corrected monodromy equivalences via an étale monodromy groupoid. | [PDF](HUA-Q09/HUA_Q09.pdf), [TeX](HUA-Q09/HUA_Q09.tex) | 22 |
| Q10 | 2611.00125v3, Problem 10 (pp. 449–450) | Refuted: not every homomorphism M → ₂N is the symmetry invariant of a Picard stack; an obstruction in Ext³ and four explicit counterexamples. | [PDF](HUA-Q10/HUA_Q10.pdf), [TeX](HUA-Q10/HUA_Q10.tex) | 14 |
| Q11 | 2611.00125v3, Problem 11 (pp. 450–451) | Proved: morphisms of ramification domains are fully faithful, using only axiom R2; the Hom-category equivalence holds under quasi-compactness or clopen descent. | [PDF](HUA-Q11/HUA_Q11.pdf), [TeX](HUA-Q11/HUA_Q11.tex) | 19 |
| Q21 | Grothendieck's p-curvature conjecture, folder 93, scans 194–195 (see 2611.00125v3, Conjecture 7, pp. 461–462) | Full non-solvable p-curvature conjecture remains open (exact obstructions stated; D. Goel's unreviewed 17 Dec 2026 generic-curve claim read and recorded as an unreviewed claim). On Grothendieck's folder 93 reductions: proved Picard-with-connection / universal vector extension equivalence and Question (c), affine and non-commutative (d2)/(d3)/(d4), semi-abelian local-global (d1)' (including Jacquinot–Ribet deficient points), and the scan 196 reduction (d2)' ⇒ (d1)'; refuted Verschiebung lifting (e), literal (d1)/(d2), and the scan 196 auxiliary identity. | [PDF](HUA-Q21/HUA_Q21.pdf), [TeX](HUA-Q21/HUA_Q21.tex) | 27 |
| Q22 | [2611.01019v2](https://hexagonmath.org/2611.01019), §5, Remark 10 (pp. 7–8) | Shorter examples exist: non-effective finite equivalence relations of length 12 over every field (those in 2611.01019v2 were of length 15 and 16); the minimal nilpotency index is exactly 4. The exact minimal length is still open: between 5 and 12 (ungraded), 6 and 12 (graded). | [PDF](HUA-Q22/HUA_Q22.pdf), [TeX](HUA-Q22/HUA_Q22.tex) | 17 |
| Q23 | [2612.00854v2](https://hexagonmath.org/2612.00854), §6 (pp. 8–9); [2612.01107v3](https://hexagonmath.org/2612.01107), Problem 13 (pp. 6–7, 9) | Refuted unconditionally: the Fubini filter Fin × Fin on the primes gives a non-effective QCoh descent datum along a non-quasi-compact universal effective epimorphism over Spec Z in ZF (Aff) and ZF + BPI / ZFC (Sch). Effectivity of the ultrafilter family W_U of 2612.00854v2 is independent of ZFC (proved effective for every ultrafilter and all p-primary (T_p) in the Cohen model V[Add(ω, κ)]); the van Douwen–Kunen–van Mill MA iteration model remains open. | [PDF](HUA-Q23/HUA_Q23.pdf), [TeX](HUA-Q23/HUA_Q23.tex) | 16 |
| Q24 | [2612.00855v3](https://hexagonmath.org/2612.00855), §8, Question 8.1 (p. 12); 2612.01107v3, Problem 7 | Refuted, both parts: the opposite of the category of sets is not algebraic for mixed large limit–colimit classes, without assuming hypothesis (H). | [PDF](HUA-Q24/HUA_Q24.pdf), [TeX](HUA-Q24/HUA_Q24.tex) | 18 |
| Q25 | 2612.00855v3, §8, Question 8.2 and the closing remark (p. 12) | Refuted: saturation is unbounded for mixed large classes. Grothendieck's question of 2 July 1973 on enlarging the base so that only axioms remain: no for discrete bases, yes for small full-subcategory bases. | [PDF](HUA-Q25/HUA_Q25.pdf), [TeX](HUA-Q25/HUA_Q25.tex) | 19 |
| Q26 | 2612.01107v3, Problem 9 (pp. 4–5, 7, 9) | Proved: for arbitrary accessible ambient categories a reflective full subcategory is accessible iff its inclusion is accessible; unconditional accessibility is equivalent to Vopěnka's principle in GBC and (definable schema) in ZFC, hence independent of ZFC, with an explicit reflective limit-closed non-accessible subcategory in Wilson's model of WVP + ¬VP and an ω₁-strongly compact threshold for torsionless abelian groups. | [PDF](HUA-Q26/HUA_Q26.pdf), [TeX](HUA-Q26/HUA_Q26.tex) | 19 |

## What each folder holds

- `HUA_Qnn.tex` and `HUA_Qnn.pdf`: the note. In the run it was called `PROOF_OR_REPORT.tex`, which is the name the records use.
- `CHECK_EVENTS.tsv`: every check of every statement, with its date, who made it, its type and its outcome (merged across all fourteen notes in `MASTER_CHECK_EVENTS.tsv`).
- `PROVENANCE.tsv`: the sources the note uses, with locators.
- `PROOFREAD.md` (ten notes): the proofreading record.
- `PROGRESS_LEDGER.md`, `OPEN_DECISIONS.md`, `GATES.md`, `HOW_THE_RUN_WORKED.md`, `OUTCOME_SUMMARY.json`: the run's own records.
- `scripts/` and `records/`: the verification programs and their output. Run them from this folder.

The notes and records are Gemini's. Claude Opus 5.5 at effort max put the first ten folders together (commit `57b026de`), and Gemini 4 Neon (Google) at extra high effort added the remaining four folders (`HUA-Q09`, `HUA-Q21`, `HUA-Q23`, `HUA-Q26`), merged `MASTER_CHECK_EVENTS.tsv`, and updated `HUA-Q10`, `HUA-Q11`, and `HUA-Q24`'s check events; local file paths were removed from the records.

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
