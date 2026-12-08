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

## Chapter 5: decisive steps and recorded controls — 7 December 2026

This continuation reconciles existing same-model GPT-6 Astra Pro proof reviews and saved control results. It executes no new mathematical tests. A finite control is a diagnostic of the displayed formula at its recorded scope, not a proof of a universal, categorical or asymptotic statement. Pure proof controls are identified as such. Known human theorems retain their source credit. No human expert review, formal proof certificate or runtime-observed effort/product-mode setting is asserted.

All paths in the evidence register below are relative to TOME_II_A, except the explicitly identified historical temporary script. Source hashes and the full label-to-evidence map accompany this append in its isolated proposal record.

### 1. The all-base filtered de Rham construction

Printed labels: `thm:ch05-delta-all-bases`, `prop:ch05-delta-bbm-comparison`, `cor:ch05-l6-whole-claim`.

**Decisive step.** Intrinsic cotangent and dual-isogeny descriptions identify both Hodge ends before localization. One diagonal finite subgroup, tail products for finite strings, and their comparison transformations give the required localization; descent of cofiber-sequence diagrams retains the extension class. The positive/negative models differ by (1,-1). Derived base change is termwise on vector bundles; the crystalline comparison retains its p-nilpotent scope.

**Recorded diagnostic.** The saved exact matrix run checks 288 vertical comparisons, 48 diagonal quotients, 5,600 projection compositions, 108 graph lifts and 25 polynomial specializations. Eight adverse controls detect wrong shift/dual/homotopy signs, product-of-quotients kernels, loss of the extension and ordinary instead of derived base change. The alpha_2 tensor replacement has dimensions (1,2,1), whereas the co-Lie complex has (1,1,0). Root replay is recorded. None of these finite cases proves localization, descent or the human abelian inputs.

**Check kind and evidence.** Executed bounded formula controls, plus recorded full proof/source review. Evidence D.

### 2. The finite co-Lie formulas, deformation coefficients and transitivity

Printed labels: `prop:ch05-source-illusie-colie`, `thm:ch05-source-illusie-deformations`, `prop:ch05-source-bt-range`, `prop:ch05-colie-transitivity`.

**Decisive step.** Keep Cartier duality, derived coefficients and the precise sites in Illusie’s finite locally free and equivariant formulas. The deformation theorem has J contained in K with JK=0. For transitivity, pull the cotangent triangle to the identity and use the torsor square; Tor-independent base change supplies the quotient term.

**Recorded diagnostic.** These are exact known-human theorem/source checks, not numerical re-proofs. The finite-level differential statement retains both n≥n′≥N and the separate n−n′≥N zero-map bound. The transitivity receipt records the actual Stacks statements/proofs and Illusie formulas opened. Dropping the Tor-independent square or replacing the derived tensor product by an unqualified ordinary one is excluded at the statement level; no executed mutation test is claimed.

**Check kind and evidence.** Recorded human-source and proof-scope checks; no numerical test. Evidence S.

### 3. The literal scalar Frobenius anomaly

Printed labels: `prop:ch05-source-scalar-anomaly`.

**Decisive step.** Associativity gives F=F(VF)=(FV)F=pF. Since p−1 is a Witt unit, F=0; finite freeness and p-torsion-freeness then force M=0.

**Recorded diagnostic.** The pure algebra control is the nonzero rank-one weight-one example F=pσ, V=σ^(-1), whose two composites both equal p. It distinguishes the literal incompatible display from the corrected relation. The precheck was written before the new root proof was opened, with prior classical F,V exposure disclosed. No computer execution is asserted.

**Check kind and evidence.** Pure proof control. Evidence S.

### 4. Character complexes and arbitrary coefficient change

Printed labels: `thm:ch05-gchar-general`, `prop:ch05-gchar-descent`, `thm:ch05-gchar-nonflat`, `prop:ch05-gchar-class-naturality`.

**Decisive step.** The canonical free abelian resolution has flat endpoints and a flat middle image over Z/n. Tensoring each of its two short exact pieces therefore preserves the two-extension for an arbitrary structure sheaf, including a nonflat one. A specified classifying morphism transports the construction; it does not automatically make its degree-two coefficient map injective.

**Recorded diagnostic.** Root and scoped peer checks explicitly retain the derived tensor product for arbitrary characters, finite-local-projectivity for Ext²=H²End, and the distinction between naturality and injectivity. These are proof controls in the receipts. No unrecorded finite computation or universal-cover construction is claimed.

**Check kind and evidence.** Pure proof and human-input scope checks. Evidence G.

### 5. The cocycle sign and the rank-one coefficient boundary

Printed labels: `prop:ch05-gchar-lift-sign`, `cor:ch05-gchar-rankone-prime`, `prop:ch05-gchar-rankone-nine`.

