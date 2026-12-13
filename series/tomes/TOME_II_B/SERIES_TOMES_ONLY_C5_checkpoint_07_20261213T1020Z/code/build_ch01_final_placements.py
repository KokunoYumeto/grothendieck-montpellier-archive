"""Rebuild the exposed 138-row placement proposal from frozen reviewed inputs.

This program writes only the proposal table and its validation receipt.  It
never edits the chapter, master inventory, or the admission program.  The
frozen baseline keeps later admissions from silently changing this review.
"""

import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent
CAND = ROOT / 'records/CH01_INDEX_PLACEMENT_CANDIDATES.tsv'
CHAPTER = ROOT / 'chapters/01_correspondences.tex'
OUT = ROOT / 'records/CH01_FINAL_PLACEMENT_DECISIONS.tsv'

def table(p):
    with p.open() as f:
        return list(csv.DictReader(f, delimiter='\t'))

rows = table(CAND)
packet = json.loads((ROOT / 'records/CH01_PLACEMENT_INPUTS.json').read_text())
assert packet['schema'] == 'ch01-placement-inputs-v1'
assert hashlib.sha256(CAND.read_bytes()).hexdigest() == packet['source_hashes']['records/CH01_INDEX_PLACEMENT_CANDIDATES.tsv']
master = packet['inventory_snapshot']
admitted = packet['baseline_admissions']
assert len(admitted) == 54
abstract = set(packet['abstract_mapping_row_ids'])
vol = {eid: (r['line'], r) for eid, r in packet['exact_id_editorial_leads'].items()}
chapter = CHAPTER.read_text()
observed_chapter_sha = hashlib.sha256(CHAPTER.read_bytes()).hexdigest()
review_snapshot = json.loads((ROOT / 'records/CH01_PLACEMENT_REVIEW_SNAPSHOT.json').read_text())
assert review_snapshot['schema'] == 'ch01-reviewed-snapshot-v1'
chapter_sha = review_snapshot['chapter_sha256']

# Every membership list below is an explicit decision after reading the full
# indexed statement. There is deliberately no keyword-based promotion rule.
D = {}
def decide(ids, target, status, reason, gap='', gates='', action='propose_admission',
           evidence='full retained indexed statement'):
    for num in ids.split():
        rid = 'IDX-' + num
        assert rid not in D, rid
        assert rid not in admitted, ('would replace explicit admission', rid)
        D[rid] = dict(target=target, math_status=status, reason=reason,
                      remaining_gap=gap, gate_ids=gates, decision_action=action,
                      evidence_grade=evidence)

decide('00003', 'prop:coordinate-closure; prop:abstract-stable-kernel-families',
       'mathematical target correction proved; documentary reading not re-certified',
       'The stability destination is the selected C_m, not the ambient cohomology. The printed coordinate proof and abstract family theorem make this condition nonvacuous.',
       'No new facsimile or handwritten-glyph judgment is supplied.')

decide('02183', 'prop:abstract-graded-kernel-signs; prop:ordinary-tensor-trace',
       'proved in the explicitly chosen even-pushforward convention; general odd-shift formulation unspecified',
       'Associativity, graph actions, transpose and tensor interchange are proved for all homogeneous kernel parities with coherent even pushforward shifts. Ordinary tensor adjoints are separately computed for arbitrary trace parity.',
       'A single unrestricted theory with odd pushforward shifts would need coordinated tensor, projection, symmetry and exchange conventions; it is not obtained by joining the two existing propositions.',
       'F-ODD-PUSH', 'admit_qualified_with_formulation_residual')
decide('02185 02650 02903', 'prop:abstract-kernel-graphs-tensor; prop:abstract-graded-kernel-signs',
       'proved: even anti-functoriality and the specified homogeneous transpose sign',
       'Factor swap reverses convolution. Later-left order gives the factor (-1)^(|K||L|) in the homogeneous even-shift theory, and the even-cycle formula is unsigned.',
       'No new interpretation of damaged manuscript sign or variance glyphs is claimed.')
decide('02186 02904', 'prop:abstract-kernel-graphs-tensor; cor:graph-variance',
       'proved by the explicitly typed graph and transpose identities',
       'The forward graph realizes specified pushforward and its transpose realizes pullback. Substitution identifies the two routes of the comparison diagram; arbitrary graphs use the canonical kernel definition.',
       'The historical diagram is not redrawn verbatim and its uncertain symbols are not newly deciphered.')
