from pathlib import Path
import csv,json,re,hashlib,collections
base=Path('/workspace/scratch/09f3b1492ff9');src=base/'source_b';out=base/'work/supplementary'
entries={r['eid']:r for r in csv.DictReader((src/'index/ENTRIES_TOME.tsv').open(),delimiter='\t')}
mapped=list(csv.DictReader((out/'PRIMARY_DEPENDENCY_MAP.tsv').open(),delimiter='\t'))
# Rendering of the source's statement field only: mathematical meaning and all qualifiers retained.
tex={
'E:SA32:B-item-200179':r'Presheaf topos gluing is identified with a bimodule; Kan extension constructs mixed pushouts and their crossing Hom sets. The author introduces reversible square and cube axioms and asserts the cube for \(W_\infty\) without verification.',
'E:SA32:B-item-200185':r'Theorem~2 says that \(W_\infty\) satisfies the full cube axiom: any two of equivalence on the intersection, equivalence on both pieces, and equivalence on the union imply the third. The author suggests a nonabelian Mayer--Vietoris argument but explicitly has not checked it.',
'E:SA32:B-item-200196':r'No exact publication or theorem locator is supplied here. Even a correct cohomological criterion would not imply the false reverse weak-equivalence assertion; this is a literature lead, not a verified proof.',
'E:SA32:B-item-200186':r'The cube implies the reversible square by its specialization with two identity vertical arrows. The author asks whether the third asphericity implication follows from the square alone and whether the cube is strictly stronger.',
'E:SA32:B-item-200191':r'Retain the reading \(W(7)\) at scan~129.',
'E:SA32:B-item-200883':r'The three cube implications are distinct. \(W_n\) satisfies forward gluing but fails reverse gluing for every finite \(n\geq0\).',
'E:SA32:B-item-200889':r'On \(Q=(\mathrm{id},i_1,\mathrm{id},j_1)\), clause \((6b)\) is tautological and \((6c)\) gives the reverse implication. On \(Q^{\prime}=(i_1,\mathrm{id},j_1,\mathrm{id})\), \((6b)\) gives the reverse and \((6c)\) the forward implication.',
'E:SA32:B-item-200200':r'Under full \(W(7\mathrm{bis})\), asphericity of \(U\to\overline U\) is equivalent to \(W\)-membership after every change of the complementary category, and it suffices to test point maps into the boundary. In particular a one-object complementary terminal category gives \(U\to X\in W\) if and only if \(U/t\) is \(W\)-aspherical.',
'E:SA32:B-item-200222':r'Resolved at cote~157-3, scan~200, lines~21--29, and scan~201, lines~2--13: Corollary~4 of Theorem~4, earlier Proposition~15 draft, manuscript p.~149. Full \(W(7\mathrm{bis})\) is retained.',
'E:SA32:B-item-200223':r'The one-point corollary is exact with \(W(7\mathrm{bis})\). A classical Dwyer map has an adjoint condition stronger than the asphericity condition proposed here.',
'E:SA32:B-200059':r'Full \(W(7\mathrm{bis})\) implies the one-point-complement equivalence between \(W\)-membership and \(W\)-asphericity; the same holds for the last untested closed point when all other boundary slices are aspherical and its endomorphisms are trivial.',
'E:SA32:B-item-200283':r'For a sieve with terminal complementary full category, \(W\)-membership of its inclusion is equivalent to asphericity only under the full reverse-excision assumption. Corollary~5 extends the test to a single closed complement point with identity endomorphism after all other boundary slices are aspherical.',
'E:SA32:B-item-200295':r'The one-point corollary endpoint is exact, including its live strong axiom. This also resolves the future pointer K157-3-09\#29.',
'E:SA32:B-200058':r'If \(f_0,f_1,f_2\) are \(W\)-smooth then their smooth integral comparison is \(W\)-smooth, with strict fibre the integral of their strict fibres. Aspherical such fibres imply a universal \(W\)-equivalence. Sieve/smooth and cosieve/proper pushouts, and two-open/two-closed covers, give \(W\)-homotopy pushouts. The converse smoothness assertion retains full reverse excision.',
'E:SA32:B-item-200280':r'The smooth integral comparison \(\varphi_Q\) is smooth when \(f_0,f_1,f_2\) are smooth; its strict fibre is the integral of the three strict fibres. The converse is stated under full \(W(7\mathrm{bis})\). Taking opposites gives the proper integral version.',
'E:SA32:B-200061':r'For the corrected smooth Grothendieck fibration over the inward fork, three \(W\)-aspherical strict fibres imply a \(W\)-aspherical total category under relative Theorem~A. Detection of the middle fibre from the total still needs full reverse excision and smooth outer maps.',
'E:SA32:B-item-200304':r'The original fibre square is not commutative. The corrected smooth fibration over the inward fork proves the forward implication when all three component fibres are \(W\)-aspherical; the converse detecting the central fibre still uses full \(W(7\mathrm{bis})\).',
'E:SA32:B-200064':r'A presheaf pushout along a monomorphism is \(W\)-homotopy cocartesian; either appropriate opposite weak-equivalence edge implies the other. The two converse membership implications require the source full \(W(7\mathrm{bis})\) assumption.',
'E:SA32:B-item-200302':r'The category-of-elements square of a presheaf pushout along a monomorphism is a pushout and pullback both in \(\mathrm{Cat}/X\) and in \(\mathrm{Cat}\). It is a \(W\)-homotopy pushout under the earlier smooth-sieve theorem.',
'E:SA32:B-item-200317':r'A smooth vertical map and a sieve horizontal map give the required homotopy pushout; the latest marginal hypothesis weakening applies.',
'E:SA32:B-item-200318':r'The earlier gluing axioms and the local forward-only annotation are read. Exact XVI renumbering remains an outstanding endpoint, not a checked link.',
'E:SA32:B-200086':r'Under full \(W(7\mathrm{bis})\), the first two cube implications hold; retract closure adds the third. The opening reference incorrectly says the earlier Proposition~6 proved the reverse direction.',
'E:SA32:B-item-200430':r'The two-open-cover corollary supplies the weak comparison for the pushout after Dwyer replacements. The claim that Proposition~6 proved \(W(7\mathrm{bis})\Rightarrow W(7)\) reverses the actual earlier implication.',
'E:SA32:B-item-200433':r'Reducing the cube to cofibrations requires showing that the comparison of the replaced pushouts is in \(W\); this must not assume the cube assertion being proved.',
'E:SA32:B-item-200439':r'The earlier axioms and Proposition~6 were reread. Their implication is reversed in scan~315. The broad future XVI replacement remains pending.',
'E:SA32:C-C-SA32-300312':r'Full \(\mathrm{Loc}(6)\) includes forward and reverse cover gluing. Ordinary categorical weak homotopy equivalences satisfy the forward part, but not the reverse part. The minimum at scan~363 with full \(\mathrm{Loc}(6)\) and containment in \(W_\infty\) therefore has no member; without containment the supplied two-pole theorem makes it total.',
'E:SA32:C-SA32-300316':r'Ordinary weak homotopy equivalences of small categories are generated under filtered colimits by weak equivalences between countable categories (the manuscript\textquotesingle s \(\aleph_0\)-accessibility). The theorem additionally lists every axiom through \(\mathrm{Loc}(9)\), including full \(\mathrm{Loc}(6)\).',
'E:SA32:C-SA32-300321':r'The author conjectures that both the minimum bare localizer and a minimum satisfying \(\mathrm{Loc}(1\mathrm{ter},2,3\mathrm{bis},4,6,7,8)\) are strictly below ordinary weak equivalences. He also says \(\mathrm{Loc}(7)\) reduces to \(D\) under \(\mathrm{Loc}(8)\) and that coproduct axiom \(\mathrm{Loc}(4)\) follows from the remaining axioms.',
'E:SA32:B-item-200227':r'Terminal-object categories and representable presheaves are totally \(W\)-aspherical. The proposed closure under unions of total sieves, even with retractions onto their intersection, is retracted in margins; the proposed outgoing-fork corollary is false.',
'E:SA32:B-200094':r'If a representable span has terminal ordinary pushout, its ambient category is simply connected but need not be weakly contractible. The outgoing fork is not XII-couniversally totally aspherical.',
'E:SA32:B-200097':r'The four-object category \(Z\) has \(BZ\simeq S^2\), terminal representable-span pushout and no retraction onto its parallel-arrow subcategory. In particular \(\pi_1(BZ)=0\) and \(H_2(BZ;\mathbb Z)=\mathbb Z\).',
'E:SA32:B-item-200474':r'The four-object category with parallel arrows \(\lambda,\mu:o\to a\) killed by each branch \(a\to b\), \(a\to c\) has no retraction fixing the parallel-arrow subcategory. It has homotopy type \(S^2\), not \(S^1\).',
'E:SA32:B-item-200475':r'For that four-object category, the pushout of the two branch representables over the middle representable is terminal. Hence the outgoing fork is not XII-totally \(W_\infty\)-aspherical.',
'E:SA32:B-item-200478':r'\(\pi_1(BV^{\prime}_0)=0\), \(H_2(BV^{\prime}_0;\mathbb Z)=\mathbb Z\); conditional Corollary~4.',
'E:SA32:B-item-200496':r'The normalized integral nerve chains of the four-object category have ranks \(4,6,4,0\), boundary ranks \(3,3\), and Smith diagonal \(1,1,1,0\) for the second boundary.',
'E:SA32:B-200099':r'The boundary sieve of an alternating grid is aspherical toward its generated closure but need not be an intrinsic \(W_\infty\)-cofibration. The finite sphere construction supplies the failure after cobase change; the source proof invokes an invalid unqualified reverse-slice test.',
'E:SA32:B-item-200476':r'For the zigzag grid boundary, its slices in its generated closure are contractible; removing four corner objects makes the inclusion classical Dwyer. The unmodified corner slices lack terminal objects.',
'E:SA32:B-item-200477':r'Use the four-object sphere \(Z\) and its terminal extension \(V^{\prime}\) to construct \(p:V\to V^{\prime}\), where \(V\) is the outgoing fork, with \(p\in W_\infty\) and a pushout along the inclusion of \(V\) into the square whose new target is not weakly contractible.',
'E:SA32:B-item-200493':r'The current transcription corrects the older note\textquotesingle s Corollary~9 to Corollary~4. Full \(W(7\mathrm{bis})\) is explicit and cannot be used unqualified for \(W_\infty\).',
'E:SA32:B-item-200497':r'The five comma categories outside the closed corner in the nine-object neighbourhood have sizes \(2,2,1,1,1\), and each has a unique initial object.'}

