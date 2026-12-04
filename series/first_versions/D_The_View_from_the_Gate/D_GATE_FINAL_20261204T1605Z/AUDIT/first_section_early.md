# Independent audit of the first-section catalogue

Date: 4 December 2026. Reader: GPT-6 Astra Pro, delegated `read_early`, inherited effort setting. Author of the catalogue: coordinating reader, not this reader. The fourteen GT catalogue entries were checked against fully read source papers; the ten finite-field and tangent entries below were independently checked at their precise statements. This second exercise is a catalogue audit, **not** a claim that this reader has read all proofs of those two additional papers.

## GT entries

All fourteen destinations are the intended unique proof labels in `sec:gt`. After the following small repairs, the catalogue entries pass at their deliberately compressed one-line scope.

| Proof label | Source checked | Outcome |
|---|---|---|
| `proof:gt-iv` | 2611.00940v2 Theorem 1 | Pass: all full profinite GT, specified Kummer cocycle. |
| `proof:gt-iiiprime` | Same, Theorem 20 and Corollaries 21–22 | Repaired vague “quilt group” to the Nakamura–Schneps subgroup. Do not identify it with the differently normalized HLS group. Generic-surface hypotheses must appear in the chapter for Corollary 22. |
| `proof:gt-normalization` | Same, Theorem 2 | Repaired the order/meaning to the explicit factorization (h\sigma), naming HLS for (h). No Galois-equality inference. |
| `proof:gt-parity` | Same, Theorem 3 and Corollary 4 | Pass, with normalized-domain qualification. |
| `proof:gt-monoid` | 2611.01024v2 Theorem A and Corollaries B,D | Pass. Arbitrary f, odd multiplier, both cycle equations; no pentagon needed. |
| `proof:gt-peripheral` | Same, Theorem E | Added compact oriented surface and nonempty boundary, since “surface group” alone suggests the closed case. Exact hyperbolicity and boundary-permutation conditions belong in the chapter. |
| `proof:gt-quadratic` | 2612.00010v1 Theorem A | Pass. Characters vanish on full GT, hence also Galois; no separation of those latter groups asserted. |
| `proof:gt-lifting` | Same, Theorem B | Pass, provided positive means exponent one, named peripherals unchanged, and the quotient is the full relative residual. |
| `proof:gt-frame` | Same, Theorems 4.17,4.20 and Corollary 4.21 | Pass. The deep witness lies in F''' and the two containments are strict. |
| `proof:gt-finite-obstruction` | Same, Theorem 5.1 and Proposition 5.3 | Repaired “finite nilpotent test” to correction by the nilpotent residual in one finite quotient; the displayed group quotient itself is A4, not nilpotent. |
| `proof:gt-dd` | Willwacher arXiv:2610.15592v4 Theorems 1.1,1.3 and §4.4 | Pass as a claim in a current unrefereed source. The full primary TeX and all proofs were read here. No FIELD_STATE certification is asserted. |
| `proof:gt-pro2-structure` | 2612.00260v1 Theorem A | Pass. The chapter must define Drinfeld GT_2 and avoid silently replacing it by the maximal pro-2 quotient of full GT. |
| `proof:gt-pro2-arithmetic` | Same, Theorem B | Pass. Unramified outside 2 and infinity is exact; it is a quotient-level Galois theorem. |
| `proof:gt-pro2-integral` | Same, Theorem C | Repaired “free in odd weights” to “free on generators in odd weights at least three”: nonzero even-weight brackets do occur. |

The catalogue correctly labels these unrefereed postings as claims. Their full proof readings are recorded separately in `RESEARCH/early_field.md`. This is not a reduction of those readings to an abstract-only check.

## Independent check of root's finite-field entries

Opened `field/hexagon/2612.00014v2/empty_exceptional_sets_for_points_and_sections.tex` lines 64–153, including definitions and all four main theorem statements.

| Proof label | Exact statement | Outcome |
|---|---|---|
| `proof:finitefield-dichotomy` | Theorem A, `thm-charp-dichotomy` | Pass as a catalogue pointer. The chapter must retain proper hyperbolicity, finite base field, and a prime in Σ different from the characteristic. “Noninjective” concerns some finite extension, as in the definition of E_C. |
| `proof:finitefield-large` | Theorem B, `thm-charp-finite` | Pass. “Jacobian-large” is the paper's noninjectivity condition on the product of omitted-prime Tate-module representations, not merely an informal largeness claim. |
| `proof:finitefield-specialize` | Theorem C, `thm-charp-fg` | Pass: hyperbolic, finitely generated over F_p, cofinite Σ, injectivity only. |
| `proof:finitefield-inner` | Theorem D, `thm-charp-second` | Repaired to a nontrivial subgroup of the omitted-prime Sylow group acting inner. The original catalogue used the whole Sylow group, a sufficient but unnecessarily restricted condition. |

## Independent check of root's tangent entries

Opened `field/hexagon/2612.00025v1/rational_tangents_from_arithmetic_correspondences.tex` main statement ranges 84–240 and the displayed theorem/proposition statements at 933–973,1085–1095,1149–1164,1349–1367,1484–1506.

| Proof label | Exact statement | Outcome |
|---|---|---|
| `proof:tangent-hom` | Theorem A, `thm-tangents-twohom` | Pass. Open maps over G_K with one common image, local degrees 1 and 2, no assumed geometricity of the source section. The ordinary parameter group is K×. |
| `proof:tangent-etale` | Theorem B, `thm-tangents-finite` | Pass over Q exactly ±16. Over a general number field the paper gives inclusion in 16μ(K), not equality; catalogue correctly restricts equality to Q. |
| `proof:tangent-unmarked` | Theorem C, `thm-tangents-unmarked` | Pass. “Unmarked” omits the generic arithmetic marking, but the example still marks inertia, the constant normal basis, and a rational base section. Chapter must explain this. |
| `proof:tangent-relative` | `thm-tangents-relative` | Pass. The injection in the relative homotopy sequence is explicitly assumed; statements about cohomology and splitting need their separate K(π,1)/Picard hypotheses in the chapter. |
| `proof:tangent-generic` | `thm-tangents-generic`, `prop-tangents-marked` | Pass as a pointer with the paper's retained geometric hypotheses. The function field is finitely generated over Q and the marking includes G_K→G_k for an identified number field; arbitrary normal bases are not asserted in the full statement. |
| `proof:tangent-ideles` | `prop-tangents-unitdefect`, `prop-tangents-ideles` | Pass. The local-to-global condition includes finite support modulo every n; a bare unrestricted product of local completions is too large. |

## Reference note

Read `sections/00_reference.tex`. The dated reference-work declaration, claim/referee/formalization distinction, paired witnesses and nonreproduction of personal material agree with the supplied instructions and the completed page readings. One editorial adjustment is advisable before both editions are built: “This edition does not reproduce” will read literally false in the companion edition. Use “The main exposition does not reproduce” or condition that sentence on the edition switch. This does not affect the mathematical catalogue gate.

**Gate outcome:** passed for the fourteen GT items and the ten independently checked finite-field/tangent items, after the exact wording repairs applied in `sections/01_new_findings.tex`. No theorem proof has been silently certified by this catalogue audit. No remaining mathematical blocker in the audited entries.
