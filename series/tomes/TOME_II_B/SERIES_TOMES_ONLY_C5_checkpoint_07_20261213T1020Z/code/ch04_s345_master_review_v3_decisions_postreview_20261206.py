"""Manual, row-specific decisions for an unexecuted placement proposal.

This is editorial audit data, not a proof-check engine.  The 53 decisions were
made against complete available witnesses; no master mutation is implemented.
"""

DECISIONS = []


def decision(number, title, coverage, bindings, assessment, *, close=None,
             replace=None, add=None, faults=None, related=None):
    DECISIONS.append(dict(number=number, title=title, coverage=coverage,
        bindings=bindings, assessment=assessment, close=close or {},
        replace=replace or {}, add=add or [], faults=faults or [],
        related=related or []))


def residual(key, kind, clause, reason):
    return dict(residual_id=key, kind=kind, clause=clause, reason=reason)


C14 = dict(
    coverage='available_mathematical_clauses_covered_documentary_residual',
    bindings=['mixed_lefschetz', 'general_picalb_inverses', 'denominator',
              'denominator_examples', 'elliptic_frobenius'],
    assessment=(
        'The mixed ample H^1 isomorphism, both separate maps phi_X and psi_X, '
        'their rational algebraic inverses with one choice for every permitted ell, '
        'and the full finite-kernel exponent denominator now have printed targets. '
        'The multiplication, product-lcm and ordinary Frobenius examples are also '
        'covered. The three IDEA occurrences remain separate records. The '
        'cote14:063–070 attribution is not replaced by a mathematical placement; '
        'root reported an exact archival check for images069–070, but this review '
        'does not turn that report into an event for the entire cited range.'),
    close={'IIB-C14-both-realizations':
        'Theorem thm:ch04-rational-picalb-corners explicitly names and inverts '
        'both phi_X and psi_X, with rational correspondences independent of ell.'},
    faults=['The prior source-allocation event is documentary, not an independent proof check.'])

decision(1, 'IIB-C14, chapter IDEA occurrence', **C14)
decision(2, 'IIB-C23, actual degree projectors and normalized strings',
    'partial_mathematical_coverage',
    ['raw_inverse_projectors', 'inverse_primitive_strings', 'unit_ring',
     'normalization', 'exterior_failure', 'ungraded_conjugation'],
    'The new raw-inverse proposition proves the two-cutoff induction inside the '
    'specified graded algebra and constructs primitive and string projectors '
    'there. The unit-string matrix algebra, contraction distinction, rank-four '
    'failure and ungraded conjugation are printed. A general theorem constructing '
    'a corner grading from arbitrary orthogonal idempotents and proving its '
    'converse is not printed: the new abstract reconstruction assumes that '
    'grading. The IDEA phrase about a ring "containing a degree grading" must '
    'mean this prescribed corner decomposition; it is false as a claim that '
    'every graded subalgebra contains all ambient degree projectors.',
    close={
        'two-cutoff-degree-projectors': 'The exact raw formula with both T_k factors is now printed.',
        'inverse-data-primitive-projectors': 'The same proposition prints p_i, all e_(i,a), and coefficient-one Lambda inside E.'},
    faults=['Do not identify a prescribed complete corner grading with an arbitrary homogeneous subalgebra grading.',
            'No idempotent lifting to Chow correspondences modulo rational equivalence is asserted.'])
decision(3, 'IIB-C27, global induction versus the fourfold critical clause',
    'partial_mathematical_coverage', ['raw_inverse_projectors', 'algebraic_inverse_equivalence'],
    'The global degree-projector induction and the geometric equivalence with '
    'algebraic complementary inverses are now printed. The fourfold claim with '
    'D=(L^2)^(-1) and the weighted map L j_* is a separate geometric statement '
    'and remains unplaced. The source report of centre-0–6 matrix controls is '
    'preserved as historical evidence, not rerun or newly certified here.',
    close={'global-projector-induction': 'The raw-inverse proposition and its geometric corollary cover this exact clause.'},
    faults=['Hard Lefschetz alone does not assert algebraicity.',
            'The weighted fourfold statement must not be substituted for an erroneous unweighted one.'])
