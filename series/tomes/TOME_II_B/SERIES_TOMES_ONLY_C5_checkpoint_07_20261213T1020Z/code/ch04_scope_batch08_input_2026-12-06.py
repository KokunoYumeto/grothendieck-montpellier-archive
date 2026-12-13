#!/usr/bin/env python3
"""Frozen content decisions for exact historical units U0486--U0585."""
from pathlib import Path
import json
import subprocess
import sys

B=Path(__file__).resolve().parents[1]
items=[]
def a(n,home,role,reason):
    items.append({'unit_id':f'U{n:04d}','home':home,'role':role,'reason':reason})
def f(n,home,target,reason=''):
    a(n,home,'historical quotation fragment',f'Exact quotation fragment retained, not an independently formulated theorem. Same-occurrence statement U{target:04d} supplies its documentary context; that contextual association is not mathematical equality. '+reason)

a(486,'Chapter4 historical dictionary','missing-definition boundary','The range supplies no A-D definitions. Proposed assignments from absent cote16 remain external and differ in certainty; do not manufacture a complete dictionary.')
f(487,'Chapter4 / Chapter12 finite-error distinction',488)
a(488,'Chapter4; Chapter12 cycle restrictions','quantifier/scope correction','Universal implications over all varieties and products differ from a fixed-X implication; integral or finite-error cycle-group maps are finer than either cohomological formulation.')
f(489,'Chapter9; Chapter4 rational operator comparison',490)
a(490,'Chapter9; Chapter4 known-input comparison','rational relative-motive scope','Retain all appended occurrences: Beauville CH_s^p uses exponent g-2p+s; Kunnemann concerns rational relative Chow motives over the stated smooth quasi-projective base and polarized abelian scheme. Neither gives whole-Chow surjectivity at the unshifted exponent.')
f(491,'Chapter4 / Chapter12 / Chapter13',492)
a(492,'Chapter4; Chapter12; Chapter13','cohomology-versus-cycle boundary','Cohomological Hard Lefschetz and global invariant cycles do not themselves give algebraic inverse correspondences, integral Chow finite-error bounds or canonical local complements. These are three separate unproved upgrades.')
a(493,'Chapter12 local cycles; Chapter10 singular formalism boundary','historical programme scope','Local punctured-space/vanishing-cycle questions retain regular X,Y. Neither the cone nor the cancelled cd argument establishes a singular correspondence formalism.')
f(494,'Chapter8; Chapter12',495)
a(495,'Chapter8 intermediate Jacobians; Chapter12 local conjectures','cover/reading metadata','Cover grouping, uncertain Jac.inter/intr transcription and marginal101 are documentary facts. No mathematical statement or numerical count is supplied.')
f(496,'Chapter4 operator normalizations',497)
a(497,'Chapter4 operator algebra','three retained normalization formulations','Preserve all appended formulations: e raises; classical f has a(r-a+1), h has2a-r; inverse lowering has coefficient1. Rational Casimir/weight projectors give matrix blocks, while integral symplectic exterior powers can retain factor2. Rational conversion and integral obstruction are distinct.')
f(498,'Chapter6 motivic Galois; Chapter5 realizations',499)
a(499,'Chapter6; Chapter5','known-input comparison with coefficients','Nori/Ayoub comparison uses a field embedded in C and the specified coefficient PID and identifies degree-zero Betti Hopf data. All appended variants retain those hypotheses; no disappearance of higher derived structure or motivic t-structure follows.')
f(500,'Chapter5; Chapter6',501)
a(501,'Chapter5 pure motives; Chapter6 groups','motivated-versus-algebraic boundary','Arapura rational pure Nori/Andre comparison has fixed Betti embedding. The mixed pro-unipotent kernel and pure pro-reductive quotient are retained. Equality with algebraic-cycle homological motives would additionally require algebraicity of all motivated classes.')
f(502,'Chapter5; Chapter2',503)
a(503,'Chapter5 numerical motives; Chapter2 equivalences','semisimplicity and realization scope','All appended statements preserve characteristic-zero coefficients, the homological-to-numerical quotient and the separate condition for a Weil realization to descend. The manuscript N means cycles modulo algebraic equivalence; nilpotence is not vanishing. No unconditional identification of equivalences or unspecified M.')
f(504,'Chapter5; Chapter6',505)
a(505,'Chapter5; Chapter6','historical construction boundary','M is already assumed; Tate, tensor-finite and Artin-Tate subcategories are formed inside it. This is not a construction of M from a universal Lefschetz correspondence ring.')
f(506,'Chapter9; Chapter4',507)
a(507,'Chapter9 Fourier/Lefschetz; Chapter4 comparison','known rational actions','Beauville Cartan sum(i-g)pi_i and Kunnemann h^i(A) to h^(2g-i)(A)(g-i) both retain rational coefficients, degree shift and Tate twist; do not identify their actions with an unshifted Chow assertion.')
a(508,'Chapter4 historical dictionary','unavailable-definition gate','Package has no A-D definitions. Proposed A to printedA and C to printedB use actual maps; draft B/D independent definitions remain unresolved.')
f(509,'Source provenance; projectivity appendix',510)
a(510,'Source provenance; projectivity appendix pending witness','truncated contextual sentence','The retained sentence stops after recycled projectivity. It classifies a reused page only; no complete mathematical assertion, original authorship or Chapter4 theorem is recovered.')
a(511,'Source provenance / Chapter4 historical apparatus','scan inventory metadata','48 retained scans and omitted numbers, handwritten/reused counts and archive sequence convention are metadata. The entry says it includes proofs A-D and a lettering table; this unit displays none of those proof bodies and does not establish them.')
a(512,'Source provenance / Chapter4 historical apparatus','search-log evidence limit','Earlier search found weight/polarization/Tate pages, not local A-D definitions or an operator-ring construction. This is a report of that search, not present primary reading.')
a(513,'Chapter7 / Chapter13 source apparatus','historical search scope','Earlier CM/Frobenius search separates Kummer/anabelian additions from manuscript and disclaims LM6A.22/general-standard-conjecture solutions; preserve those limits.')
a(514,'Chapter4 / Chapter5 / Chapter9 known-input apparatus','bibliographic access metadata','Earlier bibliography/locators/access levels for Jannsen, Grothendieck, Kleiman, Beauville and Kunnemann are inherited receipts, not newly opened primary proofs.')
f(515,'Chapter6 commutative Tannakian groups',516)
a(516,'Chapter6; Chapter7 CM comparison','finite commutative Tannakian hypotheses','Group is commutative of multiplicative type over Q and has a finite faithful polarized object. Do not extend the argument to arbitrary motivic groups or omit polarization.')
f(517,'Chapter4 positivity programme; Chapter16 pencils',518)
a(518,'Chapter4; Chapter16','unresolved research route','Reduction of Hodge-type positivity to divisors via blowups/pencils is posed as investigation. Both route and singular-fibre corrections are unstated; this is not a reduction theorem.')
f(519,'Chapter4 historical dictionary',520)
a(520,'Chapter4 historical dictionary','missing witness qualification','A-D dictionary reports absent cote16 definitions; operational proposals stay attached to that unavailable witness, not promoted to definitions on this page.')
f(521,'Chapter4 historical dictionary',522)
a(522,'Chapter4 historical dictionary','partially secured letter mapping','A is algebraic Hard Lefschetz and C is inverse-Lefschetz algebraicity in cote16/044-049. B to printedD and D to printedC are contextual only; C(X) also denotes a cycle-class vector space. Preserve the notation collision.')
f(523,'Chapter4 historical dictionary',524)
a(524,'Chapter4 historical dictionary','definition-based separation','Identify letters by actual definitions and implications; algebraic Lefschetz, inverse Lefschetz, equivalence comparison and Kunneth projectors remain four distinct assertions.')
f(525,'Chapter4 historical dictionary',526)
a(526,'Chapter4 historical dictionary','operational mapping with unresolved pair','DraftC is algebraicity of inverse/normalized lowering and printedB; draftA is algebraic HL. DraftB/equivalence and draftD/Kunneth identifications are contextual inferences, not independent supplied definitions.')
f(527,'Chapter4 historical dictionary',528)
a(528,'Chapter4 historical dictionary','operational dictionary occurrence','Retain this occurrence separately: A to printedA, C to printedB operationally; B to printedD and D to printedC remain uses-based inferences because exact definitions are missing.')
f(529,'Chapter6 Lie/group theory',530)
a(530,'Chapter6 algebraic/Tannakian groups','analytic group assertion','Claim concerns multiplicity of eigenvalue1 in the adjoint action and generation by a relevant analytic neighborhood for connected real/complex groups. It is not a Lefschetz theorem; exact neighborhood/context must accompany any standalone use.')
f(531,'Chapter6; Chapter10 fundamental-group comparison',532)
a(532,'Chapter6; Chapter10','definition plus proposed comparison','Discrete motivic group is defined as Aut-tensor(xi)=G_xi(Z); comparison with topological pi1 is proposed, not established here. Integral points and group-scheme objects must remain distinct.')
f(533,'Chapter5 numerical/homological motives',534)
a(534,'Chapter5; Chapter2','conditional radical theorem and wording gate','Under algebraic Kunneth projectors, use the precise Jannsen homological-to-numerical Jacobson-radical/nilpotence setting. The final literal phrase rationally trivial correspondences is ambiguous (rational equivalence zero is already zero in Chow); do not silently replace it by a stronger general Chow nilpotence assertion.')
f(535,'Chapter5 finite-field projectors; Chapter11',536)
a(536,'Chapter5; Chapter11; Chapter4 known-input boundary','finite-field projector theorem scope','Smooth projective finite-field Frobenius/Weil results give rational algebraic Kunneth projectors and characteristic-polynomial statements for suitable correspondences. This is not full B over arbitrary positive-characteristic fields.')
f(537,'Chapter4 operator normalizations',538)
a(538,'Chapter4','explicit rational string operators','For indices0 through m retain E, unit-step Lambda, classical coefficient j(m-j+1)F and Cartan2j-m with all three brackets. Conversion is rational and on positive string indices; no integral inverse is asserted.')
f(539,'Chapter4; Chapter6 action comparison',540)
a(540,'Chapter4; Chapter6','P1 negative control and equivariance','P1 Lefschetz SL2 moves the unit and cannot factor through the Tate representation diag(1,z). Conjugation weights z,z^-1 and the Tate-twisted map h0 to h2(1) remain equivariant. Do not confuse representation factorization with conjugation compatibility.')
f(541,'Chapter6 grading character; Chapter4',542)
a(542,'Chapter6; Chapter4','cocharacter normalization','Cohomological w(t) and Lefschetz lambda(t) differ by scalar t^-d and have equal endomorphism conjugation. Character of Q(-1) composed with w is t^2, not t; retain the factor2.')
f(543,'Unidentified recycled source; Chapter10 possible comparison',544)
a(544,'Unidentified recycled source; no Chapter4 theorem assignment','unavailable mathematical setup','Anonymous reused English page has polynomial-degree induction/direct-image comparison under modification, but variables, hypotheses, author and source are unidentified. Preserve it as unresolved provenance rather than a theorem.')
f(545,'Chapter5; Chapter6',546)
a(546,'Chapter5; Chapter6','historical construction limit','Motivic categories, automorphism groups and comparison functors are used, not constructed from Lefschetz operator rings.')
f(547,'Chapter6; Chapter7; Chapter4 negative control',548)
a(548,'Chapter6 / Chapter7; Chapter4 action distinction','elliptic action negative control','Lefschetz sl2 on H1(E) is zero, while non-CM Mumford-Tate derived SL2 has its standard representation. The product of two elliptic curves needs separate nonisogeny hypotheses; do not infer them from this comparison.')
f(549,'Chapter6; Chapter4',550)
a(550,'Chapter6; Chapter4','period action distinction','Nontrivial SL2 in the normalized elliptic period problem is not Lefschetz sl2 on H1; exact period setup remains external to this short statement.')
f(551,'Chapter6; Chapter4',552)
a(552,'Chapter6; Chapter4','explicit elliptic countercontrol','H3 and H^-1 vanish and Cartan weight is0 on H1(E), whereas non-CM Mumford-Tate derived SL2 acts nontrivially. No equality of the two groups/actions follows from the shared notation.')
f(553,'Chapter5; Chapter6',554)
a(554,'Chapter5; Chapter6','comparison versus cycle algebraicity','Chosen embedding/PID Nori-Ayoub comparison and rational motivated pure comparison do not make all motivated projectors or inverse Lefschetz operators algebraic cycles.')
f(555,'Chapter5; Chapter6',556)
a(556,'Chapter5; Chapter6','programme comparison scope','Nori/Ayoub reconstruction and pure rational Nori/Andre comparison address part of realization programme; no unspecified M identification or full standard conjecture is claimed.')
f(557,'Chapter5; Chapter6',558)
a(558,'Chapter5; Chapter6','coefficient and motivated-cycle conditions','Keep chosen complex embedding/PID for Hopf comparison, rational coefficients for Arapura and motivated correspondences for Andre. Replacing them by algebraic cycles is an additional standard-conjecture issue.')
f(559,'Chapter5; Chapter2; Chapter4',560)
a(560,'Chapter5; Chapter2; Chapter4 conditional input','semisimplicity quotient control','Numerical motives are semisimple with characteristic-zero coefficients. Descent of Weil realization requires numerical correspondences to have zero cohomological action; manuscript homological semisimplicity uses separate Lefschetz/positivity hypotheses.')
f(561,'Chapter5',562)
a(562,'Chapter5','known-input non-implication','Numerical semisimplicity does not unconditionally establish semisimplicity of the manuscript cohomological correspondence category.')
a(563,'Chapter5; Chapter2','base-field scope of numerical semisimplicity','Any base field with characteristic-zero coefficient theorem remains numerical; neither homological semisimplicity nor homological=numerical is supplied.')
f(564,'Chapter5; Chapter2',565)
a(565,'Chapter5; Chapter2','realization factorization condition','Homological correspondence quotient maps to numerical classes; numerical semisimplicity alone does not provide a Weil realization there. Equality of equivalences is the stated extra condition.')
a(566,'Chapter4 Gysin/selection input; Chapter13 lisse sheaves','complete conditional affine weak-Lefschetz lemma','Smooth affine pureD>=1 over algebraic finite field, closed-immersion functions and lisse sheaf; dense-open general hyperplanes including normalized lambda_M=1 have smoothD-1 or empty components and restriction on dual sheaf is iso belowD-1/injective atD-1. Retain all parameter/component/degree qualifiers; no Chow assertion.')
a(567,'Chapter4 actual Gysin trace remainder; Chapter13','complete source proposition','Smooth affine U/F_r, external tensor power, smooth codimension-one Y possibly empty and dual-sheaf weak Lefschetz. Exact all-n remainder uses geometric Frobenius and the actual Gysin kernel H_c^(D-1)(Y,F_k)(-1) to H_c^(D+1)(X,F_k). This is a trace identity, not a replacement by a guessed virtual summand; candidate prop:ch04-gysin-trace-remainder must preserve these definitions.')
for n,home,reason in [
 (568,'Chapter7 suppliers / Chapter16 axes, pending full witness','HD-R01 title mentions bounded product suppliers and cone correspondence; no hypotheses or conclusion are displayed.'),
 (569,'Chapter7 determinant suppliers / Chapter16, pending full witness','HD-S16 title says all determinant fourfolds over the same field; field/quantifiers/conclusion are absent.'),
 (570,'Chapter7 residual determinant sources, pending full witness','HD-S33 title says natural scalar A_m sixfold rank-nine sources are split; no definition of source or split condition is supplied.'),
 (571,'Chapter7 transfer/selection, pending full witness','D-E8-XFER-03 title mentions trivial characters and bounded component selection; no actual transfer statement appears.'),
 (572,'Chapter13 toric degeneration / Chapter7 residual factors, pending full witness','D-E8T-03 title names a rank-two toric boundary and anisotropic factor; no degeneration hypotheses or conclusion are present.'),
 (573,'Chapter7 determinant transfer, pending full witness','D-G24-04 title mentions algebraic determinant classes/transfer but supplies no mathematical declaration.'),
 (574,'Chapter7 effective degrees, pending full witness','D-UP-02 title names a uniform obstruction and finite degrees; the degrees and obstruction are not given.'),
 (575,'Chapter7 integral detectors, pending full witness','HD-E8Q5 title mentions degree costs/integral component; no coefficient/integrality conclusion is displayed.'),
 (576,'Chapter7 residual character positivity / Chapter16, pending full witness','SF-E832 title rejects compensation by a positive elliptic star; definitions and quantified assertion are unavailable.'),
 (577,'Chapter7 numerical effectiveness, pending full witness','SF-QC05 title names a numerical effective detector; no formula, scope or statement is supplied.')]:
 a(n,home,'title-only unresolved statement witness',reason+' Heading is fully read; body and proof are not. Suggested subject home is provisional, not equality or admission.')