decide('02187 02652 02906', 'PENDING:terminal-trace-adjunction; eq:transpose-adjunction',
       'pending explicit abstract terminal-trace and commutator bridge',
       'The geometric even-trace sign is already proved. The indexed scope also asks for terminal pushforward traces without perfectness and the traced-commutator obstruction in a noncommutative formulation.',
       'Print and referee the terminal-trace identity under its actual axioms, the homogeneous sign in the graded-commutative case, and the exact traced-commutator difference in the noncommutative comparison.',
       'G-TRACE', 'requires_printed_insertion')
decide('02188 02653', 'def:abstract-push-pull-data; prop:abstract-kernel-category; sec:unfinished-bivariant-monoids',
       'ungraded monoid theorem proved; degreewise-sign extension under active construction',
       'The ungraded commutative-monoid kernel theorem uses only multiplication, units, set-valued pushforwards, pullbacks and the exact exchanges. The combined source item also proposes degreewise sign involutions.',
       'Inspect the forthcoming epsilon-monoid axiom package and theorem before assigning that part a proved status; retain any genuinely unspecified odd-pushforward convention.',
       'G-EPSILON; F-ODD-PUSH', 'requires_printed_insertion')
decide('02189 02654 02910', 'def:abstract-push-pull-data; prop:abstract-kernel-graphs-tensor',
       'completed sufficient selected-map formulation',
       'The class P contains the structural maps actually used and is closed under composition and products; product and graph-diagonal exchange are stated exactly. Universal base-change stability would force P to be all maps. Forward graph transfers outside P are derived, not mislabeled as original specified pushes.',
       'The blank historical intended map class is not recovered; the printed statement is a fully specified sufficient replacement.')
decide('02192 02659 02928', 'sec:unfinished-bivariant-monoids; prop:gauged-tensor-product',
       'unspecified source formulation retained; separate tensor-product problem solved',
       'The source does not name a universal diagram, object or universal property. The tensor-product universal property in the commutative gauged category is proved, including degenerate source cones, and cannot determine the unnamed construction.',
       'Recover a specific diagram and claimed universal property before an existence theorem can be posed.',
       'F-UNIVERSAL', 'retain_explicit_unspecified_formulation')
decide('02193 02661 02932', 'thm:special-bivariant-equivalence; ex:partition-singleton',
       'proved special-system theorem and counterexample to unrestricted singleton reconstruction',
       'Special external-product algebra isomorphisms, perfect multiplicative traces and paired adjoint morphisms are retained. The field/even-trace theorem proves the claimed reconstruction in that scope; the partition example disproves dropping specialness.',
       'Do not interpret the special-to-special equivalence as a theorem about arbitrary degenerate systems.')
decide('02194 02662 02933', 'prop:coordinate-closure; PENDING:symmetric-subspace-converse',
       'forward coordinate criterion proved; full symmetric-subspace formulation pending',
       'The printed proposition starts with unital graded subalgebras. The indexed statement starts with symmetric linear subspaces and asks that kernel actions, external products and appropriate elementary graph classes imply algebra closure and structural push-pull stability.',
       'State the converse with C_0=R, the required graph orientations and unit/terminal maps explicit, derive multiplication using the transposed diagonal, and avoid imposing unmentioned homogeneous-component closure on the subspace version.',
       'G-SUBSPACES', 'requires_printed_insertion')
decide('02195 02663 02934 02935',
       'cor:diagonal-coproduct; prop:finite-set-reconstruction; thm:special-bivariant-equivalence',
       'Frobenius reconstruction proved in printed field scope; wider coefficient and formulation clauses pending',
       'The special-system diagonal is determined by Delta=mu_!(1), with mu_!(a)=(a tensor 1)Delta and counit, coassociativity and Koszul cocommutativity. The full indexed records also retain finite-projective coefficient-ring scope and an unspecified wider degenerate-gauge axiom request.',
       'Explicitly extend the diagonal corollary to finite projective even-trace Frobenius algebras over a commutative ring, and name the wider degenerate diagonal-axiom request as a separate unspecified formulation.',
       'G-FINITE-PROJECTIVE; G-DEGENERATE-DELTA', 'requires_printed_insertion')