decision(4, 'IIB-C14, audit-copy IDEA occurrence', **C14)
decision(5, 'IIB-C14, top-level IDEA occurrence', **C14)
decision(6, 'B-LA actual Gysin kernel and signed affine remainder',
    'available_mathematical_clauses_covered_documentary_residual',
    ['affine_trace', 'affine_nonzero'],
    'The signed remainder is the trace on the actual Gysin kernel plus the '
    'ordered bottom tensor cohomology under the printed weak-Lefschetz '
    'restriction hypotheses. The affine hyperbola has remainder r^n and detects '
    'the nonzero kernel. The independent weights cross-link remains documentary; '
    'no hard-Lefschetz or semisimplicity assumption is inserted.',
    faults=['An ambient difference of traces is not a substitute for the actual kernel.'])
decision(7, 'IIB-C25, restriction/Gysin corrections and critical powers',
    'no_full_printed_mathematical_destination', [],
    'The full restriction and Gysin correction formulas, the missing primitive '
    'direction on the (1,1)-curve in P1 x P1, the factor 1/2, the line-in-P2 '
    'adverse example, and the critical L versus L^2 powers are not supplied by '
    'the unit-string theorem. The incidence-axis identity elsewhere in Chapter 4 '
    'has different hypotheses and does not settle this composite IDEA. Keep the '
    'Kleiman mixed-product typo attribution separate as well.',
    related=['unit_ring', 'normalization'],
    faults=['Neither a related string model nor a different incidence theorem proves these exact correction formulas.'])
decision(8, 'IIB-C24, all Lefschetz maps, order-two algebra and duality',
    'no_full_printed_mathematical_destination', [],
    'The six-dimensional quotient example, the order-two associative algebra '
    'with its alternating-four-form condition, and the independent choices '
    'separating hard Lefschetz from Poincare duality are not printed in the '
    'reviewed production. The orbit-growth note remains expressly unproved. '
    'Top-power invertibility is not used as a replacement for all Lefschetz maps.',
    faults=['The orbit-growth note is not a theorem.', 'Poincare duality and hard Lefschetz are separate hypotheses.'])

decision(9, 'C-SA06-264, rational inverse and normalized divisor',
    'available_mathematical_statement_covered', ['denominator', 'normalized_divisor_hom'],
    'The actual Hom lattice and its rationalization give the unique inverse '
    'normalized divisor of an isogeny; integrality is equivalent to an actual '
    'inverse, hence to an isomorphism. The 3,835-character witness is fully '
    'available and has no clipped mathematical tail. Its historical source '
    'checks and unrelated bibliography are preserved without blanket admission.',
    faults=['No universal zero-cycle or Jacobian-retraction conclusion follows from this isogeny statement.'])
decision(10, 'C-SA06-265, exponent rather than kernel order',
    'corrected_available_math_covered_original_tail_unavailable',
    ['denominator', 'denominator_examples'],
    'The corrected least denominator is the exponent of the full kernel group '
    'scheme. Multiplication by 2 has denominator 2 and degree 2^(2g), also in '
    'characteristic 2. This covers the correction, not the false literal '
    'strongest order claim. Retain the scan64 diagnosis and the unavailable '
    '4,000-character continuation.',
    faults=['The historical order-equals-least-denominator assertion remains false in general.',
            'Geometric kernel points do not replace the full finite group scheme.'])
decision(11, 'C-SA06-266, Tate index and torsion-free high odd cohomology',
    'available_math_covered_original_tail_unavailable',
    ['tate_isogeny', 'tate_index_exponent', 'integral_picalb', 'integral_duality'],
    'For ell different from the characteristic, the Tate cokernel is the '
    'ell-primary kernel, its index is ell^(v_ell deg u), and integral '
    'invertibility is equivalent to ell not dividing the degree. The maximum '
    'elementary-divisor exponent gives the denominator valuation. For a general '
    'variety the full high odd group requires the separate Neron-Severi torsion '
    'condition; the free quotient and full target are not conflated. The '
    'unavailable tail remains.',
    faults=['No assertion at ell equal to the characteristic.',
            'The full target can contain torsion even when its free quotient is identified.'])
decision(12, 'C-SA06-442, prescribed tensor action and shifted Cartan',
    'no_full_printed_mathematical_destination', [],
    'This witness is a tensor-automorphism obstruction on P1 and a comparison '
    'of shifted Cartan/weight and Tate conjugation, not the universal associative '
    'string algebra. It distinguishes ordinary End(h(P1)) from graded '
    'correspondences with twists. All these clauses and the clipped tail remain '
    'residual; the earlier-run scope remains explicit.',
    related=['unit_ring'],
    faults=['A tensor naturality obstruction is not resolved by matrix generation in an endomorphism algebra.'])