a(578,'Chapter7 special residual plane; Chapter4 axes input','conditional two-dimensional algebraic-space assertion','Requires referenced embedded-axis setup, odd f, p congruent2 mod3, order3 automorphism lifting with polarization, Frobenius inversion, potential Tate rank2 and normalized semisimple eigenvalues1,-1. Preserve zero-or-entire-plane conclusion and positivity on actual classes. Definition of actual cycle field (base finite field versus geometric field) and referenced lattice setup must be supplied before standalone use; not all potential Tate classes are automatically algebraic.')
a(579,'Chapter16 geometric heights; Chapter4 selected-pencil input','conditional radical/positivity corollary','Only pencils selected by the cited axes theorem. Height on CH_hom of generic hypersurface is semidefinite and radical is image from blown-up ambient space. Do not extend to arbitrary axes or erase the actual Chow group and image condition.')
a(580,'Chapter4 axes selection; Chapter7 / Chapter11 CM input','HC_CM-conditional arbitrary-ambient axes','Assume HC_CM, dimension2r+2 r>=2, disjoint smooth connected r-fold centres with parity, fixed ampleH and sufficientlylarge t. Dense closed axes through centres have all-power conclusions for positive rational product polarizations, all ell and Tate. Actual algebraic Gysin kernel is projected-centre span; no all-ample/mixed-real assertion.')
a(581,'Chapter11; Chapter2; Chapter5 abelian-type motives','strong HC_CM-conditional Chow equivalence','Over finite field or its algebraic closure, geometric rational Chow motive must lie in thick rigid abelian/Artin tensor category. Retain actual CH_Q isomorphism to numerical cycles and integral torsion/tau equivalences; this is stronger than B/D and cannot be deduced from operator algebra alone.')
a(582,'Chapter4 primitive incidence; Chapter2 representatives; Chapter7 CM input','conditional incidence polarization','HC_CM, algebraicallyclosed positive-characteristic field, odd-dimensional abelianA, family class z with exact H1 tensor primitive realization and nondegenerate rational self-incidence isogeny. Polarizing class is (-1)^m/2 diagonal pullback, with rational ampleness; keep sign and half factor and standard incidence object assumptions.')
a(583,'Chapter7 determinant models; Chapter4 residual positivity input','conditional mixed residual models','Two specified relative blocks, odd ranks, Q(zeta3) order3 action, relative Betti polarizations, wholly algebraic positive determinant lines, relations(*) d3 and common algebraic projectors are all assumptions. Referenced theorem/relations need definition before standalone use; local forms alone do not suffice.')
a(584,'Chapter4 / Chapter7 lifting and lattice input','strong every-lift assertion','For smooth sufficientlyample double intersection in abelian sixfold, every smooth projective lift has relative Albanese embedding and stated freeness/base-change/Hodge-deRham/filtered-surjectivity/perfect-pairing properties. Ring R and lift conventions are inherited missing setup; do not replace every lift by one chosen embedding lift or regard this as ordinary cohomological HL.')
a(585,'Chapter4 ambient algebraic primitive block; Chapter11 Tate transfer','separate conditional positivity and Tate clauses','Algebraic selfadjoint projectors onto ambientU and primitive complement are cohomological operators here, not asserted Chow idempotents. Hodge standard on X^a sum polarization yields positivity on algebraic primitive ambient U^tensor a for positive product polarizations; separately ambient potential-Tate algebraicity gives Tate-spanning. Retain fixed coefficient prime, j-range and a0 convention; no arbitrary residual-block positivity.')

assert len(items)==100 and [r['unit_id'] for r in items]==[f'U{i:04d}' for i in range(486,586)]
p=B/'records/CH04_SCOPE_BATCH08_INPUT_2026-12-06.json'
if p.exists(): raise SystemExit('Append-only input already exists')
p.write_text(json.dumps({'batch':'08','read_evidence':'Complete untruncated exec output for U0486-U0585 on 2026-12-06 after exceptional recovery; 100 exact unit strings read. Titles/fragments are explicitly distinguished from complete statements; no proof bodies displayed. Source-informed documentary reader, no clean reproof status.','reviews':items},ensure_ascii=False,indent=2)+'\n')
subprocess.run([sys.executable,str(B/'code/ch04_scope_write_review_batch_2026-12-05.py'),str(p)],check=True)