# Human source credits for the actual printed labels; no AI source is promoted to human provenance.
credits={
'lem:sieve-cover-nerve':('R. W. Thomason, Cat as a closed model category (1980), proof of Proposition4.3, pp315–317 (cosieve nerve-cover argument; dual gives sieve case); A. Hatcher, Algebraic Topology (2002), Proposition0.16,p15.','Elementary nerve calculation and CW homotopy-extension argument; no novelty claimed.'),
'prop:forward-sieve-gluing':('A. Hatcher, Algebraic Topology (2002), Theorem4.5,p346; Proposition4G.1,p458. Grothendieck, Les Derivateurs XII ms79/157-3scan130 and XVI Loc6a/157-4scan290 identify the historical forward clause.','Whitehead and homotopy invariance of gluing.'),
'lem:finite-acyclic-noncontractible-nerve':('A. Hatcher, Algebraic Topology (2002), Example2.38,p142; Proposition4G.1,p458.','Hatcher supplies the acyclic presentation complex; the explicit35-object categorical model and its159-arrow certificate are this run\'s implementation of that known construction, not a count stated by Hatcher.'),
'prop:finite-failure-reverse-excision':('Grothendieck, Les Derivateurs XII Theoreme2,ms78/157-3scan129 (claim corrected); A. Hatcher, Algebraic Topology (2002), Example2.38,p142; Theorem1.20,p43; Mayer–Vietoris,pp149–150; Corollary4.33,p367.','Double-cone construction (one unreduced suspension) using acyclicity and homological Whitehead.'),
'cor:sieve-equivalence-nonaspherical-comma':('Grothendieck, Les Derivateurs XII Proposition7 and corollary,ms84–85/157-3scans135–136; Theorem4 Corollaries4–5,ms149–151/scans200–202 (conditional assertion preserved). Hatcher Example2.38 and Corollary4.33 as used by the preceding finite construction.','Explicit comma calculation in the finite counterexample; this does not prove the full positive conditional criterion.'),
'prop:homological-reverse-excision':('A. Hatcher, Algebraic Topology (2002), Mayer–Vietoris chain construction,pp149–150; Grothendieck, Les Derivateurs XII,ms75–78/157-3scans126–129 (axiom scope).','Short exact sequence of chains and its mapping-cone sequence; assembled homological statement.'),
'prop:reverse-excision-dwyer':('R. W. Thomason, Cat as a closed model category (1980), Proposition4.2,p313; Proposition4.3 and Corollary4.4,p314. A. Hatcher, Example2.38,p142, for the input complex.','Double subdivision provides Dwyer maps; Thomason proves preservation under pushout, not reverse reflection.'),
'prop:four-object-sphere':('Grothendieck, Les Derivateurs, later appendix§2.6,ms10–12/cote157-3scans345–347, especially his corrective S2/no-retraction margin on346 and representable-pushout equality on347.','Authorial corrected example; two-cone proof and pointwise Yoneda calculation. No priority claim for the correction.'),
'prop:six-object-pushout':('Grothendieck, Les Derivateurs, later appendix,ms14–15/cote157-3scans350–351; R. W. Thomason (1980), Proposition4.3/Corollary4.4,p314, for any subsequent transfer.','Explicit categorical pushout is a double terminal extension; the source\'s pi1/reverse-slice route is replaced by the direct suspension calculation.'),
'prop:grid-boundary-noncofibration':('Grothendieck, Les Derivateurs, later appendix,ms12–16/cote157-3scans347–352; R. W. Thomason (1980), Definition4.1,p313, Proposition4.3 and Corollary4.4,p314.','ExactPhi2×Phi2 instance, closed-Dwyer adjoints and extra horizontal weak equivalence; no certification of all manuscript index parities.'),
'prop:corrected-axiom-dependencies':('Grothendieck, Les Derivateurs XVI Proposition3.1,cote157-4scan294, with definitions/margin at290,293; XII Proposition6,ms78/cote157-3scan129.','Source\'s two degenerate-cover arguments; only(6a)⇒(6\'a),(6b)⇒(6\'b),(6c)⇒both and W7⇒W7bis.'),
'lem:total-asphericity-final-targets':('Grothendieck, Les Derivateurs XII Definition1,ms88–89/cote157-3scans139–140, and component factorization,ms91–93/scans142–144.','Complete the source\'s discrete-fibration/connected-comma factorization argument; distinguish ordinary finality from homotopy finality.'),
'prop:terminal-total-asphericity':('Grothendieck, Les Derivateurs XII Proposition9(a),ms97/cote157-3scan148, including its explicit marginal formula f_!1=h_f(v0).','Known source assertion with standard Yoneda/Kan proof; representable presheaves follow because their element categories have terminal objects.'),
'prop:fork-total-asphericity-failure':('Grothendieck, Les Derivateurs XII Proposition9(b) and attempted repair,ms97–100/cote157-3scans148–151, already marked false; explicit corrected example atscans345–347.','Authorial withdrawal and sphere example; complete verification for W_infinity and all nonzero coefficient rings uses homological reverse excision.'),
'prop:kan-monomorphism-failure':('Grothendieck, Les Derivateurs XII,ms98–99/cote157-3scans149–150, especially the author\'s margin identifying failure already for the fork.','Pointwise two-to-one map between Kan-extended representables, and failed intersection preservation; not an unacknowledged new source error.')}