decision(13, 'C-SA06-443, unit and classical lowering coefficients',
    'available_mathematical_statement_covered', ['normalization', 'abstract_string_coefficients'],
    'The finite-string coefficient a(r-a+1), the identities F=UD and U=FD# '
    'on positive string positions, and the exterior factor 2 are covered by '
    'the printed normalization and rational model. If D is written as an '
    'everywhere invertible rational diagonal operator, its value on the bottom '
    'must be set to 1. This is a diagonal re-expression, not an integral inverse '
    'claim. Historical computations are not rerun by this placement.',
    faults=['Positive-index inversion and the bottom convention must be distinguished.'])
decision(14, 'C-SA06-88, mixed ample degree-one Lefschetz',
    'available_math_covered_original_tail_unavailable', ['mixed_lefschetz', 'normalized_divisor_hom'],
    'The printed mixed ample corollary has the correct degree and Tate twist, '
    'a common rational normalized divisorial inverse for all ell, and '
    'independence from the auxiliary complete-intersection curve. Rational '
    'ample classes are included. Historical promised/sketched proof status '
    'and the missing continuation of the 4,000-character witness remain.',
    faults=['A current proof does not rewrite a historical promise as an on-page proof.'])
decision(15, 'CL-SA07-201, arbitrary-ring corner grading',
    'no_full_printed_mathematical_destination', [],
    'The source statement requires the general construction from a complete orthogonal '
    'idempotent system, additive corner degrees and a compatible converse. '
    'The new abstract intrinsic-projector theorem assumes the displayed corner '
    'grading, so it does not supply this construction as a printed result. '
    'Keep that residual, the source index-sign issue and the unavailable tail.',
    related=['abstract_intrinsic'],
    faults=['The source nu-nu-prime degree-order warning is retained.'])
decision(16, 'CL-SA07-202, intrinsic recovery from extreme annihilators',
    'available_math_covered_original_tail_unavailable', ['abstract_intrinsic', 'source_target_annihilators'],
    'The abstract theorem now reconstructs the prescribed projectors from '
    'central left and right annihilators in successive corners, with fixed '
    'degree range and genuine opposite two-sided inverses. It treats zero '
    'outer pairs. The faithful realized joint-kernel/spanning-image lemma has '
    'its own weaker hypotheses and is kept distinct. The source middle-index '
    'and scan faults, plus the clipped tail, remain preserved.',
    close={'intrinsic-annihilators': 'The abstract theorem and the separate realized lemma now print the exact hypotheses and two annihilators.'},
    faults=['Ambient linear inverse data alone do not satisfy the abstract internal-inverse hypothesis.',
            'Historical middle-index and transcription defects are not erased.'])
decision(17, 'CL-SA07-203, supported inverse products in a subring',
    'available_math_covered_original_tail_unavailable', ['supported_inverse_products'],
    'The actual source assertion assumes genuine supported two-sided inverse '
    'pairs and the same unit. The last paragraph of the intrinsic section '
    'prints the elementary conclusion that their two products are the source '
    'and target projectors in the subring. This is distinct from, and requires '
    'no appeal to, reconstruction from raw global inverses. The old route name '
    'was broader than this row. Preserve the wrong-support source issue and tail.',
    close={'two-cutoff-degree-projectors': 'For this row only, the correct supported-product clause is printed; the old raw-cutoff route is replaced by that narrower exact binding.'},
    faults=['Do not relabel supported inverse data as raw global inverse data.',
            'The literal wrong inverse-support formula in the source remains a separate defect.'])
decision(18, 'CL-SA07-204, primitive decomposition and coefficient-one lowering',
    'available_math_covered_original_tail_unavailable', ['primitive_over_rings', 'unit_lowering_action'],
    'The primitive-kernel decomposition, injective primitive strings, and '
    'coefficient-one lowering are printed over an arbitrary commutative base '
    'ring. This covers the complete available mathematical clause and is '
    'stronger than the field version. The source blank formula (6.5), '
    'inconsistent exponents and the unavailable tail remain recorded.',
    faults=['No missing source equation is silently filled in as an original transcription.'])
