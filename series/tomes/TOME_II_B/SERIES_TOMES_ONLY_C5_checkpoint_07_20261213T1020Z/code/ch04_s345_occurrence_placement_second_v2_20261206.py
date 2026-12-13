#!/usr/bin/env python3
"""Assemble a bounded placement proposal. No production/master mutation."""
from __future__ import annotations

import copy
import csv
import hashlib
import io
import json
import pathlib
import re
from collections import Counter
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORK = ROOT.parent
OLD = ROOT / 'records/derivations/CH04_S345_OCCURRENCE_CONCORDANCE01_2026-12-06'
OUT = ROOT / 'records/derivations/CH04_S345_OCCURRENCE_PLACEMENT_SECOND_V2_2026-12-06'
IDENTITY = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; /root/ch04_classical_order_second; no human verification'


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def js(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + '\n'


def read(name):
    return json.loads((OLD / name).read_text())


def covered(clause, *labels, qualification=''):
    return {'clause': clause, 'destinations': list(labels), 'qualification': qualification}


def residual(key, kind, clause, reason):
    return {'residual_id': key, 'kind': kind, 'clause': clause, 'reason': reason}


ROUTES = {}


def route(key, title, covers=(), residuals=(), scope='Exact isolated mathematical clauses; no enclosing-row or documentary admission.'):
    ROUTES[key] = {'route_id': key, 'title': title, 'covered_clauses': list(covers), 'residual_clauses': list(residuals), 'scope': scope}


S3 = 'thm:ch04-integral-lefschetz-algebra'
DEC = 'lem:ch04-primitive-decomposition-over-rings'
ACT = 'thm:ch04-integral-universal-action'
FUN = 'cor:ch04-integral-action-functoriality'
CONJ = 'ex:ch04-ungraded-string-conjugation'
NORM = 'lem:ch04-contraction-normalization'
RANK = 'rem:ch04-contraction-rank-four'
PA = 'thm:ch04-picalb-integral-correspondence'
DIV = 'lem:ch04-picalb-normalized-divisors'
DEN = 'prop:ch04-isogeny-inverse-denominator'
TATE = 'prop:ch04-integral-tate-isogeny'
MIX = 'cor:ch04-picalb-mixed-ample-lefschetz'
TRACE = 'prop:ch04-gysin-trace-remainder'

route('unit_ring', 'Integral unit-string algebra', [
    covered('One ordinary-power free string of every length; coefficient-one raising/lowering generate the full product of integral matrix rings.', S3),
    covered('Correct matrix-unit range and degree, integral rank, bottom-threshold matrix units.', 'eq:ch04-integral-matrix-unit', S3),
    covered('Independent endpoint formula and longest-string removal method are both retained.', 'eq:ch04-top-bottom-projection', S3),
])
route('strings', 'Hard Lefschetz implies the primitive decomposition', [
    covered('All complementary hard-Lefschetz isomorphisms imply the direct primitive/string decomposition over an arbitrary commutative base ring.', DEC, 'eq:ch04-ring-primitive-decomposition'),
    covered('Coefficient-one lowering and the action on primitive multiplicity modules.', ACT, 'cor:ch04-string-multiplicities'),
    covered('Classical contraction has weighted coefficients, distinct from unit lowering.', NORM, 'eq:ch04-contraction-unit-lowering'),
])
route('action', 'The graded universal action with prescribed degree projectors', [
    covered('Existence, uniqueness, converse, and the requirement to preserve the given degree projectors.', ACT, 'ex:ch04-prescribed-degree-projectors'),
    covered('Subalgebra criterion with lowering AND all prescribed projectors; block annihilators; functoriality and arbitrary base change.', FUN),
    covered('Nonuniqueness without grading/projector data.', CONJ),
], scope='No inference from given-projector universality to recovery of projectors from arbitrary inverse data in a subring.')
route('conjugation', 'Ungraded conjugation', [covered('g=1+tL fixes L and changes lowering by t(E11-E00)-t^2 L and changes the projectors.', CONJ)])
route('normalization', 'Classical and coefficient-one lowering', [
    covered('Integral commutators; primitive coefficient r(m-r+1); general iterated coefficient and top factor (m!)^2.', NORM, 'eq:ch04-contraction-commutators', 'eq:ch04-contraction-primitive-coefficients', 'eq:ch04-contraction-string-position'),
    covered('Unit lowering equals contraction divided by a(m-a+1) on positive string positions; both kill the bottom.', 'eq:ch04-contraction-unit-lowering', qualification='The source D/D-sharp or D^{-1} notation is a diagonal re-expression of this coefficient formula. Set D(v0)=v0 when an everywhere invertible rational D is used. It is not a new integral inverse.'),
    covered('Ordinary and divided-power factorials, and the rank-four exterior control.', 'eq:ch04-contraction-divided-powers', RANK),
], scope='SL-04 was integrated by root at 07:16:46 UTC. For the source H=n-N convention the printed [N,L]=2L and [N,C]=-2C give [H,L]=-2L and [H,C]=2C. No documentary scan attribution follows.')
route('exterior', 'The actual symplectic exterior lattice', [
    covered('omega^n=n! vol; ordinary integral top hard Lefschetz fails for n>=2; normalized lowering sends vol to (1/n) times a sum of distinct basis monomials.', NORM),
    covered('rank four: omega^2=2 vol, C omega=2, C^2 omega^2=4, and Lambda_N vol=omega/2.', RANK),
])
route('endpoints', 'Bottom and top endpoint operators', [covered('L Lambda and Lambda L are identity away from bottom/top endpoints; endpoint kernels/images are distinct from degree projectors.', S3, DEC, ACT, 'eq:ch04-top-bottom-projection')])
route('denominator', 'The full-kernel exponent in the actual Hom lattice', [
    covered('d u^{-1} is integral iff [d] kills the full finite kernel scheme; exponent is the least denominator and has the same prime support as degree.', DEN, 'eq:ch04-denominator-kernel'),
    covered('The integral inverse exists iff the isogeny is an isomorphism.', DEN),
], scope='Arbitrary-field abstract isogeny statement; full kernel scheme, not just geometric points.')
route('divisor_hom', 'Normalized divisors and the mixed Hom group', [
    covered('Normalized integral divisor classes are actual Hom(A_Y,P_X), with Poincare normalization on both axes.', PA, 'eq:ch04-picalb-normalized-hom', DIV),
    covered('The quotient by the two factor Picard groups is the normalized subgroup; exchanging X and Y gives the source Hom(A_X,B_Y) convention.', DIV, qualification='Use the chosen basepoints to subtract the two factor restrictions. This is the explicit convention translation, not a change of coefficient lattice.'),
], scope='The current geometric section assumes algebraically closed k and chosen basepoints. Do not silently extend its normalized-family assertion to arbitrary k.')
route('c4b', 'The corrected mixed-curve integral correspondence package', [
    covered('An integral curve correspondence induces an actual u_Z:P_X->A_Y; a_l(Z):H^1(Y)->H^(2n-1)(X)(n-1) is invertible iff u_Z is an isogeny.', PA, 'eq:ch04-picalb-curve-factorization', 'prop:ch04-picalb-tate-identity'),
    covered('A unique normalized rational divisor for u_Z^{-1}; its TRANSPOSE gives the cohomological inverse, with no additional overall minus sign and independently of ell.', PA, 'eq:ch04-picalb-divisor-action'),
    covered('Its exact integral denominator is the full kernel-scheme exponent; integral inverse iff u_Z is an isomorphism.', PA, DEN),
    covered('Index in the free target is ell^v_ell(deg u_Z); the full target has the additional NS ell-primary torsion obstruction.', PA, 'lem:ch04-picalb-integral-duality', TATE),
], [residual('C4B-source-context', 'documentary_scope', 'The unavailable original C_cycles global field/basepoint conventions, and its literal Corollary 2.5/14:64 comparison.', 'The retained C.4b witness fixes map directions and torsion quotient, but not the unavailable surrounding convention. Current theorem gives the full mathematical package in its explicitly algebraically closed, pointed scope; do not mark unseen context proved.')], scope='Complete current-scope mathematical placement, with source-convention and historical qualifiers retained. The source literal B_X must be identified before replacing it by current P_X.')
route('mixed_lefschetz', 'Mixed ample degree-one Lefschetz', [
    covered('Products of n-1 ample classes give rational H^1 hard Lefschetz, induced by the actual Picard--Albanese isogeny and with an ell-independent rational normalized divisorial inverse.', MIX, PA),
    covered('The chosen complete-intersection curve does not affect the resulting rational inverse; rational ample classes are included.', MIX),
], scope='Algebraically closed field, arbitrary characteristic, and ell different from the characteristic, as stated in the current section.')
route('mixed_polarization', 'The separate unscaled polarization clause', [
    covered('The printed proof supplies the scaled ample identity -M u_h=lambda_(j^*Theta_C), and hence the isogeny.', 'eq:ch04-picalb-mixed-polarization', MIX),
], [residual('unscaled-polarization', 'mathematical_clause', 'The unscaled -u_eta is an actual polarization in the declared convention.', 'A positive integer multiple being represented by an ample line bundle is not the printed unscaled assertion. Root and a separate worker are investigating this gate; this proposal contains no proof or solution.')])
route('jacobian_realization', 'The source-specific psi_A / phi_Z realization identity', [
    covered('The current chapter proves the general dual Tate-module identity and the sign f_C^*=-lambda_Theta^{-1}.', 'prop:ch04-picalb-tate-identity', 'eq:ch04-picalb-tate-identity', 'eq:ch04-picalb-theta-sign', 'eq:ch04-picalb-curve-diagonal'),
], [residual('jacobian-normalization-dictionary', 'normalization_comparison', 'psi_A Z_*=(phi_Z^vee)^* for a curve on A^vee x A with the source Poincare/positive-Abel definitions.', 'The new general theorem is related, but the exact specialization, factor order, transpose and normalization dictionary have not been printed as this formula. Source statements/definitions were sent to root separately; no equality is inferred merely from similar names.')])
route('tate', 'Integral isogeny Tate lattices', [
    covered('Galois-equivariant exact cokernel sequence and index ell^v_ell(deg u), hence the exact prime-to-ell criterion.', TATE, 'eq:ch04-integral-tate-exact'),
    covered('The sum of elementary-divisor valuations is the degree valuation; their maximum is the exponent valuation.', 'cor:ch04-tate-index-versus-exponent'),
], scope='Arbitrary field, ell different from characteristic. A cohomological target containing torsion must first be treated as in the Picard--Albanese theorem.')
route('denominator_examples', 'Multiplication, products, and genuine Frobenius examples', [
    covered('[a] has denominator a and degree a^(2g); ([a],[b]) has denominator lcm(a,b).', 'ex:ch04-denominator-distinction'),
    covered('Elliptic relative Frobenius has exact denominator p and trivial geometric-point kernel; ordinary kernel is geometrically mu_p.', 'lem:ch04-elliptic-frobenius-denominator'),
    covered('The explicit E/F5:y^2=x^3+3x has split kernel mu_5 over F5; an ordinary nonsplit example distinguishes geometric and original-field claims.', 'ex:ch04-ordinary-frobenius-original-field'),
], scope='The universal claim ker(F)=mu_p over an arbitrary original field is not asserted. The canonical pointwise-trivial-kernel statement is covered; the IIB-C14 wording is interpreted over its algebraically closed geometric section or the explicit split example.')
route('trace', 'Signed affine remainder on the actual Gysin kernel', [
    covered('The dual-coefficient restriction hypotheses, D-1 to D+1 Gysin map, twist (-1), geometric Frobenius and signed trace identity.', TRACE, 'eq:ch04-actual-gysin-kernel', 'eq:ch04-signed-trace-remainder'),
    covered('Nonzero actual kernel for the affine conic and the possibly empty hypersurface boundary; no semisimplicity assumption.', 'ex:ch04-affine-nonzero-kernel', 'rem:ch04-empty-affine-hypersurface'),
])
route('trace_context', 'The separate weights crosslink', [], [residual('weights-crosslink', 'documentary_source', 'Root-owned 2611.00789v3 section 5 weights crosslink.', 'The exact affine trace statement is printed, but no new source verification of the weights paper is made here.')])
route('order', 'The ordinary-power weighted order', [
    covered('Indices n=1:1, n=2:32, n=3:483729408=2^13*3^10; replacement by unit lowering gives the full integral product for every n.', 'ch04-classical-order-indices', S3),
    covered('The all-n corner calculation W_n V_n and the exact two-inclusion corner lattice.', 'ch04-classical-order-general-index', 'ch04-classical-order-corner-lattice', 'ch04-classical-order-corner-index'),
    covered('Distinct constructive fiber-product method for n=2 and n=3, with quotient maps, reverse inclusion and indices.', 'ch04-classical-order-constructive-fiber-product-identification'),
    covered('Adverse weighted-versus-normalized control.', 'ch04-classical-order-adverse-control'),
], scope='Only the inherited small-index and normalized assertions are bound to SL-09. The all-n formula has no priority claim. The fiber-product presentation is source-informed and preserves its inherited ownership. Root added retained library 245.17; this program does not change library records.')
route('general_corners', 'General orthogonal-idempotent corner grading', [], [residual('general-corner-grading', 'mathematical_clause', 'A general unital ring with complete orthogonal projectors has the stated corner Z-grading, with additive degrees and the compatible converse.', 'The current string theorem verifies its explicit product algebra, not the general ring statement.')])
route('intrinsic_projectors', 'Intrinsic central projectors from annihilators', [], [residual('intrinsic-annihilators', 'mathematical_clause', 'Recover central extreme-degree idempotents from joint kernels/spanning images and two-sided homogeneous inverse data.', 'Current universal action prescribes the projectors and therefore does not prove their intrinsic reconstruction.')])
route('cutoff_projectors', 'Both cutoffs in the general subring reconstruction', [], [residual('two-cutoff-degree-projectors', 'mathematical_clause', 'Projectors lie in the graded sub/overring containing the homogeneous inverse data; pi_k=u_k T_k L^(n-k) T_k with both supports.', 'The actual source two-cutoff formula and containment theorem are not printed in the new given-projector universal action.')])
route('primitive_projectors', 'Primitive/string projectors from arbitrary inverse data', [covered('Canonical primitive kernels, projections in the ambient module, and matrix units once the degree decomposition is given.', DEC, ACT, 'eq:ch04-integral-matrix-unit')], [residual('inverse-data-primitive-projectors', 'mathematical_clause', 'The degree-cutoff inverse formula reconstructs primitive/string projectors and Lambda inside the specified correspondence subalgebra.', 'Ambient split decomposition is not the full subalgebra reconstruction claim.')])
route('algebraicity_equivalence', 'Equivalences of algebraic inverse data', [covered('A subalgebra contains the universal action iff it contains normalized lowering and the prescribed degree projectors.', FUN)], [residual('algebraicity-inverse-equivalence', 'mathematical_clause', 'The full equivalence among algebraic complementary inverse Lefschetz maps, algebraic lowering, and algebraic degree projectors.', 'The direction reconstructing the projectors from inverse data requires the distinct inductive algebra statement.')])
route('support_correction', 'The exact inverse-composite support correction', [covered('The primitive-decomposition proof uses the correct inverse maps on their actual source and target degrees.', DEC, ACT)], [residual('support-counterexample', 'mathematical_clause', '(w_i L^(n-i)-1)pi_i=0 uses the bottom support; replacing it by pi_(2n-i) fails on a length-two string.', 'Correct supports are used in production, but this exact adverse statement and its source correction are not printed.')])
route('dual_opposite', 'Duality and the opposite graded algebra', [], [residual('dual-opposite-algebra', 'mathematical_clause', 'Dualizing reverses degrees, exchanges raising/lowering conventions, and passes to the opposite algebra; transpose reverses products.', 'No exact general dual/opposite-algebra statement was located among the current mapped sections.')])
route('top_block', 'Extreme-corner test versus an arbitrary Lefschetz element', [covered('The explicit longest-block idempotent and matrix units detect the top string in the universal model.', S3, ACT)], [residual('general-top-block-test', 'mathematical_clause', 'The general intrinsic-ring equivalence of nonzero extreme corners, end projectors and L^n Lambda^n, together with its limitation for arbitrary elements.', 'The model calculation does not explicitly state the whole general corner test.')])
route('not_hl', 'A nonzero top power is insufficient', [], [residual('six-dimensional-counterexample', 'mathematical_clause', 'Q[x,y]/(x^4,y^2-xy,x^2y-x^3): x is Lefschetz, y^3=x^3 is nonzero, but y:H^2->H^4 has rank one.', 'This distinct six-dimensional counterexample has no printed destination in the inspected sections.')])
route('lefschetz_locus', 'Rational variation on the Lefschetz locus', [], [residual('rational-lefschetz-locus', 'mathematical_clause', 'Zariski-open Lefschetz locus; rational dependence on L with complementary determinant denominators; Lambda(cL)=c^{-1}Lambda(L).', 'The new formulas are compatible with this assertion but do not print the complete parameter-space claim.')])
route('rational_envelope', 'The rational weighted envelope and the Casimir method', [
    covered('Weighted sl2 coefficients and commutators, and unit-generated integral matrix algebra.', NORM, S3),
    covered('The order with degree projectors has finite index in the full matrix product; the n=2 weighted integral order is proper.', 'ch04-classical-order-indices', 'ex:ch04-weighted-lowering-integral'),
], [residual('rational-envelope-without-projectors', 'unprinted_bridge', 'Q[L,F,H]=Q[L,Lambda] is the full product when no degree projectors are separately supplied.', 'The weighted order theorem includes projectors; an explicit rational interpolation bridge is needed for this exact source assertion.')])
route('casimir_method', 'The independently retained Casimir method', [], [residual('casimir-method', 'method_obligation', 'The source Casimir and weight-projector construction of all matrix blocks.', 'The all-n corner proof is a different method and does not erase this explicitly retained method in U0497/IDX-03408. The separate U0675 statement does not assert this method.')])
route('tensor_action', 'Tate tensor automorphisms and the prescribed raising operator', [], [residual('tensor-versus-raising', 'mathematical_clause', 'Tensor automorphisms fix the unit inclusion on h(P1); the prescribed Lefschetz raising matrix does not; the Cartan/weight shift and Tate-character conjugation.', 'These motivic tensor-group assertions are not statements about the integral string order and have no mapped proof here.')])
route('graded_motivic', 'Ordinary versus graded motivic correspondences and weight shifts', [], [residual('graded-motivic-tensor-clauses', 'mathematical_clause', 'All three retained clauses: End(h(P1))=Q+Q versus graded matrix correspondences; variety-dependent weight/Cartan scalar shift; Tate-character scaling and commutation of its kernel.', 'No general motivic tensor assertion follows from the universal matrix-ring calculation.')])
route('relative_chow', 'Relative Chow motives and the Beauville exponent', [], [residual('relative-chow-shift', 'mathematical_clause', 'Kunnemann relative rational Chow-motive Lefschetz over a smooth quasi-projective base and the exponent g-2p+s; no unshifted whole-Chow or integral conclusion.', 'This external bridge and its negative scope are separate from the current integral string theorem.')])
route('dictionary', 'Manuscript A/B/C/D versus printed conjecture names', [covered('The unit/classical lowering distinction is now explicit.', NORM, RANK)], [residual('manuscript-conjecture-dictionary', 'documentary_source', 'Manuscript A/B/C/D maps to printed A/D/B/C in the supplied cote convention.', 'Published names and the new mathematical lemma do not verify missing draft definitions or handwriting. Retain the distinct statement that the package lacks complete draft B/D definitions.')])
route('unspecified_map', 'An independently specified universal map in an earlier note', [covered('The mathematical need for specified projectors and the failure of ungraded uniqueness.', ACT, 'ex:ch04-prescribed-degree-projectors', CONJ)], [residual('earlier-chosen-map', 'documentary_source', 'The earlier note compares with a chosen universal map, but the cited cote11 segment supplies no such chosen map.', 'A newly printed universal construction cannot fill in an absent historical choice.')])
route('historical_invocation', 'Historical invocation of grading hypotheses', [covered('The universal action requires the prescribed degree projectors.', ACT, 'ex:ch04-prescribed-degree-projectors')], [residual('earlier-invocation', 'documentary_source', 'The earlier run invokes cote16 grading/projector hypotheses.', 'The historical invocation is not rechecked by the new theorem.')])
route('sl04_documentary', 'SL-04 documentary remainder', [], [residual('SL04-H8-cote', 'documentary_source', 'H8 attribution; cote16 scans014/016 incompatibility; normalization/coefficient-ring/revision-layer diagnosis; original SL-08 forward link.', 'The math is fully placed at the new normalization bridge. Exact H8/cote attribution and revision history remain separate, as root directed.')])
route('sl08_documentary', 'SL-08 source corrections and incomplete exterior tail', [], [residual('SL08-scan-attribution', 'documentary_source', 'Attribution of the wrong index bound to scan015 and the rank-five comparison to scan017.', 'Correct range and rank are printed, but this placement does not reverify the scan attribution.'), residual('SL08-incomplete-tail', 'unavailable_tail', 'The original master witness ends after “after inverting”.', 'Do not supply the missing denominator or infer the continuation from another result.')])
route('hua_scope', 'The whole Hua finding has additional scope', [], [residual('Hua-characteristic-zero', 'mathematical_clause', 'The rank-one conclusion needs characteristic zero; torsion-free over a positive-characteristic domain does not recover equality of integer weights.', 'This extra clause is not the new universal action or normalization bridge.'), residual('Hua-documentary', 'documentary_source', 'Physical transcription endpoints, project wording, cited paper comparison, and pseudo-inverse uniqueness attribution.', 'No whole finding or unseen paper passage is admitted from the mathematical overlap.')])
route('heading', 'A heading is not a recovered theorem', [], [residual('C4-heading-only', 'heading_only', 'IDX-05798 / E:RESEARCH_SA06:C.4 has only a heading isolated as U0668.', 'The new C.4b theorem cannot promote an unrecovered enclosing C.4 statement.')])
route('idea_c14', 'IIB-C14 context', [covered('The mixed ample construction, actual cycle isogeny, and its rational cohomological inverse in the current geometric setting.', MIX, PA, 'prop:ch04-picalb-tate-identity')], [residual('IIB-C14-both-realizations', 'source_scope', 'The idea phrase “both rational realization inverses” may refer to both separate source maps phi_X and psi_X.', 'The current theorem prints the cycle inverse and transposed-divisor inverse; the source phrase is not silently equated with an unspecified pair of separate maps. This dictionary remains for exact source comparison.'), residual('IIB-C14-cote', 'documentary_source', 'The cote14:063–070 attribution and historical example wording.', 'Retain the source metadata; no new scan check is made.')])
route('idea_c24', 'Order-two algebra and independent HL/PD conditions', [], [residual('order-two-algebra-HL-PD', 'mathematical_clause', 'Full order-two associative algebra, alternating-four-form associativity condition, and independent phi/Q degeneracy distinguishing hard Lefschetz from Poincare duality.', 'These idea clauses and their adverse examples are not printed in the current S3-related sections.'), residual('orbit-growth', 'unproved_context', 'The unproved orbit-growth note.', 'It remains unproved context, not a theorem.')])
route('idea_c25', 'Restriction/Gysin endpoints and critical powers', [covered('Specific normalized endpoint identities and left/right inverse arguments for incidence Picard restriction.', 'eq:ch04-incidence-unit-lowering-identities', 'eq:ch04-incidence-left-inverse', 'thm:ch04-incidence-hyperplane-restriction', qualification='Conditional on the exact algebraic normalized-lowering hypothesis B(X,h) stated there.')], [residual('restriction-gysin-full-formulas', 'mathematical_clause', 'The full restriction-shortens/Gysin-raises primitive-string formulas including vanished endpoints.', 'The incidence proof uses particular endpoint identities, not the complete source formula package.'), residual('critical-powers-and-adverse-examples', 'mathematical_clause', '(1,1)-curve in P1xP1 factor1/2 control; line-in-P2 false-lift control; critical L on XxY and L^2 on X^2.', 'These exact adverse examples and product/square formulas have no printed destination in the inspected files.'), residual('Kleiman-typo-attribution', 'documentary_source', 'The claimed printed Kleiman mixed-product typo.', 'No fresh exact published-source comparison is made.')])
route('idea_c27', 'Global projector induction and the fourfold critical statement', [], [residual('global-projector-induction', 'mathematical_clause', 'Global projector induction with both support cutoffs, and its algebraicity consequences.', 'Not replaced by the arbitrary-ring action with prescribed degree projectors.'), residual('fourfold-critical-corollary', 'mathematical_clause', 'The exact recovered fourfold statement using D=(L^2)^{-1} and the weighted map L j_*.', 'The incidence and codimension-two trace theorems are different statements and do not close this occurrence.')])

CANONICAL = {
    'B-PA:divisor-hom': ['divisor_hom'],
    'B-PA:mixed-polarization': ['mixed_polarization'],
    'B-PA:mixed-lefschetz': ['mixed_lefschetz'],
    'E:RESEARCH_SA06:C.4b': ['c4b'],
    'B-PA:denominator-examples': ['denominator_examples'],
    'B-PA:integral-tate-isogeny': ['tate'],
    'B-PA:jacobian-realization': ['jacobian_realization'],
    'B-LA:strings': ['strings'],
    'B-LA:central-annihilators': ['intrinsic_projectors'],
    'B-LA:degree-projectors': ['cutoff_projectors'],
    'B-LA:primitive-projectors': ['primitive_projectors'],
    'B-LA:universal-ring': ['unit_ring'],
    'B-LA:integral-exterior': ['exterior'],
    'B-LA:ungraded-nonuniqueness': ['conjugation'],
    'WB-0001.009': ['trace'],
}
IDEAS = {
    'IIB-C14': ['mixed_lefschetz', 'denominator', 'divisor_hom', 'denominator_examples', 'idea_c14'],
    'IIB-C23': ['general_corners', 'cutoff_projectors', 'primitive_projectors', 'unit_ring', 'normalization', 'exterior', 'conjugation'],
    'IIB-C24': ['not_hl', 'idea_c24'],
    'IIB-C25': ['idea_c25'],
    'IIB-C27': ['idea_c27'],
    'B-LA:actual-kernel': ['trace', 'trace_context'],
}
UNITS = {
    'U0115':['tensor_action'], 'U0116':['normalization'], 'U0142':['mixed_lefschetz'],
    'U0149':['general_corners'], 'U0150':['intrinsic_projectors'], 'U0151':['cutoff_projectors'],
    'U0152':['strings'], 'U0153':['algebraicity_equivalence'], 'U0154':['endpoints'],
    'U0155':['exterior'], 'U0156':['normalization'], 'U0157':['unit_ring'],
    'U0158':['action'], 'U0159':['support_correction'], 'U0160':['conjugation'],
    'U0161':['dual_opposite'], 'U0162':['top_block'], 'U0163':['not_hl'],
    'U0164':['lefschetz_locus'], 'U0482':['historical_invocation'], 'U0484':['graded_motivic'],
    'U0497':['rational_envelope','casimir_method','normalization'], 'U0668':['heading'],
    'U0675':['rational_envelope'], 'U0829':['unit_ring'], 'U0830':['trace'],
    'U1146':['dictionary'], 'U1148':['normalization'], 'U1149':['unspecified_map'], 'U1151':['normalization'],
}
DIRECT = {
    'IDX-00530':['denominator','divisor_hom'], 'IDX-00531':['denominator'],
    'IDX-00532':['tate','denominator'], 'IDX-05372':['normalization','sl04_documentary'],
    'IDX-05376':['unit_ring','action','exterior','sl08_documentary'],
    'IDX-05391':['order'], 'IDX-05427':['unit_ring','action','exterior','normalization','hua_scope'],
    'IDX-05802':['c4b'], 'IDX-03370':['relative_chow'],
    'IDX-02640':['normalization'], 'IDX-02665':['unspecified_map'],
    'IDX-02986':['dictionary'], 'IDX-02988':['normalization'],
}


def proposal(keys, witness_limit='', extra=()):
    keys = list(dict.fromkeys(keys))
    covered_items = [x for k in keys for x in ROUTES[k]['covered_clauses']]
    rem = [x for k in keys for x in ROUTES[k]['residual_clauses']] + list(extra)
    if witness_limit:
        rem.append(residual('enclosing-witness-limit', 'unavailable_tail', witness_limit, 'Only the isolated retained statement is compared. No absent enclosing source tail is supplied.'))
    return {
        'route_ids': keys,
        'destinations': list(dict.fromkeys(z for x in covered_items for z in x['destinations'])),
        'covered_clauses': covered_items,
        'residual_clauses': rem,
        'mathematical_coverage': ('no_full_printed_mathematical_destination' if not covered_items else 'partial_or_context_limited' if rem else 'isolated_statement_covered'),
        'master_mutation_authorized': False,
        'new_proof_admission': False,
        'source_version_and_checks_preserved': True,
    }


def main():
    if OUT.exists():
        raise SystemExit('Refusing to overwrite an existing proposal version.')
    start = now()
    input_hashes = {p.name: {'sha256': sha(p.read_bytes()), 'bytes': p.stat().st_size} for p in OLD.iterdir() if p.is_file()}
    masters = read('CURRENT_MASTER_BINDINGS.json')
    units = read('UNIT_OCCURRENCE_BINDINGS.json')
    canonical = read('CANONICAL_OCCURRENCE_BINDINGS.json')
    formal = read('FORMAL_VERSION_BINDINGS.json')
    ideas = read('IDEA_CONTEXT_BINDINGS.json')
    joins = read('SOURCE001_JOINS.json')
    incoming = read('INCOMING_TRANSFERS.json')
    old_checks = read('INHERITED_CHECK_EVENTS.json')
    inv_bytes = (ROOT / 'INVENTORY.tsv').read_bytes()
    events_bytes = (ROOT / 'CHECK_EVENTS.tsv').read_bytes()
    inv = list(csv.DictReader(io.StringIO(inv_bytes.decode()), delimiter='\t'))
    ev = list(csv.DictReader(io.StringIO(events_bytes.decode()), delimiter='\t'))
    inv_by_id = {x['row_id']: x for x in inv}
    ev_by_id = {x['event_id']: x for x in ev}
    for x in masters:
        assert inv_by_id[x['master_row']['row_id']] == x['master_row']
    for x in old_checks:
        assert ev_by_id[x['event']['event_id']] == x['event']
    exact_keys = {v for x in masters for v in [x['master_row']['row_id'], x['master_row']['source_id']]}
    old_event_ids = {x['event']['event_id'] for x in old_checks}
    current_checks = [x for x in ev if x['event_id'] in old_event_ids or x['statement_id'] in exact_keys or set(re.split(r'\s*;\s*', x.get('source_ids', ''))) & exact_keys]
    assert len(current_checks) == 41
    all_rows = []

    def flat(layer, occurrence_id, source_id, statement_hash, q, original_ref):
        all_rows.append({'layer': layer, 'occurrence_id': occurrence_id, 'source_id': source_id,
                         'statement_sha256': statement_hash, 'original_record': original_ref,
                         'proposal': q})

    unit_proposals=[]
    for x in units:
        y=copy.deepcopy(x); uid=x['unit']['unit_id']
        q=proposal(UNITS[uid], x['occurrence'].get('witness_limit',''))
        y['placement_proposal']=q; unit_proposals.append(y)
        flat('unit', x['occurrence']['occurrence_id'], x['occurrence']['source_id'], x['unit']['statement_sha256'], q, {'unit_id':uid})

    master_proposals=[]
    for x in masters:
        row=x['master_row']; rid=row['row_id']; sid=row['source_id']
        if rid in DIRECT: keys=DIRECT[rid]
        elif sid.startswith('SOURCE001:'): keys=CANONICAL[sid[len('SOURCE001:'):]]
        elif row['kind']=='idea': keys=IDEAS[next(k for k in IDEAS if sid.endswith(':'+k))]
        else: keys=[k for c in x['clause_bindings'] for k in UNITS[c['unit_id']]]
        assert keys, rid
        extras=[]
        if rid=='IDX-00531':
            extras.append(residual('historical-order-assertion', 'historical_refutation', 'The historical strongest “best denominator is the kernel order” reading.', 'Retain it as the corrected/refuted historical assertion, never as the new theorem.'))
        q=proposal(keys, x.get('enclosing_tail_limit',''), extras)
        y=copy.deepcopy(x); y['placement_proposal']=q; master_proposals.append(y)
        flat('master', rid, sid, x['statement_sha256'], q, {'row_id':rid})

    canonical_proposals=[]
    for x in canonical:
        can=x['canonical']; q=proposal(CANONICAL[can['source_id']])
        for occ in x['occurrences']:
            y={'canonical':copy.deepcopy(can), 'original_occurrence':copy.deepcopy(occ), 'prior_decision':copy.deepcopy(x['decision']), 'placement_proposal':copy.deepcopy(q)}
            canonical_proposals.append(y)
            flat('canonical', occ['occurrence_id'], can['source_id'], occ['statement_sha256'], q, {'group_id':can['group_id']})

    formal_proposals=[]
    for fam in formal['main_families']:
        keys=['unit_ring','strings','action'] if fam['source_label']=='prop-bl-universal' else ['trace']
        for occ in fam['occurrences']:
            q=proposal(keys); y={'source_label':fam['source_label'], 'original_occurrence':copy.deepcopy(occ), 'prior_decision':copy.deepcopy(fam['decision']), 'placement_proposal':q}; formal_proposals.append(y)
            flat('formal', occ['statement_occurrence_id'], fam['source_label'], occ['statement_sha256'], q, {'source_file':occ['source_file'],'line_start':occ['line_start']})
    for i,occ in enumerate(formal['denominator_versions']):
        q=proposal(['denominator']); y={'source_label':'prop:bpa-exponent','original_occurrence':copy.deepcopy(occ),'placement_proposal':q}; formal_proposals.append(y)
        flat('formal',f'DENOMINATOR-FORMAL-{i+1}', 'prop:bpa-exponent', occ['statement_sha256'],q,{'source_file':occ['source_file'],'line_start':occ['line_start']})

    idea_proposals=[]
    for x in ideas:
        sid=x['source_row']['id']; q=proposal(IDEAS[sid]); y=copy.deepcopy(x); y['placement_proposal']=q; idea_proposals.append(y)
        flat('idea_metadata',x['metadata']['occurrence_id'],sid,x['source_row_canonical_json_sha256'],q,{'source_file':x['metadata']['source_file']})

    join_proposals=[]
    for i,x in enumerate(joins):
        sid=x['source_id']; keys=IDEAS[sid] if sid in IDEAS else CANONICAL[sid];q=proposal(keys)
        y=copy.deepcopy(x); y['placement_proposal']=q;join_proposals.append(y)
        oid=f"SOURCE001-JOIN:{x['source_file']}:{x['source_line']}:{sid}"
        flat('source001_join',oid,sid,x['statement_sha256'],q,{'join_index':i,'source_record_sha256':x['source_record_sha256']})

    incoming_proposals=copy.deepcopy(incoming)
    incoming_proposals['placement_proposals']=[]
    master_q={x['master_row']['row_id']:x['placement_proposal'] for x in master_proposals}
    for occ in incoming['selected_occurrences']:
        rid=occ.get('row_id') or occ.get('inventory_rows')
        assert rid in master_q, (occ['occurrence_id'],rid)
        # Incoming statements have their own complete witness; do not inherit an absent master tail.
        q=proposal(master_q[rid]['route_ids'], occ.get('witness_limit',''))
        incoming_proposals['placement_proposals'].append({'occurrence_id':occ['occurrence_id'],'exact_master_row':rid,'placement_proposal':q})
        flat('incoming_transfer',occ['occurrence_id'],occ.get('eid') or occ.get('source_id'),occ['source_statement_sha256'],q,{'row_id':rid})

    assert len(masters)==53 and len(units)==31 and len({x['unit']['unit_id'] for x in units})==30
    assert len(canonical)==15 and len(canonical_proposals)==69
    assert len(formal_proposals)==17 and len(ideas)==21 and len(joins)==53
    assert len(incoming['selected_occurrences'])==9 and len(incoming['selected_adjudications'])==9
    assert len(incoming['all_intake_occurrences_preserved'])==86 and len(incoming['all_prior_adjudications_preserved'])==86
    assert len(old_checks)==41 and len(all_rows)==253
    assert len({(x['layer'],x['occurrence_id']) for x in all_rows})==253

    prod_names=['04_integral_operators.tex','04_integral_universal_action.tex','04_contraction_normalization.tex','04_classical_order.tex','04_isogeny_denominators.tex','04_integral_tate_isogeny.tex','04_picard_albanese_integral.tex','04_affine_trace.tex','04_incidence_picard.tex','04_codimension_two_trace.tex']
    labels={}; prod={}; production_statements=[]
    for fn in prod_names:
        p=ROOT/'chapters'/fn; b=p.read_bytes();s=b.decode(); rel=str(p.relative_to(ROOT));prod[rel]={'sha256':sha(b),'bytes':len(b)}
        for m in re.finditer(r'\\label\{([^}]+)\}',s):
            assert m.group(1) not in labels, m.group(1)
            labels[m.group(1)]={'file':rel,'line':s[:m.start()].count('\n')+1,'file_sha256':sha(b)}
        for m in re.finditer(r'\\begin\{(theorem|proposition|lemma|corollary|remark|example|counterexample)\}[\s\S]*?\\end\{\1\}',s):
            production_statements.append({'file':rel,'environment':m.group(1),'labels':re.findall(r'\\label\{([^}]+)\}',m.group()),'line_start':s[:m.start()].count('\n')+1,'text':m.group(),'sha256':sha(m.group().encode())})
    used=sorted({z for x in all_rows for z in x['proposal']['destinations']})
    assert all(x in labels for x in used), [x for x in used if x not in labels]
    supplement=ROOT/'records/derivations/CH04_S7_SUPPLEMENTAL_OCCURRENCES12_2026-12-06.json'
    s7=json.loads(supplement.read_text()); omitted=[x['row_id'] for x in s7['rows']]
    assert omitted==['IDX-07420','IDX-07422','IDX-07423'] and all(x in inv_by_id for x in omitted)

    OUT.mkdir(parents=True)
    writes={}
    def put(name,obj):
        b=(obj if isinstance(obj,str) else js(obj)).encode();p=OUT/name
        with p.open('xb') as f:f.write(b)
        assert p.read_bytes()==b
        writes[name]={'sha256':sha(b),'bytes':len(b),'write_completed_utc':now()}

    put('CLAUSE_ROUTES.json',ROUTES)
    put('MASTER_PROPOSAL.json',master_proposals)
    put('UNIT_OCCURRENCE_PROPOSAL.json',unit_proposals)
    put('CANONICAL_OCCURRENCE_PROPOSAL.json',canonical_proposals)
    put('FORMAL_VERSION_PROPOSAL.json',formal_proposals)
    put('IDEA_OCCURRENCE_PROPOSAL.json',idea_proposals)
    put('SOURCE001_JOIN_PROPOSAL.json',join_proposals)
    put('INCOMING_PROPOSAL.json',incoming_proposals)
    put('PRESERVED_CHECK_EVENTS.json',{'original_41_bindings_unchanged':old_checks,'current_exact_matches':current_checks,'new_check_event_created':False,'matching_rule':'Exact event_id, exact statement_id, or semicolon-delimited exact source_id; no prefix match of C.4 with C.4d/C.4l/etc.'})
    # Preserve the remaining documentary ledgers byte-for-byte, without promoting old statuses.
    for fn in ['LIBRARY_LINK_OBLIGATIONS.json','SOURCE_CREDIT.json','METHOD_AND_CONTEXT_OBLIGATIONS.json','COVERAGE_CONTROLS.json','FULL_DIRECT_ALIAS_AND_EQUALITY_PASS.json']:
        put('PRESERVED_'+fn,(OLD/fn).read_text())
        assert sha((OUT/('PRESERVED_'+fn)).read_bytes())==input_hashes[fn]['sha256']
    put('PRODUCTION_LABELS.json',{'all_current_labels':labels,'used_labels':used,'production_files':prod,'statement_environments':production_statements})
    put('OCCURRENCE_ROWS.json',all_rows)

    def table(rows):
        out=io.StringIO();w=csv.writer(out,delimiter='\t',lineterminator='\n');w.writerow(['layer','occurrence_id','source_id','statement_sha256','coverage','route_ids','destinations','unresolved_ids','unresolved_clauses'])
        for x in rows:
            q=x['proposal'];w.writerow([x['layer'],x['occurrence_id'],x['source_id'],x['statement_sha256'],q['mathematical_coverage'],';'.join(q['route_ids']),';'.join(q['destinations']),';'.join(y['residual_id'] for y in q['residual_clauses']),json.dumps(q['residual_clauses'],ensure_ascii=False)])
        return out.getvalue()
    unresolved=[x for x in all_rows if x['proposal']['residual_clauses']]
    put('PLACEMENT_ROWS.tsv',table(all_rows))
    put('RESIDUAL_OCCURRENCES.tsv',table(unresolved))
    index=['# Every retained occurrence and its proposed destination','', 'These are occurrence layers, not a count of distinct theorems. Each original version and witness remains separate.','']
    for layer in ['master','unit','canonical','formal','idea_metadata','source001_join','incoming_transfer']:
        index += [f'## {layer}','']
        for x in [a for a in all_rows if a['layer']==layer]:
            q=x['proposal'];index += [f"### {x['occurrence_id']}",'',f"Source: `{x['source_id']}`. Statement hash: `{x['statement_sha256']}`.",'', 'Destinations: '+(', '.join('`'+z+'`' for z in q['destinations']) or 'none')+'.','']
            for y in q['residual_clauses']:index += [f"- **{y['residual_id']}** ({y['kind']}): {y['clause']} {y['reason']}"]
            if not q['residual_clauses']:index += ['No residual for the isolated mathematical statement in the specified current scope.']
            index+=['']
    put('ALL_OCCURRENCES.md','\n'.join(index))
    summary={'created_utc':now(),'identity':IDENTITY,'purpose':'Placement proposal only; no new proof admission or shared mutation.','supersedes':'CH04_S345_OCCURRENCE_PLACEMENT_SECOND_V1_2026-12-06, preserved unchanged; three occurrence-scope refinements described in handoff.',
             'counts':{'current_inventory':len(inv),'current_check_events':len(ev),'selected_master':53,'unit_occurrences':31,'unique_units':30,'canonical_groups':15,'canonical_occurrences':69,'formal_versions':17,'idea_metadata':21,'source001_joins':53,'selected_incoming':9,'all_incoming_preserved':86,'all_prior_incoming_adjudications_preserved':86,'original_checks_preserved':41,'occurrence_layer_rows':253,'rows_with_residual':len(unresolved)},
             'coverage_counts':dict(Counter(x['proposal']['mathematical_coverage'] for x in all_rows)),
             'master_coverage_counts':dict(Counter(x['placement_proposal']['mathematical_coverage'] for x in master_proposals)),
             'SL04':'Integrated, not pending; root message 07:16:46 UTC, chapters/04_contraction_normalization.tex.',
             'unselected_incoming_scope':'The 77 unselected incoming occurrences and every prior adjudication are preserved unchanged, without a new S3/S4/S5 placement.',
             'S7_control_rows':omitted,'S7_new_placement':False,
             'new_primary_searches':0,'builds':0,'mathematical_computations':0}
    put('SUMMARY.json',summary)
    put('INPUT_SNAPSHOT.json',{'started_utc':start,'original_concordance_files':input_hashes,'INVENTORY.tsv':{'sha256':sha(inv_bytes),'bytes':len(inv_bytes)},'CHECK_EVENTS.tsv':{'sha256':sha(events_bytes),'bytes':len(events_bytes)},'production':prod,'source_statement_dictionary_file':{'path':'source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_picard_albanese.tex','sha256':sha((WORK/'source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_picard_albanese.tex').read_bytes())},'code':{'path':str(pathlib.Path(__file__).relative_to(ROOT)),'sha256':sha(pathlib.Path(__file__).read_bytes())}})
    put('METHODS_AND_CONTROLS.json',{
        'retained_methods':[
            {'method':'Bottom-threshold matrix units','labels':['eq:ch04-integral-matrix-unit'],'status':'Printed and retained independently.'},
            {'method':'Endpoint formula','labels':['eq:ch04-top-bottom-projection'],'status':'Printed and retained, including zero-length case.'},
            {'method':'Remove the longest string','labels':[S3],'proof_title':'A proof by removing the longest string','status':'Printed as a distinct complete method.'},
            {'method':'Arbitrary-ring primitive decomposition and action','labels':[DEC,ACT,FUN],'status':'Now integrated; given-projector hypothesis remains explicit.'},
            {'method':'Weighted corner lattice','labels':['ch04-classical-order-corner-lattice','ch04-classical-order-general-index'],'status':'Now integrated; all-n formula carries no priority claim.'},
            {'method':'Constructive n=2,3 fiber products','labels':['ch04-classical-order-constructive-fiber-product-identification'],'status':'Now integrated; inherited source-informed method, not a second blind reproof.'},
            {'method':'Full finite-kernel descent','labels':[DEN],'status':'Retained over arbitrary fields with scheme exponent/order/points distinguished.'},
            {'method':'Actual-kernel affine trace cancellation','labels':[TRACE],'status':'Dual coefficients, degree, twist, geometric Frobenius and no semisimplicity all preserved.'},
        ],
        'now_integrated_earlier_candidates':[DEC,ACT,FUN,TATE,'lem:ch04-elliptic-frobenius-denominator','ex:ch04-ordinary-frobenius-original-field',NORM],
        'codimension_two':{'label':'prop:ch04-codim-two-original-field-trace','status':'Integrated, exact original-field trace statement; not a substitute for IIB-C27 fourfold critical inverse-Lefschetz or for any S3/S4/S5 occurrence with different hypotheses.'},
        'controls':{'all_253_occurrence_layer_rows_present':True,'all_original_master_rows_equal_current':True,'all_41_original_events_equal_current':True,'all_16_main_formal_copies_retained':True,'standalone_denominator_retained':True,'all_used_labels_present':True,'source_hash_changes_not_treated_as_equal':True,'C4_prefix_false_joins_excluded':True,'S7_three_omission_controls_present_in_inventory':True,'no_new_mathematical_controls_or_build':True},
        'root_owned_library_work':'245.17 added at the order theorem per root message; all old library obligations are preserved. No number is borrowed and LIBRARY_LINKS.tsv is not changed.',
    })
    put('EXPOSURE.md',f'''# Exposure and authority receipt

Identity: {IDENTITY}.

This is a post-source occurrence-placement comparison. It is not a blind reproof. The complete original concordance handoff and its statement/occurrence records were read, along with current production. Existing order and SL-04 independent freezes remain unchanged and retain their original exposure histories. The agent's older S2 and surface work is not reopened here.

The current integral operators, arbitrary-ring action, denominators, affine trace, and contraction normalization files were read in full. Full formal statement environments and section hypotheses were read for the Picard--Albanese, Tate, order and codimension-two sections; the selected Picard--Albanese sign/factorization and mixed-polarization proof regions were also read. Current incidence statement environments, the normalized-lowering assumptions and the hyperplane-restriction proof were read to avoid claiming that its endpoint formulas cover every IIB-C25 clause. This placement does not claim a fresh full proof audit of every newly integrated chapter.

The original canonical/unit/formal statement layers, all 53 selected master bindings, all 21 idea metadata occurrences, all 53 SOURCE001 joins and all 9 selected incoming occurrences were compared. The 86 incoming raw records and 86 earlier adjudications are preserved as supplied; no claim of a new mathematical review of their 77 out-of-scope occurrences is made. Original checks are copied unchanged. Exact semicolon-delimited source identifiers, not substring matches, are used: C.4 is not C.4d or C.4l.

After the unscaled-polarization residual was reported, root requested STATEMENTS ONLY for a separate gate. The source file source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_picard_albanese.tex was then read in bounded extracts. The extraction read its opening conventions and first divisor statement; proposition 410–425; regions 350–410 and 724–793; the exact polarization-convention equation; lines containing psi/u_Z/that convention; and 201–216 plus 291–311. This exposed the curve-surjectivity lemma and its proof at 390–408, the top-odd/fundamental-group discussion, and the opening of the Jacobian-factorization proof through the definition of phi_Z and the realization identity. The line-filter output additionally exposed isolated later realization/inverse equations. This is truthfully retained as source-assisted placement exposure, not a new independent derivation. The unscaled-polarization proof body at 426 onward was not opened as a continuous proof. Root received only target statements, definitions and exact locators, not proof steps or a proposed solution. The canonical packet's short phrase “in the declared convention” was not treated as a complete definition.

No new literature/web search, source scan, numerical search, monograph build, bibliography mutation, master-table edit or shared TeX edit was performed. No mathematical assertion is admitted merely because a keyword or label matches. Root owns all application of this proposal and any subsequent proof integration. The physical creation times are in RECEIPT.json; no earlier memory time is represented as a physical freeze.
''')
    put('REVIEW_AND_HANDOFF.md',make_handoff(summary,master_proposals))
    assert (ROOT/'INVENTORY.tsv').read_bytes()==inv_bytes
    assert (ROOT/'CHECK_EVENTS.tsv').read_bytes()==events_bytes
    for fn,v in input_hashes.items():assert sha((OLD/fn).read_bytes())==v['sha256']
    receipt={'started_utc':start,'completed_utc':now(),'identity':IDENTITY,'files':writes,'original_packet_unchanged':True,'selected_master_rows_and_41_events_unchanged':True,'shared_files_written':[],'readback':{fn:sha((OUT/fn).read_bytes())==v['sha256'] for fn,v in writes.items()},'code_sha256':sha(pathlib.Path(__file__).read_bytes()),'scope':'Proposal only. No new proof admission, priority claim, source promotion, master edit or build.'}
    put('RECEIPT.json',receipt)
    print(js({'directory':str(OUT),'receipt_sha256':sha((OUT/'RECEIPT.json').read_bytes()),'handoff_sha256':sha((OUT/'REVIEW_AND_HANDOFF.md').read_bytes()),'summary':summary}))


def make_handoff(summary,masters):
    rows=[]
    for x in masters:
        q=x['placement_proposal'];r=x['master_row']
        rows.append('| '+r['row_id']+' | '+r['source_id'].replace('|','\\|')+' | '+', '.join('`'+z+'`' for z in q['destinations'])+' | '+('; '.join(z['residual_id'] for z in q['residual_clauses']) or 'none for isolated statement')+' |')
    return '''# S3/S4/S5 exact occurrence placement proposal, second worker, version 2

## Decision and scope

Version 2 preserves version 1 unchanged. It removes master-only tail restrictions from complete incoming witnesses, assigns the Casimir method only to the occurrence that actually states it, and removes unavailable C_cycles context from the separate IIB-C14 idea. These are occurrence-scope refinements; no mathematical proof or shared source changes were made.

The new production closes the previously missing arbitrary-ring string decomposition/action, the complete current-scope Picard--Albanese correspondence, integral Tate index, actual elliptic Frobenius example, weighted order and SL-04 normalization clauses. **SL-04 is integrated**, using the labels in `chapters/04_contraction_normalization.tex`; it is not left pending.

This packet proposes placements and records exact residuals. It does not change INVENTORY, CHECK_EVENTS, shared TeX, bibliography, wrappers or library tables, does not create proof-admission events, and does not build either monograph. Every old status/check/occurrence is preserved. The original concordance handoff remains unchanged; its old “outside” or “pending candidate” decisions are retained as history rather than silently rewritten.

## What is retained

There are **53 selected master rows, 31 unit occurrences (30 unique unit IDs), 15 canonical groups with 69 occurrences, 16 main formal copies plus one standalone denominator proposition, 21 idea metadata occurrences, 53 SOURCE001 joins, and 9 selected incoming transfers**. Their seven layers give 253 rows, not 253 distinct theorems. Both occurrences of U1146, all eight copies of each main formal proposition, all three C14 transfers, every baseline/revision/current source role, and all old hashes remain distinct.

All **41 original check events** match the current CHECK_EVENTS records exactly. All 53 selected master rows are byte-equivalent at the parsed-field level to the original packet. All 86 incoming records and all 86 prior adjudications remain in INCOMING_PROPOSAL.json; the 77 unselected records receive no new placement. The wider current inventory contains '''+str(summary['counts']['current_inventory'])+''' rows, while the old concordance census had 9735; the selected 53 rows are unchanged. Exact identifier matching prevents the heading C.4 from swallowing C.4d/C.4l and their unrelated events.

`PLACEMENT_ROWS.tsv` is the compact all-occurrence table. `RESIDUAL_OCCURRENCES.tsv` names every occurrence with an unresolved clause. `ALL_OCCURRENCES.md` expands every one of the 253 rows, with full occurrence IDs, source hashes, printed labels and individual residual descriptions. `CLAUSE_ROUTES.json` supplies the exact clause descriptions. Original record objects are retained in the layer-specific JSON files, with the new proposal in a separate field.

## Principal placements

| Source clause | Current exact destination | Scope retained |
|---|---|---|
| Unit-string full integral matrix product; correct index range and grading | thm:ch04-integral-lefschetz-algebra; eq:ch04-integral-matrix-unit; eq:ch04-top-bottom-projection | Unit lowering, one free ordinary-power string of each length. Bottom-threshold and longest-block removal are distinct methods. |
| Hard Lefschetz gives the decomposition; prescribed-projector graded action | lem:ch04-primitive-decomposition-over-rings; thm:ch04-integral-universal-action; cor:ch04-integral-action-functoriality | Arbitrary commutative base ring. Given projectors are not recovered from arbitrary inverse data merely by this theorem. |
| Ungraded conjugation/nonuniqueness | ex:ch04-ungraded-string-conjugation; ex:ch04-prescribed-degree-projectors | Separate adverse controls for the two different hypothesis failures. |
| SL-04 commutators, primitive coefficients, top factorial and actual exterior lattice | lem:ch04-contraction-normalization; rem:ch04-contraction-rank-four; all five eq:ch04-contraction-* labels | Integrated 07:16:46 UTC per root. H8/cote provenance remains documentary. D/D-sharp notation is translated coefficient by coefficient; no integral inverse is invented. |
| Weighted SL-09 indices and unit-lowering distinction | ch04-classical-order-indices; ch04-classical-order-adverse-control | 1,32,483729408; exact fixed ordinary-power lattice. |
| All-n exact corner calculation and constructive n=2,3 fiber products | ch04-classical-order-general-index; ch04-classical-order-corner-lattice; ch04-classical-order-constructive-fiber-product-identification | No priority claim. Fiber products retain their source-informed inherited-method provenance. |
| Full-kernel exact denominator | prop:ch04-isogeny-inverse-denominator; ex:ch04-denominator-distinction | Arbitrary fields; full finite kernel scheme; exponent versus rank versus points. |
| C.4b mixed-curve map, normalized transposed inverse, free index and torsion distinction | thm:ch04-picalb-integral-correspondence, items 1–6; prop:ch04-picalb-tate-identity | Full mathematical package in algebraically closed pointed scope; unavailable original global conventions and historical claims not promoted. |
| Integral Picard quotient/Hom | lem:ch04-picalb-normalized-divisors; eq:ch04-picalb-normalized-hom | Normalize by the two factor restrictions and exchange X,Y to match Hom(A_X,B_Y). |
| Mixed ample H1 and ell-independent rational inverse | cor:ch04-picalb-mixed-ample-lefschetz | This does not close the separate unscaled-polarization wording. |
| Integral Tate index and Frobenius | prop:ch04-integral-tate-isogeny; cor:ch04-tate-index-versus-exponent; lem:ch04-elliptic-frobenius-denominator; ex:ch04-ordinary-frobenius-original-field | ell is invertible; geometric mu_p versus split original-field mu_p is explicit. |
| Signed affine trace and actual kernel | prop:ch04-gysin-trace-remainder; ex:ch04-affine-nonzero-kernel; rem:ch04-empty-affine-hypersurface | Dual coefficients, D−1→D+1, twist (−1), geometric Frobenius and no semisimplicity retained. |

## Mathematical and normalization residuals

1. **B-PA:mixed-polarization** has three canonical occurrences and a SOURCE001 join. The source says the *unscaled* −u_eta is a polarization. Current eq:ch04-picalb-mixed-polarization proves a scaled ample identity and the isogeny. It is not an exact printed unscaled conclusion. Root has assigned a separate gate; no solution is proposed here.
2. **B-PA:jacobian-realization** has three canonical occurrences and a SOURCE001 join. Current general Tate/Poincare formulas and the theta sign are related, but the exact source identity psi_A Z_*=(phi_Z^vee)^* still needs the source normalization/transpose dictionary stated and checked. Exact statement/definition locators have been sent to root without proof steps.
3. **Intrinsic projector recovery** remains distinct: B-LA:central-annihilators, B-LA:degree-projectors, B-LA:primitive-projectors, U0150/U0151/U0153 and the corresponding master/source versions. The actual two-cutoff formula and the reconstruction inside a specified subalgebra are not consequences of an action required in advance to preserve the projectors.
4. **General ring and parameter statements** remain unprinted: U0149 corner grading; U0159 support counterexample; U0161 dual/opposite algebra; U0162 general extreme-corner test; U0163 six-dimensional non-HL example; U0164 rational dependence on the open Lefschetz locus. The explicit product-ring calculations do not erase these separate statements.
5. **Rational envelope without supplied projectors and the Casimir method** remain for U0497/IDX-03408 and U0675/IDX-06068. The finite-index weighted order includes degree projectors, while the source rational envelope is generated by the weighted operators themselves. The needed interpolation bridge is not silently identified with the all-n corner proof. The distinct Casimir method is an explicit obligation only for U0497/IDX-03408; it is not added to the shorter U0675 statement.
6. **Motivic tensor and relative Chow clauses** remain: U0115/IDX-00611; all three U0484/IDX-03366 clauses; IDX-03370. Coefficient-one matrix operators alone prove none of those tensor/naturality/Beauville-shift assertions.
7. **IIB-C24, IIB-C25, IIB-C27** retain their full idea/example scope. Current incidence restriction uses specific unit-endpoint identities, but does not print all restriction/Gysin string formulas, the (1,1)-curve and line-in-P2 controls, critical product/square powers, the order-two algebra/HL-versus-PD classification, or the fourfold critical inverse statement. The integrated codimension-two original-field trace proposition is a different theorem.
8. **Hua finding IDX-05427** contains a separate characteristic-zero/rank-one qualification; its integral normalization overlap does not close that clause.

## Documentary, source-scope and witness residuals

The H8/cote SL-04 attribution remains separate after its complete mathematical normalization gate. Manuscript A/B/C/D nomenclature (U1146/IDX-02986, both incoming transfers), an earlier chosen universal map not supplied by the cote11 segment (U1149/IDX-02665), and the historical invocation in U0482/IDX-03365 are not newly checked by the mathematical theorems. The SL-08 wrong-bound/scan/rank attribution and its incomplete “after inverting” tail are retained. The historical strongest kernel-*order* denominator assertion remains refuted/corrected; it is not relabelled as the exponent theorem.

C.4b is mathematically placed in the new section's declared scope; the unavailable C_cycles global conventions and literal 14:64/Corollary 2.5 comparison remain documentary. IIB-C14 retains the exact “both realization inverses” wording rather than silently assigning an unspecified pair of source maps; its cotes and source-specific wording remain attached. The weights crosslink 2611.00789v3 §5 remains separately unverified. IDX-05798/U0668 remains heading-only. Every 4000-character witness limit is copied to the residual table, including cases whose isolated statement is now fully covered. This is why a completed mathematical clause does not automatically close an enclosing master row.

The three known S7 omission controls, IDX-07420, IDX-07422, IDX-07423, are present in the complete inventory. They are retained as controls, with no new S3/S4/S5 placement. Root's codimension-two integration is acknowledged at prop:ch04-codim-two-original-field-trace, without using it to close a differently stated occurrence.

## Exact master-row proposal

This table lists every selected master row. Full statements, occurrence hashes, old statuses and checks remain in MASTER_PROPOSAL.json; the last column names all residual categories for that row. The machine files expand them, including the complete source locators for every duplicate/version.

| Master row | Exact source ID | Proposed printed labels | Residual IDs |
|---|---|---|---|
'''+ '\n'.join(rows)+'''

## Application and provenance

Root should apply only the exact covered clauses and retain each unresolved clause and every prior check. Existing library obligations are copied byte-for-byte; root's 245.17 addition is acknowledged without editing library tables. No proposed numeric theorem number is inferred from an unbuilt aux file. The stable descriptive labels are the placement anchors.

The new packet is source-exposed placement work, not an independent mathematical reproof. The complete exposure statement and actual write/readback times are in EXPOSURE.md and RECEIPT.json. No optional computations or literature searches were performed. The completed independent order and SL-04 freeze records remain unchanged.
'''


if __name__ == '__main__':
    main()