decide('02196 02669', 'def:special-bivariant-system; prop:finite-set-reconstruction',
       'modern empty-index extension fixed; historical glyph remains documentary uncertainty',
       'The current category expressly includes the empty finite set, assigns R with identity trace there, and uses the associated unit/trace operations. This is a declared extension of the nonempty indexing category.',
       'The ambiguous empty-index/gauge glyph is not adjudicated by this choice.',
       'D-EMPTY-GLYPH', 'admit_mathematical_choice_with_documentary_residual')
decide('02217 02641 02710', 'def:abstract-push-pull-data; prop:abstract-kernel-category',
       'proved abstract kernel construction under exact projection and exchange axioms',
       'The fourfold-integral proof gives associativity, literal diagonal units and action compatibility for arbitrary stipulated multiplicative coefficient systems, without perfectness or Kunneth. The product and graph squares used are explicit.',
       'No equality of kernels is inferred only from equality of realized operators.')
decide('02285', 'eq:mixed-divisors; prop:abelian-additivity',
       'normalized divisor and graph statements proved; missing general algebraicity criterion unspecified',
       'The combined problem contains both full-graph nonadditivity/H1 additivity and the normalized Poincare-divisor identification. Both are now printed. The broader mixed-H1 algebraicity request lacks a condition and quantifiers.',
       'A criterion for arbitrary mixed H1 classes cannot be reconstructed from the normalized divisor universal property alone.',
       'F-MIXED-H1', 'admit_qualified_with_formulation_residual')
decide('02342', 'prop:dual-abelian-pairing-twists; eq:abelian-exterior-homology; eq:mixed-divisors',
       'orientation and opposite-twist check completed in an explicit convention',
       'The exterior order, top trace orientation, complementary exterior power, Tate-module twist +1, H1 dual twist -1 and c1=-e convention are separately explicit.',
       'No manuscript sign glyph was newly inspected.')
decide('02642 02911', 'prop:abstract-stable-kernel-families',
       'proved for unital multiplicative subsets; additive and scalar refinements separated',
       'Stable subsets give wide kernel subcategories with literal restricted composition, units and tensor products. Additive subgroup closure gives subrings; retaining every terminal scalar gives A(e)-subalgebras.',
       'No additive, scalar-linear or homogeneous-component closure is silently inferred from subset stability.')
decide('02649 02899 03056', 'prop:abstract-kernel-category',
       'proved literal diagonal identity and identity action',
       'Product pullback of a diagonal, the projection formula and p composed with Delta=id prove both unit laws directly in the kernel group/monoid. The operator identity follows as well.',
       'No unrestricted diagonal self-intersection exchange or Kunneth hypothesis is used.')
decide('02651', 'eq:abstract-terminal-scalars; PENDING:terminal-trace-adjunction',
       'terminal scalar algebra proved; structural-trace clause pending explicit placement',
       'End(e)=A(e), structural scalar pullback and projection-formula linearity are printed, with graded centrality for odd scalars. The source also names structural pushforwards as traces.',
       'Attach the explicit kappa_X=pi_X* terminal-trace formulation now being prepared.',
       'G-TRACE', 'requires_printed_insertion')
decide('02655', 'thm:seed-extension; ex:oddseed-coordinate-counterexample',
       'corrected: qualified seed-span theorem proved; literal unrestricted claim refuted',
       'The positive formula is proved for even kernels with arbitrary seeds, or graded kernels with homogeneous seeds and graded extension. The complete finite-set-coordinate E^4 example disproves unrestricted odd kernels with an inhomogeneous seed.',
       'Retain the allowed-map category; adjoining additional maps can invalidate the negative example.')
decide('02664 02936', 'thm:special-bivariant-equivalence',
       'proved geometric realization from stipulated Weil axioms',
       'Kunneth, perfect product traces, even geometric trace degree and Koszul symmetry make finite powers of a pure-dimensional smooth projective variety a special system. The argument does not require H0=R or connectedness.',
       'Pure dimension remains required; no arbitrary disconnected mixed-dimension extension is implicit.')
decide('02667 02927', 'prop:trace-adjoint; lem:homogeneous-trace-adjoint; PENDING:adjoint-type-correction',
       'adjoint degree proved; explicit indexed type emendation pending',
       'The adjoint has target B and degree i+D_B-D_A. The particular source display must use phi_B(f_*x), since f_*x lies in B; phi_A cannot be applied there.',
       'Print the mathematical phi_A to phi_B correction and distinguish it from a new handwriting judgment.',
       'G-ADJOINT-TYPE', 'requires_printed_insertion')