decision(19, 'CL-SA07-205, algebraic inverses and lowering equivalence',
    'available_math_covered_original_tail_unavailable',
    ['raw_inverse_projectors', 'inverse_primitive_strings', 'algebraic_inverse_equivalence'],
    'The new proposition and geometric corollary cover complementary inverse '
    'maps, degree/primitive/string projectors and coefficient-one lowering '
    'inside the realization image. The implication from some algebraic '
    'complementary isomorphism uses geometric rationality of the characteristic '
    'polynomial; it is not asserted for an arbitrary graded subalgebra. '
    'This is an equivalence of conditions, not unconditional truth of the '
    'standard conjecture or a Chow-idempotent lifting statement. The tail remains.',
    close={'algebraicity-inverse-equivalence': 'The exact geometric equivalence is now printed, with its rationality qualification.'},
    faults=['The conjectural algebraicity condition is not established for every variety.',
            'No lifting of realization idempotents modulo rational equivalence.'])
decision(20, 'CL-SA07-206, endpoint projections and kernels',
    'available_math_covered_original_tail_unavailable', ['unit_endpoints', 'primitive_over_rings'],
    'The printed unit actions and bottom/top projection formulas give precisely '
    'the source endpoint identities; their kernels and images are the same '
    'direct-sum string positions. The endpoint p_i are not the total-degree '
    'projectors pi_i. This equivalent reading is confined to the normalized '
    'string representation, and the clipped tail remains.',
    faults=['Ordinary contraction cannot replace normalized lowering in these identities.',
            'The source written lowering degree +2 requires the recorded correction to -2.'])
decision(21, 'CL-SA07-207, failure of ordinary integral exterior Lefschetz',
    'literal_claim_refuted_corrected_clause_covered_tail_unavailable', ['exterior_failure'],
    'The ordinary integral exterior assertion fails for n>=2 because the top '
    'map multiplies by n!. The production normalization section prints this '
    'obstruction and the rank-four values. Place the refutation and corrected '
    'scope, never the literal false integral-HL claim. Preserve the source '
    'uncertain parenthesis/revision layer and unavailable tail.',
    faults=['Ordinary exterior contraction is not integral unit-string lowering.'])
decision(22, 'CL-SA07-208, contraction is not coefficient-one lowering',
    'literal_identification_refuted_corrected_clause_covered_tail_unavailable', ['normalization', 'exterior_failure'],
    'The primitive coefficient and rank-four calculations establish the exact '
    'normalization mismatch, including over Q before renormalization. The '
    'correct coefficient-one operator is printed. The source (6.5)/(15) '
    'reference ambiguity and its false identification remain distinct from '
    'the corrected mathematical statement; the tail stays unavailable.',
    faults=['The original coefficient-free contraction identity is not admitted.'])
decision(23, 'CL-SA07-209, corrected matrix units, range and rank',
    'corrected_available_math_covered_original_tail_unavailable', ['unit_ring', 'unit_matrix_units'],
    'The product of Mat_(n-i+1)(Z), the matrix-unit multiplication and degree, '
    'and the index range 0<=alpha,beta<=n-i are printed. The free rank is '
    'the sum of the displayed square block sizes, hence the stated cubic '
    'polynomial and rank five at n=1. This placement uses that transparent '
    'rank count; it does not endorse the source bound 2n-i. The source '
    'attribution and missing continuation remain.',
    faults=['The source upper bound 2n-i is wrong; the corrected bound is n-i.'])
decision(24, 'CL-SA07-210, prescribed-grading universal representation',
    'available_math_covered_original_tail_unavailable', ['unit_universal', 'unit_subalgebra', 'ungraded_conjugation'],
    'Existence, uniqueness and converse of the graded representation are '
    'printed with every prescribed degree projector fixed. The subalgebra '
    'criterion requires both the lowering operator and the projectors. '
    'Conjugation supplies nonuniqueness without that grading data. Preserve '
    'the source withdrawal/compatibility warning and the unavailable tail.',
    faults=['L alone does not determine the ungraded lowering or projectors.'])
decision(25, 'CL-SA07-211, wrong inverse support and length-two control',
    'partial_mathematical_coverage', ['supported_inverse_products'],
    'The positive supported inverse identities have an exact printed target. '
    'The source also gives the specific wrong formula '
    '(w L^(n-i)-1) pi_(2n-i)=0 and its length-two counterexample. That '
    'negative control is not the new example showing that both T_k cutoffs '
    'are needed, and is not separately printed. Keep support-counterexample '
    'and the missing tail as residuals.',
    faults=['Wrong-source support is not repaired by merely mentioning a different cutoff counterexample.'])
