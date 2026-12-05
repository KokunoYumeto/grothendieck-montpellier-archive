# Cylinder proof comparison after independent derivation

Date: 5 December 2026. Worker: GPT-6 Astra Pro, `/root/proof_structure`, inherited effort setting (numeric setting not exposed), TOME_II_B.

## Chronology and scope

The complete independent derivation, its source-verification appendix, and the exact controls were written and reported to the parent before the supplied proof was opened. The parent then authorized this comparison. The first opening of the supplied proof occurred after the Chapter 1 referee report was written: only lines 513–610 of `draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_cycle_equivalence.tex` were displayed and read. No claim is made to have read the whole cycle-equivalence unit or its research proof.

Independent derivation SHA-256 at comparison: `ec5fb23cceed4c6d9b614f79978daedd7b9df288b74562192cc64af1fa0abc8e`.
Supplied complete file SHA-256 identifying the compared range: `0ab0143679376b5219734e4cda2e7c71a9a17030aabc148555af513ee40c459d`.

This comparison is a separate targeted check. It does not retroactively convert the independent derivation into a proof-informed reading. Earlier statement summaries were disclosed in the independent exposure record.

## Comparison result

**Agreement on the torsion-annihilation lemma and the cylinder implication. No gap found in the compared proof.** The most delicate positive-characteristic step is the same in both derivations: specialize the whole finite expression for a torsion element, keep the Albanese morphism to a spread abelian scheme, and use the integral H^1 isomorphism to control the special-fibre ell-primary part. The supplied proof explicitly includes this step; the initially identified torsion-of-a-sum risk does not occur in it.

| Point | Supplied proof | Independent derivation | Judgment |
| --- | --- | --- | --- |
| Torsion in a sum | Specializes z=sum W_j*nu_j together with a witness ell^r z=0 | Same full-expression specialization | Correct; neither assumes each original summand is torsion |
| Specialization of Albanese | Spreads b_j:T_j->B_j and uses lisse H^1 to obtain a prime-to-ell isogeny Alb(T_s)->B_s | Same H^1 argument, with explicit ell-primary decomposition | Correct; no unsupported equality of relative and fibre Albanese schemes |
| Finite-field zero-cycles | Uses a curve and torsion of its Jacobian points | Makes the curve normalization and lifting of support points explicit; cites Charles–Poonen Cor.1.9 | Same classical mechanism; added details improve self-containment |
| Torsion prime control | Each special parameter class has no ell-primary component; its image has order prime to ell | Same, with finite-order least-common-multiple explanation in controls | Correct |
| Bloch specialization | Uses Proposition 3.8 and smooth proper base change on Q_ell/Z_ell cohomology | Original printed pages viewed and isomorphism checked explicitly | Exact primary-source match |
| Characteristic zero | Uses regularity of Abel–Jacobi over C and finite-data descent to C | Uses good reduction to finite characteristic uniformly, avoiding Abel–Jacobi as an additional input | Different route in characteristic zero; no novelty claim |
| Passage from point map to torsion zero-cycles | States that integral u_Z=0 sends torsion CH_0(A) into N^i(X) | Explicitly writes xi-([alb(xi)]-[0]) in K_A | Valid omitted routine step; insert the sentence in the tome for clarity |
| Rational-to-integral conclusion | Vanishing on Q_ell/Z_ell implies rational Tate vanishing; duality and torsion-free H^1(A) finish | Detects a nonzero lattice coefficient at a sufficiently deep ell-power layer, then uses the integral trace pairing | Both valid; independent proof makes the finite-torsion limitation explicit |
| Weakened rational premise | Finite-field elliptic diagonal gives zero rationalized point group but nonzero H^1 action | Same construction, using E:y²=x³+x over F_5 and independently enumerated two-torsion | Correct control; not proof of the general theorem by computation |

## Suggested exposition additions, not mathematical repairs

1. In the sentence passing from u_Z=0 to torsion CH_0(A), explicitly choose a=alb(xi) and subtract [a]-[0]. This shows exactly where the definition of N^i is used.
2. State that only a finite expression and its finite rational-equivalence witnesses are spread; no simultaneous spreading of the vanishing at every point of A(k) is required.
3. Keep the distinction between Bloch's Theorem 4.2 (proved prime-to-characteristic statement) and its preceding Theorem 4.1 (announced full-torsion assertion). The supplied paragraph already does so correctly.
4. The proof may retain either characteristic-zero route. If it uses Abel–Jacobi, the regularity and torsion compatibility inputs need their own exact source locators, including Bloch Proposition 3.7 for the torsion comparison. The uniform specialization route in the independent derivation avoids that extra input.
5. A single finite torsion-layer computation does not detect all ell-adic coefficients. The exact matrix control 2^r I, invisible modulo 2^r but visible modulo 2^(r+1), should remain in the decisive-step record, not replace the lattice proof.

## Additional consequence in the inspected range

The paragraph following the cylinder proof derives dependence of the complementary divisor-valued transpose only on u_Z. Its structure is sound: represent algebraically trivial classes by curve families, compose to obtain a divisor correspondence, identify its induced map as a homomorphism of abelian varieties, and use the vanishing cylinder plus faithfulness of the rational Tate realization on actual homomorphisms. No Tate-fullness theorem is needed. The phrase “kernel contains the Zariski-dense ell-primary torsion” is justified for an abelian variety over an algebraically closed field with ell invertible; alternatively Hom-to-Tate injectivity gives the same conclusion immediately. This paragraph was checked only at the given range; the preceding definition of the complementary transpose was not opened in this comparison.

## Check event recommended

For the supporting lemma and main cylinder theorem: current-run independent re-proof by the same model, followed by a separate supplied-proof comparison with agreement. Preserve the earlier inherited checks. There is no reason to label these results unestablished after this check. Novelty and the full surrounding chapter's coverage remain separate decisions.