decide('02709 03055', 'prop:abstract-graded-kernel-signs; prop:oddseed-kernel-left-sign',
       'proved in the declared later-left, even-pushforward convention',
       'The order of homogeneous kernels is fixed. Ordered pull-multiply-push gives action composition, and the tensor action has exactly its Koszul interchange sign. Geometric pushforward degrees are even.',
       'This is not an unrestricted odd-pushforward convention.')
decide('02898', 'prop:abstract-kernel-category; prop:abstract-graded-kernel-signs',
       'proved ungraded/even-shift abstract associativity',
       'Both parenthesizations have the identical ordered fourfold integrand. Product exchange, projection formula and functorial pushforward suffice. The source itself reserves arbitrary graded shifts for an explicit sign convention.',
       'Arbitrary odd pushforward shifts remain an explicitly unspecified extension.',
       'F-ODD-PUSH', 'admit_qualified_with_formulation_residual')
decide('02900', 'prop:abstract-kernel-graphs-tensor',
       'proved graph functor with specified-pushforward scope explicit',
       'Canonical graph kernels compose by source restriction. For maps in P, graph-diagonal exchange identifies them with actual graph pushforwards; the stated graph formula follows.',
       'For maps outside P, canonical transfers are derived and not original datum.')
decide('02901', 'prop:abstract-kernel-category; prop:abstract-kernel-graphs-tensor; cor:graph-variance',
       'proved kernel realization and mathematical target correction',
       'The action respects convolution, sends an allowed forward graph to pushforward and its transpose to pullback. The target of f_*a is A(Y), and the underlying map has direction X to Y.',
       'The inherited scan alarm is retained without claiming a fresh ink adjudication.')
decide('02902', 'prop:abstract-kernel-graphs-tensor; prop:abstract-graded-kernel-signs',
       'proved tensor interchange in the ungraded and even-shift graded theories',
       'The external-kernel proof separates the two product integrations and supplies the homogeneous factor (-1)^(|L2||K1|). Coherent product isomorphisms and graph functoriality give the tensor symmetry.',
       'No general odd-pushforward sign convention is asserted.',
       'F-ODD-PUSH', 'admit_qualified_with_formulation_residual')
decide('02905', 'eq:abstract-terminal-scalars',
       'proved terminal-scalar action with graded-central qualification',
       'End(e)=A(e) as monoids and rings in the additive setting. Structural pullback acts on every coefficient object; projection formula gives the specified linearity. Odd terminal scalars obey the printed graded-central formulas.',
       'A(e) is not identified with a separately fixed field without an extra hypothesis.')
decide('02908', 'def:abstract-push-pull-data; prop:abstract-kernel-category',
       'completed sufficient ungraded multiplicative-monoid formulation',
       'The displayed axioms and proof need no addition or additive inverses. Pushforward is a map of sets, and the kernel action is a functor to sets.',
       'No literature-priority or historical-completeness claim is attached.')
decide('02909', 'sec:unfinished-bivariant-monoids; PENDING:epsilon-monoid-theorem',
       'degreewise-sign formulation under active construction',
       'The source explicitly proposes graded components with involutions, not individual monoid automorphisms on odd-degree pieces. A coherent multiplication/push-pull/sign axiom package is needed.',
       'Inspect the forthcoming epsilon-monoid derivation and its sign compatibility before admitting the proposed formulation.',
       'G-EPSILON', 'requires_printed_insertion')
decide('02912', 'prop:abstract-stable-kernel-families; eq:abstract-kernel-vectorization; eq:abstract-kernel-unvectorization',
       'proved mathematical stable-family converse with structural graph hypotheses',
       'The wide subcategory contains all required graph kernels and is tensor/transpose closed. Literal cap-cup bending recovers every Hom set from Hom(e,X), including multiplicative subsets, subrings and terminal-scalar refinements.',
       'The disputed manuscript stability word remains documentary uncertainty. A merely same-object subcategory, or a smaller graph list omitting terminal units, is not asserted sufficient.')
decide('02913', 'lem:stable-intersections; prop:abstract-stable-kernel-families',
       'proved existence of the generated stable family by intersections',
       'Intersections preserve each stipulated closure operation; the ambient theory supplies a nonempty collection containing the seeds. Subset, subring and A(e)-subalgebra versions retain their distinct closure requirements.',
       'This existence argument does not imply the separate unrestricted one-layer seed formula.')