**Decisive step.** With the positive connecting injection and standard inhomogeneous coboundary, the positive multiplication-defect cocycle represents minus the Yoneda class. Prime-field rank one lifts by finite-image averaging.

**Recorded diagnostic.** The explicit Z/9 character sending a generator of C3 to4 cannot lift to a rank-one representation modulo81: the cube congruence is the adverse pure proof control. Root and peer records check this and the p=2 prime-rank-one case. No program run is claimed for these congruences; zero-class conclusions do not erase the sign convention.

**Check kind and evidence.** Pure algebraic and sign controls. Evidence G.

### 6. Geometric realization of the co-Lie obstruction

Printed labels: `thm:ch05-colie-surface`, `cor:ch05-colie-curves`, `cor:ch05-colie-linear-surfaces`, `prop:ch05-colie-norm-threefold`.

**Decisive step.** Universal norm coefficients separate first jets on the free locus of repeated regular representations. Generic complete intersections and the Koszul calculation give H¹(O)=0; the torsor spectral sequence then injects the degree-two group obstruction. An additional H²(O)=0 gives the stronger threefold isomorphism. Frame torsors and faithful scalar extension retain the required monodromy and obstruction.

**Recorded diagnostic.** The recorded proof controls distinguish injection from isomorphism, curves from surfaces, and the specified norm-span equations from an unnamed historical system. Curves have no coherent degree-two obstruction; curve products provide the stated full-monodromy boundary controls. These are geometric proof arguments, not output of the finite matrix script.

**Check kind and evidence.** Recorded geometric proof controls. Evidence C.

### 7. The exact minimum character ranks

Printed labels: `prop:ch05-general-linear-sections`, `thm:ch05-colie-minimum-rank`.

**Decisive step.** Explicit small-rank sections and order/commutation obstructions determine the prime-field GL lifting list; frame torsors then give arbitrary-base splitting below the sharp ranks4,3,2. The geometric construction attains those ranks.

**Recorded diagnostic.** The actually executed exact matrix script records subgroup/reduction orders6 for GL2(F2),48 for GL2(F3), and168 for GL3(F2), with seven-line permutations in the last case. The five-entry characteristic-two affine contradiction is identically1. Root read and reran the script. These finite controls support indexing and section constructions; the written proof supplies the all-prime obstruction and arbitrary-base theorem.

**Check kind and evidence.** Executed exact finite-matrix controls with written universal proofs. Evidence C.

### 8. Three distinct crystalline deformation scopes

Printed labels: `thm:ch05-three-deformation-scopes`.

**Decisive step.** The exact known Lau/Grothendieck–Messing theorem treats connected groups, groups with connected dual, and the bounded-divided-power case separately. The split augmentation identity IC∩J=IJ and finite support explain the permitted transport; full faithfulness then glues over schemes.

**Recorded diagnostic.** The source/proof review checks every morphism and contravariant Hodge arrow, and rejects inferring global ideal nilpotence from pointwise or finite-list termination. It does not add noetherianity, odd p or canonical-p compatibility. The underlying Berthelot–Messing comparison is credited through the actually read Lau locus; its unread original proof is not represented as independently checked. No numerical theorem test is claimed.

**Check kind and evidence.** Known-human theorem and proof-scope control. Evidence N4.

### 9. Complete reconstruction and the exact dyadic loss

Printed labels: `thm:ch05-complete-reconstruction`, `prop:ch05-dyadic-obstruction`.

**Decisive step.** Canonical divided-power valuations permit finite-level lifting for odd p; at2 the first step costs exactly one factor2, after which the4-adic powers are nilpotent. Effectivity passes compatible finite-projective/BT systems to the complete ring. The q=−1 Kummer extension detects the remaining integral obstruction, with cancellation by2 performed over Z2 before base change.

**Recorded diagnostic.** The saved run contains489,087 bounded assertions: exact valuations, Kummer carry laws, transitions and both doubling factorizations. Its four explicit negative controls reject dyadic PD nilpotence at weight4 modulo4, the wrong carry sign, an undoubled component label and omission of the congruence in the obstruction. The ring (Z/4)[t]/(t²+1) supplies the last distinction. Finite checks do not prove crystalline effectivity or the complete-base theorem.

**Check kind and evidence.** Executed bounded exact controls plus proof/source review. Evidence N5.

### 10. Serre–Tate equivalence and the normalized universal extension

Printed labels: `thm:ch05-serre-tate-equivalence`, `prop:ch05-ue-pd-scope`.

**Decisive step.** The full marked Serre–Tate category is the exact Katz theorem with Drinfeld’s proof. Messing’s normalized PD transport, linear coefficient morphisms and Lie comparison have their stated local-liftability and divided-power hypotheses; the entire fppf group is not silently identified with its Lie crystal.