# coverage, labels, covered components, missing components, proposed status
P={}
def put(eid,cov,labels,covered,missing='',status=''):
 P[eid]=(cov,labels.split(),covered,missing,status)
put('E:DER_LOCALIZERS:A8','partial','prop:finite-failure-reverse-excision','XII Theorem2 is false, with the finite witness.','The homological-only R3 inference, the four axioms equivalence, W_Z containment, and non-RT-fixed accessible examples A.5–A.7 are not established by the admitted labels.')
put('E:POLES:B.8','wholly covered','prop:finite-failure-reverse-excision prop:corrected-axiom-dependencies prop:reverse-excision-dwyer','Failures of W7,W7bis,Loc6b,Loc6c; resulting false bundles in XII2 and XVI5.4; classical-Dwyer reverse-edge counterexample.',status='proved')
put('E:POLES:G.2','partial','prop:forward-sieve-gluing prop:finite-failure-reverse-excision prop:corrected-axiom-dependencies','Forward clauses hold, reverse clauses/Loc6c fail, and the historical theorem/remark is addressed.','The source additionally includes object-to-cube reduction under retract closure. The selected dependency proposition does not establish that reduction.')
put('E:SA32:B-item-200179','partial','prop:finite-failure-reverse-excision prop:corrected-axiom-dependencies','The final cube assertion for W_infinity is identified and refuted.','Bimodule description of topos gluing, mixed Kan pushouts and crossing Hom-set formulas are outside these admitted facts.')
put('E:SA32:B-item-200185','wholly covered','prop:finite-failure-reverse-excision prop:corrected-axiom-dependencies','Full historical statement, author\'s unperformed verification, finite counterexample and forward correction.',status='false as stated, with the counterexample and the corrected statement')
put('E:SA32:B-item-200196','wholly covered','prop:finite-failure-reverse-excision','The absence of an exact locator in this particular source note is a bounded bibliographic observation; its cohomological shortcut cannot prove the refuted implication.',status='known, cited')
put('E:TOTAL_ASPHERICITY:A:audit-prop7counter','wholly covered','cor:sieve-equivalence-nonaspherical-comma prop:finite-failure-reverse-excision','The exact finite one-complement counterexample and failures of both full axioms; source condition cannot be deleted.',status='proved')
put('E:POLES:A.2','wholly covered','lem:sieve-cover-nerve prop:corrected-axiom-dependencies','Sieve square, full biconditional and three-clause cube definitions, including empty cases.',status='known, cited')
put('E:POLES:A.3','wholly covered','prop:corrected-axiom-dependencies','All three Loc6 clauses, author\'s exclusion of6c from Loc6, and the Loc6-prime/XII notation crosswalk.',status='known, cited')
put('E:POLES:A.10','wholly covered','prop:corrected-axiom-dependencies','All three exact implication formulas and W7⇒W7bis, with the two degenerate-cover proofs.',status='known, cited')
put('E:SA32:B-item-200186','partial','prop:corrected-axiom-dependencies','Cube⇒square by identity-component specialization.','The questions whether the square gives the third asphericity clause and whether cube is strictly stronger need their exact modern resolution, beyond the proved directions.')
put('E:SA32:B-item-200191','wholly covered','prop:corrected-axiom-dependencies','The operative axiom is W7; source transcript reads deleted8 followed by7 and definitions fix its mathematical identity.',status='known, cited')
put('E:SA32:B-item-200883','not covered','','Only the W_infinity specialization is in the admitted section.','Forward gluing and reverse failure for every finite truncation W_n, including n=0, require their own stated proof. Do not infer the full finite-n theorem from W_infinity alone.')
put('E:SA32:B-item-200889','wholly covered','prop:corrected-axiom-dependencies','All four clause readings of the exact two degenerate covers.',status='known, cited')
put('E:POLES:G.4','partial','cor:sieve-equivalence-nonaspherical-comma','Unqualified one-complement converse is false for W_infinity.','Positive equivalences under full W7bis, the multi-point Corollary5, and the forward statement for every fundamental localizer are not proved by the counterexample alone.')
put('E:TOTAL_ASPHERICITY:A:audit-prop7','not covered','','The printed strong hypothesis has been checked at its source.','Its complete equivalence under arbitrary complementary-category replacements and all point tests remains to be proved/admitted; a negative specialization is not a proof of this positive theorem.')
put('E:SA32:B-item-200200','not covered','','Source-scope comparison only.','Full conditional equivalence under complement replacement and the point-test reduction, including the one-complement positive criterion.')
put('E:SA32:B-item-200222','wholly covered','cor:sieve-equivalence-nonaspherical-comma','Exact cross-reference to Corollary4/Theorem4 and its retained strong hypothesis.',status='known, cited')
put('E:SA32:B-item-200223','partial','cor:sieve-equivalence-nonaspherical-comma','Necessity of distinguishing the strong axiom from W_infinity, and Thomason\'s actual adjoint condition.','Positive exactness of the conditional one-point corollary and the full comparison with the manuscript\'s proposed asphericity condition.')
put('E:SA32:B-200059','not covered','','Source hypotheses read.','Positive full-W7bis one-point equivalence and its last-closed-point variant are not supplied by the admitted counterexample.')
put('E:SA32:B-item-200283','partial','cor:sieve-equivalence-nonaspherical-comma','The unconditional W_infinity version fails and the source explicitly retains the strong axiom.','Conditional positive equivalence and complete Corollary5 last-point reduction.')
put('E:SA32:B-item-200295','wholly covered','cor:sieve-equivalence-nonaspherical-comma','Exact endpoint resolution of the earlier pointer, including the strong axiom.',status='known, cited')
for eid,missing in [
 ('E:POLES:G.8','The explicit reverse-smoothness counterexample, forward theorem and Corollaries1–3 for every fundamental localizer, and positive strong-axiom converses.'),
 ('E:SA32:B-200058','Smooth Grothendieck integrals, strict fibre formula, universal equivalence conclusion, all smooth/proper pushout criteria, and the conditional converse.'),
 ('E:SA32:B-item-200280','Smoothness of the integral comparison, strict fibre formula, the strong-axiom converse and proper dual.'),
 ('E:SA32:B-200061','The corrected inward-fork Grothendieck fibration, relative TheoremA application and central-fibre detection criterion.'),
 ('E:SA32:B-item-200304','The exact noncommuting square, corrected fibration and both indicated directions of its fibre criterion.')]:
 put(eid,'not covered','','The distinction between forward and reverse source hypotheses is recorded.',missing)