decide('02916', 'thm:seed-extension; prop:oddseed-kernel-left-sign; ex:oddseed-coordinate-counterexample',
       'multilinear substitution proved with the stated parity/homogeneity convention',
       'Pullback of separate inputs, ordered multiplication and projection pushforward define the operations. Substitution combines the kernels by the corresponding product convolution; the extension theorem makes precisely the scalar-sign cases explicit.',
       'An unrestricted inhomogeneous-seed/odd-kernel one-layer span is false; the printed counterexample must remain part of the reconciliation.')
decide('02922', 'prop:ordinary-tensor-trace; thm:special-bivariant-equivalence; def:abstract-push-pull-data',
       'proved for the exact canonical product/graph square types',
       'Even trace degrees make tensor adjoints factor without an additional sign. Applying this factorization to one retained factor gives product-square exchange; graph restriction is the projection-formula case. The finite-power proof writes these actual operations.',
       'Do not replace these squares with all Cartesian squares; the weighted-gauge counterexample rules out that inference.')
decide('02931', 'thm:special-bivariant-equivalence; PENDING:Hua-special-target-known-result',
       'tensor-power construction proved in the printed graded scope; ungraded all-field primary scope verified',
       'Fibrewise multiplication and units define pullbacks; trace adjoints give functorial pushforwards; product traces preserve Poincare duality. Hua Theorem 1.2(2) independently states the ungraded construction over an arbitrary field.',
       'Place the verified ungraded primary statement without silently restricting its field characteristic or importing an arbitrary degenerate equivalence.',
       'G-HUA', 'requires_printed_insertion')
decide('03052', 'prop:trace-adjoint; PENDING:compatible-quotient-bridge',
       'coefficient-ring Poincare definition covered; conditional quotient bridge pending',
       'Finite projective graded modules with perfect trace are treated over a commutative coefficient ring. The source only asserts operation descent for quotient relations known to be compatible, and does not assert perfect duality for all quotients.',
       'Print the conditional inheritance of the displayed push-pull identities by a quotient stable under those operations; proving individual cycle relations compatible remains later work.',
       'G-QUOTIENT', 'requires_printed_insertion')
decide('03054 03057', 'eq:kernel-composition; prop:abstract-kernel-category; PENDING:compatible-quotient-bridge',
       'formal composition and unit laws proved; compatible-cycle-quotient instantiation pending',
       'The full indexed scope allows rational cycles modulo a compatible adequate equivalence. Abstract associativity and diagonal identities need only the descended product, projection and exchange identities, not Chow perfectness.',
       'State explicitly that an operation-compatible quotient inherits the kernel construction, without claiming here that every named Picard/Albanese relation is adequate.',
       'G-QUOTIENT', 'requires_printed_insertion')

decide('00550', 'LATER:zero-cycles modulo algebraic equivalence',
       'excluded from Chapter 1; later mathematical obligation retained',
       'Degree classification of zero-cycles modulo algebraic equivalence is a separate endpoint theorem. Rational equivalence cannot replace algebraic equivalence in the assertion.',
       'Prove the connected smooth-projective algebraic-equivalence degree classification in the cycle-equivalence chapter.',
       'L-CYCLE-EQUIVALENCE', 'relocate_later_chapter')
decide('02646 02989', 'LATER:motives, idempotent summands and Tate twists',
       'excluded from Chapter 1; additional categorical completion required',
       'The graded kernel category is not already the category of triples (X,p,m). Formal sums, idempotent splitting and the stated twist convention are additional constructions.',
       'Supply the (X,p,m) category and its Hom corners, composition and full embedding in the motives chapter. The formal additive envelope alone does not settle the idempotent/Tate clauses.',
       'L-MOTIVES', 'relocate_later_chapter')
decide('02671', 'LATER:derived kernels and their K-class operators',
       'excluded from Chapter 1; comparison lead retained without equivalence claim',
       'The retained source compares Rp2*(Lp1*F tensor^L L) with its K-class operator under appropriate perfectness/properness. It does not assert equivalence of derived and cycle-correspondence categories.',
       'Check the actual cote47 endpoint, hypotheses and K-class comparison in its derived-kernel chapter.',
       'L-DERIVED', 'relocate_later_chapter')
decide('02707', 'LATER:compatibility of individual cycle equivalences',
       'excluded from Chapter 1; relation-specific descent proofs retained',
       'The record lists numerical, homological, algebraic, Picard and Albanese quotients. The formal quotient theorem is conditional and cannot establish compatibility for every listed relation.',
       'Prove the actual pullback/product/pushforward descent for each named relation; do not infer specialness or perfect duality.',
       'L-CYCLE-EQUIVALENCE', 'relocate_later_chapter')
