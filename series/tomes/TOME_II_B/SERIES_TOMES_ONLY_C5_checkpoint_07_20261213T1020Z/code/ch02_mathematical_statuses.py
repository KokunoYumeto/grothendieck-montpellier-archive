"""Explicit mathematical dispositions for the reviewed Chapter 2 proposal.

This module changes status wording only. Source occurrence identities, proofs,
receipts, hypotheses, scope limits and later-home judgments are not inferred
from label presence. Its tables express the substantive judgments reviewed by root.
"""

PROVED_SCOPES = {
'prop:albanese-correspondence-ideal': 'over an algebraically closed field, for smooth targets and the stated smooth projective parameters: N is a correspondence ideal contained in algebraic equivalence; for projective X, N^1=0 and N^dimX is the degree-zero Albanese kernel; the full quotient retains degree',
'prop:albanese-rectangle': 'over an algebraically closed field in the stated smooth projective category: P is divisible and the product of two algebraically trivial classes, or an algebraically trivial class with a usual-tau-trivial class, vanishes modulo N',
'prop:albanese-parameter-multiplier': 'for a smooth projective parameter over an algebraically closed field: the integral family factors through its degree–Albanese group, depends only on the usual-tau class, and is represented on the Albanese after one positive integer multiplier; no canonical division is asserted',
'ex:zero-fibres-nonzero-family': 'the stated pullback line-bundle class on T times P1 is a nonzero family class with zero point fibres; multiplying by the hyperplane gives the separate codimension-two example on T times P2',
'ex:integral-point-division': 'on a complex elliptic point group, no additive endomorphism u satisfies2u=id, because nonzero2-torsion would map to zero; half the diagonal therefore does not act on the integral group merely because that group is divisible',
'thm:integral-albanese-cylinder': 'for smooth projective X of dimension n, an abelian parameter A over algebraically closed k, integral Z of codimension i and ell invertible in k: actual integral u_Z=0 implies the transpose H^(2(n-i)+1)(X,Z_ell(n-i)) to H1(A,Z_ell) is zero',
'lem:bloch-kills-albanese-ideal': 'for ell invertible over algebraically closed k: Bloch’s torsion cycle map kills the ell-primary torsion in N; specialize the entire witnessed torsion relation, not its potentially nontorsion summands',
'ex:rationalized-albanese-cylinder': 'over Fbar_5 the stated elliptic diagonal family has u_Z tensor Q=0 but nonzero identity cylinder for every ell unequal to5; this refutes the rationalized premise',
'prop:morphic-albanese-detection': 'for smooth projective complex X and an abelian family: N is killed by the full morphic map; the stated surjections and the equivalence between zero morphic family and zero rational Lawson cylinder hold; only the last finite-target map is an isogeny of abelian varieties',
'lem:elliptic-countable-periods': 'for the stated nonzero rational elliptic morphism into a countable-period inductive mixed-Hodge Jacobian: the inverse image of torsion is countable; no finite-dimensional representability is assumed',
'thm:albanese-sixfold-family': 'there is a smooth projective complex sixfold and an integral codimension-four elliptic family with zero integral Betti class and nonzero u_Z tensor Q',
'lem:quadric-primitive-cycle': 'on the specified split six-dimensional quadric, the two displayed planes meet in P2 and their difference has square degree -2, is nonzero and is primitive in the stated realization',
'prop:effective-lawson-survival': 'for the specified smooth geometric-generic quadric hypersurfaces: degree14 has the required vanishing through10 and degrees d>=11 through9, giving the stated rational Lawson suspension survival with the full smooth-base/relation-space scope',
'thm:effective-albanese-sixfold': 'for the displayed degree14 equation with65892 basis monomials,65891 independent normalized coefficients, and the specified generic elliptic point: the stated codimension-four family has zero ordinary cylinder and nontorsion P-value after every allowed complex embedding',
'cor:effective-elliptic-cylinder': 'for the specified effective degree14 data: the rational elliptic Lawson cylinder is injective and both finite Walker and ordinary abelian family maps are zero',
'prop:integral-family-transpose': 'for an actual integral family u_Z:A(k) to P^i(X), with i+j=dimX+1: its transpose P^j(X) to A-dual(k) is representative independent and integral; this does not extend to arbitrary denominator-cleared P-to-P maps',
'cor:general-p-transpose-fails': 'even over C and after rationalization, a correspondence can induce the zero P^3(X) to P^1(E) map while its transpose induces a nonzero P^1(E) to P^4(X) map; general P-to-P transposition is therefore not representative independent',
'prop:pointgroup-algebraic-multiple': 'for actual homomorphisms of abelian point groups under the stated algebraicity-after-a-multiple condition: the exact torsion-annihilation criterion governs integral division; prime-to-characteristic descent holds, while unrestricted characteristic-primary division is not asserted',
'ex:ordinary-frobenius-duality': 'the stated ordinary elliptic Frobenius example obstructs unrestricted additive transposition of denominator-cleared point-group maps in characteristic p',
'prop:supersingular-pointgroup-duality': 'for supersingular elliptic curves under the printed p-local coefficient convention: the stated point-group duality survives because the relevant characteristic-primary point torsion is absent',
'lem:divisible-domain-multiplier': 'for homomorphisms from a divisible group: multiplication by an integer is injective on the actual Hom group, and a represented multiple determines a fraction only under the stated torsion-annihilation condition',
'prop:algebraic-multiple-family-category': 'for maps already respecting the degree–Albanese factorization and represented after a positive integer: subgroup, functoriality, pointed splitting and composition hold; finite sums are adjoined formally; unrestricted set-map saturation is false',
'prop:algebraic-multiple-inverses': 'inverse closure holds in the printed abelian-source/target and polynomial-endomorphism cases; it does not establish inverse closure for arbitrary pairs of higher P groups',
'lem:suslin-albanese-kernel': 'over an algebraically closed field: ordinary-Albanese Suslin classes move into dense opens, the Albanese map is surjective on n-torsion for every n including p powers, and its kernel is divisible; the semiabelian boundary is treated separately',
'thm:all-albanese-parameters': 'over an algebraically closed field, integrally and in all characteristics: the stated affine, quasiprojective, separated finite-type and smooth projective parameter definitions generate the same N, with the printed ordinary/semiabelian conventions',
'prop:albanese-surface-generators': 'over an algebraically closed field in every characteristic: smooth projective surfaces generate N integrally; the high-degree section gives an actual Albanese isomorphism, including its p-primary part',
'thm:chow-albanese-sheaf': 'for the stated Chow sheaf with transfers, with coefficients Z[1/e] in characteristic exponent e and integral coefficients in characteristic zero: its large one-motivic reflection has point kernel N and connected point group P; finite-dimensional representability is not asserted',
'prop:albanese-projective-bundle': 'for a projective bundle of rank r>=1: the integral Chow projective-bundle decomposition descends to N and P with the displayed inverse correspondences; the stated nonrational family range propagates',
'thm:rational-albanese-families': 'the blowup construction gives rational varieties carrying the stated invisible families in codimensions i>=5 and dimension difference d-i>=3; the separately stated nonrational range is i>=4,d>=i+2',
'prop:bounded-k-classes': 'for the printed projective setting: the three bounded-K0 descriptions are equivalent with a common source and finitely many Hilbert polynomials; the generator twist for universal kernels may differ from the original twist',
'eq:integral-leading-chern': 'for i>=1 in the support filtration: the leading Chern term is (-1)^(i-1)(i-1)! times the cycle class; the integral factorial is retained',
'cor:leading-k-surface': 'the support-filtration cycle map has the stated factorial consequence, and the smooth-surface endpoint is integral; no general cancellation of the factorial in Chow is asserted',
'prop:bounded-cycle-consequences': 'a fixed effective translate together with finitely many numerical classes gives bounded cycle representatives; a specified bounded filtered-K lift gives factorial Chern realizations and finitely many numerical classes; the missing bounded lifting converse is not asserted',
'prop:rational-base-pencil': 'for the stated smooth blowup with exceptional divisor C times a rational base S and smooth generic fibre over k(S): CH^i of that fibre is generated by CH^i(X) and CH^(i-1)(C); the shift is i-1, not i-dimS in general',
'thm:albanese-defect': 'over C: the maximal divisible part of the ordinary defect is the kernel of P to the Walker target, and its quotient is ker(alpha); only D^2 and the dimension-adjusted D^(n-1) have the stated stable birational and degree-transfer properties',
'prop:albanese-product-kernels': 'over C with integral Chow groups: ker(Walker)=A*H and N=<H*H>_0 for the stated unprimed adequate relations; the primed Saito quotient is distinct',
'lem:generic-albanese-family-test': 'over C: an abelian family’s rational vanishing is tested at one point generic over a finitely generated common field of definition; arbitrary witness coefficients are allowed in the spread',
'thm:fixed-target-family-converse': 'for a fixed smooth projective complex X and codimension i: the printed integral and rational whole-family converse, Walker-isomorphism and product-generation criteria are equivalent; the theorem does not assert that these criteria hold for every X',
'prop:surface-support-defect': 'over C, if CH0 is supported in dimension<=2: the stated integral Walker quotients hold in codimensions2 and n-1; the resolved diagonal supplies the displayed integer annihilator and preserves the distinction from the finite ordinary defect',
'thm:albanese-fourfold-even-degree': 'for the specified72-coefficient determinantal threefold and transcendental Legendre elliptic factor: the fourfold has an exact-order-two ordinary defect in codimension3; the stated rational covers of its projective stabilizations have even degree',
'cor:ordinary-defect-all-intermediate': 'for every d>=4 and3<=i<=d-1: the specified fourfold times P^(d-4) has an exact-order-two algebraic Chow class and P/ordinary-AJ defect class z times h^(i-3), recovered integrally using h^(d-i-1); this is an individual class, not a whole-family counterexample',
'prop:numerical-tau-obstruction': 'in characteristic zero, for every n>=3 and2<=i<=n-1: the stated Qbar Fermat-quartic class and its projective-factor propagation are homologically/numerically trivial but not usual-tau trivial',
'prop:ordinary-chow-rectangles': 'under the stated algebraically closed-field convention: all six universal ordinary-Chow rectangle formulations are equivalent; the specified independent-coordinate complex elliptic rectangle has infinite order; over Fbar_p the degree-zero Albanese map is an all-primary isomorphism',
'prop:finite-family-numerical-consequences': 'under the explicit finite-type relative-cycle/connected-stratum family premise: the kernel modulo algebraic equivalence is finite, numerical equals usual tau, and the numerical lattice yields finite generation; the premise is not asserted universally',
'lem:torsion-free-quotient-test': 'for finitely generated Z_ell modules: the three printed zero-map tests agree after removing torsion/localizing; the integral lattice quotient is not identified with its Q_ell span',
'lem:curve-middle-projector': 'for a pointed smooth projective curve over the stated field: the integral outer and middle Chow projectors are orthogonal idempotents, and removing the outer components preserves the degree-zero family; no zero-cohomology-to-zero-P inference follows',
'prop:inverse-nilpotence-scope': 'under the explicitly stated numerical splitting and nilpotence hypotheses, or the separately stated polynomial-endomorphism hypotheses: denominator clearing constructs the inverse on the actual P groups; the hypotheses are not proved for every geometric bijection',
'eq:abelian-parameter-square-subgroup': 'for the stated integral ordinary-Chow relation: the subgroup generated from abelian-parameter Albanese kernels equals A*A in both directions; its equality with every variety’s Albanese kernel is not proved',
'prop:rectangle-characteristic-zero-scope': 'in characteristic zero of positive transcendence degree: the universal abelian-kernel premise fails by the stated GGP/genus-two/base-change argument; the conditional Qbar converse remains open',
'eq:algebraic-homological-griffiths': 'over C with rational cycle coefficients: the algebraic quotient maps to the rational cohomological image with Griffiths kernel; a rational image in Q_ell cohomology is not its Q_ell-linear span',
'ex:albanese-numerical-factor': 'on the stated complex sixfold an algebraically trivial class times a homologically, hence numerically, trivial class survives in P tensor Q; the numerical-factor strengthening is false',
}

