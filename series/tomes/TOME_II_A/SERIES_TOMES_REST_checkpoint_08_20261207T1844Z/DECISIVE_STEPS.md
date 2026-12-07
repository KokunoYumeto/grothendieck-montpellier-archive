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


## Chapter3 decisive steps and adverse controls

The full proofs and exact source identities are in the Chapter3 fragments and frozen reconstruction/referee records. These entries record mathematical checks, not completion of the integrated production or inventory gates. Root and separate workers use the same GPT-6 Astra model, task-designated Pro mode; reasoning effort is not exposed. The exposure chronology remains attached to each derivation rather than being reset by a later task.

| Result or target | Step on which the argument depends | A case or control that can reject it | Actual evidence |
| --- | --- | --- | --- |
| thm:ch03-ct-inverse-cartier | The bounded-monomial differential complex splits over an arbitrary constant ring; the integral additive-defect polynomial makes the inverse map intrinsic. | The nonreduced epsilon^p ring refutes using the full B′-cotangent module; x and x+1 refute an additive all-elements cycle representative. | Root and separate fresh27-claim reconstructions; explicit finite multiplication/derivative matrices over F_p and F_p[epsilon]/epsilon². |
| thm:ch03-ct-intrinsic-p-curvature | Jacobson Lie-polynomial terms and the scaled Ore correction cancel between derivations and the integrable connection. | The wrong plus sign fails the p=3 scaled-operator control; dropping integrability or replacing Frobenius pullback by tensor power changes the assertion. | Full intrinsic proof; exact opened Cartier/Seshadri/Katz statements and Katz's own erratum; separate small operator controls. |
| thm:ch03-ct-matrix-algebra; thm:ch03-ct-image-descent | The finite projector gives actual matrix units and a two-sided inverse to multiplication, with no freeness assumption on the coefficient module. | x_i^p=a_i prevents treating the projector as evaluation at0; the infinite simultaneous projector is absent from every finite-word coordinate algebra. | Definition-based matrices check all units in18finite models and explicit nonreduced coefficients; universal proof is not inferred from that finite sample. |
| cor:ch03-ct-local-logarithms | The horizontal module is a finite projective rank-one summand; its local generator becomes a unit. | omega=0 with reference d+dx satisfies the difference-form Cartier condition but retains nonzero reference p-curvature. | Both projector and matrix-innerness proofs printed; reference-curvature adverse control computed. |
| thm:ch03-ct-picard-p; ex:ch03-ct-elliptic-five | Unique pth roots of unit ratios satisfy the cocycle, and perfect constants remove the global-unit quotient. | E1 has C(dx/y)=2dx/y, so dx/y itself is not fixed; over F5 only scalar0 is fixed. Point counts cannot give scheme rank25. | Two fresh cocycle/elliptic derivations; exact polynomial extraction and smoothness/regularity proofs; independent Silverman degree input plus finite-flat DVR argument. |
| prop:ch03-frobenius-kernel-ideal | The augmentation splitting survives the scalar twist and identifies the fiber ideal with elementwise p^n-th powers. | x_1^(p^n−1)x_2 survives the Frobenius quotient for n≥1; n=0 must be excluded from this non-equality example. | Root derivation, exact SGA3 statements and separate full-referee correction FG-1. |
| ex:ch03-artin-sixteen | The Jacobian relations leave x³y³ nonzero while killing df. | A homogeneous Artin algebra contracts by Euler and cannot serve as this counterexample; prematurely killing x³y³ destroys the witness. | Exact rational28-monomial relation matrix has rank12; independent cyclic16-dimensional representation proves independence. |
| prop:ch03-finite-target-transitivity | Finite target representability survives the indicated quotient under one of two explicit finiteness hypotheses. | Ordinary Omega_Q[[t]]/Q has function-field rank≥2, although finite-target Omega is Bdt; arbitrary algebraic differentials cannot be substituted. | Root and fresh separate proofs retain both different alternatives and continuous formal branches. |
| ex:ch03-taylor-sign | Scalar balancedness for phi1*M→phi2*M requires expansion of phi1(a) about phi2(a). | With phi2(x)=x+epsilon over F3, the wrong sign sends equal tensors to x and x+2epsilon. | Actual quotient arithmetic for primes3,5,7 and the full two-scalar-action proof; exact BdJv1p4 source comparison. |
| ex:ch03-pd-product; ex:ch03-weighted-noncompletion | Prime-power operations satisfy the full iteration coefficient modulo each prime, while the product filtration is finite support. | gamma2=0 does not kill higher gamma_(q^r); a partial-sum compatible limit has no global finite-support lift; Z2 has3!J^[3]=(4), not(8). | Exact factorial/Lucas coefficients for selected primes and all m,n≤20; full all-prime proof and explicit non-surjective limit witness. |
| prop:ch03-first-order-pd-cutoff | In B⊕Omega, at most one differential factor occurs, so PD weight drops by at most one and mJ^[r+1]=0. | The unshifted cutoff or an ordinary tensor envelope would not follow from the proof; actual quotient derivative sends x^n to nx^(n−1). | Root/source-aware repair and separate full PD proof; quotient differential calculation supplies a falsifying same-level control. |
| ex:ch03-pd-sheaf-derived-limit | The sheaf is defined on every test, and the canonical Z/p^n tests give a projective telescope or an exact left Kan extension. | Replacing derived limit by ordinary limit gives0 instead of F_p[[t]]/F_p[t]; a bare tower without an all-test sheaf would not refute the source. | Two distinct full site-level justifications, explicit Delta-cokernel inverse, and actual ordinary-limit ambient Cech comparison. |
| ex:ch03-integral-inf-pd-torsion; prop:ch03-integral-inf-pd-endomorphisms | pth powers of coordinate lifts are independent on every PD test, but arbitrary ordinary tests detect higher Hasse transport. | The lower cutoff u^p=0 hides the obstruction; the correct u^(p+1)=0 test retains u^p. First derivative commutes with x^p while its pth Hasse commutator is1. | Three separately preserved derivations with distinct exposure declarations;162finite checks for p=2,3,5,7,11. Exact End rings add the all-order ordinary test and square-zero PD derivative criterion. |
| ex:ch03-no-integral-lattice | Clearing denominators and choosing a nonzero least-valuation section makes a/p nonintegral while stability requires it integral. | The integral connection d+dt has the stable lattice B; replacing1/p by1 removes the contradiction. A full-lattice iteration gives an independent unbounded denominator test. | Root and separate worker proofs; both minimal-valuation and iteration arguments printed. |
| thm:ch03-drst-affine; thm:ch03-drst-global | One-test comparison is valid for all abelian sheaves; affine diagonal tests are acyclic, and their countable surjective structure tower has no lim1. | The noncrystal weighted-site example shows why arbitrary coefficient transitions cannot be presumed surjective. Nonaffine tests are not all acyclic. | Root and fresh AP proofs, complete PD quotient construction, exact extension-by-sums adjunct and flabby restriction; separatedness retained for the global diagonal. |
| thm:ch03-ft-existence | A bounded generator family must be constructed, including finite witnesses for whichever arrows are inverted. | Creating finite limits and colimits alone is insufficient; filtered-colimit preservation alone does not factor the required inverse structural arrows. | Root and separate statement-only topoi work, then full selected-arrow SGA cardinal-filtration adaptation; entire adaptation reread at final fragment. |
| thm:ch03-ft-single-derived; ex:ch03-ft-coinduction | The exact free operator ⊕_(n≥0)f*^n preserves the adjunction needed for injectives; the general mate does not have this formula. | F_p⊗_Z− is a nonexact left adjoint and does not preserve underlying injectives; free-monoid coinduction has a nonzero b-coordinate killed by evaluation. | Actual Hom-adjunction proofs and actual monoid/group coinduction computations, including invertible structures. |
| comp:ch03-line-f-transform | Nonzero exponent residues modulo p are unit derivative pairs, leaving exactly the source p-de Rham summand. | Degreewise p^q gives only a bounded-degree isogeny, not an integral quasi-isomorphism; the two maps have different definitions. | Full all-mod-p^n monomial contraction and explicit chain-map identities; Ogus's exact coefficient/quasi-nilpotence hypotheses source-checked. |
| ex:ch03-mixed-uniformizer | Delta(Ez)=Delta(E)z²+phi(E)Delta(z) forces pi³=z0²+2w0 under any ordinary evaluation. | In F2[pi]/pi4, squares have only degrees0,2; pi³ cannot be a square, even though no delta-preservation is demanded of the target map. | Definition-based mixed polynomial evaluation and exhaustive mod2 square computation; exact AYv2p18 arrow scope. |