decide('02720 02986', 'LATER:Lefschetz operators and standard-conjecture conventions',
       'excluded from Chapter 1; operator and convention obligations retained',
       'These records concern hyperplane induction, operator projectors, Tate-twist naturality and the manuscript/printed A-B-C-D dictionary. Normalized lowering is not classical sl2 lowering, and twisted naturality is not untwisted commutation.',
       'Check the actual operators, source categories, projector claims and exact letter dictionary in the standard-conjecture chapter.',
       'L-STANDARD-CONJECTURES', 'relocate_later_chapter')
decide('02846', 'LATER:standard-conjecture source comparison',
       'excluded from Chapter 1; exact-ID editorial lead recovered, original body absent',
       'The source index retains only the SA05-54 identifier. The older volume inventory gives the exact-ID lead to compare mathematical contents before identifying conjecture letters; this is weaker than a recovered original item.',
       'Retain the original-body absence and perform the actual convention comparison in the later chapter.',
       'L-STANDARD-CONJECTURES; D-ORIGINAL-BODY', 'relocate_later_chapter',
       'ID-only source index plus exact-ID inherited editorial lead')
decide('02721 03065', 'LATER:numerical motives and semisimplicity',
       'excluded from Chapter 1; known-source theorem and radical hypotheses retained',
       'Numerical semisimplicity and the radical assertion belong to the motives chapter. The homological-correspondence radical statement explicitly assumes algebraic Kunneth projectors.',
       'Verify and cite the exact Jannsen statements; do not transfer numerical semisimplicity to homological motives.',
       'L-NUMERICAL-MOTIVES', 'relocate_later_chapter')
decide('02991', 'LATER:de Rham and Dieudonne comparison',
       'excluded from Chapter 1; external connection, not a correspondence-leaf theorem',
       'The perfect-field characteristic-p Oda comparison and Hodge subspace concern de Rham/Dieudonne realization. Prime-to-p etale exterior cohomology does not prove it.',
       'Check Oda conventions and exact hypotheses in the appropriate realization chapter.',
       'L-DERHAM', 'relocate_later_chapter')

RECOVERED = 'ID-only source index plus exact-ID inherited editorial lead; original item body absent'
decide('03296', 'LATER:one-cycle Picard-to-Albanese correspondence',
       'reclassified from mixed divisors by exact-ID editorial evidence; later obligation',
       'The older inventory exact-ID lead concerns a one-cycle Z on X times Y inducing Pic0_red(X) to Alb(Y), including normalized divisorial correspondences. Its cote14/058-061 scope differs from the atomic mixed-divisor link used in the initial candidate table.',
       'Use the actual one-cycle action with its cycle codimension, definition/regularity and Picard/Albanese universal properties in the later cycle chapter. The original source body is still unavailable.',
       'L-PICARD-ALBANESE; D-ORIGINAL-BODY', 'relocate_later_chapter', RECOVERED)
decide('03313', 'known:relative-acyclicity; prop:site-acyclicity-full; ex:site-relative-acyclicity',
       'recovered editorial lead reconciled to cited intrinsic/site-relative acyclicity',
       'The exact-ID lead distinguishes all objects of the ringed topos from a presenting site and states the intrinsic epimorphic-family criterion. SGA4 V4.3/4.5 and the printed counterexample cover precisely those clauses.',
       'The missing original SA06-205 item body is not recovered or assigned the atomic claim scope by inference.',
       'D-ORIGINAL-BODY', 'admit_recovered_editorial_scope', RECOVERED)
decide('03314', 'known:cech-comparison; PENDING:local-effacement-cech-hzero',
       'comparison range reconciled; extra recovered local-effacement clause pending explicit display',
       'The exact-ID volume lead states the comparison range and that local effacement kills Cech H0 of the positive derived-cohomology presheaves. SGA4 V3.1 and the proof of V3.4 supply the latter: a separated Cech-H0 presheaf with zero associated sheaf is zero.',
       'Print Cech H0(H^q)=0 for q>0 with the exact presheaf/limit convention. Preserve original-body absence.',
       'G-LOCAL-EFFACEMENT; D-ORIGINAL-BODY', 'requires_printed_insertion', RECOVERED)
