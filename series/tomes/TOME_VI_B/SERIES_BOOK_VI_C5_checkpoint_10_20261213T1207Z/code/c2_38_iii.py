from c2_38_i import *
q=A/'C2_XV_REC';d=A/'C2_XV'
rec='See records/C2_XV/FIRST.md, SELECTION_FIRST.md, REVIEW.md and SOURCE_RECEIPTS.tsv, C2_XV_REC/INDEPENDENT.md, COMPARISON.md and check_recognition.out.'
hv='Hovey1999 — Mark Hovey, Model Categories'
be='Beke2000 — Tibor Beke, Sheafifiable homotopy model categories'
r='sec:xv-retracts';z='par:xv-closures';di='par:xv-diamond';sel='sec:xv-selection';it='par:xv-iterated'
ms(r,'XV Definition 4.1, Proposition 4.2 and Corollaries 1–2 pp.28–31, scans 154–157','The fixed endpoint distinguishes a retract under the source from a general retract. Only the map at issue must factor.')
credit(r,hv,'Hovey','Lemma 1.1.9 p.5','Lift with identity as bottom or top. In either direction this produces the prescribed retraction.')
ms(10,'XV Proposition 4.3 and its margin pp.32–34, scans 158–160','The five-condition comparison with restricted cancellation is Grothendieck’s. '+y+' supplies the direct inner-intersection proof and aligns the two closure tests.')
credit(10,hv,'Hovey','Lemma 1.1.9 p.5','Use the section equation after factoring a member of the intersection.')
ms(z,'XV Corollaries 1–3 pp.34–36, scans 160–162','Separate the assumption on the inner retracts from that on composition. The original argument uses closure of W to obtain the first.')
credit(z,'JoyalTierneyBis35 — André Joyal and Myles Tierney, Quasi-categories vs Segal spaces, version 2','Joyal;Tierney','Definition 7.7 and Proposition 7.8 pp.36–37','The model test with finite limits and colimits. The proof of retract closure first treats a fibration. The retraction is ts on A.')
credit(z,'RiehlBiloc33 — Emily Riehl, Categorical Homotopy Theory','Riehl','Definition 11.3.1 and Lemma 11.3.3 pp.138–139','Comparison with the bicomplete formulation. Riehl explicitly credits Joyal and Tierney for the proof.')
ms(11,'XV Proposition 4.3, Corollaries 3–4, pp.32–36, especially scan 162 margin','The distinctions are tested by '+y+'. The infinite complement is from DER_XV-a p.36, the two-arrow right class from SA32 B21. The simultaneous even restrictions, chain, product, and duplicate-object tests are from SERIES_BOOK_VI_C2.')
ai(11,'SA32 agent b, 27 November 2026, B21, lines 258–274 of the report received in 005','Two-object category with F consisting of the two arrows from zero. The earlier script tenth_checks.py was not included. New enumeration from definitions.')
ai(11,'DER_XV-a commentary on p.36, 10 November 2026','Injections of empty or infinite complement are invariant under isomorphism. The complement retract witnesses the defect. Finite parity realizes it using finite sets.')
ai(11,'C2_XV_REC/INDEPENDENT.md §§1–2, current worker recognition38','Identity-only, two-axis and duplicated-level variants. These tests were made from the hypotheses alone.')
ms(sel,'XV (4.4.1)–(4.4.2) pp.37–38 and p.42 marginal notes, scans 163, 164, 168','The first pair alone gives both identities. Obtaining the second pair is an additional assertion.')
ms(di,'XV Proposition 4.4.2 and Corollaries 4.4.3–4, pp.40–41, scans 166–167','Filtered closures of both tests by commuting pushouts and filtered colimits. The omission is the factorization before equating P∩W with L.')
ai(di,'DER_XV-a, pp.40–41','Diamond, singleton identity and supplementary factorization. The diplomatic text has inclusion, agreeing with the proof. The equality reading belongs to the edition comparison.')
ms(12,'XV Corollaries 4.4.4–5 and Proposition 4.4.6 pp.40–42, scans 166–168','Four equivalent tests. The first factorization at the final proposition precisely supplies the missing premise.')
credit(12,'GrothendieckDerivateursXIII — Alexander Grothendieck, Les Dérivateurs XIII','Grothendieck','XIII, Proposition 4 pp.10–11, scans 016–017','Change first along an intrinsic map, then use the given weak arrow as the comparison under the changed map.')
ai(12,'DER_XV-a pp.40–42','The map onto the singleton misses the fold test. This separates a particular generating candidate from the two unconditional identities.')
ms(13,'XV p.43, scan 169 lines 4–18','Grothendieck asks for the small set with the first generators fixed. The version with only pushouts and filtered colimits, the two routes to J and explicit witness closure are compared by '+y+', SERIES_BOOK_VI_C2.')
credit(13,be,'Smith;Beke','Theorem 1.7 and Lemmas 1.8–1.9 pp.8–10, Remark 1.11 pp.10–11, Proposition 1.15 p.12','Jeff Smith’s solution sets at generators, with proof by Tibor Beke. The pushout route is Lemma 1.9. The compactness assumptions behind the two applications of the small object argument are spelled out in Remark 1.11.')
credit(13,'RosickyCombXV — Jiří Rosický, On combinatorial model categories, version 1','Smith;Rosický','Theorems 4.1 and 4.2 pp.10–11','Accessibility and necessity of the solution set condition in the combinatorial case, credited to Smith. Here the ambient category need not be locally presentable.')
credit(13,'RaptisRosickyXV — George Raptis and Jiří Rosický, The accessibility rank of weak equivalences, version 2','Raptis;Rosický','§2 pp.3–4, pullback before Proposition 2.2 and Proposition 2.2','Replacement by a fibration tests the original arrow for weakness. Use this inverse image and search for representatives of each diagonal.','idea')
sga(13,'I, 9.21.15–16 pp.169–170','Close subsets under selected bounds. Here there are at most h chosen witness operations per element, and the power h^d absorbs the d-ary operations.')
ai(13,'C2_XV_REC/INDEPENDENT.md, solutions and directed presentations','Factor the chosen weak arrow first. Then a lift for i supplies the intervening square. The second proof uses μ=2^τ in place of h^d.')
ms(it,'XIII pp.91–95 and XV Lemma 5.10 pp.62–64, scans 188–190','Slices of the bounded family and their total category flatten iterated colimits. '+y+' applies the argument to the closure in the arrow category at a common rank.')
for i,level,basis,test in [
(10,'k','Grothendieck proves the five equivalent conditions under the restricted cancellation assumption. The two condition letters in the last substitution must be interchanged.','Four thin categories. All 2,521 cancelling cases pass both directions and both restricted factorizations. Noncancelling controls and strict counterexamples were found.'),
(11,'o','Finite parity distinguishes cancellation, exact factorization and closure. The product and duplicated-level tests give further separations.','All 499 tested finite functions have both parity factorizations separately. Precisely 172 fail strict factorization. The script checks each filler and both sets of retract controls at the indicated sizes.'),
(12,'k','Grothendieck’s Proposition 4.4.6 is valid. The assumed inclusion rI in W restores the factorization needed in his proof.','On the chain and diamond the four conditions agree for 175,808 proposed J. The diamond with I the short weak arrow fails the pushout test before rI is assumed weak.'),
(13,'o','Factor through a solution target first, or push out the generator first. Conversely close a presentation under witnesses for all squares into a replacement.','6,912 closures include 314 nonweak subdiagrams closed under bounds alone and 168 failures of directedness with only witnesses. The infinite proof is the rank argument in the text.')]:
 check(i,k(i),test+' C2_XV_REC/check_recognition.py.','recognition38','computation or formal certificate')
 check(i,k(i),('Reconstructed the restricted recognition implications, omissions and counterexamples.' if i<12 else 'Derived selection from the solution set and conversely by the replacement criterion. The four-way formulation was checked after the seal.' if i==13 else 'Compared the exact four statements after the independent choice of J.')+' C2_XV_REC/INDEPENDENT.md and COMPARISON.md.','recognition38','independent re-proof' if i!=12 else 'targeted proof check')
 attach(i,basis,rec,level)
