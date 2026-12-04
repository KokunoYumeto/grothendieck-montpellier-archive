"""Build the cycles contribution's result and check registers.
All statements below are newly worded summaries, not source transcriptions.
"""
from pathlib import Path
import json,re,csv
base=Path(__file__).parent
papers={r['key']:r for r in csv.DictReader(open('sources/ours/PAPERS.tsv'),delimiter='\t')}
R=[]
proved='proved and checked by an independent reading (source record)'

def add(id,statement,status,paper,locator,section,url='',identifier='',note=''):
    if paper in papers:
        m=papers[paper]
        if not identifier:identifier=m['hexagon_id'] or 'in preparation'
        if not url and m['hexagon_id']:url='https://hexagonmath.org/'+m['hexagon_id']
        ptitle=m['title']
    else:ptitle=paper
    R.append(dict(id=id,statement=statement,status=status,paper=ptitle,identifier=identifier,locator=locator,source_url=url,section=section,check_note=note,paper_key=paper))

def own(id,st,p,loc,sec,note=''):
    add(id,st,proved,p,loc,sec,note=note or 'Independent complete proof reading is reported by the supplied source; current checks have the narrower scope recorded in checks.json.')

def bg(id,st,p,loc,sec,url='',note=''):
    add(id,st,'proved (background)',p,loc,sec,url=url,note=note)

def definition(id,st,p,loc,sec,url=''):
    add(id,st,'definition',p,loc,sec,url=url)