decide('03401', 'prop:abelian-additivity; eq:abelian-exterior; PENDING:dual-abelian-functor',
       'additive/exterior clauses reconciled; recovered dual-functor clause pending explicit statement',
       'The exact-ID editorial lead gives abelian additivity, duality reversing arrows, faithful additive H1 and exterior cohomology. It does not include the zero-cycle quotient merely linked through an atomic items array.',
       'Define f^vee by pullback of algebraically trivial line bundles and state (gf)^vee=f^vee g^vee. Preserve original-body absence.',
       'G-DUAL-FUNCTOR; D-ORIGINAL-BODY', 'requires_printed_insertion', RECOVERED)
decide('03402', 'prop:dual-abelian-pairing-twists; eq:mixed-divisors; prop:cycle-map-compatibility',
       'recovered source commentary reconciled to explicit variance and sign conventions',
       'The exact-ID lead is documentary commentary about divisors, self-dual homomorphisms, alternating pairings and different variance of pullback/intersection/Pontryagin operations. The chapter makes these distinctions and the c1=-e convention explicit.',
       'Treat the lead as commentary, not a newly independent theorem; original-body and ink-level uncertainty remain.',
       'D-ORIGINAL-BODY', 'admit_recovered_editorial_scope', RECOVERED)
decide('03403', 'prop:abelian-exterior-push; prop:abelian-image-recognition',
       'recovered editorial pushforward lead proved with source dimensions and twists explicit',
       'The degree shift and complementary pullback duality are displayed. The pushed unit is degree times the image class in the generically finite case and zero upon a positive dimension drop.',
       'Original item body absent; this admission concerns the actual recovered exact-ID editorial statement only.',
       'D-ORIGINAL-BODY', 'admit_recovered_editorial_scope', RECOVERED)
decide('03405', 'prop:abelian-image-recognition',
       'recovered editorial wedge/lattice distinction proved',
       'A nonzero decomposable wedge determines the rational image through its wedge annihilator. The diagonal ell-isogeny example disproves recovery of the integral image lattice; determinant content has only the displayed primary information.',
       'Original item body absent; retain the editorial witness strength.',
       'D-ORIGINAL-BODY', 'admit_recovered_editorial_scope', RECOVERED)
decide('03406', 'prop:site-acyclicity-full; lem:represented-covering-nerve; prop:site-functor-acyclicity-full',
       'recovered editorial site-functor lead reconciled to exact proved hypotheses',
       'The source-relative acyclicity criterion and transfer theorem are now fully stated. Good source covers are cofinal under refinement, and canonical represented nerve comparisons identify all differentials. Continuity supplies target covering.',
       'The exact original item is absent; the recovered lead does not license a stronger target-cover cofinality assertion.',
       'D-ORIGINAL-BODY', 'admit_recovered_editorial_scope', RECOVERED)
decide('03407', 'known:module-cohomology; prop:site-acyclicity-full',
       'recovered editorial module-cohomology lead reconciled to cited theorem',
       'SGA4 V3.5 gives natural cohomology agreement with the underlying abelian sheaf via acyclicity/effacement. The chapter distinguishes that input from preservation of injective objects by forgetting modules.',
       'Original item body absent; no claim to recover all missing original quantifiers.',
       'D-ORIGINAL-BODY', 'admit_recovered_editorial_scope', RECOVERED)
decide('05403', 'thm:special-bivariant-equivalence; ex:partition-singleton; PENDING:Hua-special-target-known-result',
       'primary special-target theorem verified; exact known-result placement pending',
       'Pinned Hua primary Theorem1.2(1), printed p21, proves the ungraded commutative arbitrary-source/special-target naturality statement. Its proof pp21-22 and constant-system Counterexample1.4 p22 were read. This wider known result is distinct from the current special-to-special graded equivalence.',
       'Place the exact ungraded/nonempty-finite-set/special-target theorem with its citation and no Lean certification; retain the separate unspecified degenerate-diagonal request.',
       'G-HUA; G-DEGENERATE-DELTA', 'requires_printed_insertion',
       'full indexed finding plus newly opened commit-pinned primary theorem and proof')

# Later integration reviews may update only explicitly listed rows, never by
# looking for words in a source statement.
updates = ROOT / 'code/ch01_final_placement_updates.json'
if updates.exists():
    for rid, update in json.loads(updates.read_text()).items():
        assert rid in D and rid not in admitted, rid
        D[rid].update(update)