**Recorded diagnostic.** The recorded source checks distinguish group transport, linear reconstruction and Lie realization. They retain a nilpotent ideal and p-nilpotent base where required. These known-human results have source/proof controls, not a newly executed numerical test of the categorical equivalence.

**Check kind and evidence.** Recorded exact known-human inputs. Evidence U.

### 11. Nonlinear automorphisms and dependence on the whole group

Printed labels: `prop:ch05-ue-nonlinear-automorphism`, `cor:ch05-ue-fixed-endpoint-rigidity`, `prop:ch05-ue-entire-group-dependence`, `prop:ch05-ue-nonintegrable-lie-line`.

**Decisive step.** An additive higher-p-power polynomial descends through the explicit pushout, has identity differential, and still acts nonlinearly on the vector part. Fixed linear endpoints instead give rigidity by uniform p-power annihilation. Intrinsic pE recovers a quotient with parameter q^p=1+t^p; a putative additive-to-multiplicative tangent c must satisfy c^p=0.

**Recorded diagnostic.** The existing algebra program checks descent, additivity, inverse, identity differential and nonzero nonlinear polynomial for p=2,3,5. It checks q↦q^p and all residue-unit changes in those examples; root rerun is separately saved. The proof control c=ut with t^p≠0 prevents integrating the displayed Lie line. These are finite algebra examples, not a computation of the general universal-extension functor.

**Check kind and evidence.** Executed finite algebra diagnostics and pure proof boundaries. Evidence U.

### 12. Marked ordinary and connected extension parameters

Printed labels: `thm:ch05-ordinary-extension-parameters`, `prop:ch05-connected-extension-parameters`, `cor:ch05-relative-connected-parameters`, `cor:ch05-extension-compatibility-locus`.

**Decisive step.** Marked parameters arise from the finite-level pushout and uniform kernel exponent; formal smoothness supplies compatible lifts. The character lattice and dual Tate factors retain their covariance. A morphism exists exactly when the pushed and pulled extension classes agree; actual maps form a Hom torsor, and a kernel description needs compatible origins.

**Recorded diagnostic.** The recorded proof checks retain all finite locally free levels, fppf p-divisibility and the split zero section. The explicit ordinary Kummer controls in evidence K test carry laws and the actual R-point parameter convention. No unconditional uniqueness, origin-free kernel description or arbitrary-base Hom vanishing is inferred from fibrewise assertions.

**Check kind and evidence.** Proof controls; ordinary formulas also have executed Kummer diagnostics. Evidence U, K.

### 13. Fibrewise zero versus global Hom

Printed labels: `prop:ch05-unbounded-nilideal-hom`.

**Decisive step.** An injective direct system of truncated polynomial rings retains compatible nonzero p-power roots in its nilideal; they define a global homomorphism although every geometric-fibre map is zero.

**Recorded diagnostic.** This explicit direct-limit construction is the adverse pure proof control against replacing uniform nilpotence by a fibrewise statement. The root review checks injectivity of the system and compatibility of the roots. No finite enumeration is claimed to establish the unbounded construction.

**Check kind and evidence.** Pure proof control. Evidence U.

### 14. Universal coefficient duality, elliptic periods and determinant

Printed labels: `prop:ch05-compound-coefficient-dual`, `prop:ch05-compound-elliptic-periods`.

**Decisive step.** The vector coefficient is (R¹f*O)^dual and Lie U(A)=H¹dR(A)^dual in the stated convention. The analytic universal extension is the quotient by the period graph. A splitting would make the two quasi-periods proportional to the periods, contradicting the contour/Legendre relation; the ordered determinant is −2πi.

**Recorded diagnostic.** The exact symbolic matrix check verifies M^tJM=det(M)J and a square-lattice specialization fixes the sign. These do not numerically prove the general period relation: the complete contour argument supplies it. The source comparison distinguishes U(A) from the Picard-with-connection realization for A^dual and retains the characteristic-zero hypotheses.

**Check kind and evidence.** Executed sign/algebra control plus full analytic proof. Evidence K.

### 15. The scalar Picard–Fuchs differential character

Printed labels: `thm:ch05-compound-picard-fuchs-character`.

**Decisive step.** The dual Leibniz identity constructs Q with Q(∇x)=P⟨ω,x⟩, keeping all Picard–Fuchs coefficients on the left. Since the Hodge form annihilates the vector kernel, a change of lift by w contributes Q(∇w)=0; additivity and descent follow.

**Recorded diagnostic.** The saved exact symbolic run makes both the elimination identity and lift-change residual zero and verifies the Legendre exact-form identity. Omitting the ∇ω term gives the explicitly nonzero polynomial t^6−2t^4−t^3−6t−3. The result is a differential construction on sections/finite jets; no ordinary morphism A→Ga or Manin kernel/Mordell theorem is asserted.