LEAF_STATUS = {
'010':('definition','N is the subgroup generated by Albanese-kernel evaluations; integral independence of the stated parameter classes is proved over algebraically closed k'),
'011':('proved','under the explicit algebraically closed-field convention: the endpoint/projectivity issues and integral parameter-independence assertions hold; no arbitrary-base-field extension is claimed'),
'012':('proved','the generated relation is graded, contains rational equivalence and permits one product-parameter presentation for any finite sum'),
'013':('proved','N is stable under the stated proper pushforwards, smooth-variety pullbacks and correspondences; exterior products, intersections and the projection formula descend'),
'015':('proved','Albanese equivalence implies algebraic equivalence in the stated parameter category'),
'016':('proved','when rational and algebraic equivalence coincide, N adds no new equivalence; this includes the stated point, projective spaces and complete flags using their cited Chow formulas'),
'017':('proved','for smooth projective X over algebraically closed k, the zero-cycle subgroup is ker(degree,Alb); after a base point the full quotient is Z plus Alb(k)'),
'018':('proved','in codimension one over algebraically closed k, N^1=0 via the reduced Picard/Albanese factorization, including positive characteristic'),
'020':('false','the universal identification with rational equivalence, and universal rational vanishing of curve rectangles, are false over C; the ordinary-Chow counterexample is in prop:ordinary-chow-rectangles'),
'021':('proved','P is divisible and both internal and external alg-times-alg, and alg-times-usual-tau, products vanish modulo N'),
'022':('false','the proposed alg-times-numerically-trivial vanishing is false; ex:albanese-numerical-factor gives the counterexample, while prop:albanese-rectangle retains the valid usual-tau hypothesis'),
'023':('definition','evaluation factors through the degree–Albanese object, with the proved pointed component u_Z:Alb(Y)(k) to P^i(X); the constant and degree-zero targets are distinct'),
'024':('proved','the actual integral family depends only on the usual-tau class; both printed proof methods retain the multiplier and avoid canonical division'),
'025':('proved','an integral cycle U realizes [m] on Alb(Y) for some positive integer m, and realizes the family on the Albanese after that multiplier; m=1 and prime-to-characteristic m are not asserted'),
'027':('proved','equal Albanese sums give equality modulo the parameter relation; the cancelled equality of unqualified cycles is not restored'),
'028':('known','the ordinary integral curve/abelian parameter theorem is known and cited; its quotient-class consequence is proved without asserting that curves generate the N ideal'),
'029':('definition','an algebraic-multiple family must first satisfy degree–Albanese factorization, then have one represented positive multiple; actual integral cycle families satisfy both conditions'),
'030':('false','unrestricted set-map saturation is false by the displayed nonconstant P1 to E[2] map; saturation is proved only for the already relation-respecting homomorphisms in prop:algebraic-multiple-family-category and lem:divisible-domain-multiplier'),
'031':('proved','the relation-respecting algebraic-multiple families form a subgroup and are contravariant in parameters and covariant for the stated integral target correspondences'),
'032':('proved','a chosen base point splits a family into a constant and an algebraic homomorphism on Alb(Y); point differences generate Alb(Y), without point-surjectivity of Y(k)'),
'033':('definition','algebraic P-group homomorphisms are actual homomorphisms represented after a positive integer; their composition is proved, and finite sums are adjoined formally'),
'034':('false','an arbitrary rational correspondence need not act additively on the integral P group: half the elliptic diagonal cannot give 2u=id; ex:integral-point-division supplies the counterexample and prop:pointgroup-algebraic-multiple gives the corrected criterion'),
'035':('open','inverse closure for arbitrary bijective algebraic higher-P group maps remains open; prop:algebraic-multiple-inverses proves the abelian/polynomial cases and prop:inverse-nilpotence-scope proves the explicit numerical-split/nilpotent cases; no geometric bijection counterexample is claimed'),
'036':('proved','for an actual integral family and i+j=dimX+1, the complementary transpose descends to P^j(X) to A-dual(k); no arbitrary P-to-P transposition is inferred'),
'037':('false','the unrestricted denominator-cleared transpose bijection is false: cor:general-p-transpose-fails and ex:ordinary-frobenius-duality exhibit the distinct obstructions; prop:integral-family-transpose and the stated point-group criteria are the corrected assertions'),
'038':('false','general P-to-P representative-independent transposition is false even after rationalization by cor:general-p-transpose-fails; the realized abelian-source direction remains valid'),
'039':('proved','for actual integral u_Z=0 and ell invertible, the correctly graded integral cylinder is zero; both uniform-specialization and characteristic-zero Abel–Jacobi methods are printed'),
'040':('proved','for finitely generated Z_ell modules the stated zero-map tests agree, while the torsion-free lattice quotient remains distinct from its Q_ell span'),
'041':('proved','the transpose degree shift is2i-2dimX, so the source degree for target H1 is2(dimX-i)+1; the shortened erroneous exponent is corrected'),
'042':('known','the generating-curve H1 consequence is known and cited at known:generating-curve-hone: integral Z_ell for ell invertible and integral Betti over C; no finite-coefficient injection or point-surjectivity is asserted'),
'043':('known','the classical pointed-curve projector formulas are known and cited; lem:curve-middle-projector proves the integral identities and normalization in the stated arbitrary-characteristic scope, without the unfinished cohomology-to-P inference'),
'044':('false','the ordinary zero-cylinder to zero-family converse is false over C, even rationally, by thm:albanese-sixfold-family and thm:effective-albanese-sixfold'),
'045':('proved','over C ordinary Abel–Jacobi kills N and factors through P to its algebraic intermediate-Jacobian target; injectivity and representability of P are not inferred'),
'049':('definition','the letter uses cycles modulo algebraic equivalence tensor Q; the proved Griffiths-kernel sequence distinguishes this from the rational cycle-class image, with the known Clemens input cited'),
'063':('false','the universal usual-tau triviality of homologically trivial cycles is false already for the stated smooth projective characteristic-zero counterexamples in prop:numerical-tau-obstruction; no absent singular formulation is recovered'),
'064':('proved','the three bounded-K0 descriptions are equivalent with a common source and finitely many Hilbert polynomials; finite Hilbert polynomials alone are insufficient'),
'065':('proved','bounded universal kernels have a common generator after a possibly different twist; using the original twist without justification is corrected'),
'066':('open','the bounded-cycle to bounded-filtered-K-lift equivalence remains open without an exact K-equivalence definition and bounded lifting proof; prop:bounded-cycle-consequences, eq:integral-leading-chern and cor:leading-k-surface prove only the displayed positive arrows and endpoint'),
'067':('proved','a fixed effective translate and finitely many numerical classes give bounded cycle representatives, using the cited bounded-degree Chow parameter spaces'),
'068':('proved','a specified bounded filtered-K0 lift gives factorial Chern realizations, and such bounded realizations give finitely many numerical classes; no integral factorial cancellation is made'),
'069':('open','the general integral K-equivalence definition and bounded lifting theorem remain missing; the surface endpoint is proved, and SOURCE001 curve-parameter local/rational lifting does not establish the general assertion'),
'071':('proved','the stated quotient rectangle identities and ordinary-Chow six-condition equivalence hold with their exact equivalence-relation and ground-field hypotheses; uncertain manuscript decorations are not adjudicated'),
'072':('proved','for an abelian variety, additivity of a to [a]-[0] makes this section the inverse of Alb; the arbitrary-X converse is a different open assertion'),
'074':('known','Roitman’s prime-to-characteristic torsion comparison and Milne’s characteristic-primary comparison are known and separately cited; existence of a regular quotient does not identify its entire Chow source'),
'077':('proved','under the rational-base/product-exceptional-divisor hypotheses, the generic-fibre formula uses CH^(i-1)(C); the source shift i-dimS is valid only when dimS=1'),
'078':('proved','under those same rational-base hypotheses, closure, exceptional localization and descent from k(S) give the generic-fibre generation formula; no arbitrary-base or closed-fibre uniformity is asserted'),
'080':('known','the numerical/Euler/usual-tau line-bundle criterion is known and cited at known:numerical-divisor-criterion; its all-cycle extrapolation is false by prop:numerical-tau-obstruction, and the Euler test must use every coherent sheaf'),
'081':('false','the universal finite-family description of numerically trivial Chow classes is false by the stated K3/Mumford obstruction; prop:finite-family-numerical-consequences proves its conditional consequences only'),
'082':('proved','under the explicit finite-type relative-cycle family premise, numerical equals usual tau and the quotient modulo algebraic equivalence is finitely generated; the unconditional premise is false in the cited surface case'),
'083':('open','identifying the entire algebraically trivial Chow group with its universal regular representative under the manuscript conditions remains open; known:regular-representative-dimension and prop:finite-family-numerical-consequences do not supply the missing kernel control'),
'084':('open','the arbitrary-X rectangle-to-Albanese converse remains open over Qbar and the specified further positive-characteristic cases; prop:ordinary-chow-rectangles, eq:abelian-parameter-square-subgroup and prop:rectangle-characteristic-zero-scope prove the listed equivalences, subgroup identity, finite-field case and characteristic-zero restriction'),
}