assert len(rows) == 138
assert len({r['row_id'] for r in rows}) == 138
assert set(D) | set(admitted) == {r['row_id'] for r in rows}
assert not (set(D) & set(admitted))

result = []
for r in rows:
    rid = r['row_id']; m = master[rid]
    original = r['reason'].split(' Placement assessment:')[0]
    original = original.removeprefix('Full indexed statement/problem: ')
    original = original.removeprefix('Complete retained ID-only fragment (no statement): ')
    if rid in admitted:
        g = admitted[rid]
        decision = dict(
            target=m['printed_label'], math_status=m['status'],
            reason=g[4],
            remaining_gap='None added by this review. Preserve all explicit qualifications in the existing admission and its adjacent printed clauses.',
            gate_ids='', decision_action='preserve_existing_admission',
            evidence_grade='full retained indexed statement; existing explicit admission retained')
    else:
        decision = D[rid]
    lead = ''
    locators = r['source_locators']
    if decision.get('extra_source_locators'):
        locators += '; ' + decision['extra_source_locators']
    if 'exact-ID' in decision['evidence_grade'] or rid == 'IDX-02846':
        ln, vr = vol[r['eid']]
        lead = vr['statement_or_lead']
        locators += f'; exact-ID alternate editorial witness=source/volumes/VOL_III_A_MOTIVES/INVENTORY.tsv:{ln}'
    review = 'records/CH01_REVISED_REFEREE.md; records/CH01_REMAINING_GATES.md'
    if rid in abstract:
        review += '; records/ABSTRACT_KERNEL_INDEX_MAPPING.tsv'
    if rid in {'IDX-02931', 'IDX-05403'}:
        review += '; records/CH01_REMAINING_GATES.md#f-verified-primary-hua-bibliographic-receipt'
    result.append(dict(
        row_id=rid, eid=r['eid'], target=decision['target'],
        math_status=decision['math_status'], decision_action=decision['decision_action'],
        reason=decision['reason'], remaining_gap=decision['remaining_gap'],
        gate_ids=decision['gate_ids'], original_indexed_statement=original,
        alternate_exact_id_lead=lead, evidence_grade=decision['evidence_grade'],
        prior_candidate_status=r['math_status'],
        current_inventory_target=m['printed_label'], current_inventory_status=m['status'],
        source_locators=locators, review_records=review,
        reviewed_chapter_sha256=chapter_sha))

labels = set(review_snapshot['chapter_labels'])
observed_labels = set(re.findall(r'\\label\{([^}]+)\}', chapter))
missing_targets = []
for item in result:
    assert item['original_indexed_statement'], item['row_id']
    assert 'PENDING:' not in item['target'], item['row_id']
    assert item['decision_action'] != 'requires_printed_insertion', item['row_id']
    assert not any(g.strip().startswith('G-') for g in item['gate_ids'].split(';')), item['row_id']
    for target in item['target'].split(';'):
        target = target.strip()
        if target.startswith('LATER:'):
            continue
        if target not in labels or target not in observed_labels:
            missing_targets.append((item['row_id'], target))
    if item['row_id'] in admitted:
        old = master[item['row_id']]
        assert item['target'] == old['printed_label']
        assert item['math_status'] == old['status']
        assert item['decision_action'] == 'preserve_existing_admission'
assert not missing_targets, missing_targets
assert sum(bool(item['alternate_exact_id_lead']) for item in result) == 10

with OUT.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(result[0]), delimiter='\t', lineterminator='\n')
    w.writeheader(); w.writerows(result)

from collections import Counter
summary = dict(
    rows=len(result), preserved_explicit_admissions=len(admitted),
    current_target_labels_checked=len(labels), missing_target_labels=missing_targets,
    pending_insertion_rows=0, exact_id_editorial_leads=10,
    observed_chapter_sha256=observed_chapter_sha,
    observed_chapter_is_reviewed_snapshot=observed_chapter_sha == chapter_sha,
    decisions=dict(Counter(r['decision_action'] for r in result)),
    gates=dict(Counter(g.strip() for r in result for g in r['gate_ids'].split(';') if g.strip())),
    reviewed_chapter_sha256=chapter_sha,
    output_sha256=hashlib.sha256(OUT.read_bytes()).hexdigest())
(ROOT / 'records/CH01_FINAL_PLACEMENT_VALIDATION.json').write_text(json.dumps(summary, indent=2)+'\n')
print(json.dumps(summary, indent=2))