**Check kind and evidence.** Executed symbolic positive and adverse controls. Evidence K.

### 16. The joint-orbit lattice and rank-one effectivity

Printed labels: `prop:ch05-compound-joint-orbit`, `cor:ch05-compound-effective-tate`.

**Decisive step.** Bound all words in F and V on a basis and take their integral span. It lies between two Witt lattices, is finite free, and is stable under both operators. In rank one, F=p^a times a unit gives the exact inequalities0≤a≤i for V=p^iF^(-1); twisting must distinguish changing the output weight from a fixed-weight convention.

**Recorded diagnostic.** The recorded p=2,3,5 conjugate-lattice examples have an unstable standard lattice and a stable conjugate; all words through length8 respect the bounded valuation. Thirty-two exact rank-one samples check the formula. The adverse pure valuation example F=p^(i+1), V=p^(-1) has bounded forward F-orbits but unbounded V-orbits. No finite word bound proves the infinite-word theorem or a broader crystalline equivalence.

**Check kind and evidence.** Executed bounded matrix/valuation diagnostics and pure infinite-orbit proof. Evidence K.

### 17. The ordinary parameter with Katz’s positive pushout convention

Printed labels: `prop:ch05-compound-ordinary-kummer`.

**Decisive step.** With fixed markings, use X_i^N=q^(−i) and the positive carry q^floor((i+j)/N). The finite-level group law, inclusions, p-map and actual R-point recovery give Katz’s parameter; reversing the equation convention replaces q by q^(-1).

**Recorded diagnostic.** The saved exact run checks953 associativity triples, detects56 invalid products when the carry is omitted, and verifies the q-exponent identities for inclusions and p-maps. Dual-number tests at p=2,3,5,7 show1+ε is not a p-th power. The characteristic-two differential is exactly dlog(1+ε)=(1+ε)dε before passing to the cotangent space. Root’s original Katz-page reading fixes the convention.

**Check kind and evidence.** Executed finite-level diagnostics with source-checked convention. Evidence K.

### 18. Bounded kernels and supersingular nonsplitting

Printed labels: `prop:ch05-bounded-kernel-isogeny-splitting`, `prop:ch05-supersingular-formal-extension-counterexample`.

**Decisive step.** Multiplication by the kernel exponent factors through the quotient and gives a section after pullback. For the supersingular example, universality makes the identity extension class nonzero; cancellation through nonzero[p](t) prevents a formal splitting from killing the nonzero vector hull.

**Recorded diagnostic.** The actually run finite groups Z/p² with kernel pZ/p², p=2,3,5, check factorization, lack of an integral section and the split-product control; Z/8 with kernel2Z/8 rejects using exponent2. Substitution t↦t^(p²) has rank8 when the necessary target degrees are kept, while the zero substitution has rank0 and a premature cutoff loses rank. These tests do not verify p-divisibility or compute a supersingular formal law/universal extension.

**Check kind and evidence.** Executed finite factorization/substitution diagnostics; written geometric proof. Evidence E.

### 19. Picard components, Artinian quotients and multiplicative lifting

Printed labels: `thm:ch05-weil-barsotti-multiplicative-coefficients`, `prop:ch05-picard-component-correction`, `thm:ch05-sga3-artinian-quotient`, `thm:ch05-sga3-multiplicative-subgroup-lifting`, `cor:ch05-formal-torus-and-artinian-quotient`.

**Decisive step.** Weil–Barsotti uses Pic^0, not the full Picard functor. The exact SGA3 quotient/lifting theorems retain subgroup monomorphisms and their Artinian/finite-type hypotheses. In the commutative case, conjugacy reducing to the identity becomes equality; iteration gives the compatible torus.

**Recorded diagnostic.** The recorded degree check gives0=0 for degree zero but4≠2 for a degree-one primitive elliptic line bundle. The GL2(F3[ε]/ε²) conjugation test changes diag(2,1) by upper-right2ε while leaving its reduction fixed, detecting the need for commutative uniqueness. A merely finite kernel leaves stabilizers and is a pure proof control against a free-action torsor assertion. No numerical test of the human SGA theorems is claimed.

**Check kind and evidence.** Executed degree/conjugacy diagnostics and exact human-source controls. Evidence E.

### 20. Tate’s specified generic-fibre full faithfulness

Printed labels: `thm:ch05-tate-generic-fibre-full-faithfulness`.

**Decisive step.** Extend the specified generic-fibre morphism by the cited full-faithfulness theorem; applying the same theorem to its inverse proves the marked uniqueness statement.

**Recorded diagnostic.** The adverse logical control is to forget the specified generic identification: full faithfulness does not then assert a unique unmarked isomorphism. The source/proof record retains Tate’s hypotheses and locators. No numerical Tate theorem test is claimed.