put('E:POLES:G.9','partial','prop:finite-failure-reverse-excision','The finite sieve cover supplies the obstruction mechanism to reverse reflection.','The presheaf/category-of-elements passage, positive pushout assertion for every modern fundamental localizer and both forward implications still need their own proof. Even the presheaf-form counterexample must print that passage.')
put('E:SA32:B-200064','partial','prop:finite-failure-reverse-excision','Reverse reflection is invalid in the underlying finite-cover example.','Full presheaf pushout comparison, its general-localizer forward implications, and the explicit translation of the finite cover to subterminal presheaves.')
put('E:SA32:B-item-200302','not covered','','No general category-of-elements theorem is among the admitted labels.','Strict pushout-and-pullback statements in both categories and W-homotopy cocartesianness in the stated generality.')
put('E:SA32:B-item-200317','not covered','','Source annotation is identified.','General smooth/sieve homotopy-pushout criterion at the source\'s weakened hypothesis.')
put('E:SA32:B-item-200318','wholly covered','prop:corrected-axiom-dependencies','The formerly outstanding crosswalk is now matched: the local forward square clause is XVI Loc6-prime-a. Historical reading-state metadata should be retained, not recast as a theorem.',status='known, cited')
put('E:POLES:G.15','partial','prop:corrected-axiom-dependencies','The opening reference is reversed; Proposition6 gives W7⇒W7bis.','Square⇒first two cube clauses, retract argument for third clause, and the missing replacement comparison referred to as A.8–A.12 are not proved by the selected directions.')
put('E:SA32:B-200086','partial','prop:corrected-axiom-dependencies','The erroneous opening historical reference is corrected.','The asserted converse from full W7bis to the cube and its retract-closure clause remain outside the selected proposition.')
put('E:SA32:B-item-200430','partial','prop:corrected-axiom-dependencies','The historical implication is reversed.','The general replacement pushout comparison referred to in its first sentence is not supplied merely by the finite-grid calculation.')
put('E:SA32:B-item-200433','wholly covered','prop:corrected-axiom-dependencies','The source\'s precise circularity warning is identified; it asks for a replacement-pushout comparison and must not assume the desired cube theorem.',status='known, cited')
put('E:SA32:B-item-200439','partial','prop:corrected-axiom-dependencies','The backward reference is corrected.','The broader promised replacement of the appendix argument by XVI remains separate; the elementary direction proposition does not constitute that replacement.')
put('E:POLES:G.22','partial','prop:finite-failure-reverse-excision prop:corrected-axiom-dependencies','The all-axioms portion is false because it includes Loc6b.','Accessibility, all other axioms in the list, and independence of the detailed accessibility proof from reverse excision still require their own checks. Preserve rather than discard them.')
put('E:POLES:D.4','partial','prop:finite-failure-reverse-excision prop:corrected-axiom-dependencies','The full-reverse axiom cannot be read as a property of W_infinity.','The unrestricted strengthened minimum is total; the forward-only minimum equals W_infinity; and the no-contained-minimum assertion need the relevant minimum/two-pole results with exact hypotheses and primary credits.')
put('E:SA32:C-C-SA32-300312','partial','prop:forward-sieve-gluing prop:finite-failure-reverse-excision prop:corrected-axiom-dependencies','Exact full-Loc6 scope and forward/reverse behavior of ordinary weak equivalences; root has separately identified the no-contained-minimum consequence.','The unrestricted strengthened minimum being total is a further two-pole theorem. Preserve Cisinski\'s weak-minimum credits; they do not prove this stronger theorem.')
put('E:SA32:C-SA32-300316','partial','prop:finite-failure-reverse-excision prop:corrected-axiom-dependencies','The extra all-axioms bundle fails in its Loc6 component.','The positive countable-subcategory accessibility theorem is the main first clause and is not proved in the gluing section.')
put('E:SA32:C-SA32-300321','partial','prop:corrected-axiom-dependencies','The strong Loc6 content of the stability-list conjecture is identified.','The minimum bare-localizer question, strengthened minimum, Loc7-to-D reduction underLoc8, and coproduct consequence need their actual source results, not just a reverse-excision counterexample.')
put('E:POLES:G.5','wholly covered','prop:terminal-total-asphericity prop:fork-total-asphericity-failure prop:kan-monomorphism-failure prop:homological-reverse-excision','Retracted union and retraction repairs fail, including for every nonzero coefficient ring despite full homological W7; explicit Kan-monomorphism/intersection failure.',status='proved')
put('E:TOTAL_ASPHERICITY:A:audit-prop9b','wholly covered','prop:terminal-total-asphericity prop:fork-total-asphericity-failure prop:homological-reverse-excision','Two total sieve branches and total intersection, both retractions, nontotal union for W_infinity and every nonzero coefficient ring; full strong hypothesis holds in homology.',status='proved')
put('E:SA32:B-item-200227','wholly covered','prop:terminal-total-asphericity prop:fork-total-asphericity-failure prop:kan-monomorphism-failure','Terminal categories and representable presheaves, authorial retraction of the union/retraction assertion, and negative outgoing-fork result.',status='proved')
put('E:SA32:B-200094','partial','prop:four-object-sphere prop:fork-total-asphericity-failure','Noncontractible terminal representable-span pushout example and failure of fork totality.','The universal assertion that every ambient category with such a terminal representable-span pushout is simply connected is not proved by the one example.')
put('E:SA32:B-200097','wholly covered','prop:four-object-sphere','Exact sphere type, terminal representable pushout, no retraction, pi1 and H2.',status='proved')
put('E:SA32:B-item-200474','wholly covered','prop:four-object-sphere','Exact four-object category, S2 rather than S1, and no retraction fixing its circle subcategory.',status='proved')
put('E:SA32:B-item-200475','wholly covered','prop:four-object-sphere prop:fork-total-asphericity-failure','Pointwise terminal pushout and the resulting failure of XII-totality.',status='proved')
put('E:SA32:B-item-200478','partial','prop:four-object-sphere','Corrected pi1 and H2; Corollary4 is explicitly conditional.','This is a reading-question row: the associated uncertain W1/W_infinity glyph and extra point before V_prime_0 remain uninspected optically. Mathematics is settled; do not claim the entire reading question resolved.')
put('E:SA32:B-item-200496','wholly covered','prop:four-object-sphere','C0,C1,C2 ranks4,6,4 and no higher chains; ranksd1=d2=3; torsion-free H1=0 gives primitive imd2 and Smith diagonal1,1,1,0.',status='proved')
put('E:POLES:G.6','partial','prop:six-object-pushout prop:grid-boundary-noncofibration','The appendix sphere/grid instance and its false pi1 computation are repaired.','The separate general mechanism at XII ms104–107, for every nonempty simply connected auxiliary Y, and its contractibility-if-and-only-if are not proved by the finite instance.')
put('E:SA32:B-200099','partial','prop:grid-boundary-noncofibration','Exact Phi2×Phi2: asphericity toward generated closure, failed intrinsic cofibration, repaired pushout route.','The source\'s broader n,m family and indexing parity must be settled. Do not read the narrow printed25-object theorem as full admission of the general source proposition.')
put('E:SA32:B-item-200476','partial','prop:grid-boundary-noncofibration','For n=m=2, all slices in generated closure are contractible and four corner slices lack terminal objects.','The full parameter scope and the claimed Dwyer property after deleting four corners have not been independently certified by the two corner-inclusion checks.')
put('E:SA32:B-item-200477','wholly covered','prop:six-object-pushout','Exact p:fork→terminal extension is a weak equivalence; square cobase change has S3 target.',status='proved')
put('E:SA32:B-item-200493','wholly covered','prop:finite-failure-reverse-excision','Corrected source cross-reference is Corollary4,ms149; the explicitly required W7bis cannot be supplied by W_infinity.',status='known, cited')
put('E:SA32:B-item-200497','wholly covered','prop:grid-boundary-noncofibration','All five exact comma categories of the nine-object corner and their initial objects, with independently executed adjoint/slice checks.',status='proved')