C='sec:cycles';F='sec:fourier';I='sec:incidence';H='sec:heights';S='sec:surfaces';B='sec:brauer';T='sec:chowtests';L='sec:localcycles';FH='sec:formalheights';LS='sec:localsymbols'
p02='E_IIIA_02_HEIGHTS';p03='E_IIIA_03_INCIDENCE';p04='E_IIIA_04_SURFACES';p07='E_IIIA_07_LOCAL';p08='E_IIIA_08_CHOW';p09='E_IIIA_09_BRAUER';p10='E_IIIA_10_HEIGHTS'
kleiman='https://doi.org/10.1090/pspum/055.1/1265519'
bg('A001','Composition of algebraic correspondences acts as composition on cohomology, by triple-product intersection, proper pushforward and projection formula.','Classical correspondence calculus','Displayed composition and its projection-formula proof',C)
add('A002','Standard conjecture D: the natural map from algebraic cohomology classes to numerical classes is injective; its kernel is the intersection radical.','open conjecture','Kleiman, The standard conjectures','§5',C,url=kleiman)
add('A003','Lefschetz standard conjecture B: the inverses of hard Lefschetz are induced by rational algebraic correspondences.','open in general; known in stated classical cases','Kleiman, The standard conjectures','§4, Proposition 4-3',C,url=kleiman)
add('A004','Hodge standard conjecture: the signed primitive intersection form is positive on rational algebraic classes.','open in general; characteristic-zero and abelian cases proved','Kleiman, The standard conjectures; Milne 2026','§5; see root results R010–R012 for the 2026 abelian case',C,url=kleiman,note='General conjecture retained; no all-abelian openness claim. Root independently checks current primary sources.')
bg('A017','Hard Lefschetz for smooth projective varieties in Betti or prime-to-characteristic ell-adic cohomology.','Kleiman, The standard conjectures','p. 11, property (6)',C,url=kleiman,note='Cohomology restricted to the indicated theories; no claim made for an arbitrary axiomatic Weil theory.')
bg('A005','The normalized Poincare derived transform is an equivalence with composite (-1)*[-g].','Mukai, Duality between D(X) and D(Xhat)','Theorem 2.2, p.156',F,'https://doi.org/10.1017/S002776300001922X')
bg('A006','Rational Chow Fourier transform exchanges convolution and intersection, with the dimension sign, and squares to (-1)^g[-1]*.','Beauville, Quelques remarques sur la transformation de Fourier','Proposition 3, pp.243–244',F,'https://math.univ-cotedazur.fr/u/beauvill/pubs/fourier.pdf')
bg('A007','For an elliptic curve, Fourier sends [0] to 1 and 1 to -[0].','Mukai and Beauville Fourier transforms','Mukai Examples 2.6; Beauville Proposition 3; worked calculation',F,'https://doi.org/10.1017/S002776300001922X')
bg('A008','Codimension-two universal regular representatives exist and satisfy the stated separable base-change property.','Achter–Casalaina-Martin–Vial, A functorial approach to regular homomorphisms','Theorems 5.10 and 6.1, pp.113–114',I,'https://api.algebraicgeometry.nl/Article/19846/2023-1-003.pdf')
definition('A009','Integral incidence compatibility I_Z=u_Z^vee rho u_Z and the universal comparison q from the regular representative to the incidence quotient.','Beauville; Integral autoduality for Murre incidence','Beauville Definitions 3.4.1–3.4.2, Example 3.4.4(i), p.347; incidence paper §1',I,'https://www.numdam.org/item/ASENS_1977_4_10_3_309_0.pdf')
own('A010','The generic genus-three hyperelliptic Jacobian over the perfected seven-parameter field in characteristic five has no integral incidence-compatible autoduality on its codimension-two representative.',p03,'Theorem A',I)
own('A011','The translated Abel-curve family on this genus-three Jacobian has integral incidence homomorphism -2 times the principal polarization.',p03,'Lemma 3.1',I)
own('A012','The codimension-two algebraic representative of the specified generic Jacobian has dimension at most three.',p03,'Proposition 2.3; Lemmas 2.1–2.2',I)
own('A013','The even-sum six-dimensional F2 permutation representation of S7 is irreducible, excluding the degree-eight isogeny kernel forced by integral incidence.',p03,'Lemma 4.1 and proof of Theorem A',I)
bg('A014','Kahn admissible extensions compute geometric heights on geometrically algebraically trivial cycles.','Kahn, Refined height pairing','Definition 2.10, equation (2-9), Theorem 5.6(a)',H,'https://msp.org/ant/2024/18-6/ant-v18-n6-p01-p.pdf')
own('A015','An extension can be made vertical-orthogonal exactly when it annihilates the vertical radical; the corrected pairing is alpha beta minus a^t G^{-1}b.',p02,'Lemma 5.1',H)
own('A016','A codimension-two smooth blowup has Chow splitting by ambient pullback and exceptional pushforward; the same maps split cohomology.',p02,'Lemma 4.2',H)
own('A020','Every characteristic admits the displayed quadric pencil with zero generic cycle, signed ambient square two, and two local corrections equal to one.',p02,'Theorem A',H)
own('A021','For smooth-axis pencils and algebraically trivial generic restrictions, the height equals ambient intersection minus the basis-independent singular-fibre Gram corrections.',p02,'Theorem B',H)
own('A022','For Lefschetz pencils away from characteristic two, the vertical quotients are zero or rank one of square (-1)^m; the vanishing-space dichotomy gives the displayed height identities.',p02,'Theorem C',H)
own('A023','Incidence geometric height equals the Poincare biextension pairing divided by the miniversal multiplicity, with full finite-extension degree and no additional half.',p02,'Theorem D',H)
own('A024','For E^4 and every d=3e, e≥2, a specified separable double cover produces a corestriction-zero plane with height matrix diag(-12d^3,4d), and the positive vector has Albanese-trivial h-product.',p02,'Theorem E',H)
own('A025','Elliptic-product incidence forms have the displayed off-diagonal matrix and opposite primitive/Lefschetz signs, including finite-kernel E^2 maps on E^3 in every characteristic.',p02,'Theorem F',H)
own('A026','The explicit characteristic-five cubic pencil has integral fibres, zero ambient P^2, and an elliptic constant factor detected by a composite [-2] from its singular cone axis.',p02,'Theorem G',H)
own('A027','A supplied algebraic normalized Lefschetz lowering correspondence gives exact hyperplane restriction ranges and the smooth-axis constant-trace assertion, including abelian ambient varieties in every characteristic.',p02,'Theorem H',H)
own('A028','The homological height quotient of an abelian Lefschetz pencil is canonically the signed orthogonal sum of its primitive ambient and primitive axis cycle spaces, with exact radical and positivity comparisons.',p02,'Theorem I, all paragraphs',H)
own('A029','The P2×P2 pencil over Z[1/2] has an integral generic-zero class of square three; its three vertical surfaces give correction 3 and the displayed radical identity.',p02,'Proposition 8.1',H)
add('A030','Divisor Tate asserts surjectivity of Pic(X) tensor Q_l onto degree-two Galois-invariant geometric cohomology over the stated base field.','open conjecture in general','Divisor Tate conjecture; surface paper','§1 definition of T_l^1',S)
own('A031','Universal divisor Tate on the stated simply connected test surfaces over finite fields of characteristic p is equivalent to geometric divisor Tate on all smooth proper varieties over finitely generated fields of characteristic p.',p04,'Corollary B',S)
bg('A032','Over a fixed finite field, universal surface divisor Tate is equivalent to testing surfaces with H1(O)=0.','Yuan, Positivity of Hodge bundles','Theorem 1.6 and §4.2',S,'https://arxiv.org/abs/1808.03960')
own('A033','For fixed k,l,N,epsilon, universal surface Tate is equivalent to testing geometrically simply connected H1(O)=0 surfaces with very ample canonical bundle and the full stated numerical thresholds.',p04,'Theorem A',S)
own('A034','The Hilbert-square universal family is finite flat of degree two in every characteristic and satisfies q*q_*=1+sigma and q_*q*=2; exceptional square pushes to minus the diagonal.',p04,'Lemmas 6.2–6.3 and proof of Lemma 6.9',S)
bg('A035','A positive-dimensional smooth quasiprojective subscheme of projective space over F_q has smooth codimension-one hypersurface cuts over F_q in every sufficiently large degree.','Poonen, Bertini theorems over finite fields','Theorem 1.1, p.1100; proof overview pp.1100–1101',S,'https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n3-p06.pdf',note='Existence consequence of the positive-density theorem; statement and closed-point sieve overview read directly at the published primary source. No complete re-proof claimed.')
own('A040','On every finite-type finite-field base, the geometric section Kummer sequence splits, the section completion comparison is an isomorphism, and four arithmetic/geometric torsor conditions are equivalent.',p09,'Theorem A',B)
own('A041','Surface divisor Tate is equivalent to all-prime-to-p arithmetic Brauer finiteness modulo unit cups and to relative-curve Brauer finiteness; equal-unit maps have the stated full localized finite-generation consequence.',p09,'Theorem B, including equal-units assertion',B)
own('A042','Universal finite generation of abelian torsors after inverting p is equivalent to universal surface Tate; torsion and free lattice are exactly as stated, and sectioned Jacobians suffice for the converse.',p09,'Theorem C',B)
own('A043','Over F2[t], the explicit supersingular elliptic family has injections F2[t]/F2[t²] into 2-torsors and relative 2-Brauer classes via its explicit alpha2 subgroup.',p09,'Theorem D',B)
bg('A044','For a smooth geometrically connected variety over a finite field, the rational Picard/Kummer sequence in degree two splits equivariantly.','Ertl–Keller–Qin, Comparison of different Tate conjectures','Proposition 2.6, p.14 of v4',B,'https://arxiv.org/abs/2012.01337v4')
definition('A045','Arithmetic unit cup classes are formed in the order arithmetic Frobenius character cup Kummer unit; their image C_S is prime-to-p Brauer torsion.',p09,'§1 and arithmetic unit-cup construction',B)
bg('A046','For a smooth geometrically connected finite-field variety, finiteness of geometric invariant Brauer torsion at one ell≠p is equivalent to finiteness of the entire prime-to-p invariant group.','Qin, On geometric Brauer groups and Tate–Shafarevich groups','Theorem 5.2, pp.14–15',B,'https://arxiv.org/abs/2012.01681v2')
definition('A050','The point-and-diagonal Chow algebra on each power has rational cycle-class map to the specified Weil cohomology.',p08,'§1',T)
own('A051','All-power point-and-diagonal cycle-class injectivity is equivalent to the full finite list of Euler, point, modified-diagonal, rectangular Young and finite tensor Chow identities, with the stated effectivity qualification.',p08,'Theorem A',T)
own('A052','A rational cohomology table gives the explicitly displayed total computable cutoff B_{n,a,b} via the controlled Dickson length and polynomial elimination parameters.',p08,'Theorem B',T)
bg('A053','For P1×P1 the diagonal is h1+h2 and has self-intersection 2h1h2; closing graph cycles inserts the top tangent Chern class.',p08,'Point-and-diagonal graph calculus; displayed P1 example',T)
definition('A054','The degree-one point splits the unit projector and provides positive-part tensor cumulants whose bending gives cycles on powers.',p08,'§1 notation for M,V,L and kappa_m; tensor construction',T)
own('A055','Testing point-and-diagonal injectivity on the single power max(2,2n+1,2a(b+1),r_1,...,r_s) is equivalent to all-power injectivity.',p08,'Corollary 1.1',T)
bg('A056','Small-diagonal relations padded by a point are controlled by the modified diagonal through the hyperoctahedral relation groups.','Spink, Modified diagonals and linear relations between small diagonals','Theorem 2.5 and Corollary 2.6, p.5 of v1',T,'https://arxiv.org/abs/1810.00951v1')
definition('A060','Ordinary algebraic equivalence uses endpoint differences on one fixed product with a smooth proper parameter curve; B^r=CH^r/J^r and the inherited local dimension function is fixed.',p07,'§1 definitions',L)
local_main={
'A061':('A','Every excellent local domain of dimension N≥2 with residue field Fpbar has CH_1(Spec R)_Q=0 and CH^{N-1}(puncture)_Q=0, including mixed characteristic.'),
'A062':('B','Completed Fermat-quartic curve cones have the displayed integral additive B1 groups; the strict-local quartic surface cone has a non-torsion ordinary J2 Gysin class giving an infinite localization kernel.'),
'A063':('C','On fixed products of an arbitrary noetherian local coefficient-k algebra with a smooth projective curve or surface, rank/determinant and the integral gamma bounds and Adams polynomial hold.'),
'A064':('D','For the specified algebraizable henselian positive-characteristic modification with ample exceptional conormal, all top gamma classes on the fixed exceptional parameter product lift; d≤2 gives full rational K0 surjectivity and K−1 vanishing.'),
'A065':('E','For a projective SNC surface with a positive exceptional divisor of negative normal bundle, restriction/ch2 surjects onto component CH0 and its kernel lies in whole-family ordinary differences, without dual-complex assumptions.'),
'A066':('F','The positive-characteristic algebraizable local threefold top quotient is exactly the component Albanese-kernel quotient by the displayed whole-family and exceptional-cycle images.'),
'A067':('G','Over an algebraic closure of Q, lifting a top gamma class from E×P to each finite positive-conormal Cartier neighbourhood is equivalent to lifting its pushforward determinant; the stated graph criterion follows.'),
'A068':('H','The strict-local cone over the complex Fermat quintic has degree B2(resolution)_Q≅Q and B2(puncture)_Q=0.'),
'A069':('I','The three stated characteristic-zero cone classes have exact top Chow and ordinary quotient descriptions, including integral Z/g for the specified differential vanishing surfaces and complex products of algebraic-number curves.'),
'A070':('J','Complex strictly local regular punctures have nonzero rational ordinary J in every available positive codimension, and nonzero B in every stated non-top middle codimension; CH and J vanish beyond the dimensional range.'),
'A071':('K','The full ordinary divisor restriction theorem gives characteristic-zero injectivity, positive-characteristic integral surjectivity and rational isomorphism ranges, sharp complex failures, and torsion over Fpbar.'),
'A072':('L','All complex higher ordinary restriction ranges are sharp; the stated lower positive-characteristic non-torsion failures and exact-order-p kernels in every N≥2r hold with the complete field and dimensional hypotheses.'),
'A073':('M','For every algebraically closed characteristic-p field, every N≥2 and every 1≤r≤N−1, an excellent normal strict-local regular puncture has a quotient B^r onto the additive residue field.'),
'A074':('N','Positive-characteristic smooth cones, a single smooth ample-conormal exceptional divisor, and SNC fibres over Fpbar have the displayed full K0/Chow/ordinary top quotient formulas.'),
'A075':('O','The global ample mixed-intersection Picard-to-Albanese map of the stated SNC divisor is an isogeny in every characteristic; the resolved positive-characteristic local quotient has the exact degree-and-Albanese kernel denominator.'),
'A076':('P','For r≥2,N≥4^{r−1}+2r−1 and (r,N)=(2,6), an algebraizable complex ordinary restriction cokernel surjects integrally onto the Fermat quartic Jacobian point group.'),
'A077':('Q','A projective characteristic-p SNC surface with H² of its dual complex zero and surjective joint rational Picard restriction has S(E)≅⊕CH0(E_i), full degree-zero ordinary-family image, and quotient Q^{components}.')}
for id,(letter,st) in local_main.items():own(id,st,p07,'Theorem '+letter,L)
own('A078','The table gives all universal ordinary divisor injection/surjection/isomorphism dimensions for integral and rational coefficients over the three specified kinds of algebraically closed fields.',p07,'Corollary 1.1',L)
add('A079','For all excellent normal strictly henselian characteristic-zero local domains with coefficient field, regular puncture and N≥3, rational vanishing of the top ordinary quotient B^{N−1} remains open.','open',p07,'Question 1.2 (label q-local-main); closing section What remains open',L,note='The open question is carried with the exact normality, coefficient-field, dimension and regular-puncture hypotheses.')
add('A080','General higher rational ordinary restriction injectivity for N≥2r+1 and surjectivity for N≥2r+2 over larger algebraically closed characteristic-p fields remain unclassified.','open',p07,'Theorem L discussion; closing section What remains open',L)
bg('A082','Full local Picard restriction in dimension at least four is injective with the characteristic-zero depth hypothesis and injective up to p-primary torsion in characteristic p.','Bhatt–de Jong, Lefschetz for local Picard groups','Theorem 0.1, p.833',L,'https://www.numdam.org/item/10.24033/asens.2228.pdf')
definition('A090','The top Artin–Mazur functor is the infinitesimal kernel of multiplicative degree-n cohomology; finite height is read from the first nonzero p-series term.',p10,'Definition 1.1; Stienstra §2.2',FH)
bg('A091','For a smooth anticanonical hypersurface, the top formal-group logarithm is the sum of integer diagonal coefficients B_t divided by t.','Stienstra, Formal group laws arising from algebraic varieties','Theorem 1, pp.907–908; §3.9, p.914',FH,'https://doi.org/10.2307/2374494')
own('A092','A logarithm T+(B/p^h)T^{p^h}+higher terms with v_p(B)=h−1 gives p-series coefficient (1−p^{p^h−1})B/p^{h−1}, a unit, at that degree.',p10,'Lemma 3.2',FH)
own('A093','For every prime p and h≥1 an explicit smooth geometrically integral anticanonical hypersurface over Fp of degree p^h+p+1 and dimension p^h+p−1 has top formal-group height h.',p10,'Theorem A',FH)
own('A094','The displayed smooth stabilization of a degree-u polynomial, for p|Q and Q≥u+2, gives a smooth geometrically integral anticanonical hypersurface while preserving all diagonal coefficients B_t integrally for t≤Q.',p10,'Proposition 4.1 (hypersurface and coefficient assertions)',FH)
own('A095','The explicitly prescribed monomial multiplicity list has a unique diagonal count vector, yields the stated factorial formula, vanishes before p^h, and has first coefficient valuation h−1.',p10,'Proposition 5.2 and proof of Theorem A',FH)
own('A096','The displayed degree-seven F2 example has logarithm T+3T4/2 and 2-series 2T−21T4; the next height has coefficient1260 of valuation2 and degree11.',p10,'Example 6.2 and following paragraph',FH)
bg('A097','Kawakami–Takamatsu–Yoshikawa realize all finite heights over an algebraically closed field with degree p^h−1 for h>1, and give prime-field F2 examples of even height2r at degree2^r+1.','Kawakami–Takamatsu–Yoshikawa, Fedder type criteria I and II','II Convention4.15 and Theorem4.18; I §6.2 Example6.7',FH,'https://arxiv.org/abs/2511.17270v1',note='Both primary sources read; no assertion that a nonempty algebraic-closure locus contains an Fp-point.')
own('A098','The same prime-field formal height occurs in every d≥p^h+p+1 with d≡1 modulo p.',p10,'Corollary 6.1',FH)
add('A099','Minimum dimension and degree for each prescribed finite formal-group height over each prime field are open optimization problems in the construction.','open',p10,'§7 Scope and further questions',FH)
for id,st,loc,refined in [
 ('A101','The raw ambient signed-intersection height identity for pencils with geometrically integral fibres.','cote44 scan004, proposed Theorem5','A020; A021'),
 ('A102','Positivity of the unrestricted full middle incidence autoduality.','cote44 scan002, proposed Theorem4; primitive revision onscan008','A025; A004'),
 ('A103','The constant part of the generic incidence Picard variety is the ambient image under fibre integrality alone.','cote44 scan004, proposed Theorem6','A026; A027'),
 ('A104','The unqualified relative Brauer cokernel is finite when characteristic-primary torsion is included.','cote12 scan079, literal all-torsion reading','A043; A041'),
 ('A105','Localization from a regular puncture to the complement of a regular principal divisor has finite Chow kernel in every degree.','cote14 scan107, assertion3','A062'),
 ('A106','Ordinary algebraically trivial local cycles vanish in the proposed upper range r≥(N+1)/2.','cote14 scan106, assertion1','A070')]:
 add(id,st,'refuted (specified reading)','Montpellier archive; refinements in supplied papers',loc,H if id<'A104' else (B if id=='A104' else L),url='https://github.com/KokunoYumeto/grothendieck-montpellier-archive',note='Refuted by '+refined+'; fresh mathematical restatement, no source wording reproduced.')