**Check kind and evidence.** Pure proof/source control. Evidence E.

### 21. Finite-type spreading, the literal criterion and open overlaps

Printed labels: `ch05:repr-finite-type-repair`, `prop:ch05-terminal-functor-eight-condition-counterexample`, `ch05:repr-H-counterexample`, `ch05:repr-open-overlap-gluing`.

**Decisive step.** An lfp inverse of a local-ring isomorphism spreads to an open isomorphism. For the literal criterion, the terminal functor over k[t] satisfies1–7 but the square-zero algebra with one torsion summand at every closed point has modular generic point and no nonempty modular open. The subgroup H independently separates all-adic continuity from generic spreading. Gluing needs the stated whole overlap to be open.

**Recorded diagnostic.** These are explicit proof controls, not numerical experiments. The terminal-functor source check fixes S=S′ and preserves the unrestricted quantifier on Z. The finite-type repair has its separate hypothesis; no complete amended eight-condition theorem is claimed. H supplies the adverse comparison to Artinian representation, and the root successor review checks its fpqc, filtered-colimit and all-noetherian-adic properties.

**Check kind and evidence.** Pure counterexample, proof and primary-wording controls. Evidence R.

### 22. Proper BT Hom descent and finite-cover local-family effectivity

Printed labels: `ch05:repr-bt-proper-hom`, `ch05:repr-local-family-effectivity`.

**Decisive step.** Use the finite coefficient algebra of the whole p-divisible system, noetherian infinitesimal rigidity, and the actual double product to turn the diagonal into a closed immersion. Local-family effectivity uses finite closure over a geometrically unibranch cover, normalization only for radiciality, all local marks, triple compatibility and descent.

**Recorded diagnostic.** Recorded pure proof controls: k[t^4,t^5]⊂k[t] has t^6 equalizing the actual double product via x^6−y^6=(x+y)(x^5−y^5)−xy(x^4−y^4) but not descending at a finite group level. The1+ε Kummer extension rejects omission of schematic dominance. The square-zero Zp⊕Qp/Zp example rejects unrestricted noetherian rigidity, without claiming a general nonnoetherian proper-Hom counterexample. Unbounded dimensions over a product of fields reject removal of local noetherianity from local-family effectivity. The polynomial identity, rather than a preliminary search, is the verification.

**Check kind and evidence.** Pure algebraic/geometric adverse controls. Evidence R.

### 23. The two square-zero Amitsur kernels

Printed labels: `prop:amitsur-square-zero-boundary-comparison`.

**Decisive step.** The two long exact cohomology sequences identify the kernels as quotients of H¹(J) by the additive and logarithmic boundary images. The identity on H¹(J) induces the natural comparison exactly under the relevant containment, and an isomorphism exactly when the images coincide; expansion gives δlog(u)=u^(-1)δ(u).

**Recorded diagnostic.** The saved program checks100 square-zero local boundary cases; omitting u^(-1) fails in60. A nonsquare-zero ring retains the ε² term and rejects using1+x+y for(1+x)(1+y). These are local algebra checks, not a constructed counterexample to every supplementary hypothesis of the manuscript’s Amitsur lemma.

**Check kind and evidence.** Executed local algebra controls and cohomological proof. Evidence A.

### 24. Finite-field nonembedding after every finite extension

Printed labels: `thm:finite-field-formal-nonembedding`.

**Decisive step.** A p-adically transcendental unit in the explicit connected height-two Dieudonné module remains transcendental after taking a nonzero integral power. After every finite residue extension, an intertwiner with an abelian target would contradict algebraicity of the latter’s Frobenius. Perfect-field classification supplies the group with the fixed covariance convention.

**Recorded diagnostic.** The saved program checks192 exact matrix/extension identities. Its algebraic-parameter control at p=3 has the supersingular elliptic Frobenius polynomial T²+3, demonstrating why arbitrary algebraic parameters cannot supply the obstruction. No finite or numerical test proves transcendence or classification; those are the written argument and credited human inputs.

**Check kind and evidence.** Executed matrix/algebraic-parameter controls; pure transcendence proof. Evidence A.

### 25. The mixed genus-two curve and unpolarized nonproduct

Printed labels: `ch05-genus2-mixed-explicit`.

**Decisive step.** For y²=x^6−x^4−1 over F3, the two quotient elliptic curves have Hasse coefficients2 and0. Their differential pullbacks form matrix[[0,1],[2,0]] with determinant1, giving the tangent step for the étale isogeny and the formal inverse. The unpolarized nonproduct needs vanishing cross-Hom, rigidity and seesaw before the theta-divisor contradiction.