decision(26, 'CL-SA07-212, ungraded conjugation',
    'available_math_covered_original_tail_unavailable', ['ungraded_conjugation'],
    'The exact g=1+tL conjugation formula, including the linear diagonal term '
    'and -t^2 L term, is printed together with the changed degree projectors. '
    'It proves nonuniqueness from an ungraded L. The circled-negative source '
    'history and the clipped tail remain unchanged.',
    faults=['No uniqueness claim is made without prescribed grading.'])
decision(27, 'CL-SA07-213, dual grading and the opposite algebra',
    'no_full_printed_mathematical_destination', [],
    'The general finite Lefschetz-module duality, reversal of grading and '
    'anti-multiplicative transpose into the opposite algebra are not printed '
    'as this source result. The adjoint identity for complementary degree '
    'projectors is narrower. Keep the full dual-opposite-algebra residual '
    'and the missing tail.', related=['raw_inverse_projectors'],
    faults=['A projector-adjoint identity alone is not the full opposite-algebra theorem.'])
decision(28, 'CL-SA07-214, the full-length block nonvanishing test',
    'partial_model_coverage_general_clause_not_separately_printed', ['unit_endpoints'],
    'The explicit string model prints L^n Lambda^n as the longest-string top '
    'projection. The source packages the equivalence with extreme corners '
    'and end-degree projectors in a general completely graded Lefschetz '
    'algebra. Keep that general packaged clause unplaced: it tests presence '
    'of a block and is not hard Lefschetz of an arbitrary degree-two element. '
    'No missing source tail is supplied.',
    faults=['Nonzero top power is not a hard-Lefschetz criterion for an arbitrary algebra element.'])
decision(29, 'CL-SA07-215, six-dimensional top-power counterexample',
    'no_full_printed_mathematical_destination', [],
    'The full available witness specifies Q[x,y]/(x^4,y^2-xy,x^2y-x^3), '
    'degree two generators, x Lefschetz, x^3=y^3 nonzero, and rank-one '
    'middle multiplication for y. This exact example is not printed. Its '
    'pairing is degenerate, so it must not be advertised as a Poincare-duality '
    'counterexample. Keep the complete example residual.',
    faults=['The six-dimensional algebra is not a Poincare-duality algebra.'])
decision(30, 'CL-SA07-216, rational dependence on the Lefschetz locus',
    'no_full_printed_mathematical_destination', [],
    'The source asserts the open locus, rational dependence of normalized '
    'lowering on L, determinant denominators and Lambda(lambda L)=lambda^(-1) '
    'Lambda(L). Explicit inverse formulas in production are related but do '
    'not print this parameter-space statement. Preserve the residual and '
    'the unavailable continuation.', related=['raw_inverse_projectors'],
    faults=['A suggestive inverse formula is not a printed parameter-locus theorem.'])

decision(31, 'SA05-1004, diagonal normalization with the bottom convention',
    'available_mathematical_statement_covered', ['normalization', 'abstract_string_coefficients'],
    'The complete finite-string comparison is covered: F(L^j a)=j(m-j+1) '
    'L^(j-1)a, F=Lambda D, Lambda=F D^(-1), and endpoint factors 1 and '
    '(m!)^2. The source deliberately sets D(a)=a; retain that convention '
    'when expressing the printed coefficients as an invertible rational '
    'diagonal map. This remains earlier-run mathematics, not a quotation '
    'from unavailable cote16 pages.',
    faults=['Keep D on the primitive bottom separate from the positive-index coefficient.'])
decision(32, 'SA05-1029, an earlier independently chosen universal map',
    'no_full_printed_mathematical_destination', [],
    'The current universal theorem explains what a prescribed-projector '
    'representation would be. It does not recover the earlier chosen map '
    'Phi->E or make it appear in the cited cote11 segment. This is a '
    'contextual comparison lead, explicitly not a manuscript theorem. '
    'Keep earlier-chosen-map as a documentary residual.',
    related=['unit_universal', 'ungraded_conjugation'],
    faults=['An abstract existence theorem does not identify a historical chosen map.'])
decision(33, 'SA05-C1081, manuscript conjecture-letter dictionary',
    'partial_mathematical_coverage', ['normalization'],
    'The lowering-normalization distinction has a printed mathematical target. '
    'The manuscript A/B/C/D versus published A/D/B/C dictionary requires the '
    'missing exact cote16 comparison, and the available consolidated witness explicitly '
    'retains that qualification. Preserve it together with the unavailable '
    'tail and the Chapter 1 allocation event; no source-letter dictionary '
    'is inferred from modern naming conventions.',
    faults=['Published conjecture names alone do not determine the manuscript letters.'])