bg('A110','For a regular proper curve model over a complete DVR with algebraically closed residue field, the corrected intersection using Mb=a computes the divisor–zero-cycle local Neron pairing.','Pepin, Neron pairing and relative algebraic equivalence','Introduction equation(2), p.1316; Theorem2.2.1',LS,'https://msp.org/ant/2012/6-7/ant-v6-n7-p02-p.pdf')
bg('A111','The semi-factorial-model intersection pairing agrees with Neron, is independent of model, satisfies projection formula, and has denominator bounded by the Picard component exponent.','Pepin, Neron pairing and relative algebraic equivalence','Definition2.1.1; Proposition2.1.3; Theorem2.2.1; Corollary2.2.2, pp.1320–1323',LS,'https://msp.org/ant/2012/6-7/ant-v6-n7-p02-p.pdf')
bg('A112','Principal local pairings are valuations of norm evaluations; the product formula gives global descent and the cited convention gives the Neron–Tate bilinear pairing.','Pepin; Lang, Les formes bilineaires de Neron et Tate; Kahn','Pepin proof of Theorem2.2.1 p.1325; Lang §5 Theorem5 pp.440–441; Kahn §5C Theorem5.10',LS,'https://www.numdam.org/item/SB_1962-1964__8__435_0.pdf')
bg('A113','On P1 over k(B), the local pairing of [a]−infinity with [b]−[c] is v((b−a)/(c−a)), whose global sum is zero.','Worked principal-divisor calculation','Displayed calculation from principal evaluation and degree of a principal divisor',LS)
bg('A114','The normalized projective height is invariant under homogeneous rescaling and finite field extension; a uniform finite-support local bound gives the displayed global bound.','Lang, Les formes bilineaires de Neron et Tate','§§1 and6, pp.435,441–442; displayed calculation',LS,'https://www.numdam.org/item/SB_1962-1964__8__435_0.pdf')