Executed finite-control receipts: checks/chapter03_cartier_models.json, PASS16:41:07UTC,2563checks across18models with25adverse-control records; checks/chapter03_crystalline_boundaries.json, PASS17:07:42UTC,5885checks; checks/CHAPTER03_INTEGRAL_INF_PD_CONTROLS.json, PASS17:48:12UTC,162checks. Program hashes are retained inside these receipts. These are computations, not formal proof certificates and not evidence for untested universal claims.


## Chapter3 additional two-lift and characteristic-two examples

For ex:ch03-two-frobenius-lifts, the decisive step is that the forced coefficient at n=2^r has constant valuation v2(a0)+1. Coordinate-iterate decay alone loses its strength on division by n!. The adverse control is the actual integral unit exponential in the t-adic formal ring; the base and completion must therefore be retained. PD fresh §22.2 and FROBENIUS_TWO_LIFTS_STATEMENT_ONLY_REPROOF.md give separately frozen derivations, followed by root source-aware comparison.

For ex:ch03-ct-elliptic-two, the apparent poles at (0,1) and infinity both cancel in characteristic2: the resulting differential is a unit multiple of the relevant local parameter differential. If either cancellation failed, the proposed global counterexample would fail. Full calculations are printed; the initial fresh Cartier record is the independent source of this example.