decision(34, 'SA05-C1083, F=Lambda D and the top factorial',
    'available_math_covered_original_tail_unavailable', ['normalization', 'abstract_string_coefficients'],
    'The same exact diagonal conversion, bottom value 1 and top factor '
    '(m!)^2 are printed as the finite-string normalization comparison. '
    'This is earlier-run mathematics, not a direct manuscript formula. '
    'The 4,000-character continuation remains unavailable.',
    faults=['No integral D inverse is inferred from rational normalization.'])
decision(35, 'SA06-253, earlier projector-hypothesis invocation',
    'no_full_printed_mathematical_destination', [],
    'The source states that no universal ring or uniqueness theorem occurs '
    'on scan117. Current projector and universal-action theorems do not '
    'change that documentary fact or supply the missing cote16 endpoint. '
    'Keep the earlier-invocation residual and the original restoration note.',
    related=['raw_inverse_projectors', 'unit_universal'],
    faults=['A contextual lead remains distinct from an on-page assertion.'])
decision(36, 'SA06-255, tensor obstruction, dimension shift and Tate character',
    'no_full_printed_mathematical_destination', [],
    'The full available witness contains three distinct tensor/motivic '
    'clauses: the prescribed P1 obstruction, the dimension-dependent Cartan '
    'shift and Tate-character conjugation. None is supplied by the '
    'associative string algebra. Preserve all three and the clipped tail, '
    'with the earlier-run rather than authorial scope.',
    related=['unit_ring'],
    faults=['Do not collapse tensor naturality and grading shifts into matrix generation.'])
decision(37, 'SA06-261, relative Chow motives and the Beauville exponent',
    'no_full_printed_mathematical_destination', [],
    'Kunnemann\'s rational relative Chow-motive theorem for polarized abelian '
    'schemes over a smooth quasi-projective base, and the exponent g-2p+s '
    'on CH_s^p, are not printed in this Chapter 4 packet. Keep the exact '
    'relative-chow-shift residual. Neither whole-Chow unshifted surjectivity '
    'nor an integral finite-error assertion follows.',
    faults=['The coefficient ring, base, and Beauville eigenspace hypotheses are essential.'])
decision(38, 'SA06-31, rational Casimir and weight separation',
    'available_mathematical_statement_covered', ['weighted_rational_envelope', 'casimir_projectors', 'normalization'],
    'The rational weighted-envelope proposition now gives the sl2 brackets '
    'and full matrix-block image without supplied degree projectors. Its '
    'proof prints Casimir and weight interpolation, and the normalization '
    'section supplies the diagonal conversion and exterior factor 2. '
    'The source itself labels these as earlier-run additions; no attribution '
    'to the effectivity pages is made.',
    close={'rational-envelope-without-projectors': 'The new rational envelope theorem does not assume projectors.',
           'casimir-method': 'The production proof explicitly prints Casimir and weight projectors.'},
    faults=['Retain the source distinction between earlier-run calculations and authorial claims on these scans.'])
decision(39, 'SL-04, contraction coefficients and the H8 endpoint',
    'available_mathematical_clauses_covered_documentary_residual', ['normalization', 'exterior_failure'],
    'The commutators, general primitive coefficients, iterates, endpoint '
    '(r!)^2 qualification and rank-four factor 4 are printed. The H8 and '
    'cote16 scan014/016 attribution remains documentary. The full available '
    '1,410-character witness has no inferred missing continuation.',
    faults=['The square factorial is only the endpoint specialization, not the general iterate.'])
decision(40, 'SL-08, normalized universal ring and recovered localization tail',
    'partial_mathematical_coverage_full_bounded_original_now_available',
    ['unit_ring', 'unit_matrix_units', 'primitive_over_rings', 'unit_universal',
     'unit_subalgebra', 'ungraded_conjugation', 'exterior_failure'],
    'The exact original HODGE_SIGN.tex lines1561–1678 were recovered and read '
    'in full. They close the previous unavailable-tail uncertainty, but reveal '
    'an additional mathematical assertion: all ordinary exterior '
    'hard-Lefschetz maps become isomorphisms after inverting n!, so the '
    'universal action applies over Z[1/n!]. That localization clause is not '
    'in the production snapshot reviewed here. The matrix ring, arbitrary-base '
    'universal property, prescribed projectors, conjugation and integral '
    'exterior obstruction are printed. Preserve the scan attribution and '
    'the original verification-boundary history.',
    replace={
        'SL08-incomplete-tail': 'Replaced by exact original lines1561–1678; the recovered missing denominator is n!, and the localization clause is retained separately.',
        'enclosing-witness-limit': 'For this row only, the exact bounded original is physically available and read; the old 4,000-character clipping no longer limits this subsection.'},
    add=[residual('SL08-exterior-localization', 'mathematical_clause',
        'For the rank-2n symplectic exterior lattice with ordinary wedge operator, all L^(n-i) become isomorphisms over Z[1/n!], and the normalized universal action applies there.',
        'The production snapshot prints the top-factorial obstruction and the abstract universal property, but not the full localization assertion. Parent has initiated a separate statement-only proof; no later integration is assumed.')],
    faults=['Do not identify the normalized matrix ring with the distinct integral contraction order.',
            'Original verification-boundary statements are inherited events, not new executions.'])