fragment=(base/'fragment.tex').read_text()
tags=set(re.findall(r'\\Result\{([^}]+)\}',fragment))
ids={r['id'] for r in R}
assert tags==ids,dict(missing=sorted(tags-ids),unused=sorted(ids-tags))
R.sort(key=lambda r:r['id'])
(base/'results.json').write_text(json.dumps(R,ensure_ascii=False,indent=2)+'\n')

checks=[]
current='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not exposed; cycles exposition run'
for r in R:
    id=r['id'];p=r['paper_key'];status=r['status']
    if p in papers and status==proved:
        date='2026-12-01' if p==p07 else '2026-11-30'
        if id=='A031':
            checks.append(dict(statement_id=id,date='2026-12-03',who='Separate GPT-6 Astra instance (OpenAI), ChatGPT Pro mode; supplied revision record',type='targeted proof check',outcome='HISTORICAL SOURCE-REPORTED EVENT: separate instance checked the norm descent and equivalence in the revised Corollary B. The 30 November Claude reading predates this corollary and is not credited to it.'))
        else: checks.append(dict(statement_id=id,date=date,who='Claude Opus 5.5 (Anthropic), effort max; supplied manuscript record',type='targeted proof check',outcome='HISTORICAL SOURCE-REPORTED EVENT: closing credits report an independent complete reading following every proof. This run inspected that record; it did not observe the historical execution or certify the theorem formally.'))
    typ='carried as background without fault found'
    outcome='Statement, hypotheses, coefficient convention and locator compared with the cited source or displayed derivation. No full independent re-proof is claimed in this run.'
    if status=='definition':outcome='Definition and all comparison domains checked against the cited source and used consistently in the exposition.'
    if status.startswith('open'):outcome='Recorded as open; no proof claimed. Scope checked against the supplied current paper and field-state information.'
    if status.startswith('refuted'):typ='refuted, with refined statement id';outcome=r['check_note']
    checks.append(dict(statement_id=id,date='2026-12-03',who=current,type=typ,outcome=outcome))

