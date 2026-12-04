#!/usr/bin/env python3
"""Persist the root writer's explicitly authored section and check records."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1]
def put(name,head,rows):
    # Independent auditors may refine existing locators and decisions.
    # Adding a completed unit must not overwrite those reviewed records.
    target=P/'records'/name
    existing={}
    if target.exists():
        with target.open() as f:
            old=list(csv.reader(f,delimiter='\t'))
        if old and old[0]!=head:raise ValueError('Header mismatch: '+name)
        existing={r[0]:r for r in old[1:]}
    rows=[existing.get(r[0],r) for r in rows]
    with (P/'records'/name).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(head);w.writerows(rows)
units=[
('sec:banach-algebras','r01_banach_algebras.tex','W-R15','63/070,072','Remling, Banach algebras, pp.67–74; Hassen2606.03708, abstract only.',
 'Spectral-radius criterion, noncommutative counterexample, explicit inverse bound, two limit criteria, connected finite-dimensional unit group and winding components all recalculated.'),
('sec:integrated-representations','r02_integrated_representations.tex','W-R14','63/068','Dawson, Dewage, Mitkovski and Ólafsson2025, AppendixA.2.',
 'Vectorwise integration avoids false operator-norm continuity; uniform boundedness required for global L1; translation convolution and triangular kernel computed; local convex completeness and equicontinuity specified.'),
('sec:smooth-approximation','r03_smooth_approximation.tex','W-R22','119/163–165','Dyatlov2022, Theorems1.11–1.14, pp.19–23.',
 'Bump endpoints, support, derivative estimates, modulus error, tent-function peak and mass, Bernstein variance and antiholomorphic-circle obstruction checked.'),
('sec:complex-analysis','r04_complex_analysis.tex','W-R23;W-R24;W-R26','119/166–177,184–185','Tao2016, Notes3, §§1–3.',
 'Primitive-period equivalence, shrinking-rectangle estimate, quotient-kernel argument, uniform Taylor expansion, Morera order, Cauchy estimates and maximum-modulus equality checked without circular use of analyticity.'),
('sec:winding-homotopy','r05_winding_homotopy.tex','W-R25','119/174,178–183','Tao2016, Notes3, §§1–3.',
 'Index integrality, zero on unbounded component, parameter-edge increments, grid cancellation, primitive along the homotopy and slit-plane counterexample to the row-union connectivity inference checked.'),
('sec:residues','r06_residues.tex','W-R27','119/186–192','Tao2016, Notes4, Lemma1, Exercises5–11, Theorems12 and22.',
 'Laurent coefficient estimates, negative-tail global convergence, finite singular set on compact homotopy image, full principal-part subtraction, parameter-invariant differential residue and all three worked integrals checked.'),
('sec:completion','r07_completion.tex','W-R01;W-R02;W-R03;W-R05','62/020,022–026,041–049,051–055','Stacks10.51.2 and10.97.1–10.97.6, tags00IN and0BNH.',
 'Rees finite-generation proof, strictness counterexample, coefficientwise total-order completion, complete Nakayama, exact inverse limits, tensor identification and failure of faithfulness at x=1 checked against raw pages and official full proofs.'),
('sec:filtered-enveloping','r08_filtered_enveloping.tex','W-R04','62/045,047','Etingof2024, Section13, Theorems13.1–13.2 and Lemma13.11, pp.74–77.',
 'Normal-ordering proof read through all three symmetric-group relations; Heisenberg products independently calculated; increasing filtration and finite-generation hypothesis separated from complete decreasing filtration.'),
('sec:valuation-extensions','r09_valuation_extensions.tex','W-R06;W-R07','62/029,031,033,035,037,039','Ribenboim1957 §3 Lemmas7–10 and Corollary2, pp9–11; Artin–Whaples1945 pp471–472; Brown1972 Cor6.2 and Appendix; Weimann–Roé Theorems2.2,3.3,3.6; Kuhlmann2601.04872v2, full six-page proof.',
 'Arbitrary-rank rational-separator proof read in original images; common-coarsening obstruction, congruence65mod72, maximal-place extension, value/residue basis, convex subgroup transport and Kuhlmann two-stage defect construction checked. Current theorem remains a preprint claim; rank-one question remains open in the consulted source.'),
('sec:elliptic-formulary','r10_elliptic_formulary.tex','W-R08;W-EARLY-41','63/016–026,087–089;93/003,005–011','Deligne1968, §§1–3 and Proposition6.1; original public manuscript M/68/28.',
 'Pole filtration, cubic relation, dualizing differentials on node/cusp, all five coordinate formulas, nine invariant transformations, c4³-c6² identity and d6/d8 identities recalculated. Symbolic polynomial checks all passed; d8 has coefficients-48 and18. Fixed differential normal form restricted to invertible6.'),
('sec:elliptic-moduli','r11_elliptic_moduli.tex','W-R09;W-EARLY-42;W-EARLY-43','63/027–031,090–094;93/012–020,022','Deligne1968 §§2–4; Voight2026 version1.0.7u Lemma11.1.2 pp159–161 and Theorem42.1.9 pp769–772; Sosa-Gomez2026 Propositions1–2 and Lemma1 pp4–6; Deligne–Rapoport1973 III1.2–1.3 and VI1.1–1.3; Conrad–Edixhoven–Stein2003 Theorems3.1.1 and3.2.1 pp357–359.',
 'Ordinary and supersingular normal forms, nilpotent thickening qualifications, twists, all576 automorphism compositions over F16, orders12/24, Hurwitz order, explicit sextic invariant functions, trace obstruction and point counts checked. Classical formal quotient reconstructed from auxiliary level proof; tame and wild ramification distinguished; mixed-characteristic counterchecks verified symbolically.'),
('sec:modular-forms','r12_modular_forms.tex','W-R10;W-EARLY-44;W-EARLY-45','63/032–034;93/004,021–025','Deligne1968 Propositions7.1–7.2 pp17–19; Katz1973 §§1.0–1.1,2.0–2.1 and AppendixA1.2; Deligne–Rapoport1973 VI4.3–4.9 pp277–282; Katz1981 Theorems1.2.1 and2.1 with full proofs pp141–158.',
 'Integral denominator saturation separated from failed surjective base change; Tate c6=-E6 sign verified directly and at Katz original p160; coefficient formulas, Legendre six-orbit calculation, p5/p7 Hasse roots and weighted mass checked. Ordinary canonical lift explained through extension classes and formal multiplicative parameter; Tate-cusp and Serre–Tate neighbourhoods distinguished.')
,
('sec:modular-congruences','r13_modular_congruences.tex','W-R11','63/042–048','Atkin–O’Brien1967, Theorems1–2 and Lemmas1–10, complete18pages; Garvan–Shomanov2026, Theorems1.2 and4.4, full18page public version; Katz1973 §§3.12–3.13 pp137–141.',
 'Partition243 counterexample, J coefficient reduction modulo13, eta-product first vector, two leading operator determinants, all fourteen floor residues and three partition Hecke examples computed exactly. Both complete congruence arguments read; classical modular-form input is attributed, and unrefereed source status distinguished from the 2026 published theorem.')
,
('sec:padic-hecke','r14_padic_hecke.tex','W-R12','63/049–055,057–064','Atkin1968 §§4–7; Atkin1969 full8page typescript; Katz1973 §§3.1–3.13 pp112–141; Guerzhoy2006 full7pages; Bringmann etal2606.14020v1 full19pages.',
 'Residual U29 diagonalization, conjugate descent, period840, weight24 Hecke matrix, canonical-subgroup Newton slopes and ordinary projection mechanism checked. Distinct asymptotic and sharp precision claims retained. Recent interior-pole theorem reported as preprint claim; Lemma2.1 fails independent p5 check, without refuting the final theorem.'),
('sec:coefficient-computation','r15_coefficient_computation.tex','W-R13','63/054–055','Atkin1968 §8; Stein2007 Theorem9.18 and Corollary9.20 pp171–174 fullproofs; Lauder2011 §§1–3.4.2 pp214–224.',
 'Pentagonal support count and N^(3/2) leading operation count derived; partition table independently checked by logarithmic derivative. Weight12 congruence modulo691 certified by Sturm bound1. Lauder truncation, log-weight conjugation, extra precision, pU integrality alternative and general-level nonunit-pivot qualification preserved.')
,
('sec:tannakian-reconstruction','r16_tannakian_reconstruction.tex','W-R17;W-M075','119/070–073;66/004,topic22','Saavedra Rivano1971, pp258–261; Milne2026 II3.1–3.30 pp91–105 and II5.1 pp106–107, complete proof ranges.',
 'Matrix-coefficient coend, finite subobject-stabilizer algebra, tensor multiplication and duality antipode checked against both proofs. Z-graded/Gm and N-graded/multiplicative-A1 examples computed; internal Hom distinguished from dualizability; faithful-flat and closed-immersion criteria illustrated by GL2/PGL2 and diagonal Gm.')
,
('sec:fibre-gerbes','r17_fibre_gerbes.tex','W-R18;W-M067','119/071,074–077;66/003,topic14','Saavedra Rivano1971, pp259 and389–392; Milne2026 II8.1–8.7 pp117–120, IV10.2 proof10.5 p203, V2.1–3.16 pp217–222 and III5 p159.',
 'Faithful-flat representability proof and twisting inverse read in full; square-root torsor including tensor pairing orientation calculated. Gerbe reconstruction checked by neutralization/descent, End(unit)=k omission illustrated explicitly, and slope1/2 isocrystal endomorphism algebra computed to prove nonneutrality.')
,
('sec:tannakian-polarizations','r18_tannakian_polarizations.tex','W-R19','119/062–065','Saavedra Rivano1971, pp1144–1147; Deligne–Milne2022 pp40–49, especially Proposition4.11, Lemma4.15 and Theorems4.16–4.17; Milne2026 VI3–10 pp251–264.',
 'Bilinear parity/adjoint matrix identities and cross-summand sign test calculated; compatibility retained as a distinct hypothesis. Semisimple splitting, compact-form descent and central-twist classification explained from full proofs. SL2/SU2 matrices and two C2 polarizations computed; old disconnected-group question answered at the later general theorem.'),
('sec:tate-triples','r19_tate_triples.tex','W-R20','119/066–069,076–077','Saavedra Rivano1971 pp1246–1248; Milne2026 VI11–12 pp264–271, full proof ranges, with neutrality distinguished from compact-compatible positivity.',
 'Central quotient (G0×Gm)/mu2, character s^-2, parity and weight-zero distinctions checked. GL2 determinant pairing, tensor-square value2, real quaternionic target and Weil operator square computed. Geometric Koszul sign cancelled explicitly; conditional standard-conjecture hypothesis retained.')
,
('sec:abelian-motives-current','r20_abelian_motives_current.tex','W-R21;W-M059','119/208–209,230–232;66/002,topic5','van Hoften–Sempliner2610.00259v2 TheoremI, Lemma2.3.2, Theorems2.3.4 and4.0.2, Lemmas4.2.7–4.2.10; ChatGPT–Claude2610.00226v1 Theorem1.1 and §§2–5 with AppendixA; Milne1999 Theorems6.1 and7.1; Milne2002 Theorems2.1 and3.3; Milne2026HTS complete11pages; Hazama2003 pp627–628,632–637,641–655.',
 'Equivariant Euler determinants, CM graph intersections and primitive Gram matrix computed. Complete two recent source proofs followed through trace transport, surface projectors, doubling constant term and isometry variation, and through CM marking, Weil projector, Rosati endomorphism, reductive centralizer and admissible simultaneous lift. Classical Tate and positivity implications kept distinct from preprint inputs; ordinary/supersingular point counts and the necessary sign checked.')
,
('sec:anabelian-bridge','r21_anabelian_bridge.tex','W-R28','119/138–143,208,230–232',
 'Guillot2014 §§2,4,5 pp26–30,32–33,42–57; Köck2014v2 full13pages; Carlson–Haine–Wolf2024 §4 pp19–25; Carlson–Stix2410.22474v2 complete26pages; FixedFields2612.00381v1 §§3–4,6–7 pp5–18; Asayama2601.10298v1 complete18pages.',
 'Permutation/genus and elliptic-j faithfulness examples recalculated. Full September reconstruction proof read, including Jacobian dichotomy, quasi-sections, codimension-one extension and étale-object comparison. December constructibility repair and all selected scalar/fixed-field arguments read at complete proof ranges; Asayama entire proof read. Central base-comparison obstruction retained, and claims outside inspected ranges not used.')
,
('sec:research-programme','r22_nuclear_spaces.tex','W-R29;W-M086','119/197–200,215–220;84/005,129;134-4/084',
 'Grothendieck1954 Bourbaki §§1–2 pp193–197; Becnel–Sengupta2016 §§2–3,8 and Facts13–14; Minlos1958 Theorem1/Lemmas1–4 pp440–442; Duru–Kitover–Orhon2612.02635v1 Corollaries6.2–6.3(a,b) pp15–16 and selected full reduction proofs.',
 'Three tensor norms, Hilbert–Schmidt diagonal factorization, weighted nuclear transitions, compactness tails, continuous dual and Gaussian support computed. Original Minlos sphere/ellipsoid argument read; recent C(K) nuclear/integral/p-summing norm formulas followed at full selected proofs with bidual band projections and finite trace tests. Preprint status and failed source downloads recorded.')
,
('sec:derived-functors-bridge','r23_derived_functors.tex','W-R30','119/198–200,216–220',
 'Stacks2026 §§13.11–12,13.18,13.20–22,13.27 and13.31; complete used proof ranges in derived.pdf pp38–41,64–68,71–75,87–90,97–100.',
 'Explicit Ext and Tor groups, extension presentations and Baer sum computed; roofs distinguished from homotopy equivalences. Comparison theorem explained through null homotopies; unbounded dual-number counterexample and nonzero two-row d2 computed. S3 real cocycles and fixed algebras calculated; existing composite theorem cross-referenced.')
,
('sec:k-theory-bridge','r24_k_theory.tex','W-R31','119/198–199,205,217–219,227–228;63/097(mathematical lead only)',
 'Weibel2013 I Theorem2.7/Exercise2.8 and3.10–3.11 pp12–14,21–24; II §§4,6–7,8 pp25–29,49–56,79–83; Köck–Turner2026 publishedTheorem6.4/Proposition5.1, complete26page preprint; Harris–Köck–Taelman2017 Proposition5.11 andTheorems8.5/8.18, full used proof ranges.',
 'Cartan map2, infinite dual-number Tor, P1 exterior/Adams computations and cusp Milnor-patching Picard obstruction checked. Noetherian G0 homotopy separated from regular K0 and module extension. Recent relative kernel correction, composition/product argument, cube exact sequence and relative field-extension operations explained from complete source proof.')
,
('sec:descent-bridge','r25_descent.tex','W-R32','119/199–200,219',
 'Stacks35.3 Proposition35.3.9 andLemmas35.3.5–8 complete proofs; Perry2010 §§7–9 pp18–21; Shaul2603.04376v1 complete21pages with selected public codeat80ff3db.',
 'Equalizer/cocycle and split-cover proof, Amitsur exactness, real semilinear swap and scalari invariant bases computed. Arbitrary projectivity descent explained through tensor-kernel stabilization, countable inverse-limit lifting, countable enlargement and transfinite split filtration. Classical theorem distinguished from2026 formalization; no local Lean build claimed.')
,
('sec:excellence-bridge','r26_excellence.tex','W-R33','119/200,219',
 'Stacks15.53 complete section and15.51.10 proof; Ma–McDonald–R.G.–Schwede2026 complete24pages, Theorem2.2/5.3 andCorollaries5.4/5.6; Asgharzadeh2609.24577v3 complete16pages, Theorems1.2/1.5; Huneke–Raicu1408.7098v1 Section3 pp13–15.',
 'Formal fibres, cusp normalization/conductor, monomial integral closure and uniform DVR bound computed. Entire2026 uniformity proof read through exact twisted complex, truncated hypercover, perfect trace and uniform denominator; classical external criteria identified. Printed Artin–Rees target M corrected to intended N using original-author exposition. Radicalized rank2 counterexample, prime-rank trace factorization and characteristic-zero two-branch obstruction checked.')
,
('sec:crystals-bridge','r27_crystals.tex','W-R35;W-M062','119/202–203,206,222,224–225,228;66/002topic8',
 'Stacks60.17–22 pp31–46 and50.20/50.24 pp46–50,60–67; Lau2026 complete46page revised source, Theorems7.6/7.9/9.3 andCorollary9.5; Hexagon2611.01501v1 complete8pages.',
 'Taylor transport, nilpotent rank2 connection/dual, P1 trace and nonseparated affine crystalline H1 computed. Entire Lau proof read, including semiperfect kernel nilpotence, deformation tower, overlap descent, infinite p-basis case and explicit divided connections. Ordinary/filtered/divided distinctions and contravariance retained. Reduced counterexample all-index detector, scalar identities and completion survival checked; source stays an unrefereed claim.')
,
('sec:finite-flat-bridge','r28_finite_flat_groups.tex','W-R36','119/202–203,223–225',
 'Milne2017 Chapter11 pp209–215,223–230; Conrad2016 Examples1.4/2.4 pp2,7–8; Zink1984 translated pp61–66,71–74,79–84,100–104; Yang2611.41437v1 complete17pages.',
 'Rank-p Hopf laws, restricted derivations, dual pairing, imperfect nonsplit extension and wound group calculated. Covariant/contravariant slopes distinguished. Full recent proofs read through finite Frobenius intersections, isogeny bounds, Hilbert–Samuel growth, Legendre transforms, truncated Witt base change, infinite-product failures and explicit Cartier-chain families. Characteristic2 law, inverse, coordinate change and torsion dimensions computed; general converse left open.')
,
('sec:zeta-current','r29_zeta_functions.tex','W-R38','119/203–204,225–226',
 'Milne2013 §§27–30,33 pp154–183,193–196; Deligne1974 §6 and§7 pp294–301; Alpöge–Claude2026 shorter formal proof, exact A/B/C assembly files and selected upstream proofs; LeanFRO/Mathlib Nov21 certificate; Sutherland Nov27 verification.',
 'Euler/log-det conversion, compact supports and all finite-field counts computed. Classical purity proof traced through symplectic even powers, separate rationality, pencil and tensor amplification. Complete GRH A/B/C assembly and zero reduction read, upstream selected proofs recorded; covariance/index factor2, place-dependent twists, positivity of target dimension and cancellation of H retained. Formal standing verified publicly; no local rebuild claimed.')
,
('sec:etale-finiteness','r30_etale_finiteness.tex','W-R40','119/205–206,228–229',
 'Milne2013 §§15,17–19 pp105–108,116–121,123–125; ESS2022 Theorem1.1/1.3 andPropositions3.4/4.1; Lara–Srinivas–Stix2024 complete3page source; Noohi2004 §§7,10–11; Chowdhury–Modin2609.17255v1 complete5pages; Hexagon2611.01432v2 complete12pages.',
 'Artin–Schreier independence and adic Kummer computation distinguish coefficient hypotheses. Classical finite presentation explained through uniform H2 bounds and proper overlap descent. Full new stack and boundary proofs read; inertia images distinguished from stabilizers, original divisors from exceptional valuations, and normal generation from subgroup generation. Quotient surface and wreath-product examples calculated.')
,
('sec:riemann-roch','r31_riemann_roch.tex','W-R41;W-M058;W-M064','119/206–207,230;66/002topics4,10',
 'Borel–Serre1958 §§6–7,9,11,13; Weibel2013II8.8–8.10; Navarro2611.41601v1 complete7pages; Navarro2611.41663v1 complete16pages; Stacks064N/0658; Milne2013 §§27,29.',
 'P1/P2 all-integer Euler characteristics, divisor Todd factor, pseudocoherent/nonperfect dual numbers and equivariant curve-cover Euler class computed. Classical duality proof explained without novelty claim. Complete localized integralRR proof read through finite Chern windows, Adams/Bott conjugation and unit-ideal weight separation preserving large-prime torsion; unavailable companion manuscripts excluded.'),
('sec:degeneration-bridge','r32_degeneration.tex','W-R42','119/207,230–231',
 'Illusie2021 pp90–101; Grothendieck1966 main theorem andSections1–3 pp59–72; Philip2026 complete14pages, Philip2025 complete29pages and2024Sections2–3 pp5–29; Mohajer2611.17685v1 Sections3/6.1; Besser–Loeffler–Zerbes2014v2 Section1.1.',
 'Tate lattice/monodromy, first-order Hodge line, Legendre centralizer and quadratic-twist finite inertia computed. Classical homomorphism extension traced through prime-independence, arithmetic spread, Tate/Serre–Tate and descent. Published inertia classification followed through rational group algebras, admissible filtrations, integral lattices and positive periods; November boundary and dual module proofs read in full, with arithmetic pairing normalization kept separate.')
,
('sec:higher-symmetry','r33_higher_symmetry.tex','W-R43','119/283–284,286 (mathematical portions only)',
 'Huebschmann2023 Sections2–7,11 complete17pages; Brown1994 complete10page electronicversion; Şahan–Berberoğlu2026 Definitions2.4/2.8/2.10/3.1/4.1 andTheorems4.5/4.10 pp724–733.',
 'Crossed-modulekernel/cokernel andcategoricalgroupoperations, outer-actionH3cocycle andC2centralextensions, reflexivegraphinternalHom andPeifferquotientcomputed. Discrete/completegraphcomparison andm-loopcentreC2 worked fully. Octoberconstructionsexplainedwith explicitsemidirectinverse; broadgraphclassificationreportedwithunreadoriginalscopehonestlyidentified.')
,
('sec:james-construction','r34_james_construction.tex','W-R44','119/285–286 (mathematical portions only)',
 'Baues–Brown1993 complete12page2007electronicversion, Theorems0.1/2.2/2.4/3.2/3.4; Hatcher2002 Theorem4J.1/Lemma4J.2 pp470–473 andHopfremark474.',
 'Connected/cofibredhypotheses andwordfiltrationmadeexplicit; product/colimitproofideas andloopspaceMayerVietorisproofchecked. Circleallcellsboundaryzero,Z2rank4tensor/rank3squarequotient,cyclicHopfformulaandHeisenbergtestcomputed. Symmetricproductproposalnotdeducedfromwordtheorem; currentadjacentambientgeneralizationsconsidered/excludedatabstractscope.')

,
('sec:trace-forms','r35_trace_forms.tex','W-R50','119/296–297 (published course-report mathematics)',
 'Lewis–Morales1994 complete7pages; Serre1984 pp651–665,670–671; Snaith1985 complete5pages; Serre2025v4 §§2.3,3.2,4.2–4.4; Gille–Hirsch2019 pp13–17 and Hirsch2020 AppendixA p806; Zhang2610.29876 complete15pages; Aoki2026 Theorem3 p10.',
 'Matrix/quaternion trace forms, spinor correction, quintic Newton equations and exceptional sextic orbit calculations checked. Detection is explained via odd index, reflection invariants and the separated Witt filtration, with characteristic hypotheses compared at source. Complete cyclic integral trace classification proof read through conductor separation, dyadic parity and Gaussian resolvents; integral quartic Gram matrices calculated. Current unrefereed status retained.')
,
('sec:exceptional-invariants','r36_exceptional_invariants.tex','W-R47;W-R48','119/292–295,301(public mathematical course report and seminar programme)',
 'Serre1995Sections8–9; BaekNeherZainoulline2012Section4; GPR2024Section41pp429–440; Rost1991all5pages and2002all9pages; Garibaldi2016pp14–20; GaribaldiSemenov2010pp1–6; PeterssonThakur2603.17649pp1–19; OfekReichsteinScavia2608.01595all29pages; GilleParimala2406.17355v2Section6.1.',
 'Octonion norms, all twelve G2index parity classes, realAlbert signatures, first-Tits triple symbol, E8Hasse counts and corrected Killing differences computed. Full selected2026homogeneity and Laurent-field splitting proofs followed; external norm-similarity/cyclic-isotope/finiteAbclassification inputs identified. Reduced versus division and kernel versus injectivity remain distinct; unrefereed status explicit.')
,
('sec:negligible-cohomology','r37_negligible_cohomology.tex','W-R52','119/300;301–302 public seminar lists treated separately',
 'GhermanMerkurjev2022Proposition2.1; GhermanMerkurjev2024all8pages; MerkurjevScaviaJAMS2026all21pages; MerkurjevScaviaMathAnn2026all38pages; Scavia2611.17255v1all26pages; KhareMerkurjev2026all7pages; TouzeVanderKallen2010pp268–269.',
 'Universal versus relative negligibility, elementary two-group normal forms, transferred degree-two obstruction, odd-p torus weights, characteristic-two matrix contradiction and all-field classification checked. Complete November global-field and quaternion proofs read, quadratic universal obstruction and Poitou–Tate annihilation explained, odd-p six-dimensional construction and dimension-twelve rational example computed. November threshold errors reserved outside the monograph.')
]
put('SOURCES_ROOT.tsv',['section','cotes_scans','works'],[(s,c,w) for s,f,i,c,w,k in units])
put('COMPLETED_ROOT.tsv',['section','file','ideas','date','status'],[(s,'sections/'+f,i,'2026-12-04','Complete draft; awaiting independent Part E audit') for s,f,i,c,w,k in units])
put('CHECK_EVENTS_ROOT_SECTIONS.tsv',['statement_id','date','who','type','outcome'],[(s+':claims-and-computations','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run',k) for s,f,i,c,w,k in units])
print('Recorded',len(units),'completed root units.')