assert {r['eid'] for r in mapped}==set(P)
def takegroup(t,start):
 assert t[start]=='{';d=1;i=start+1
 while d:
  if t[i]=='{' and t[i-1]!='\\':d+=1
  if t[i]=='}' and t[i-1]!='\\':d-=1
  i+=1
 return t[start+1:i-1],i

def strip_source_tex(eid,t):
 if t.startswith('\\begin{claim}'):
  i=len('\\begin{claim}')
  for _ in range(3):_,i=takegroup(t,i)
  t=t[i:]
 else:t=re.sub(r'^\\begin\{(?:theorem|proposition|lemma|corollary)\}(?:\[[^\]]*\])?','',t)
 t=re.sub(r'\\label\{[^}]*\}','',t)
 t=re.sub(r'\\end\{(?:claim|theorem|proposition|lemma|corollary)\}\s*$','',t)
 for a,b in [(r'\Winfty',r'{W_\infty}'),(r'\W',r'{W}'),(r'\Z',r'\mathbb{Z}'),(r'\Cat',r'\mathrm{Cat}'),(r'\Fl',r'\operatorname{Mor}')]:
  t=re.sub(re.escape(a)+r'(?![A-Za-z])',lambda m:b,t)
 t=re.sub(r'\\claimref\{([^}]*)\}',lambda m:'source statement~'+m[1],t)
 return t.strip()