proofchecks={
 'A005':'Read the original kernel-composition proof of Mukai Theorem2.2; verified antidiagonal, inversion and shift in the stated absolute-field setting.',
 'A006':'Read Beauville Proposition3 and traced the biextension/projection identities, including both signs.',
 'A007':'Recomputed the unit/point transform from the trivial restriction of the normalized kernel and the square identity.',
 'A010':'Followed the source proof from the integral translation family through the dimension bound, degree equation and Galois-stable kernel; no descent of rho was imposed.',
 'A011':'Checked that addition C×C→Theta has generic degree2, normalization removes factor pullbacks, and restriction gives -2lambda.',
 'A012':'Checked miniversal multiplicity restrictions against ACMV Proposition8.2 and read the ordinary-specialization slope exclusion in the source Proposition2.3.',
 'A013':'Independently checked the elementary even-sum-module argument and degree(square)=2^6.',
 'A014':'Read Kahn Definition2.10 and Theorem5.6(a), retaining the algebraically trivial domain and specified-model assumptions.',
 'A015':'Independently recomputed the radical obstruction and Schur-complement correction by expanding the two corrected extensions.',
 'A016':'Read the source blowup proof from localization, projective-bundle decomposition and excess intersection; checked the maps and sign convention.',
 'A021':'Checked the correction formula against the supplied admissibility domain, the full radical obstruction, and Kahn primary statement; did not re-prove all geometric admissibility inputs.',
 'A023':'Checked the multiplicity correspondence, full finite-extension degree, and no-extra-half convention against source TheoremD and Kahn elliptic comparison.',
 'A031':'Read CorollaryB norm proof: finite common field of definition, norm class=sum Galois conjugates=d alpha, then division by d. Checked Morrow/Ambrosi primary ranges.',
 'A032':'Read Yuan Theorem1.6 and §4.2, tracking same-constant-field Bertini, ample Hodge bundle and the isogeny-factor transfer.',
 'A033':'Checked all thresholds in TheoremA and the source Chern-number leading terms; traced the first proof through the generic Jacobian factor.',
 'A034':'Read source Hilbert universal-family and trace lemmas; checked why the degree-two trace identities do not require division in the characteristic-two model.',
 'A040':'Traced the source Leray/section-subspace splitting strategy and compared its smooth-piece input with EKQ Proposition2.6; the full all-base descent was carried from the recorded complete reading.',
 'A041':'Read the unit-cup order and statement of the universal criterion; checked the simultaneous-prime input at Qin Theorem5.2; singular descent was not independently reconstructed.',
 'A043':'Checked the projective alpha2 inclusion on a²=0 and the odd-polynomial additive quotient; full relative-Brauer comparison carried from the source record.',
 'A044':'Read EKQ Proposition2.6, including alteration pull/push with composite degree and the generalized Frobenius eigenspace splitting.',
 'A046':'Read Qin Theorem5.2 and its proof, checking that the conclusion controls the whole non-p group over a finite field.',
 'A051':'Checked the source full identity list, rational-versus-coefficient-field effectivity qualification, and the absence of an assumed algebraic parity projector. Tensor invariant-theory proof is not independently reconstructed.',
 'A052':'Compared every displayed parameter with source TheoremB; checked the controlled bad-sequence order and the embedding of smaller tests in the common power.',
 'A053':'Recomputed (h1+h2)^2=2h1h2 in the P1 product Chow ring.',
 'A056':'Read actual Spink version1 Theorem2.5 and Corollary2.6; corrected the locator from a mismatched theorem numbering.',
 'A067':'Checked that the exact lifting assertion is finite-level and keeps the fixed proper parameter product; no inverse-limit/algebraization implication was added.',
 'A071':'Compared all divisor-range cases and coefficient-field assumptions with TheoremK and Corollary1.1, including the prime-primary kernel qualification.',
 'A072':'Compared each of the four range clauses with TheoremL; retained transcendence assumptions for non-torsion positive-characteristic examples and exact-order-p status of the final witness.',
 'A074':'Compared all three parts of TheoremN, preserving strict localization rather than completion, all-r cone formulas, and exceptional conormal hypotheses.',
 'A075':'Read the mixed-intersection map definition and the exact degree/Albanese denominator of TheoremO; did not replace whole-family relations by componentwise algebraic triviality.',
 'A077':'Checked the joint Picard map, separate connected double curves, dual-complex hypothesis and the assertion about the whole-family image.',
 'A078':'Compared each dimension-table entry with source Corollary1.1 and its fixed-field quantifiers.',
 'A082':'Read primary Theorem0.1, retaining dimension4 and the characteristic-zero depth condition.',
 'A091':'Visually read the primary scanned Theorem1 and specialization §3.9; checked the one-coordinate anticanonical substitution.',
 'A092':'Independently computed the truncated inverse series and the unit coefficient, including the factor 1-p^{q-1}.',
 'A093':'Followed both proof stages and the h=1 seed; checked the precise degree p^h+p+1 and the prime field throughout.',
 'A094':'Independently checked the exponent-forcing coefficient preservation and the derivative contradiction proving smoothness, including p=2.',
 'A095':'Checked prefix equations forcing the unique count vector, and Legendre valuation (s-h(p-1))/(p-1)=h-1.',
 'A096':'Recomputed both displayed integer examples and the logarithm inversion.',
 'A097':'Read KTYII Convention4.15/Theorem4.18 and KTYI Example6.7 directly; preserved algebraic-closure versus explicit prime-field inputs through their actual coefficient-space constructions.',
 'A098':'Checked that Q=d-1 preserves all needed coefficients and is a multiple of p under the exact congruence and lower bound.',
 'A110':'Checked the symmetric intersection matrix correction and its ambiguity by the full fibre; read Pepin introduction equation(2).',
 'A111':'Read the primary model-independence/projection-formula argument and precise denominator statement in the published source.',
 'A112':'Read the norm/valuation principal case; independently followed cancellation by the product formula and checked Lang/Kahn normalization passages.',
 'A113':'Recomputed f(z)=(b-a)/(c-a) for f=x-a and its degree-zero divisor on the base curve.',
 'A114':'Recomputed homogeneous rescaling and finite-extension weight sums in the primary height definition; checked the finite-support uniform bound.'
}
for id,outcome in proofchecks.items():checks.append(dict(statement_id=id,date='2026-12-03',who=current,type='targeted proof check',outcome=outcome))
for c in json.loads((base/'computation_results.json').read_text()):
 for id in c['statement_ids']:
  checks.append(dict(statement_id=id,date='2026-12-03',who=current,type='computation or formal certificate',outcome='Exact finite computation passed: '+c['check']+'. See check_calculations.py and computation_results.json. This is a finite arithmetic check, not a formal proof certificate for the geometric theorem.'))
# Preserve precise historical limitations rather than treating attempts as completed reproofs.
for id in ['A010']:
 checks.append(dict(statement_id=id,date='2026-12-03',who='Separate GPT-6 Astra instance (OpenAI), ChatGPT Pro mode; historical supplied incidence revision record',type='independent re-proof',outcome='SOURCE-REPORTED: TheoremA reconstructed from the statement before any search or manuscript access; later full proof/source comparison. This exposition run did not perform or observe that separate reconstruction.'))
checks.append(dict(statement_id='A033',date='not specified in supplied record',who='Separate GPT-6 Astra instance (OpenAI), ChatGPT Pro mode; supplied surface-paper record',type='independent re-proof',outcome='SOURCE-REPORTED: main theorem reconstructed from statement only by the Hilbert-square route; recorded as a second proof. Exact reconstruction date is not specified in the source record.'))
(base/'checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(results=len(R),check_events=len(checks),tags=len(tags),all_tags_registered=True)))