check(it,'XV 5.10','Regrouping uses a new fixed set of small colimits. Each old term enters at a stage below the regular successor. Slices of the new terms have the requisite accessibility.','size38')
check(5,'XV p.44','11,000 cocone comparisons. The 86 spans adding a point include 84 cases where reuse of an old point gives the wrong size. 175 naturality tests. See C2_XV_SIZE/support_controls.out.','size38','computation or formal certificate')
def between(a,b):return c[c.index(a):c.index(b,c.index(a)+len(a))].strip()
def dec(n,i,why,more=(),state='known, cited',txt=None):closed(n,i,why,more,state,rec,txt)
dec(2596,11,'The formal conditions are valid. The original classes in the sideways corollary need not be closed, even when weak arrows compose and all three equalities hold.',[10,r,z],false)
dec(3316,10,'Lifting in the factorization of a weak left map gives a retract. Factoring a weak map with second factor in TF gives the other implication by cancellation.',[r,z])
dec(3317,11,'The completion of both pairs is valid with the inner-closure hypothesis and composition for the equality. The uncompleted margin fails in the two-object groupoid and in sets.',[10,z],false)
opening=between('From now on \\(W\\) contains',r'\paragraph{The missing hypothesis')
dec(3318,sel,'One closed pair already supplies the weak factorizations. An arbitrary arrow still requires a factorization by the second pair. The retract condition closes that pair.',[12,13],qual,opening)
tri=between('In XV, Definition~4.1',r'\begin{proposition}[Recognition')
dec(3323,r,'Statement (4.2.3) is the triangle used in the proof. The section equations alone are the content of the earlier label.',txt=tri)
dec(3324,10,'The live primes and bars in (b) show that closure of TC removes the sole remaining prime there. For (b′) the analogous hypothesis is closure of TF.',[z],false,between('On p.~33 use','Alternatively one can pass'))
dec(3327,r,'The weaker structure was defined in XIII p.27. The reference on scan 160 uses the fixed-source retract argument of XV Proposition 4.2, rather than a size estimate.',[10],txt=tri)
dec(3328,1,'In construction 4.4 use Theorem 1 with a limit of sufficiently large cofinality. This supplies the first pair only.',[12,13])
coro=between('Under \\(TC=TC\'\\)',r'\begin{counterexample}[Three separate')
dec(3330,z,'In Corollary 2 the partner is F because TC′ is lF. Lifting against TC does not give the required equality.',[10],false,coro)
dec(3331,11,'The chain with two weak short edges and missing composite satisfies weak cancellation and the completed lifting requirements. The reverse inclusion needs weak mixed composites.',[10,z],false)
dec(3332,z,'Both completed classes are determined by the two intersections. The symbol E′ is not among the four defined classes.',[10],txt=coro)
dec(3339,sel,'Even when both identities hold, a proposed J may detect surjections alone. A weak surjection can still fail the missing fold test.',[12,13],qual,opening)
dec(3344,13,'The presenting set gives solution sets at I by regrouping. Both the pushout and direct factorization constructions work. Conversely, retaining a witness for each square gives a uniform set of weak presenting arrows.',[12,it],qual)
dec(3350,sel,'The retract criterion is Corollary 2 to Proposition 4.2 on p.31. The completion assertion starts on p.35. The first pair and the candidate pair are constructed by Theorem 1 on pp.10–12.',[r,10,1,12],txt=opening)
for n in [2596,3317]:
 x=ixr['B-%05d'%n];x['credited_to']+=' SA32 B21 and DER_XV-a, '+y+'.'
x=ixr['B-03333']
v=next(x for x in inv if x['status'].startswith('not printed')and x['source']=='index')
x.update(statement='The singular article and the uncertain ending at 157-4 scan 163 line 32 leave the last stroke of the noun unresolved.',place='Montpellier 157-4, XV p.37, scan 163 line 32',printed_label='not printed',status=v['status'],checks=who+', coordinator, '+now+'. Read the line and its live continuation.',credited_to='Alexander Grothendieck, Montpellier 157-4 scan 163. SA32 item 200699, '+y+'.',reason='Whether the ending has an extra letter changes no quantifier. The second factorization is the single mathematical question on the following lines.',processing_state='Documentary, no mathematical claim.',printed_components='not printed')
check(x['row_id'],x['source_id'],x['statement']+' '+x['reason'])
new.append(x)
commit('Recognition')
