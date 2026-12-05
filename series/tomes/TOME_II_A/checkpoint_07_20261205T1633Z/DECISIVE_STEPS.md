# Decisive steps and adversarial checks

Writer: TOME_II_A / root, GPT-6 Astra (OpenAI), designated ChatGPT Pro mode; reasoning effort not exposed. Date: 5 December 2026. Finite tests below supplement, and do not replace, the written general proofs.

## Cartier quotient pairing

Decisive step: reducing x^i d(x^j) in B=Lambda[x]/(x^p−a) selects i+j=p. Only this exponent produces x^(p−1); reduction of larger exponents cannot contribute. The anti-diagonal entries j are units over every F_p-algebra. Independent polynomial arithmetic tested 41 matrices and 3318 entries with a second SymPy implementation. Negative control: i+j=p−1 fails in every tested case. Characteristic two deliberately fails the alternating-form claim.

## Pfaffian normalization

Decisive step: the unique matching has coefficient c_p=(−1)^r r!, whose square is Delta=(−1)^((p+1)/2). The ordered-wedge normalization therefore squares to Delta^(−1) times the determinant pairing. Modular elimination, recursive Pfaffians and exact SymPy determinants agree. There are 754 coordinate substitutions and three universal coefficient-polynomial checks, including nonreduced-base-sensitive identities. Negative control: at p=5 the normalized square is 1 while the determinant is −1.

## Frobenius twist and conic obstruction

Decisive step: a norm from the unramified quadratic extension of F_2(s)((t)) has even t-adic valuation; t times a square has odd valuation. The source conic is thus pointless. Riemann–Roch converts any degree-one line into a point, excluding a square root of the canonical bundle. Exact symbolic differentiation checks smoothness. Control: the squared-coefficient conic must have the point (t:0:1), and direct substitution confirms it. Finite-field point counts would not test this imperfect-field assertion.

## Imperfect-field quantifier

Decisive step: the separable closure of F_2(t) excludes t^(1/2), yet etale charts show every nonempty smooth finite-type variety over it has a rational point. This is a conceptual counterexample, not a finite numerical computation. The known theorem at Stacks tag056U is an independently opened control for the smooth-point assertion. The explicit two-variable imperfect field in the preceding construction shows that the existence of some pointless conics remains true.

## Boundary pairings

Decisive step: the boundaries are split summands over the prime field and remain so after scalar extension to arbitrary Lambda. This extends every boundary functional and proves surjectivity of the induced dual map; equal ranks over fields alone would not suffice. Independent statement-only reconstruction by the sources worker is recorded separately. From-definition matrices test 16 cases, 34 pairings and 1068 equations d²=0. Six odd-characteristic controls reject an incorrect unsigned symmetry. Selecting the constant coefficient instead of the top coefficient makes the one-variable pairing degenerate.

## The two Frobenius ranks

Decisive step: F_H=alpha q′ factors a surjection through an injection, whereas F_V=q alpha is a different composite. Exact sequences give rank(F_H)=g without ordinarity. The adjoint uses ⟨z,iota w⟩=S(qz,w). Twelve exact linear-algebra models verify adjoint, images, kernels and zero composites. The nonordinary models reject equality of full and coherent ranks. The two smooth elliptic curves are geometric controls, with Cartier respectively fixed on dx/x and zero on dx.

## Finite divided-power coefficient rings

Printed labels: thm:pd-finite-initial, thm:pd-normal-form and cor:pd-annihilator-length. The universal quotient exists because (Lambda_0-p) intersect J=(Lambda_0-p)J; here p-torsion-freeness of W is used exactly at augmentation. The normal form stands on the reverse ideal inclusion: the proposed coefficient lattice must be stable under every translated carry, not merely contain a list of relations. The constant carry contributes p^(p m_nu), and all earlier carries supply the missing index powers. Both root and a fresh same-model worker derived the two inclusions, including every ordinary quotient indexed by r.

The definition-based program check_pd_coefficient_rings.py verifies11 rings and25 quotients by actual multiplication matrices and p-local lattice tests, and checks Smith invariants independently with SymPy. The known small controls are W^(1)=W[theta]/(8,2theta,theta²−4) at p=2 and W/p^7 plus two W/p directions at p=3. Increasing the proposed scalar-annihilator exponent by one fails in every tested case. The first theta quotient also rejects automatic PD descent: gamma_2(theta) maps to−2 in W/4. The quotient at nu=0 rejects automatic compatibility with canonical base divided powers.