CANONICAL_DEFINITIONS = {'CH02-D01','CH02-D02','CH02-D03','CH02-D07','CH02-D08','CH02-D10','CH02-D11','CH02-D12','CH02-D14','CH02-D16','CH02-D18','CH02-D19','CH02-D20','CH02-D21','CH02-D23','CH02-D25','CH02-D27','CH02-D30','CH02-D31','CH02-APD-01','CH02-APD-02','CH02-APD-03','CH02-APD-04'}
CANONICAL_BOUNDARIES = {'CH02-D13','CH02-D15','CH02-D17','CH02-D22'}
DEFINITIONS={
'CH02-D01':'k is algebraically closed, Chow groups are integral, and usual-tau triviality means that a positive multiple is algebraically trivial',
'CH02-D02':'a family evaluates v by p_X*(Z times p_T*v); its parameter kernel consists of degree-zero cycles killed by the ordinary Albanese',
'CH02-D03':'N is the sum of those parameter-kernel images; A_Alb=CH/N and P=CH_alg/N, with the degree component retained separately',
'CH02-D07':'for a pointed abelian parameter, u_Z(a) is the class of Z_a-Z_0 in P',
'CH02-D08':'an algebraic-multiple point family first factors through the degree–Albanese object and then has one positive integer multiple represented by an integral cycle',
'CH02-D10':'the complementary integral transpose uses i+j=dimX+1 and has Picard-valued target A-dual(k)',
'CH02-D11':'regularity requires the maps induced by algebraic cycle families to be morphisms to the abelian target; it is additional to being an abstract homomorphism on P',
'CH02-D12':'an algebraic representative is universal among regular homomorphisms from CH_alg to abelian varieties',
'CH02-D14':'the Galois cocycle of a family is rho(Z_(g t0)-Z_t0), and the corresponding family map uses rho(Z_t-Z_t0); components and choice of target torsor are retained',
'CH02-D16':'the codimension-i transpose on an n-fold shifts realization degree by2i-2n, and the cylinder to H1 starts in degree2(n-i)+1',
'CH02-D18':'Bloch’s ell-primary torsion map has the stated Q_ell/Z_ell cohomological target, with ell invertible; it is not automatically an intermediate-Jacobian lattice quotient',
'CH02-D19':'the full morphic, finite coniveau Walker, and ordinary algebraic intermediate Jacobians are three different targets over C',
'CH02-D20':'the support-sequence mixed-Hodge boundary defines the cited Walker construction; its Jacobian functor has the printed right-exact, not left-exact, scope',
'CH02-D21':'Lawson homology is defined by the homotopy groups of cycle spaces, and its inductive mixed-Hodge Jacobian is the full morphic target',
'CH02-D23':'the split quadric, difference of its two planes, geometric-generic degree14 hypersurface with one normalized coefficient and65891 independent remaining coefficients, and its restricted cycle are the specified effective data',
'CH02-D25':'bounded K0 subsets are represented using the stated finite-type vector-bundle families on the fixed projective variety',
'CH02-D27':'the support filtration on K0 is indexed by codimension and receives the leading cycle map CH^i to gr_F^i K0',
'CH02-D30':'the book explicitly uses usual tau, although the manuscript’s symbol is undefined; no other tau convention is silently substituted',
'CH02-D31':'the rational algebraic quotient is (CH/CH_alg) tensor Q and differs from the rational realization image by the Griffiths kernel',
'CH02-APD-01':'ordinary and semiabelian parameter kernels and each allowed parameter category are distinguished before the integral equality theorem',
'CH02-APD-02':'H_T is degree-zero Suslin homology and K_T is its ordinary-Albanese kernel, with the boundary-torus convention explicit',
'CH02-APD-03':'the large one-motivic reflection of the Chow sheaf uses Z[1/e] in characteristic exponent e and Z in characteristic zero; its connected part is a sheaf kernel, not an asserted finite-dimensional variety',
'CH02-APD-04':'D is the ordinary Abel–Jacobi kernel on P; Saito’s integral adequate products A*H and the zero-cycle closure <H*H>_0 are separately defined',
}
KNOWN_SCOPES={
'known:regular-representative-dimension':'for the stated smooth projective X over an algebraically closed field, a surjective regular homomorphism has a miniversal cycle of positive degree, and an algebraic representative exists exactly when dimensions of surjective regular targets are bounded',
'known:regular-family-torsor':'over any field K, a Galois-equivariant regular homomorphism on a smooth proper X and a family over a nonempty smooth geometrically connected T determine the stated abelian torsor and map; sums give Baer sums',
'known:two-quadrics-rationality':'over an arbitrary field, the stated smooth intersection of two quadrics in P5 is rational exactly when it has a rational line; the alternate ACMV proof keeps its separate field restrictions',
'known:numerical-divisor-criterion':'for a line bundle on the stated proper scheme over an algebraically closed field, numerical triviality, usual tau and the Euler equality for every coherent sheaf are equivalent',
'known:clemens-quintic':'a very general smooth complex quintic threefold has an infinite-dimensional rational Griffiths group; specified coefficients and a Qbar example are not inferred',
'known:generating-curve-hone':'a pointed smooth projective generating curve gives integral H1 injection, Z_ell for ell invertible and integral Betti over C; no finite-coefficient injection is asserted',
}