**Recorded diagnostic.** The production arithmetic receipt checks all three squarefreeness gcds, both rational quotient identities, Hasse coefficients[2,0], determinant1 and point counts2,4,2. Duplicating the quotient columns produces determinant0. The Cartier matrix is diag(0,2), with stable rank1. The theta argument is a pure proof control: polarized indecomposability alone would not prove the unpolarized assertion. The corrected scope is étale isogeny, with no uncertified prime-to-3 degree or resolution of separate p-rank-zero/moduli questions.

**Check kind and evidence.** Executed arithmetic and pure geometric proof controls. Evidence J.

### 26. Cyclic groups, sharp derivative divisibility and total slope

Printed labels: `prop:ch05-cyclic-model`, `prop:ch05-propagation`, `thm:ch05-cyclic-divisibility`, `thm:ch05-honda`, `thm:ch05-total-slope`.

**Decisive step.** The actual integral Teichmüller coordinates and complementary cyclic display give the Cartier dual. Unique weighted paths and digit carries give the exact floor; the integral commuting error has greater valuation and yields full-cycle affine propagation. A common monomial gives sharpness, and the Fourier eigenvalue calculation gives the total-slope bound and alternating equality case. Integral finite-order coefficients permit nonflat base change.

**Recorded diagnostic.** Historical exact-Fraction execution checked720 nonempty proper cyclic types with p=2,3,5 and2≤h≤7: the gamma half-sums, total-slope bounds/equality, E_i(q), E_i(q−1), and selected affine base cases. Root’s receipt records actual code reading and replay. These finite controls do not prove the universal or asymptotic statements. The original temporary script is currently absent; its recorded hash and durable validation/replay receipts remain, as detailed in evidence P.

**Check kind and evidence.** Historically executed exact controls with surviving receipts; script availability qualified. Evidence P.

### 27. The primitive splitting and the nonunit Poincaré coefficient

Printed labels: `prop:ch05-poincare-frame`, `thm:ch05-poincare-nonunit`.

**Decisive step.** The fixed invariant integral frame and sign give the primitive splitting. The telescoping quotient identities isolate a unique minimum-weight term; strict separation from the second splitting sum and exponential terms gives every displayed coefficient valuation and the radius/slope at odd p and height at least3.

**Recorded diagnostic.** Historical rational inverse/exponential calculations record valuations−3 and−93 at degrees10 and244 for p=3,h=3,j=1, and0 and−12 at degrees4 and82 for j=2; prime-two calculations are boundary controls only. The excluded p=3,h=2,j=1 coefficient at degree4 is zero, rejecting a false finite-valuation extension to height2. Root’s replay output is preserved. No new all-prime Poincaré scope, Newton-slope interpretation or current availability of the temporary script is asserted.

**Check kind and evidence.** Historically executed coefficient and cancellation controls. Evidence P.

### 28. Kummer lifting and all inverse Newton branches

Printed labels: `ch05-lt-kummer`, `ch05-lt-newton`.

**Decisive step.** Lift the Kummer class through a compatible root cocycle and twisted corestriction divided by the prime-to-p degree. For the height-two coordinate, the integral typical logarithm determines the competing Newton vertices and all inverse branches, including equality boundaries and u=0.

**Recorded diagnostic.** These components have recorded full proof checks, not a separate numerical Newton run in this append. The root review explicitly checks both thresholds, target0<Z<a, all root multiplicities and subsequent q-division. It keeps the dyadic raw computation distinct from an odd-prime specialization. The Kummer proof does not interchange H¹ and an inverse limit without its compatible construction.

**Check kind and evidence.** Pure proof/source controls; no new numerical Newton assertion. Evidence L.

### 29. Strict Lubin–Tate frames, torsion and period ambiguity

Printed labels: `ch05-lt-frames`, `ch05-lt-lift`, `ch05-lt-torsion`, `ch05-lt-periods`.

**Decisive step.** Keep the two coefficient-ring actions and the framed/unframed categories separate. The cited integral window realizes the specified strict lift; compatible torsion generators give the Tate system with the stated reciprocity. The embedding weights fix the Hodge–Tate convention.

**Recorded diagnostic.** The recorded adverse proof control is scalar multiplication by an element of K×: the period eigen-equations alone do not reduce ambiguity to A×. A finite-level generator is not automatically a compatible infinite system; the distinct untwisted structural nonexistence statement is retained. These are exact source/proof boundaries, not numerical period calculations.

**Check kind and evidence.** Pure proof and category-normalization controls. Evidence L.

### 30. The tangent lattice and every full-lattice elementary divisor

Printed labels: `ch05-lt-pd`, `ch05-lt-comparison`, `ch05-lt-smith`.

**Decisive step.** The identity-at-zero Frobenius/horizontal comparison is a convergent product ratio. Its tangent multiplication quotient is a unit. For the full lattice, every j-minor satisfies the valuation bound and the leading Hankel antidiagonal term uniquely attains it with coefficient±1; the reciprocal lower-Toeplitz identity gives the positive exponents. This proves equality exactly for e≤p, separately from PD stability e≤p−1 and finite-quotient nilpotence e<p−1.