## Canonical exact weights and tail cutoffs

Printed labels: thm:pd-canonical-weight and cor:pd-tail-ideal. The decisive inequality is sum_j v_p(n_j!)<=v_p((sum_j n_j)!), because the associated multinomial coefficient is an integer. The single divided power of p^t attains the claimed exact-weight exponent. A uniform tail cutoff requires the inequality at every later weight, not just at the initial weight. The binary boundary p=2,t=1 has exponent s_2(m), equal to1 at arbitrarily large powers of two.

Exact rational arithmetic and ordered compositions in check_pd_coefficient_rings.py check the weight inequality and sharpness independently of the valuation formula. The adverse control e(3)=2>e(4)=1 rejects a monotone-weight inference. The known boundary (2) in Z/4 has nonzero divided powers at every binary-power index. No completeness hypothesis is used in the algebraic formulas.

## Terminating exponential and the weaker weighted condition

Printed labels: thm:pd-exp-log and ex:pd-weak-logarithm. The inverse identities are integral universal identities evaluated in a genuinely finite divided-weight quotient. A cutoff for (n−1)!J^[n] alone does not permit that evaluation of the exponential. Four finite PD algebras give668 inverse and60,756 group-law checks from exact integral PD operations. The canonical structure on (2) in Z/4 has Log(3)=0 and nonterminating Exp(2); the alternate zero-higher-operation structure on the same ideal has Log(3)=2. This tests the dependence on PD data rather than only the underlying ideal.

## Differentials and two printed source formulas

Printed labels: ex:pd-derivation-term, ex:pd-presentation-sign and ex:pd-indecomposables. The square-zero semidirect formula retains gamma_(p−1)(a)s(a) when specializing to degree p. The rational polynomial ideal detects its omission, and maps the wrong-plus defining relation to2x dx. The factorization obstruction is phi_p(d gamma_p x)=phi_p²(dx), with a nonzero independent ordinary differential in a free characteristic-p algebra. Definition-based polynomial-ring differentials give16,418 Leibniz and157 full convolution checks in three finite free PD algebras; the du_2 coefficient is1 in every case. The general known Beck theorem is not refuted by these local source errors.

## Transport, truncation and the extra vertex

Printed labels: thm:transport-rational, prop:transport-prolongation and prop:transport-contraction. Rational recovery uses invertibility of all factorials; arbitrary coefficient modules are handled at finite diagonal order and inverses follow from the cocycle after reversing vertices. Prolongation survives because at most r commutators can remove diagonal factors, giving an n+r to n map. Exactness survives inverse limits here because the signed contraction itself commutes with transitions.

The program check_transport_from_definitions.py checks917 integral homotopy identities,917 squares of the differential,1,824 transition maps and24 equalizer ranks, as well as Hasse identities and five p-curvature matrix examples. Removing the contraction sign, demanding same-level differentiation, using one common left scalar action for augmentation, or requiring the contraction to commute with a coefficient derivative each has an explicit failing test. The rank-two transport 1+u^pN has the same connection as constant transport but the horizontal identity is not stratified; the rank-one connection d+dx cannot arise from an ordinary stratification.

## The prime-power envelope presentation

The decisive step in PE1–3 is the kernel equality K intersect J=KJ in Gamma_A(I), obtained from the A-linearity of the degree-one map and the inclusion I in A. It needs no cancellation of a scalar. The reduced relation family is justified by the digit basis and by the equality of the ideals generated by all divided-power differences and by their prime-power instances. This proves an ordinary ring presentation of the universal envelope, not an iteration axiom for arbitrary functions on an existing ideal.

The program check_pd_envelope_from_definitions.py constructs four finite module-Gamma rings from their actual module-relation ideals, over Z/4, Z/9 and Z/25. All5,514 elements are enumerated to compare the kernel-intersection and product sets;323 divided-power stability tests pass. For the zero ideal over each of F_2,F_3,F_5,F_7, omitting annihilator relations wrongly retains the degree-p divided variable. The correct envelope is the coefficient field. The separate statement-only PE1–3 reproof is frozen at SHA256d32ea28d096ef4c1fe0cad171e699a756e5c00a2ebd602f717702cdfa96e6c34. The subsequent full-chapter referee accepted the printed presentation and its precise category.