decision(41, 'SL-09, exact ordinary-power order indices',
    'full_available_master_and_cleanup_statements_covered', ['classical_order_indices', 'unit_ring'],
    'Both the full index witness and the separate 815-character cleanup '
    'library statement were read. They agree on the ordinary-power lattice, '
    'the prescribed degree projectors, the indices 1, 32, 2^13 3^10, and '
    'index 1 for unit lowering. The printed theorem has the same lattice '
    'and hypotheses. All ten inherited event bindings remain separate, '
    'including background, proof, computation and placement categories.',
    faults=['The ordinary-power lattice is not the unscaled symmetric-power monomial lattice.',
            'Ten inherited events are not ten new checks.'])
decision(42, 'Hua register, literal exterior model versus normalized replacement',
    'partial_mathematical_coverage', ['exterior_failure', 'unit_ring', 'unit_universal'],
    'The literal exterior integral model is refuted, while the normalized '
    'abstract matrix ring and arbitrary-base universal property are printed. '
    'The paper\'s rank-one characteristic-zero qualification and the '
    'pseudo-inverse-uniqueness/source comparison are separate residuals. '
    'The register\'s model failure must not be rewritten as nonexistence of '
    'the abstract integral normalized ring.',
    faults=['Torsion-freeness over a positive-characteristic domain does not turn a scalar equality into an equality of integer weights.',
            'The source finding refutes the concrete exterior realization, not the normalized abstract ring.'])
decision(43, 'C.4 enclosing witness, readable C.4a and partial C.4b',
    'partial_mathematical_coverage_original_tail_unavailable',
    ['mixed_lefschetz', 'integral_picalb', 'normalized_divisor_hom', 'denominator'],
    'Although V2 isolated only the heading as U0668, the complete available '
    '4,000-character master witness contains the full C.4a statement/proof '
    'and readable C.4b clauses through the denominator discussion. Those '
    'actual clauses may be placed under the current pointed algebraically '
    'closed conventions. The enclosing C.4 tail, Questions 1–2 and unshown '
    'later assertions are not recovered or admitted. This is a correction '
    'to heading-only routing, not whole-C.4 closure.',
    replace={'C4-heading-only': 'The full available master witness, beyond U0668, contains genuine mathematical clauses. Their exact bounded placement is now supplied.'},
    add=[residual('C4-enclosing-questions-and-source-context', 'enclosing_scope',
        'The heading mentions Questions 1–2 and the complete original C.4 source range extends beyond the available witness.',
        'Only the actual available C.4a and partial C.4b text is reviewed; no clause from the absent tail or general-base context is imported.')],
    faults=['An isolated heading does not describe the full available witness, but readable clauses do not close its absent tail.'])
decision(44, 'C.4b, corrected integral isogeny inverse criterion',
    'available_math_covered_source_context_residual',
    ['integral_picalb', 'normalized_divisor_hom', 'denominator', 'denominator_examples', 'tate_isogeny', 'integral_duality'],
    'The actual cycle homomorphism, rational isomorphism/isogeny criterion, '
    'unique normalized divisor inverse, exact full-kernel exponent, '
    'multiplication-by-2 example, Tate index and torsion qualification are '
    'printed. The current production uses its algebraically closed pointed '
    'setting and explicit first/second-factor convention; it does not silently '
    'settle any unspecified broader source base-field convention. Preserve '
    'the scan64/Corollary2.5 attribution and both inherited proof-reading events.',
    faults=['The denominator concerns the inverse divisor of this specified isogeny, not the separate s_J(A) curve-inverse multiplier.',
            'The full target needs the torsion condition in addition to the prime-to-ell degree condition.'])