**Recorded diagnostic.** The saved Smith program has55 passing exact rational-DVR models; root replay agrees. In the formal-prime2,e=3 model it gives(−1,0,1), detecting the first full-lattice failure; larger examples retain all positive and negative exponents. The model is Z_(2) with a chosen p-element2^e, not a numerical construction of every ramified local field. Tangent equality, PD endpoints and the e=p+1 counterexample are written proof controls, not inferred from the finite sample.

**Check kind and evidence.** Executed algebra-model Smith checks plus proof endpoint controls. Evidence L.

### 31. Truncated co-Lie transitions at the closed endpoints

Printed labels: `ch05-lt-colie`.

**Decisive step.** Illusie’s finite-level formula identifies the four cohomology modules and the distinct inclusion/projection maps; the closed endpoint n≥n′≥N and the zero-map condition n−n′≥N have different roles.

**Recorded diagnostic.** The original-source/root review checks the n-to-omega boundary as an isomorphism on cohomology, not a global splitting of the derived complex. The author erratum is retained at its actual locus. This is a known-human theorem/source control; no numerical test or new all-base derived splitting is claimed.

**Check kind and evidence.** Exact source and proof-scope control. Evidence L, S.

### 32. The earlier-home ordinary nerve and stable-torsion correction

Printed labels: `prop:ch02-stratifying-terminal-cover`, `prop:ch03-stable-torsion-defect-correction`.

**Decisive step.** For the ordinary locally liftable site, the object condition gives the cover; finite diagonal neighborhoods live in an open neighborhood of the diagonal, and injective evaluation gives the full derived inverse limit with its Milnor term. In the stable-torsion argument, exact stable images and the free torsion quotient give defects b+c and c−k0.

**Recorded diagnostic.** Pure proof controls in the saved review: k[t]/t²⊂k[t]/t³ separates the locally liftable site from the full infinitesimal site; a=0 is the constant nerve and b=0 removes negative cohomology. The algebraic model M=W/p,N=0,D=A=k has first defect1 and zero comparison kernel, rejecting the converse implication. It is not claimed to be a geometric realization of the source’s exact sequences. No numerical test is asserted.

**Check kind and evidence.** Pure proof controls at the explicitly conditional scope. Evidence H.

### Evidence register

These paths identify existing receipts and scripts; their inclusion does not claim a fresh run. Root/source-worker execution claims remain attributed to those records.

**D.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_DELTA_POSTFREEZE_20261207/delta_matrix_controls_results.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_DELTA_ROOT_REVIEW_20261207/ROOT_MATHEMATICAL_REVIEW.json`.
- Script, present at reconciliation: `records/CONTINUATION_CH05_DELTA_POSTFREEZE_20261207/delta_matrix_controls.py`.

**S.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_SOURCE_SCOPE_BRIDGE_20261207/RECEIPT.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_SOURCE_SCOPE_BRIDGE_20261207/SCALAR_FROBENIUS_PRECHECK.md`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_COLIE_TRANSITIVITY_20261207/RECEIPT.json`.

**G.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_GENERAL_CHARACTERS_ROOT_PRODUCTION_REVIEW_20261207.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_GENERAL_CHARACTERS_SCOPED_PEER_REVIEW_20261207.json`.

**C.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_GLOBAL_COLIE_INDEPENDENT_20261207/EXACT_CHECKS.txt`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_GLOBAL_COLIE_ROOT_SUCCESSOR_20261207/ROOT_MATHEMATICAL_REVIEW.json`.
- Script, present at reconciliation: `records/CONTINUATION_CH05_GLOBAL_COLIE_INDEPENDENT_20261207/check_finite_matrices.py`.

**N4.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_NICEIV_ROOT_SUCCESSOR_20261207/ROOT_MATHEMATICAL_REVIEW.json`.

**N5.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_NICEV_POSTFREEZE_20261207/CONTROL_RESULTS.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_NICEV_ROOT_SUCCESSOR_20261207/ROOT_SUCCESSOR_REVIEW.json`.
- Script, present at reconciliation: `records/CONTINUATION_CH05_NICEV_POSTFREEZE_20261207/control_nicev.py`.