## Cartesian systems and bounded shifts

The cartesian comparison stands on the exact tensor-algebra identification followed by F=H+L and F^(2n+1) contained in H^(n+1)+L^(n+1). The uniform index2n is what permits gluing for arbitrary coefficient sheaves without quasi-compactness. Root and a fresh same-model worker independently derive these assertions; the latter also proves the bounded-shift obstruction directly from the Hom definition. Actual finite tensor-algebra/Hermite computations check651 cases, including composite-base torsion and nonflat coefficients. The264 same-level failures and the monomial u^(r+1)v^(r+1) surviving at every proposed shift r are adverse controls against conflating ordinary Pro with the bounded-shift category.

## All-prime finite PD detector

The critical binary addition defect is repaired by d e uv; at odd primes all mixed degree-p products vanish because K³=0. The complete generating polynomial must also prove uniform nilpotence: every overweight product vanishes, not just each single sequence gamma_n(z). Independent symbolic algebra checks1861 instances acrossp=2,3,5,7 against the PD axioms and weight-product definition. Omitting the binary mixed term fails. The nonzero basis vector uv detects the exact source inequality; no later cohomological application is silently inferred.


## Chapter 2 pre-publication proof gates, 5 December 2026

These packet identifiers are not yet printed labels. Their check events are pending chapter placement; frozen proof records do not imply PDF acceptance.

| Targets | Decisive step | Falsifying control and result |
| --- | --- | --- |
| CI-1a/b | Actual completed row contraction plus bounded-below spectral sequence; extra coefficient comparison is separate data. | No generic tensor/limit exchange: the infinite-rank flat tensor example in the root proof rejects it. |
| CI-2/3 | Ordered universal wedge with total sign; formal Euler contraction. | check_ci_from_definitions.py rejects 1/2! in degree two and reversed total sign; characteristic-p and integral Poincare controls fail as predicted. |
| NF-1 | Ordinary derivative is surjective on Q[x][[t]], whereas t times it has image tB. | Actual derivative matrix Smith factors are units versus t; dx remains outside the scaled image. |
| NF-2 | The all-degree epsilon free resolution is exact and its Hom differentials vanish. | Actual multiplication matrices have equal kernel and image; identity-as-differential control fails. |
| NF-3 | Full exterior Euler contraction includes torsion; d tau and d(u tau) are nonzero. | Two-term truncation produces the two classes, full quotient matrices kill them; wrong differential sign rejected. |
| NF-4 | Characteristic-three connection justified by first-order simple-pole reductions before p-curvature iteration. | Independent rational identities and nonconstant-vector D^3 checks agree; wrong primitive sign and zero-curvature controls rejected. |
| OC-5/6 | Nilpotent-filtration Cech contraction; flatness for the graph's two actions. | Arbitrary coefficients are retained, so coefficient flatness cannot be silently assumed. Full all-module proof is in fresh frozen record. |
| OC-14/15/17 | Endomorphisms defined on every nilpotent test, independent of choices. | Evaluation on X is zero but explicit doubled hypersurface or perturbed-base dual-number test is nonzero. |
| OC-2/3 | Automatic all-test flatness from evaluation flatness. | Still an explicit gate at this checkpoint, assigned to a further fresh worker; no pass recorded merely from the desired equivalence. |


## Chapter 2 successor proof closure and checkpoint 05

The all-test flat comparison, bounded Frobenius helper and absolute Witt point are now proved at their stated scopes. The integral Witt comparison is accepted at proof level through the separately preserved source-aware repair, with actual nilpotent tests, fpqc closed-part descent, derived Frobenius limits and integral torsion retained. It is credited as a known comparison; the initial partial attempts and absent native DEinf proof remain disclosed. Exact source checks distinguish the Liu, Yang, Ogus, PD and differential-smoothness scopes. Definition-based ordinary-site and Witt controls pass, including their adverse cases. See ROOT_CHAPTER02_RECONSTRUCTION_REVIEW_SUCCESSOR.md and ROOT_INTEGRAL_WITT_REPAIR_REVIEW.md.