Executed additional definition-based control program at18:36:23UTC:1826 exact checks, including rational-series inverse control, direct valuations at powers of2, exact F2 local equations and the characteristic-three noncancellation control. See checks/chapter03_additional_examples.json; these finite checks do not replace the universal proofs.

## Chapter4: two-generator PD torsion — 2026-12-05T20:40:17.110917+00:00

TA-I05380 stands on nonvanishing modulo p while preserving the full compatible PD structure. Root and fresh same-model proofs are frozen separately; a third source method uses all homogeneous presentation relations. The complete production fragment has passed a separate adversarial mathematical review. Definition-based finite PD controls passed1376 checks atp2 and7268 atp3. An additional program generated every homogeneous multiple of the actual presentation generators by the PD product law:63,388,5075,31178 relations forp2,3,5,7; the desired corner functional annihilated all and took value1 on tau. A wrong corner functional failed at each prime, as required. The p2 monomial detector is nonzero; the omitted quadratic PD correction and truncated first-level-only constructions are retained negative controls. Completion uses the nonzero first coordinate, not assumed separatedness. Program/output: code/check_chapter04_two_generator_functional.py and checks/chapter04_two_generator_functional_controls.json. Full chapter production acceptance remains pending.

## Chapter4: coefficient duality — candidate gate

DF-01–06 stand on the nonfree component lengths and the two different coefficient actions. Root complete candidate is frozen before target proof exposure; a separate same-model statement-led reproof is active. The definition-based Galois-ring program uses W_N(F4) and W_N(F9) with nontrivial Frobenius, and implements graded multiplication and functional precomposition separately. It passed1389 checks at each prime; all256 and6561 elements at length2 had distinct duality signatures. Simultaneous F,V-annihilators were exactly the preceding multiplication-p image. Wrong length, missing sigma, wrong-side left V, and duplicated-F right V each failed its designated control. This closes the finite diagnostic gate only; full all-field source comparison/independent proof/printed integration remain pending. See code/check_chapter04_coefficient_duality.py and checks/chapter04_coefficient_duality_definition_controls.json.


## Countable divided-power torsion — prop:ch04-countable-pd-torsion

The decisive step is that the entire homogeneous relation submodule, not just selected syzygies, is killed by the corner functional modulo p. Every ordinary-ideal generator is homogeneous and all its complementary-degree monomial multiples are enumerated in the proof. A separate exact computation builds those monomial products with the defining divided-power binomial coefficients and uses Gaussian elimination, without the corner detector: p=2,3,5 at j=1 and p=2 at j=2 all increase the relation rank by one when tau is added; j=0 at p=2,3,5 does not increase it, as required by the vanishing boundary. The symbolic factorial valuation proves the p-annihilator for every j>=1. Distinct multidegrees and projection to D/pD are the independent steps for the two direct-sum injections. Script and exact outputs: code/continuation_pd_family_control.py and checks/CONTINUATION_PD_FAMILY_CONTROL.json. Internal AI check by GPT-6 Astra Pro, 7 December 2026; no formal certification or human review.


## Chapter 4: actual global co-Lie and BBM obstructions

Printed labels: `lem:ch04-multiplicative-colie`, `lem:ch04-character-lift-obstruction`, `prop:ch04-colie-torsor-realization`, `thm:ch04-global-beta-counterexample`, and `thm:ch04-colie-p2-global`.