def joined_labels(labels):
    return ', '.join(labels) if labels else 'the exact recorded documentary locator'

def part_math_status(part, known_by_id, canonical_by_id, leaf_by_id, primary_credit_parts):
    pid=part['part_id']; decision=part['decision']; labels=part['labels']
    at=joined_labels(labels)
    if decision in ('later','later_pending'):
        return 'pending current review at '+part['home']+'; inherited checks retained; exact obligation: '+part['scope'].split('Source-specific disposition:')[-1].strip()
    if decision in ('documentary','documentary_only'):
        return 'documentary record, not a theorem; '+part['scope'].split('Source-specific disposition:')[-1].strip()
    if pid in known_by_id:
        k=known_by_id[pid]
        if k['primary_match_status']=='matched opened primary at recorded scope':
            return 'known, cited: '+k['statement_and_hypotheses']+' Exact source: '+k['exact_primary_locator']+'. Printed at '+at+'.'
        return 'known, cited consequence; proved short formal deduction: '+k['statement_and_hypotheses']+' Inputs: '+k['exact_primary_locator']+'. Printed at '+at+'.'
    if pid.startswith('CH02-LEAF-'):
        n=pid[-3:]
        if n not in LEAF_STATUS:
            raise AssertionError(('unclassified mathematical leaf',pid,decision))
        typ,text=LEAF_STATUS[n]
        # Two exact indexed saturation witnesses are counterexamples, whereas the
        # restricted positive statement has its own separately mapped row.
        if decision=='source_question_answered_or_claim_corrected_negatively' and n=='029':
            typ='false';text='unrestricted set-map saturation is false by the displayed P1 to E[2] counterexample; relation-respecting saturation is proved in the corrected algebraic-multiple category'
        prefixes={'proved':'proved: ','false':'false as stated: ','known':'known, cited: ','open':'open: ','definition':'definition/convention recorded; '}
        return prefixes[typ]+text+'. Labels: '+at+'.'
    if pid in CANONICAL_DEFINITIONS:
        return 'definition/convention recorded: '+DEFINITIONS[pid]+'. Labels: '+at+'. No separate theorem is asserted by this definition row.'
    if pid in CANONICAL_BOUNDARIES:
        if pid=='CH02-D17':return 'known, cited: the generating-curve H1 injection with integral Z_ell, ell invertible, and integral Betti coefficients over C; no point-surjectivity or finite-coefficient injection. Label: known:generating-curve-hone.'
        if pid=='CH02-D13':return 'known, cited: a miniversal cycle realizes a positive multiplier; this does not assert a degree-one universal cycle. The multiplier-one question remains pending at its separate Chapter8 home. Label: known:regular-representative-dimension.'
        if pid=='CH02-D15':return 'known, cited: the two-quadrics line criterion at the stated arbitrary-field scope; the alternate ACMV proof keeps its separate field restrictions. Label: known:two-quadrics-rationality.'
        return 'proved: an individual point in the finite Walker-comparison kernel does not by itself give a nonzero whole abelian family with zero cylinder, since a connected abelian variety has no nonconstant homomorphism to a finite group. Labels: '+at+'.'
    if decision=='mixed_current_and_later':
        proved=['proved '+PROVED_SCOPES[l]+'.' for l in labels if l in PROVED_SCOPES]
        cited=['known, cited: '+KNOWN_SCOPES[l]+'.' for l in labels if l in KNOWN_SCOPES]
        return ' '.join(cited+proved)+' Pending current review for the distinct later clauses at '+part['home']+'; inherited checks retained. '+part['scope'].split('Source-specific disposition:')[-1].strip()
    if 'gap' in decision:
        return 'open: the general integral bounded-K-equivalence/lifting assertion; proved clauses are the exact boundedness, factorial and conditional finite-family consequences at '+at+'. '+part['scope'].split('Source-specific disposition:')[-1].strip()
    if decision=='known_primary':
        atoms=[known_by_id['CH02-KNOWN:'+s] for s in primary_credit_parts.get(pid,[])]
        if atoms:
            return 'known, cited: '+' | '.join(k['statement_and_hypotheses']+' Source: '+k['exact_primary_locator'] for k in atoms)+'. Printed at '+at+'.'
        assert any(l in KNOWN_SCOPES for l in labels),(pid,labels)
        return 'known, cited: '+' | '.join(KNOWN_SCOPES[l] for l in labels if l in KNOWN_SCOPES)+'. Printed at '+at+'.'
    proofs=[PROVED_SCOPES[l] for l in labels if l in PROVED_SCOPES]
    if pid.startswith('CURRENT:'):
        assert len(proofs)==1,(pid,labels)
        return 'proved '+proofs[0]+'. Label: '+at+'.'
    if not proofs:
        # These are known-input definitions/bridges rather than a new current proof.
        assert all(l.startswith(('known:','eq:bloch-torsion','eq:morphic-walker')) for l in labels),(pid,labels)
        return 'known, cited: the exact input or construction stated at '+at+'; its hypotheses and opened source locators are retained in the individual literature atoms.'
    return 'proved '+ ' | '.join(proofs)+'. Labels: '+at+'.'