The 3,209-line chapter freeze has all67 packet targets and36 exact source backlinks. Its independent whole-chapter referee is incomplete, and neither edition yet includes it. Conditional row proposals cover all189 physical sources and34 mandatory handoffs; no status is promoted. CHECK_EVENTS has294 events. The accepted inventory and65/71-page PDFs are unchanged;8,943 rows remain pending. REPORT remains INCOMPLETE.

At15:01UTC the newly created designated telegram folder yielded message001 and a source update from the earlier book's checkpoint26 to30. The receipt is preserved. Its275 described new/changed files require fresh source reconciliation and do not inherit acceptance. The checkpoint05 outgoing report records all work and remaining gates. Next movement review15:17:47UTC; next checkpoint15:47:47UTC. No stop condition has been reached.

## Chapter2 accepted mathematical successor

Printed labels now replace packet-only references. The full body is mathematically accepted, including the integral Witt comparison and perfect-field dimension corollary; production acceptance remains a separate gate.

| Printed result | Decisive step | Case that can reject it |
| --- | --- | --- |
| thm:ordinary-coefficient-comparison; lem:ordinary-flat-invariants | Tensor invariants are exact for arbitrary test modules; a nilpotent reduction isomorphism lifts because the target is flat. | Removing flatness fails by the explicit B→B/(epsilon) Tor example. Actual quotient-ring/augmented-Cech controls also reject insufficient truncation and wrong signs. |
| thm:integral-witt-comparison | Ordinary A_n/J^r tests, closed-part fpqc descent and derived Frobenius limits recover the integral bijective summand, including torsion. | Spec A_n is not generally a nilpotent test; p-multiplication on W is not a discrete ML tower; F−1 is not pointwise surjective on W(F_p). Exact all-exponent factorial controls reject the omitted PD coefficient and a fixed root depth. |
| cor:ordinary-witt-dimension | Surjective top étale transitions remove the endpoint lim1 term; finite-level crystalline base change preserves finite-length semilinear Fitting summands and descends their vanishing. | Extending the algebraically closed étale formula directly to Spec F_p is false. Saying F kills N is false for F=p sigma on W; only each N/p^nN is killed. A smooth proper elliptic curve's nonzero modern PD crystalline H² rejects any substitution of PD for ordinary cohomology. |
| thm:pd-quasinilpotent-comparison (site convention) | Full PD tests need not have nilpotent underlying ideals; literal ordinary restriction is confined to the stated subsite. | In F_p⟨t⟩ the product x_0...x_(r−1) in the augmentation ideal is nonzero for every r. The full PD ideal is not ordinary-nilpotent. |

Root and the separate mathematical referee checked these steps at the exact source identities in ROOT_CHAPTER02_PRINTED_BODY_REVIEW.md, ROOT_CHAPTER02_WITT_SUCCESSOR_REVIEW.md and CHAPTER02_REFEREE_WITT_ADDENDUM.md. The new CI1Q continuation has not been accepted: its smooth affine MODULE calculation and order-zero SHEAF specialization are distinct from the still open positive-order actual-sheaf assertion.


## Actual-sheaf completed-cohomology comparison

For the finite-free Euler complex on A1 over Q, the decisive step is simultaneous local lifting. Each rational coefficient has a primitive on a two-open cover; a primitive near0 has constant coefficient1/(a-x). Infinitely many distinct poles forbid one common neighborhood. The independent reproof uses the coefficient recurrence and reciprocal poles. The class lies in every outer ideal power, so it remains invisible in every finite reduction. The exact kernel is R[[v]] / union_h A_h[[v]], and v acts bijectively on it. Both completed terms and both cohomology sheaves are flat; quasi-coherence is not inferred.

The definition-based matrix/convolution program checks120 coefficients and rejects10 wrong-formula controls. Finite distinct poles and repeated poles supply positive controls; an additional new pole defeats a fixed finite denominator. The unbounded conclusion rests on the full sheaf proof, not those finite tests. Records: ROOT_CI_SUCCESSOR_REVIEW.md; COHOMOLOGY_BOUNDARY_ACTUAL_SHEAF_COUNTEREXAMPLE.md; PD_STATEMENT_ONLY_COHOMOLOGY_KERNEL_REPROOF.md; CI_KERNEL_FRESH_STATEMENT_ONLY_REPROOF.md when frozen.