decision(45, 'F.3.2, rational operator images and integral counterexample',
    'available_mathematical_statement_covered', ['weighted_rational_envelope'],
    'The exact rational equality Q[E,Lambda]=Q[E,F,H]=product Mat_(m+1)(Q) '
    'on one string of every length is now printed without supplied projectors, '
    'together with the displayed length-two integral counterexample. '
    'The earlier II.MB03–MB03b relation remains historical metadata; no '
    'unseen source formulation is additionally admitted.',
    close={'rational-envelope-without-projectors': 'The current rational envelope theorem has exactly these generators and does not presuppose projectors.'},
    faults=['The unqualified integral extension is false for this lattice.'])

decision(46, 'SOURCE001 central annihilators, isolated statement',
    'isolated_complete_mathematical_statement_covered', ['source_target_annihilators', 'abstract_intrinsic'],
    'The faithful joint-injectivity/spanning-image statement and the abstract '
    'two-sided-inverse sufficient condition now both have exact printed '
    'targets, with the two annihilators and fixed range explicit. Their '
    'hypotheses are kept separate. The incoming source version, attribution '
    'and inherited checks remain unchanged; this placement creates no '
    'source-to-event join merely by a similar name.',
    close={'intrinsic-annihilators': 'Both exact versions are now printed with their distinct hypotheses.'})
decision(47, 'SOURCE001 inverse-based primitive and string projectors',
    'isolated_complete_mathematical_statement_covered', ['inverse_primitive_strings'],
    'The exact degree-cutoff inverse formula, genuine primitive projection, '
    'orthogonal string projections and coefficient-one Lambda are printed '
    'inside the stated realization algebra. No Chow lifting is inferred.',
    close={'inverse-data-primitive-projectors': 'All three constructions are now explicitly in the raw-inverse proposition.'})
decision(48, 'SOURCE001 signed affine trace remainder',
    'isolated_complete_mathematical_statement_covered', ['affine_trace'],
    'The complete isolated statement matches the printed signed trace '
    'remainder with the actual Gysin kernel, under the stated affine '
    'weak-Lefschetz restriction hypotheses. The contextual phrase "stated" '
    'does not remove those hypotheses or assert a theorem for every hypersurface.')
decision(49, 'SOURCE001 two-cutoff degree-projector formula',
    'isolated_complete_mathematical_statement_covered', ['raw_inverse_projectors'],
    'The printed raw homogeneous inverse theorem permits arbitrary off-target '
    'actions and gives pi_k=u_k T_k L^(n-k) T_k with both cutoffs. The '
    'supported inverse statement is not substituted for this stronger input.',
    close={'two-cutoff-degree-projectors': 'The exact formula and arbitrary off-target scope are now printed.'})
decision(50, 'SOURCE001 rank-four symplectic exterior adverse control',
    'isolated_complete_mathematical_statement_covered', ['exterior_failure'],
    'The rank-four values xi^2=2 vol and C xi=2, failure of integral ordinary '
    'hard Lefschetz and distinction from unit lowering are printed. The '
    'placement is a refutation of the literal integral/exterior identification.')
decision(51, 'SOURCE001 primitive strings and distinct lowering coefficients',
    'isolated_complete_mathematical_statement_covered', ['primitive_over_rings', 'normalization'],
    'The full primitive string decomposition with i+2a=k and 0<=a<=n-i '
    'is printed, as is the difference between unit lowering and classical '
    'sl2 coefficients. The arbitrary-base primitive lemma covers the '
    'source field setting without changing the classical coefficient convention.')
decision(52, 'SOURCE001 full integral matrix algebra on unit strings',
    'isolated_complete_mathematical_statement_covered', ['unit_ring'],
    'One string of every length 1 through n+1 with coefficient-one raising '
    'and lowering generates the full product of integral matrix rings. '
    'The printed theorem and both matrix-unit constructions have this exact '
    'scope. No ordinary exterior realization is inferred.')
decision(53, 'SOURCE001 nonuniqueness from an ungraded nilpotent',
    'isolated_complete_mathematical_statement_covered', ['ungraded_conjugation'],
    'The exact order-one-string conjugation by 1+cL fixes L and changes '
    'lowering and degree projectors. This proves the complete isolated '
    'negative statement, with the prescribed-grading uniqueness theorem '
    'retained as a separate assertion.')

assert len(DECISIONS) == 53
assert [d['number'] for d in DECISIONS] == list(range(1, 54))