def row_math_status(row, parts, known_by_id, canonical_by_id, leaf_by_id, primary_credit_parts):
    out=[]
    for p in parts:
        if row['row_id']=='IDX-00808' and p['part_id']=='CH02-LEAF-030':
            s='proved: saturation holds in the relation-respecting ambient group of actual homomorphisms; the unrestricted set-map counterexample does not refute this restricted statement. Labels: prop:algebraic-multiple-family-category; lem:divisible-domain-multiplier.'
        elif row['row_id']=='IDX-03523':
            s='proved counterexample: unrestricted set-map saturation is false, witnessed by the displayed nonconstant P1 to E[2] map; the corrected relation-respecting category is in prop:algebraic-multiple-family-category.'
        elif row['row_id']=='IDX-00562':
            s='proved: every actual integral cycle family satisfies both algebraicity conditions, degree–Albanese factorization and representability after one positive multiplier. Labels: prop:albanese-parameter-multiplier; prop:algebraic-multiple-family-category.'
        elif row['row_id']=='IDX-03358':
            s='known, cited: Bloch1979 Theorem4.2 gives the prime-to-characteristic torsion Albanese comparison in the stated smooth projective algebraically closed-field setting; no characteristic-primary assertion is attributed to that theorem.'
        elif row['row_id']=='IDX-00517':
            s='known, cited: the all-torsion Albanese comparison in the stated smooth projective algebraically closed-field setting combines the separate prime-to-characteristic theorem with Milne1982 Theorem0.1 for the characteristic-primary part.'
        elif row['row_id']=='IDX-03357':
            s='known, cited: a universal regular quotient exists in the stated representative cases, but its universal property alone does not identify its entire CH_alg source; the missing kernel-control assertion is not promoted. Label: known:regular-representative-dimension.'
        else:s=part_math_status(p,known_by_id,canonical_by_id,leaf_by_id,primary_credit_parts)
        if s not in out:out.append(s)
    status=' ; '.join(out)
    if any('editorial' in p['witness_limit'] for p in parts):
        status+=' Witness limit: this status concerns the exact-ID editorial lead only; the original item body remains absent.'
    elif any('original' in p['witness_limit'] and ('absent' in p['witness_limit'] or 'unavailable' in p['witness_limit']) for p in parts):
        status+=' Witness limit: the retained indexed statement is adjudicated; the missing full original body is not claimed recovered.'
    return status,out
