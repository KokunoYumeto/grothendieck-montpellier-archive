# Comparison: integral transpose and point-group duality

## Immutable derivation and chronology

The pre-comparison derivation is records/derivations/ch02_integral_transpose_before_source.md, SHA256 48f1c5d9e52006ee56cbc8e7680c875c441988d02e9998c953366f05f52265fc, saved by clock reading 2026-12-05 14:13:45 UTC.

Model/settings: inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. No model override.

Its exposure declaration remains controlling. Earlier inherited lines 296–320 already supplied the ordinary Frobenius/Verschiebung obstruction and prime-to-p argument; lines 322–334 supplied the integral transpose statement, descent through N^1=0, and cylinder hint. Therefore this is not a wholly blind reproof. The later transpose proof and sixfold transpose consequence were first opened after the above save.

Post-save comparison read only the following relevant ranges of:

source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_cycle_equivalence.tex

SHA256 0ab0143679376b5219734e4cda2e7c71a9a17030aabc148555af513ee40c459d:

- 296–341: previously exposed point-duality boundary and integral transpose statement;
- 490–510: cylinder typing and theorem statement, not its proof;
- 584–603: actual integral-transpose proof and the warning about rationalizing its premise;
- 876–889: transpose consequence of the sixfold statement, without its construction or effective proof.

These ranges were opened after 14:13:45 and before clock reading 14:14:32 UTC. The effective sixfold construction, sixfold_comparison, and the cylinder theorem's proof have still not been opened by this worker.

## Exact comparison table

| Inherited locator | Claim | Comparison |
|---|---|---|
| lines 322–334; eq:bce-integral-transpose; manuscript scan 037 | For i+j=n+1, an actual integral Z gives P^j(X)→P^1(A)=A^vee(k), determined by u_Z | Confirmed. The saved derivation gives the exact codimension i+j−n=1 and descent using ideal stability and N^1(A)=0. |
| lines 495–509; eq:bce-cylinder, thm:bce-cylinder; scan 038 | Integral u_Z=0 forces the integral prime-to-characteristic cylinder to vanish | Used as an explicitly permitted input, not independently re-proved in this record. The source and Tate twist agree exactly with the saved derivation. |
| lines 585–601 | Generate by curve families, compose to a divisor correspondence, detect its Jacobian→A^vee map on Tate modules | Confirmed. The saved proof has the same mathematical reduction, expands the divisor-correspondence/Kummer identification, and separates the rational detection step from the integral conclusion. No Tate conjecture is needed. |
| line 603 | The cylinder premise cannot simply be replaced by u_Z⊗Q=0 | Not re-proved here. The saved proof does not make that replacement. |
| lines 877–888 | For the sixfold codimension-four example, transpose P^3(X)→Pic^0(E) is zero despite u_Z⊗Q nonzero | Confirmed conditionally on the existence statement. The saved derivation makes the realized-family group explicit and proves noninjectivity after rationalizing that group. It has not checked existence/construction of the example. |
| lines 296–315; eq:bce-ordinary-curve, eq:bce-transpose-obstruction; scan 036 | Ordinary elliptic Frobenius inverse has an algebraic multiple but admits no additive integral dual extension | Confirmed by the saved argument and exact arithmetic controls. This was previously exposed and is not an independent rediscovery. |
| lines 316–320 | A prime-to-characteristic multiplier forces a point-group map to be algebraic | Confirmed. The saved record identifies the exact distinction between killing A[m](k) and the finite group scheme A[m]. |
| scan 037 general proposal; lines 336–339 | General complementary transposition on all up-to-multiple maps | Not promoted to a theorem. The integral realized-family result is strictly narrower, and the ordinary example blocks a universal additive extension. |

The source proof contains no mathematical discrepancy in these ranges. Its terse reference to a divisor correspondence's Tate map is valid; the saved proof supplies the usual Kummer/Poincare compatibility. It must not be interpreted as faithfulness for arbitrary abstract point-group homomorphisms.

## Additional exact conclusions in the saved derivation

These are transparent deductions of standard group and abelian-variety facts; no literature priority is claimed.

