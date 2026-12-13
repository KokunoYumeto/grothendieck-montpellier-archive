from pathlib import Path
import csv,json,hashlib,datetime,fitz,re
A=Path(__file__).resolve().parent
B=A.parent.parent
C=Path('.')
assert (C/'input/B/index/ENTRIES_TOME.tsv').exists(), 'run from the shared project root'
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
ai='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
who=ai+' (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind37'
def read(p):
 with open(p,encoding='utf8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,h,rr):
 with (A/(p+'.tsv')).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(h.split() if isinstance(h,str) else h)
  w.writerows(rr)
csv.field_size_limit(10000000)
iv=read(B/'INVENTORY.tsv');iv={x['row_id']:x for x in iv}
F,E,S,R,H,C,T,X,U,Z='sec:xvi-fib ce:xvi-base-change par:xvi-split par:xvi-composition sec:xvi-eighteen cor:xvi-absolute-eight sec:xvi-transfer ce:xvi-transfer par:xvi-two-units par:xvi-arrows'.split()
titles=dict(zip([F,E,S,R,H,C,T,X,U,Z],['Which changes of base suffice?', 'The disjoint point in the base test', 'Split families', 'Composition and retracts', 'Eighteen conditions on six classes', 'The rectangle under the absolute axiom', 'Can one compare the objects separately?', 'Separate comparisons', 'The two units', 'The conditional arrows']))
assert list(titles)==re.findall(r'\\label\{([^}]+)',(A/'fib.tex').read_text())
K='known, cited'
P='proved'
Q='false as stated, with the counterexample and the corrected statement'
N='not printed, nonmathematical record'
Brow='prop:biloc33-brown'
entries=[
(3531,F,K,'XVI §4 studies six families, separating the reference localizer from the ambient one. The contractible-base condition is the old fibration test.', '27–41, scans 303–317','001–043','Keep the transport, perfect and contractible-base classes separate throughout. Their tests against W are classified in the corollary.',H+' '+C),
(3532,E,Q,'Strong saturation alone does not pass from the contractible-base test to the homotopy-equivalence test. It suffices in conjunction with relative Theorem A.', '27, 32, scans 303, 308. XII, pp. 1–3, 51–52, 157-3 scans 052–054, 102–103','001–002','Use cylinder ends on each slice followed by cancellation after localization. The degree-two transport with a second component defeats the implication under the absolute axiom, even with filtered closure.',F),
(3533,C,P,'Every functor factors as a nerve weak equivalence followed by an ordinary smooth and proper map, also as such an equivalence followed by a split fibration with ordinarily weak transports.', '28–29, scans 304–305','006–009','The eventual fence supplies the perfect factor. Apply the free split comparison at the minimum, where relative results apply. The all-type endpoint fails properness.', 'prop:paths-map-factor prop:paths-lifting prop:biloc33-contraction'),
(3534,R,P,'Intrinsic maps compose and admit base change. Retracts require care. Smooth and proper maps admit retracts even under the absolute axiom. Locally constant Grothendieck fibrations and weak fibrations can each fail composition.', '29, 35, scans 305, 311','010–014','Absolute asphericity passes to retracts by terminal maps and split cancellation. Duplicating one point over a discrete pair disproves unconditional intrinsic retract closure. The regular two-cover detects failure of composition for both classes.', 'lem:biloc33-intrinsic ce:wk27-pi '+E),
(3535,H,P,'Inclusion of a class admitting weak-then-class factorization into the intrinsic fibrations supplies enough intrinsic fibrations. The transport and contractible-base versions agree as tests.', '31–32, scans 307–308','017–019','The first implication uses the factorization as given. Test equivalence follows by restriction to the ordinary minimum, independent of equality of the candidate classes.',C+' '+Brow),
(3536,S,P,'Split fibrations use strict contravariant diagrams. Forgetting cleavages is generally not full, but gives an equivalence after inverting fibrewise weak comparisons.', '33–35, scans 309–311. VI, p. 175, 157-2 scan 229','020–022','A cartesian section can change chosen lifts. The diagram of cartesian sections over slices is split and evaluates by a fibre equivalence. Universal and fibrewise comparisons agree here for relative markings.', 'prop:biloc33-contraction'),
(3537,H,P,'Relative Theorem A suffices for the indicated left adjoint. The (7a) to (7b) to (7c) chain and its implication to (7F) follow separately.', '36–37, 39, scans 312–313, 315','023–027','Use the marginal correction on 312. Postcomposition and the comma replacement give the adjunction. For the fibration chain use the factorization lemma and then compare with the identity.',C+' prop:mc-adj'),
(3539,H,Q,'The implication from B to C fails for arbitrary classes and holds if identities belong.', '40–41, scans 316–317','035–039','The single inclusion of the initial end of the interval tests only its identity in B. Pullback at the other end disproves C. The hypothesis of containing identities was deleted.',Brow),
(3541,H,K,'The least weak localizer in XVI, pp. 28–30, equals ordinary nerve weak equivalences.', '28, 30, scans 304, 306','006, 015','Cisinski’s minimum theorem applies to the split rule implied by the opposite-composites axiom. The original two names record a historical distinction.', 'prop:wk27-minimum'),
(3542,C,P,'Even (7b) forces forward gluing and its weaker variant. Thus the proposed separation of these conditions by (7) fails.', '37, scan 313','026','The only two possibilities are ordinary weak equivalences and all maps. Both satisfy relative Theorem A and hence forward gluing. This does not assert that existence of the left adjoints characterizes (7).','thm:wk27-relative prop:mc-adj'),
(3543,H,K,'The heading is the fibration axiom (7).', '38, scan 314, line 20','031–034','The preceding announcement on 312 and the edition p. 23 specify (7). The gluing axiom is (6).',''),
(3544,H,K,'The added clause F specifies a category with fibrations.', '39, scan 315, line 22','034','Compare the description with (W, Fib_W) on 336. The terminal projections and intrinsic fibration class fix the variance.',C),
(3545,H,K,'The second factor p of f=pi is required to belong to the candidate class.', '41, scan 317, line 29','042','The right factor supplies an intrinsic fibration. Compare the repeated factorization hypothesis on 319.',Brow),
(3546,H,K,'The three tests and the six-class list are distinct displays, both marked (4.4.1) in the manuscript.', '40–41, scans 316–317, lines 23 and 4','036–041','The edition uses (4.4.2) for the second and omits the sixth class found at the end of 317 line 4. Cite the two by contents.',''),
(3547,H,K,'Reference V or W changes the candidate class. The tested weak maps and universal conclusions use W in either case.', '28–30, 39–40, scans 304–306, 315–316','015–019, 031–038','The choice V=W is specialization. The free split and ordinary path comparisons at the minimum are weak for both markings.',C),
(3548,H,K,'The reference to Brown concerns his category of fibrant objects, factorization lemma and base extension lemmas.', '38, 43–44, scans 314, 319–320','042, 046','Checked Brown, Trans. Amer. Math. Soc. 186, Part I §1 p. 421 and §4 Lemmas 1 and 2 pp. 428–429. The second lemma uses the first and the earlier factorization.',Brow),
(3549,H,K,'The references on p. 41 lead to Corollary 4.4.10 on p. 54 and the diagram on p. 48.', '41, 48, 54–55, scans 317, 324, 330–331','040–041, 056, 065–066','Corollary 4.4.10 supplies the commuting-square argument. The preceding lemma covers only A and C.',T+' '+X),
(3550,H,K,'Read (6) for gluing, (7) for fibrations, (8) for filtered closure, (1 bis) for retracts, (1 ter) for strong saturation and (3 bis) for relative Theorem A.', '27, 32, 36, 38–39, scans 303, 308, 312, 314–315','024–034','The opening conventions on 270–271 and the correction on 312 identify the numbering. The local occurrence of (1 bis) for strong saturation on 314 is misleading.',F),
(3551,C,P,'Identifying the transport and weak triples twice leaves twelve conditions. Each perfect triple reduces to one, leaving eight before further identifications.', '41, scan 317, line 19','040–041','Both manuscript and edition p. 24 n. 28 misidentify the second pair. The perfect classes meet the Brown premises. The dichotomy further identifies all eight.',H),
(3552,H,P,'The second group of leaves treats the factorization lemma, Brown’s comparison, the rectangle, universal replacements and the first sequential assertion.', '42–57, scans 318–333','042–072','The first argument begins at 317. The proof begun at 332 continues on 333. The unit claim needs a different scope from the equivalence of tests.',C+' '+T+' '+U),
(3553,C,P,'The ordinary perfect factorization followed by free split replacement gives weak-first factorization into both reference transport classes.', '42–43, scans 318–319','044–045','Use the perfect map at the ordinary minimum before applying relative Theorem A to the free comparison. Preservation by every possible weak fibration replacement is unnecessary.', 'prop:paths-map-factor prop:biloc33-contraction '+U),
(3555,Z,P,'Both perfect triples reduce to a single condition. The composition reformulations for the two remaining W-classes hold, although closure by itself is not automatic.', '44–47, scans 320–323','048–055','C already forces the two endpoints. In the ordinary case use the intrinsic comparison and in the total case compose cartesian lifts. The component example excludes automatic composition.',R+' '+C+' cor:biloc33-list'),
(3556,C,P,'All implications in the rectangle hold under the absolute axioms. A commuting square suffices for the comparison of B tests.', '47–55, scans 323–331','055–067','The historical dotted arrow uses (7) for the reference. Restriction to the minimum proves all reverse arrows as well and avoids a general-purpose compatible replacement.',T+' '+U+' '+Z),
(3557,C,P,'Corollary 4.4.11 assumes sequential closure only on the reference. Its four tests agree even without this assumption.', '55–57, scans 331–333','068–071','Distinguish the equivalence from the path-unit argument. The latter is justified for relative sequential references and fails in the stated absolute generality.',E+' '+U),
(3558,H,P,'The terminal F of the diagram asks for enough intrinsic W-fibrations. The separate F(V) uses the reference, and a calligraphic F denotes a class of maps.', '44, 48, 50, scans 320, 324, 326','049, 056–059','The implication to F factors every map through an ordinary perfect map and uses A on that class. For F(V) the marking itself changes.',C+' '+Z),
(3559,X,Q,'Separate universally weak comparisons transfer A and C, but can fail to transfer B. Squares on weak test arrows suffice for B.', '51–54, scans 327–330','060–065','The pentagon fails after intersection with a. In Cat the fork replacement is universal and lacks a section. Adding two copies excludes comparisons with the identity. Pullback to 1 disproves B.',T+' lem:biloc33-transfer'),
(3560,H,K,'The forward chain on p. 45 cites Corollary 4.4.2.', '43, 45, scans 319, 321, line 24','045, 052','The chain appears at that corollary on 319. Item 4.4.7 gives the later diagram.',''),
(3561,H,K,'The inclusion is of reference perfect maps in intrinsic W-fibrations. The membership concerns p and yields a category with fibrations.', '50, scan 326, lines 16–18','058–059','The ordinary perfect projection of a discrete pair to a point excludes membership in W in general. The right factor p has the intended property.',C),
(3562,U,K,'The input class in the proof of Corollary 4.4.11 is the contractible-base class for V.', '56–57, scans 332, line 14, and 333, line 7','068, 070','The preceding display and continuation give the weak fibration symbol. The intrinsic class would supply too few inputs.',C),
(3563,U,K,'The mark at the unit on p. 56 adds no hypothesis to universality over the indicated base.', '56, scan 332, line 14','068','The photograph leaves the small sign uncertain. The proof requires i in the universal marking of the slice and the next triangle specifies the map.',''),
(3564,T,K,'Number 4.4.10 denotes the corollary on compatible replacements.', '54–55, scans 330, 331, line 13','065–067','The explicit heading on 330 resolves the description as a lemma on 331.', 'lem:biloc33-transfer'),
(3565,H,K,'The Brown reference is Lemma 3.2.1 on p. 20. The class diagram is on p. 30. The factorization lemma runs across pp. 41–42.', '20, 30, 41–45, scans 296, 306, 317–321','042, 046–047','The earlier statement is dual. The comparison of the three tests requires the terminal-map, closure and factorization premises.',Brow),
(4106,U,Q,'The path projection is ordinary perfect. The unit need not be universally weak even for the same strongly saturated, filtered-closed absolute marking. It is universal for a relative sequential marking tested on its own weakly fibred inputs.', '56–57, scans 332–333. VI, pp. 192–194, scans 246–248','068–072','Cut the finite support from the first endpoint over T/t and use relative Theorem A before sequential closure. The degree-two example rules out the absolute claim and changing markings. The implication from D_V to A survives by a different argument.',E+' '+C),
(4107,C,P,'All four indexed tests and all four ambient tests agree. Each implies enough intrinsic W-fibrations.', '58–64, scans 334–340','073–078, 082–083','Restrict to the minimum class before transferring C. The relative and sequential hypotheses in the diagram are unnecessary for this conclusion.',H+' '+Z),
(4109,Z,P,'Under strong saturation and relative Theorem A, B implies A. The additional hypotheses can be removed for this implication.', '61–62, 64, scans 337–338, 340. XII, pp. 53–56, 157-3 scans 104–107','080–081, 083','XII Proposition 1 cites equivalence on locally constant objects. The dichotomy bypasses this premise. For the coefficient claim see the preceding chapter with the old fibre test.',C+' thm:xv-shift'),
(4112,C,P,'D implies A, and D_V implies A even without sequential closure on either marking.', '64–65, scans 340–341','084–085','The photograph and context support sans on scan 341, where the edition prints sous. Restriction to the ordinary minimum bypasses sequential closure on both localizers.',Z),
(4114,Z,P,'No internal arrow is strict. The arrow to enough fibrations is strict, as witnessed by every finite truncation localizer.', '70–71, scans 346–347','098–099','The internal equivalences use the ordinary minimum. Enough intrinsic fibrations for every finite truncation are established separately. The cancelled sentence does not present an extra claim.',C+' prop:rc42-table cor:fib30-sphere'),
(4117,Z,P,'Theorem 4.4.13(4a) holds under (7F) on V and in fact without this extra hypothesis.', '47, 61, 63, scans 323, 337, 339','055, 079, 082','Corollary 4.4.6 uses a stronger premise. The component case has enough fibrations without transport composition closure. Restriction to minimum classes proves the stronger conclusion directly.',R+' '+C)]
assert {i for i,*_ in entries}==(set(range(3531,3566))-{3538,3540,3554})|{4106,4107,4109,4112,4114,4117}
out=[];ee=[]
for i,k,status,st,loc,aa,why,parts in entries:
 x=iv[f'B-{i:05d}'].copy()
 source=x['source_id'].split('-')[-1]
 credit='Alexander Grothendieck, XVI, §4 and references at the cited passages. Earlier SA32-'+source+', SA32 agent '+('b' if i<4000 else 'c')+', '+ai+'. DER XVI-B'+aa+', '+ai+'.'
 if i in (3532,3534,3542,3559,4106,4107,4112,4114,4117):credit+=' Further proof or counterexample in this section by '+ai+'.'
 x.update(statement=st,place='Chapter 45, '+k+', Montpellier 157-4, XVI, manuscript pp. '+loc+'.',printed_label=k,status=status,checks=who+', '+now+'. Targeted proof and source check. See records/C2_XVI_FIB/COMPARISON.md and SOURCE_RECEIPTS.tsv.',credited_to=credit,reason=why,processing_state='Checked at the indicated scope.',printed_components='; '.join([k]+parts.split()))
 out.append(list(x.values()))
 ee.append([k,now,who,'targeted proof check',why,x['source_id']])
save('INVENTORY_candidate',list(x),out)
save('CHECK_EVENTS_candidate','statement_id date who type outcome original_statement_id',ee)

flags=[
(309,'8',r'\(\mathrm{Hom}(S,\mathrm{Cat})\)',r'\(\mathrm{Hom}(S^{\mathrm{op}},\mathrm{Cat})\)','The transports are contravariant and the later display at 311 confirms the opposite.','sure'),
(314,'11',r'\(\mathrm{Loc}(1\,\mathrm{bis})\)',r'\(\mathrm{Loc}(1\,\mathrm{ter})\)','Strong saturation is (1 ter) at 314 line 18 and on 337–338. The first number here is a slip.','sure'),
(314,'20','Loc 6','Loc 7','Compare the announcement on 312 and the heading in the edition p. 23.','sure'),
(315,'22','cat. à cofibrations','cat. à fibrations','See the pair involving intrinsic fibrations here and again on 336.','sure'),
(315,'24–26','b est un cas particulier de c','c est un cas particulier de b','Take Y=S and q the identity in the b diagram. The stated implication goes in the correct direction.','sure'),
(317,'4','(4.4.1) and the six classes','Retain the six. Cite this as the list, corresponding to (4.4.2) in the edition.','The earlier (4.4.1) is at 316. The edition p. 24 numbers this list separately but omits its last entry.','likely'),
(317,'19',r'\(\mathcal F_W,\mathcal F_{W_0}\)',r'\(\operatorname{Parf}_W,\operatorname{Parf}_{W_0}\)','It is the two perfect triples that collapse by the Brown argument on 320. The edition p. 24, n. 28 repeats the slip.','sure'),
(323,'17','Corollaire 4.46','Corollaire 4.4.6','Between 4.4.5 and 4.4.7, as in edition p. 27.','sure'),
(326,'16',r'\(\operatorname{Parf}_{W_0}\subset\ldots W\)',r'\(\operatorname{Parf}_{W_0}\subseteq\operatorname{Fib}_W\)','The following factorization requires membership in intrinsic fibrations. A discrete pair over a point is perfect and need not be weak.','sure'),
(326,'18',r'\(f\in\mathrm{Parf}_{W_0}\)',r'\(p\in\mathrm{Parf}_{W_0}\)','The displayed factorization f=pi puts i in the reference marking. The second factor is p.','sure'),
(331,'13','lemme 4.4.10','corollaire 4.4.10','See the heading at 330.','sure'),
(332,'14',r'\(\mathrm{Fib}_{W_0}\), small mark on \(i\)',r'\(\mathrm{Fibf}_{W_0}\), leave the small mark unresolved.','Compare the display at 332 line 10 and 333 line 7. The photograph does not identify the sign on i securely.','likely'),
(333,'17',r'\(j_\infty\) and \(i_\infty\)',r'The same unit \(i_\infty\).','The triangle and following cancellation involve just one comparison to the path object.','sure'),
(337,'33',r'\(\mathrm{Loc}(6\mathrm c)\)',r'\(\mathrm{Loc}(7\mathrm a)\)','Compare the equivalent inclusions on 323 and in the preceding lines of this page.','sure'),
(338,'13',r'\(\mathrm{Loc}(7\mathrm c)\)',r'\(\mathrm{Loc}(7\mathrm a)\)','A and B concern the intrinsic inclusion and the preservation of comparison maps. Edition p. 35 corrects this.','sure'),
(338,'19',r'\(4^\circ\), c, XII or VII',r'\(4^\circ\), b, XII','The last two clauses are a and b. Proposition 1, p. 54, is in XII, 157-3, scan 105. Edition p. 35 gives both readings.','sure'),
(339,'15',r'\(W_0(7\text{ or }7\mathrm F)\)',r'Possibly \(W_0(7)\) in the diagram. Preserve \((7\mathrm F)\) at 337.','The photograph suggests the shorter form. The theorem and the earlier corollary have different hypotheses. The proof covers both.','possible'),
(341,'16','sans hypothèse','Retain sans hypothèse.','The edition p. 37 prints sous. The photograph and the question following a theorem under exactly that hypothesis support sans.','likely')]
assert not set((x['page_file'],x['line']) for x in read(B/'READING_FLAGS.tsv'))&set((f'157-4_scan{i}.tex',j) for i,j,*_ in flags)
save('READING_FLAGS_candidate','cote page_file line transcription_has likely_reading why how_sure',[('157-4',f'157-4_scan{i}.tex',*rr) for i,*rr in flags])
AG='Alexander Grothendieck'
xvi,xii,vi,ha,gi,ma,br,ci='GrothendieckDerivateursXVI GrothendieckDerivateursXII GrothVIHotC2 Hatcher2002 Giraud1964 Maltsiniotis2020 BrownBiloc33 Cisinski2006'.split()
sources={xvi:(AG,'Les Dérivateurs XVI, Montpellier and Paris, 18 March 2019'),xii:(AG,'Les Dérivateurs XII, Montpellier 157-3'),vi:(AG,'Les Dérivateurs VI, HOT, Montpellier 157-2'),ha:('Allen Hatcher','Algebraic Topology, Cambridge University Press, 2002'),gi:('Jean Giraud','Méthode de la descente, Mémoires de la SMF 2, 1964'),ma:('Georges Maltsiniotis','La théorie de l’homotopie de Grothendieck, augmented provisional edition, March 2020'),br:('Kenneth S. Brown','Abstract homotopy theory and generalized sheaf cohomology, Trans. Amer. Math. Soc. 186 (1973), 419–458'),ci:('Denis-Charles Cisinski','Les préfaisceaux comme modèles des types d’homotopie, Astérisque 308, 2006')}
def src(z):return z+' — '+sources[z][1]
notes=[
(F,xvi,'uses','Montpellier 157-4, pp. 27–28 and 32, scans 303–304, 308. Edition pp. 18–20.','Definitions of the old and intrinsic fibration tests and local notation.'),
(F,xii,'uses','157-3, pp. 1–3 and 51–52, scans 052–054 and 102–103. W(2), Theorem 3 and Definition 4.','Use the relative axiom over cylinders before using strong saturation on the adjacent composites.'),
(E,xvi,'corrects','Montpellier 157-4, pp. 27 and 56–57, scans 303, 332–333. Edition pp. 18–19, 32–33.','The stronger test and the proposed universal unit can fail under the absolute axioms. The degree-two example and cohomology marking are supplied here by '+ai+'.'),
(E,xii,'uses','157-3, pp. 1–3, 51–52. Compare the relative marking with the absolute opening axiom of XVI.','The earlier result includes a relative premise, beyond the strong saturation named in XVI.'),
(E,ha,'uses','Proposition 1A.2 p. 84, Theorem 2.35 and Cellular Boundary Formula pp. 139–140, Theorem 2A.1 p. 166, Theorems 3.2 and 3.5 pp. 195 and 203.','Low-dimensional cellular chains and cochains, maximal tree generators, abelianization and the degree-one universal coefficient calculation.'),
(S,xvi,'uses','157-4, pp. 33–35, scans 309–311. Edition p. 21.','The diagram must follow inverse-image maps and use contravariance.'),
(S,vi,'uses','157-2, p. 175, scan 229.','The earlier comparison of split fibrations and the categories after inversion.'),
(S,gi,'uses','Proposition 5.6 and Lemma 5.7, pp. 70–71.','Cartesian sections, evaluation over a final object and the equivalence on each fibre.'),
(R,xvi,'corrects','157-4, pp. 29 and 35, scans 305, 311. Edition pp. 19–21.','The retract assertion requires care for intrinsic maps. The composition example is inherited from DER XVI, p. 47.'),
(R,ma,'uses','Proposition 1.1.9 and Corollary 1.1.10, p. 22.','Aspherical objects and functors pass to retracts. Apply this to the comparisons after pullback.'),
(H,xvi,'uses','157-4, pp. 28–32, 36–51. Scans 304–308, 312–327. Edition pp. 19–20, 22–29, especially p. 24 n. 28.','Distinguish the reference from the tested marking, and intrinsic from weak fibrations. Correct the class count and identities premise.'),
(H,br,'uses','Part I §1, factorization lemma p. 421, §4 Lemmas 1 and 2 pp. 428–429.','Preservation between fibrant objects and base extension along fibrations under the full Brown premises.'),
(H,ci,'uses','Theorem 6.1.18, p. 242.','Identification of the weak minimum with the nerve class.'),
(C,xvi,'extends','157-4, §§4.4.1–4.4.14, pp. 40–65, scans 316–341. Edition pp. 24–37.','The two questions on pp. 64–65 are answered by restricting the actual candidate classes to the ordinary minimum first. The dichotomy is inherited from DER XVI.'),
(C,ci,'uses','Theorem 6.1.18, p. 242.','All weak localizers under discussion contain the nerve weak equivalences.'),
(C,ma,'uses','§§3.2.41–3.2.45, pp. 180–183.','The constant-tail path factorization provides an ordinary perfect right factor. The free split comparison is applied at the minimum.'),
(C,br,'uses','Part I, §4 Lemmas 1–2, pp. 428–429.','The perfect triples also reduce formally by the Brown argument. The restriction proof only needs the forward implications.'),
(T,xvi,'uses','157-4, Lemma 4.4.9 and Corollary 4.4.10, pp. 51–55, scans 327–331. Edition pp. 29–32.','In the transfer of B the compatibility square may be chosen separately for each weak arrow.'),
(X,xvi,'question','157-4, p. 52 after Lemma 4.4.9, scans 328–329. Edition pp. 30–31.','The question precedes the added square in Corollary 4.4.10. The pentagon and finite categories refuting objectwise transfer are supplied here by '+ai+'.'),
(U,xvi,'corrects','157-4, Corollaries 4.4.11–12, pp. 56–57, scans 332–333. Edition pp. 32–33.','The unit and the conclusion have separate scopes. The finite-support slice proof uses a relative premise.'),
(U,vi,'uses','157-2, pp. 192–194, scans 246–248, especially the final marginal comparison on p. 194.','The input hypothesis for the universal unit and the one-sided infinite-path version of the alternating tower.'),
(U,ma,'uses','§§3.2.41–3.2.45, pp. 180–183.','Ordinary smoothness and properness via eventual support.'),
(Z,xvi,'extends','157-4, §§4.4.6, 4.4.13–14, scans 323, 334–341, 346–347. Edition pp. 27, 33–39.','The change from composition to enough fibrations is substantive. The same minimum proof disposes of the added hypothesis altogether.'),
(Z,xii,'uses','157-3, pp. 53–56, scans 104–107, Proposition 1.','The earlier comparison uses a locally constant coefficient assertion. The proof of the rectangle bypasses that input.')]
rd='Sites compared directly. See records/C2_XVI_FIB/COMPARISON.md, SOURCE_RECEIPTS.tsv, FIRST.md and controls.out.'
save('PROVENANCE_candidate','statement role names sources locators new_and_whose read checked_by checked_at',[(f'Chapter 45, {titles[k]} [{k}]',role,sources[z][0],src(z),loc,body,rd,who,now) for k,z,role,loc,body in notes])
m=[(k,sources[z][0]+' — '+src(z),loc,body,'Source compared at this scope.') for k,z,role,loc,body in notes]
method={
F:('SA32-200897–898 and DER XVI-B001–003','The earlier relative test is separated from the new absolute premises.'),
E:('SA32-200898, DER XVI-B002 and B070–072. Compare ce:wk27-circle and ce:wk27-pi.','Test integral cohomology only in the presence of two components, retaining a rational test everywhere. The proof checks the comma axiom by primitives.'),
S:('SA32-200902 and DER XVI-B020–022, commentary on p. 35.','Compare the localized categories by evaluation and cartesian lifts.'),
R:('DER XVI commentary on p. 47, lines 399–418. Compare SA32-200900 and DER XVI-B010–014.','The two-sheeted regular action is the earlier composition example. The intrinsic retract example uses ce:wk27-pi.'),
H:('DER XVI commentary on pp. 39–45, especially lines 357–365. SA32-200905–917, 200926–931.','The single endpoint witnesses the failure without identities. The earlier commentary corrects the right factor and distinguishes gluing, saturation and Brown conditions.'),
C:('DER XVI commentary on pp. 64–65, lines 495–528. Compare thm:wk27-perfect, thm:biloc33-eight and SA32-300302, 300307, 300312.','Use the earlier dichotomy, with restriction of each test at the minimum before any relative comparison.'),
T:('DER XVI-B060–065 and commentary on p. 54, lines 435–461. SA32-200925.','Transfer on arrows given a commuting square. No simultaneous functor required.'),
X:('DER XVI-B063 and SA32-200925. See FIRST.md, tmp/xviind.md.','Earlier records left objectwise transfer open. The pentagon was found on two current passes. The finite fork, extra copies and identity tests are in FIRST.md.'),
U:('DER XVI commentary on p. 57, lines 463–482, SA32-300301.','The earlier example uses transport from a nontrivial group to a point to refute changing markings. A degree-two transport here also defeats the same-marking assertion in absolute scope.'),
Z:('SA32-300302, 300304, 300307, 300309 and 300312. DER XVI-B073–085 and B098–099. Compare prop:rc42-table.','Read the stronger (7F) premise of the synthesis separately. Enough fibrations for truncations belong to the earlier comparison.')}
m += [(k,ai+', DER XVI and SA32',*method[k],'Previous project work and present derivations distinguished in COMPARISON.md.') for k in titles]
save('METHOD_CREDITS_candidate','label precedent locator method status',m)
save('SOURCE_TIERS_candidate','printed_label tier scope human_inputs_access basis search_record',[(k,'a' if k in (F,S,T) else 'd',titles[k],' / '.join('a. '+src(z)+' '+loc for j,z,role,loc,body in notes if j==k),method[k][1],rd) for k in titles])
receipt=[]
for key,path,url,scope in [
(xvi,'reading/XV41/157-4.pdf','https://grothendieck.umontpellier.fr/157-4.pdf','Photographs of scans 332, 339 and 341.'),
(xvi,'reading/XVI_OPEN/xvi.pdf','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/der-ch16.pdf','Selected passages of edition pp. 18–39, via accompanying text.'),
(xvi,'reading/XVI_OPEN/xvi.txt','','Searchable comparison for the cited pages.'),
(br,'reading/CB37/XVI/Brown.pdf','https://pi.math.cornell.edu/~kbrown/scan/1973.0186.pdf','Inspected page images 421, 428, 429.'),
*[(k,f'input/B/library/{f}/{f}.txt','','Printed locators in PROVENANCE_candidate.tsv.') for k,f in [(ha,'C2_Hatcher2002'),(ma,ma),(gi,gi),(ci,ci)]],
*[(k,f'input/B/his_french/{co}/{co}_scan{i:03d}.tex','','Selected manuscript passages. See COMPARISON.md and tables.') for k,co,nums in [(vi,'157-2',[229,246,247,248]),(xii,'157-3',[52,53,54,102,103,104,105,106,107]),(xvi,'157-4',[296,*range(303,342),346,347])] for i in nums],
*[(xvi,'input/B/notes/DER_XVI__DER_XVI_'+f,'','Earlier project commentary and status comparison.') for f in ['blocks.tex','claims.csv']]]:
 p=Path(path)
 receipt.append([key,url or path,p.suffix[1:].upper(),hashlib.sha256(p.read_bytes()).hexdigest(),p.stat().st_size,len(fitz.open(p)) if p.suffix=='.pdf' else '',scope])
save('SOURCE_RECEIPTS','key source format sha256 byte_count pdf_pages pages_or_locus',receipt)
print(now,len(out),len(ee),len(flags),len(notes),len(m),len(titles),len(receipt))