**U.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_SERRE_TATE_UE_POSTFREEZE_20261207/ALGEBRA_CONTROLS.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_SERRE_TATE_UE_ROOT_SUCCESSOR_20261207/ROOT_ALGEBRA_CONTROLS.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_SERRE_TATE_UE_ROOT_SUCCESSOR_20261207/ROOT_MATHEMATICAL_REVIEW.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_SERRE_TATE_UE_ROOT_SUCCESSOR_20261207/ROOT_FULL_REVIEW_RECEIPT_20261207T2048.json`.
- Script, present at reconciliation: `records/CONTINUATION_CH05_SERRE_TATE_UE_POSTFREEZE_20261207/algebra_controls.py`.

**K.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_COMPOUND_INDEPENDENT_20261207/DECISIVE_CHECKS_PRE_FREEZE.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_COMPOUND_ROOT_CORE_REVIEW_20261207.json`.
- Script, present at reconciliation: `records/CONTINUATION_CH05_COMPOUND_INDEPENDENT_20261207/decisive_checks.py`.

**E.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_EXTENSIONS_PICARD_FRESH_20261207/DECISIVE_STEPS.md`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_EXTENSIONS_PICARD_FRESH_20261207/controls_results.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_EXTENSIONS_PICARD_FRESH_20261207/POSTFREEZE_CHECK_EVENTS.tsv`.
- Script, present at reconciliation: `records/CONTINUATION_CH05_EXTENSIONS_PICARD_FRESH_20261207/controls.py`.

**R.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_REPRESENTABILITY_ROOT_SUCCESSOR_20261207/ROOT_MATHEMATICAL_REVIEW.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_REPRESENTABILITY_ROOT_SUCCESSOR_20261207/CHECK_EVENTS.tsv`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_RESIDUAL_SOURCE_BINDING_20261207/CRITERION_00872_POSTFREEZE_SCOPE_CHECK.md`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_LOCALFAMILY_ROOT_CORE_REVIEW_20261207.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_LOCALFAMILY_FRESH_20261207/DERIVATION.md`.

**A.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_AMITSUR_NONEMBEDDING_FRESH_20261207/DECISIVE_CHECKS_PRE_FREEZE.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_AMITSUR_NONEMBEDDING_FRESH_20261207/DECISIVE_STEPS_PROPOSED.md`.
- Script, present at reconciliation: `records/CONTINUATION_CH05_AMITSUR_NONEMBEDDING_FRESH_20261207/decisive_checks.py`.

**J.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_GENUS2_INDEPENDENT_20261207/PRODUCTION_PROPOSAL/ARITHMETIC_RESULTS.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_GENUS2_INDEPENDENT_20261207/PRODUCTION_PROPOSAL/CHANGE_AUDIT.md`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_GENUS2_INDEPENDENT_20261207/MIXED_TYPE_6_049/POSTFREEZE_COMPARISON.md`.
- Script, present at reconciliation: `records/CONTINUATION_CH05_GENUS2_INDEPENDENT_20261207/PRODUCTION_PROPOSAL/production_arithmetic.py`.

**P.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_DISPLAYS_DERIVATIVES_INDEPENDENT_20261207/VALIDATION.md`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_DISPLAYS_DERIVATIVES_INDEPENDENT_20261207/INPUT_HASHES.tsv`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_DISPLAYS_DERIVATIVES_ROOT_CORE_REVIEW_20261207.json`.
- Historical script: `/tmp/ch05_displays_derivatives_independent_20261207/exact_check.py`, formerly exposed as `retrieved/literature/ch05_displays_derivatives_independent_20261207/exact_check.py`; recorded SHA-256 `ff1d7bc11428a7115e119b1374478900990ba188008217dfe1683e72c67380ba`. It is currently absent. The durable validation and root replay receipts above attest the earlier execution; no current re-execution is claimed.

**L.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_LUBIN_TATE_INDEPENDENT_20261207/VERIFICATION.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_LUBIN_TATE_INDEPENDENT_20261207/smith_checks.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_LUBIN_TATE_ROOT_CORE_REVIEW_20261207.json`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_LT_PRODUCTION_ROOT_REVIEW_20261207.json`.
- Script, present at reconciliation: `records/CONTINUATION_CH05_LUBIN_TATE_INDEPENDENT_20261207/smith_check.py`.

**H.**

- Receipt or proof-control record: `records/CONTINUATION_CH05_EARLIER_HOME_BINDING_20261207/MATHEMATICAL_CHECK.md`.
- Receipt or proof-control record: `records/CONTINUATION_CH05_EARLIER_HOME_ROOT_REVIEW_20261207.json`.

### Display-control reconstruction successor

After the preceding reconciliation, the original agent reconstructed `records/CONTINUATION_CH05_DISPLAY_CONTROL_RECOVERY_20261207/exact_check_reconstructed_v1.py` from the retained definitions and records. Root read the complete successor and replayed it successfully: all720 cyclic cases, the eight recorded nonzero coefficient valuations and the exact height-two cancellation agree. `ROOT_READ_AND_REPLAY.json` binds the actual successor hash and observed replay. This recovers reproducible controls, not the missing original bytes; the old hash and absence remain recorded. The prime-two samples remain controls only.