The decisive representation calculation retains the integral lattice before reduction. For the cyclic rank-two module at $p\geq5$, the lattice $L=(p,u^2)\subset\mathbf Z[C_p]$ has the wrap term $u l_{p-1}=-l_1$ modulo $p$. The periodic resolution identifies the resulting two-extension with the nonzero class $-u$. A distinct conjugation-norm argument proves the same module has no free lift modulo $p^2$. In characteristic two, the commuting-involution equations for the four-dimensional $C_2\times C_2$ module force a trace contradiction. These nonlifting representations are known: Khare--Merkurjev, Proposition 3.1 and Corollary 3.2, with their Khare--Larsen credit, and Proposition 4.1, respectively.

Bergh--Rydh's natural derived character-module formula identifies these extensions with actual co-Lie complexes. Kothari's free complete-intersection construction supplies torsors with $H^0(\mathcal O_X)=k$ and $H^1=H^2=0$. The Cartan--Leray degree-two edge then preserves the nonzero extension. The torsor is explicitly one of $k$-schemes, so its deck action on $H^0=k$ is trivial. Finally, the Cartier dual is finite étale: the actual BBM triangle identifies its first arrow with an isomorphism. This step establishes the obstruction for the genuine middle object.

The definition-based cyclic controls construct the integral action and lattice, then test the periodic class and norm at $p=2,3,5,7,11$. All 3,123 lifts at $p=2,3,5,7$ were enumerated. The small-prime integral lifts give positive controls. Deleting the wrap term preserves both cohomology modules but destroys the class; it is the explicit adverse control against replacing a derived object by its cohomology. See `checks/CONTINUATION_GLOBAL_BETA_COUNTEREXAMPLE_WORKER.json`. The affine splitting and the equivalence for the specified split category remain valid. These global counterexamples do not settle the analogous existence question in characteristic three.

## Chapter 4: general-base criteria and the failure of closure

Printed labels: `thm:ch04-level-two-balanced`, `thm:ch04-level-two-eight-general`, `thm:ch04-level-two-schematic-dominance`, and `cor:ch04-elliptic-nonhopf-closure`.

Two exact defect sequences separate the kernel condition from the cokernel condition. For finite locally free subgroup flags, rank balance turns either condition into both; adding a set of good geometric fibres meeting every nonempty open-and-closed subscheme also detects flatness of the intersection. Extending an identity from a generic locus uses schematic dominance and the flat coordinate module of the source. These hypotheses replace the specific DVR argument without assuming that closure automatically constructs a suitable flag.

The adverse example is a generic coefficient-flat graph inside $E[4]^2$ over $k[s,t]$, where $k$ is algebraically closed of characteristic two and $E$ is a supersingular elliptic curve. Its closure has generic rank 16 and fibre length 24 at the origin. A separate nonzero cross term in the tensor square proves that the coproduct fails to descend; nonflatness alone would not prove the failure of the subgroup law. The first-level closure is nevertheless $E[2]\times0$, finite locally free of rank 4. Thus a coefficient-flat ambient and a well-behaved first level do not justify the missing closure step. The explicit hypotheses, independent calculations, native elliptic input and actual controls are bound in `records/CONTINUATION_BTL623_GENERAL_BASE_HANDOFF.json`.

## Chapter 4: the finite Frobenius order and its endpoint

Printed labels: `thm:ch04-frobenius-one-index`, `prop:ch04-frobenius-associated-graded`, and `cor:ch04-frobenius-finite-order`.

The map $F_G^i$ factors through $G[n-i]^{(p^i)}$; the exponent in the twist is forced by the relative Frobenius composition. Messing's classical finite-group criterion, together with the printed reduction from one interior index, gives the pointed truncated-polynomial description. The proof distinguishes the adjacent graded isomorphisms from the ordinary augmentation filtration. Equations of degree $p^n$ do not affect ordinary neighbourhoods through degree $p^n-1$, but kill nonzero symmetric-power generators in degree $p^n$ when the dimension is positive. The endpoint $n=1$ has no interior index and is treated separately. The source authentication and controls are recorded in `records/CONTINUATION_BTL615_HANDOFF.json`. The explicit theorem does not identify the separately cited Notes I or unstated historical Proposition 2.1.

### Boundary of the countable divided-power torsion result

The boundary j=0 gives tau_0=0. The independent classes for j>=1 give a direct sum, with finite support; no product of infinitely many classes is asserted. Their images survive completion because the projection to D/pD detects every nonzero finite combination. This does not claim that the entire map D to its p-adic completion is injective. The full relation computation and controls remain in the preceding countable-torsion entry.