rows=[]
for r in mapped:
 eid=r['eid'];e=entries[eid];j=None
 try:j=json.loads(e['text'].strip().rstrip(','))
 except:pass
 statement=tex[eid] if j is not None else strip_source_tex(eid,e['text'])
 cov,labels,covered,missing,status=P[eid]
 assert cov=='wholly covered' or not status
 human=' | '.join(f'{label}: {credits[label][0]}' for label in labels)
 rows.append({'eid':eid,'source_statement_latex':statement,'source_statement_extraction':'JSON statement field rendered as LaTeX; qualifiers retained' if j is not None else 'Native source theorem statement; wrapper/private label removed; notation macros expanded','coverage':cov,'covered_components':covered,'missing_components':missing or 'None at the stated mathematical/source-record scope.','proposed_printed_labels':'; '.join(labels),'proposed_final_status':status,'status_note':'Proposal only: root must ensure all listed components occur in the admitted text. A historical positive claim can have false-as-stated status while its correction is printed as a true proposition.','human_primary_credits':human,'inherited_references_to_preserve':'; '.join(j.get('refs',[])) if j else '', 'prior_ai_source':e['source'],'source_statement_at':e['statement_at'],'source_proof_at':e['proof_at'],'source_record_sha256':hashlib.sha256(e['text'].encode()).hexdigest(),'human_expert_review':'none recorded'})
with (out/'ADMISSION_PROPOSALS.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
with (out/'LABEL_HUMAN_CREDITS.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['printed_label','human_source_and_locator','relation_and_limit','access'])
 for label,(credit,relation) in credits.items():w.writerow([label,credit,relation,'Supplied primary text/transcription inspected at the stated locus; original scan images not viewed by this worker.'])
print('rows',len(rows),'coverage',dict(collections.Counter(r['coverage'] for r in rows)))
print('proposed_statuses',dict(collections.Counter(r['proposed_final_status'] or '(none proposed)' for r in rows)))
print('human_credit_labels',len(credits))