1. For a divisible group G, an m-th homomorphism root of f:G→H exists exactly when f kills G[m], and is unique.
2. Applied to f:A→B, point-divisibility requires killing A[m](k), whereas algebraic divisibility requires killing A[m] as a group scheme.
3. The canonical rational class of a point map is f/m. Its dual acts on geometric point groups exactly when f^vee kills B^vee[m](k); this condition is independent of presentation.
4. Prime-to-p denominators can be removed from every allowable presentation.
5. For supersingular elliptic curves, multiplication by p is bijective on geometric point groups. The resulting point-map category is Hom_av⊗Z[1/p], and ordinary duality extends there. The ordinary counterexample must not be transferred to this case.
6. Neither this positive supersingular case nor rational isogeny-category duality validates unrestricted rational division on integral groups of geometric points.

## Primary verification after the derivation

Only basic prerequisites were checked; no new treatment of the exact transposition assertion was sought.

### Milne

Milne, J. S. (2008). Abelian varieties (Version 2.00). https://www.jmilne.org/math/CourseNotes/AV.pdf

Opened through the web primary at version/date text March 16, 2008 (the version history gives March 17). Exact locators verified:

- I, Theorem 7.2, printed p.33: multiplication maps are isogenies; etaleness away from the characteristic.
- I, Remark 8.12, printed p.39: quotient/factorization by a finite reduced subgroup; used only for the prime-to-p instance.
- I, Theorem 10.15 and Lemma 10.16, printed p.49: injectivity on Tate modules and prime-to-characteristic divisibility of algebraic homomorphisms.
- I, Theorem 12.1, printed p.55: H^1–Tate identification.
- III, Lemma 9.2 and Corollary 9.6, printed pp.114–115: Kummer identification and the H^1 identification of a curve with its Jacobian.

The full finite group-scheme quotient criterion in the saved derivation is a named standard quotient property. Milne's Remark 8.12 was not represented as a proof of the nonreduced generality.

Web reference IDs in this session: turn158521748view0; turn908989727view3–5; turn193463840view0–1. No new local Milne PDF was downloaded or placed in the deliverable.

### Ordinary/supersingular and Frobenius inputs

Sutherland, A. V. (2021). 18.783 lecture 13: Ordinary and supersingular curves. MIT OpenCourseWare. https://ocw.mit.edu/courses/18-783-elliptic-curves-spring-2021/6b139f926bbbe94db322ea23300b0246_MIT18_783S21_notes13.pdf

Verified pp.1–2, including Theorem 13.3 and Corollary 13.4: geometric p-torsion criterion; dual Frobenius factorization; supersingular equivalence with Frobenius trace divisible by p, and trace zero over F_p for p>3. The source confirms the 8-point ordinary and 6-point supersingular classifications computed here. Web reference turn830327254view0.

Ulmer, D. (2011). Elliptic curves over function fields. https://math.arizona.edu/~ulmer/research/papers/2011.pdf

Verified Lecture 1 §§2–3, printed pp.225–226: relative Frobenius, its dual Verschiebung, and the Hasse-invariant coefficient formula used by the exact check. Web reference turn830327254view1.

These primary web readings finished by clock 14:14:50 UTC, after the derivation save. No source PDF or extraction was written inside TOME_II_B.

## Reproducible computation

- code/ch02_pointgroup_duality_checks.py, SHA256 5461ce3729ce9d457787aeca364cc0234578ed191abcb6edaa15a9c18f254b60.
- records/CH02_POINTGROUP_DUALITY_CHECKS.json, SHA256 0260aea645f0c54ffe632d26c193bc9dfb68f7e6c801cec01af3f33ba42d6c40.

Four positive checks pass. Three intentionally false controls fail. All arithmetic is exact over F_5 or finite cyclic groups. The report explicitly says geometric p-torsion was not enumerated, and names the Hasse criterion as its geometric input.

The filesystem modification timestamps are not used as chronological evidence because they differ from the tool's UTC clock. The authoritative sequence is the saved derivation/hash receipt before the later read calls.

## Remaining scope

No gap remains in the restricted integral transpose argument under the supplied cylinder theorem. General representative-independence of arbitrary algebraic maps between abstract P-groups, inverse closure, and a universal integral point-map duality have not been inferred. Sixfold existence is still a separate input for this record; the next assigned task is to verify the effective quadric-hypersurface application before reading that inherited proof.

No chapter, master inventory, shared aggregate record, or original source was edited.

