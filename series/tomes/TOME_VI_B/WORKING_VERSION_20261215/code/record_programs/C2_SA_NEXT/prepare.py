"""Write proposals in this directory. Never update the central book files."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,re
D=Path(__file__).resolve().parent
book=D.parents[1]
root=D.parents[3]
inputs=root/'input/B'
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, worker blind32'
def read(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def write(n,rows):
    ref=book/n if n!='SOURCE_RECEIPTS.tsv' else book/'records/C2_32'/n
    keys=ref.open().readline().strip().split('\t')
    with (D/n).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(keys)
        for row in rows:
            if isinstance(row,dict):row=[row[k] for k in keys]
            assert len(row)==len(keys)
            w.writerow(row)
    print(n,len(rows))
now=datetime.now(timezone.utc).isoformat()
seal=(D/'frozen_at.txt').read_text().strip()
tested=json.loads((D/'tests.json').read_text())
tex=(D/'sa_next.tex').read_text()
labels={('counter' if a.startswith('ce:') else a.split('-')[-1]):a for a in re.findall(r'\\label\{((?:lem|prop|cor|thm|ce|par):san-[^}]+)\}',tex)}
names={('counter' if typ=='counterexample' else k):(typ.capitalize()+' 34.'+str(i)+' ('+title+') ['+labels['counter' if typ=='counterexample' else k]+']') for i,(typ,title,k) in enumerate(re.findall(r'\\begin\{(lemma|proposition|corollary|theorem|counterexample)\}\[([^\]]+)\]\s*\\label\{[^}]*san-([^}]+)\}',tex),5)}
assert len(names)==7 and '34.11' in names['counter']
loc={k:'Chapter 34, 34.'+str(i) for i,k in enumerate(names,5)}
loc.update(tests='Chapter 34, §3, before 34.5',readings='Chapter 34, §3, after 34.9',seven='Chapter 34, §4, before 34.10',discrete='Chapter 34, §4, after 34.11')
refuted='false as stated, with the counterexample and the corrected statement'
items={}
def put(ids,ls,pp,statement,reason,credit,status='proved'):
    keys=ls.split()
    main=labels[keys[0]]
    for num in ids:
        sid=('D36' if num==36 else 'E:SA32:A-'+('C-' if num<300 else '')+'SA32-100'+str(num))
        reason1=('Grothendieck, VI, manuscript '+pp+'. '+reason)
        if num>=300:reason1+=' The item reconstruction was compared after the independent arguments.'
        if num in (322,329):reason1=reason1.replace('The item reconstruction was compared after the independent arguments.', 'Only the mathematical types are adjudicated. No determination of the overwritten ink is claimed.')
        items[sid]=dict(statement=statement,place=loc[keys[0]],printed_label=main,status=status,checks=who+' | '+now+' | records/C2_SA_NEXT/COMPARISON.md',credited_to=credit,reason=reason1,processing_state='mathematical scope recorded; production tracked separately',printed_components='; '.join(labels[k] for k in keys))
testcredit='Grothendieck, VI, question on the test data. SA32 and this run give the endpoint comparisons.'
liftcredit='Grothendieck, VI, lifting and diagonal argument. Quillen’s right homotopy is the classical method.'
coarsecredit='Grothendieck, VI, Theorem–Scholium 2(I). Hovey gives the model category version. The extensions are compared here in the fibrant subcategory.'
reflectioncredit='Grothendieck, VI, Theorem–Scholium 2(II). The SA32 return and this run check the weaker functorial hypothesis by faithfulness.'
pathcredit='Grothendieck, VI, mapping paths and the two unit laws. The groupoid example here realizes the strict distinction.'
finecredit='Grothendieck, VI, split replacement and transport. The Stacks Project gives the strict model. Maltsiniotis gives the smooth fibre criterion.'
edcredit='Grothendieck, VI. Comparison of the SA32 readings with the transcription and the annotations of the electronic edition.'
put([171,317],'tests','pp. 82–84',r'The coarse slice is defined by total weak equivalences. The two comma tests on \(\mathrm{Cat}/[1]\) differ for \(W_\infty\), even for a fixed model structure.',r'The two vertex inclusions distinguish the variances. A cohomological comparison would require choices of sites and coefficients.',testcredit)
put([172,318],'path','pp. 69, 84, 105',r'The two insertions \(C(i_X),i_{CX}:CX\to C^2X\) can differ strictly or can coincide.',r'Arrow groupoids distinguish the two orders. The identity replacement realizes equality.',pathcredit)
put([173,319],'universal reflection','pp. 84–85',r'In a model category, localization of a slice at all universally weak maps admits the coarse localization as a full reflective subcategory.',r'Pullback is right Quillen. Ken Brown’s lemma proves agreement on fibrant objects without right properness.','Grothendieck’s universal test question, solved in SA32 and independently here by Brown’s lemma in the slice model structure.')
put([175,321],'lifts','pp. 90–92',r'In case \(\mathrm{(B)}\) an extension exists. Maps between fibrant objects agreeing on precomposition by a map left orthogonal in the lifting sense to \(F\) agree in \(\mathcal F[W_S^{-1}]\).',r'Both endpoints of the diagonal factorization invert the same weak map there. The precomposing map need not be weak.',liftcredit)
put([176,323],'coarse lifts','pp. 92–94',r'The classes of chosen lifts compose and define a relative functor to \(\mathcal F[W_S^{-1}]\). Replacement maps give the comparison isomorphisms.',r'Independence supplies the functor laws. Restricting the natural comparison to full subcategories supplies both inverse comparisons.',coarsecredit)
put([177,324],'tests','pp. 94–95',r'Tests containing \(1_S\) give \(W_S^{\mathcal L}\subseteq W_S\) at a fixed base. Closure under postcomposition by the change of base suffices for pullback to preserve the classes.',r'Identity tests alone need not be stable under arbitrary pullback. Product projections give only total equivalences for \(W_\infty\). No interpretation of the marginal wording is required.',testcredit)
put([178],'reflection coarse universal lifts','pp. 95–100',r'Agreement on fibrant objects gives the fully faithful section and the equality \(C(i_X)=i_{CX}\) after fine localization. Weak-then-\(F\) factorization and stability of weak maps along \(F\) suffice for agreement under all base changes.',r'Naturality is established in the fine localization. The sufficient factorization argument is separate from the model category argument.',reflectioncredit)
put([325],'universal','pp. 95–97',r'Weak-then-\(F\) factorizations and stability of weak maps under pullback along \(F\) imply agreement on fibrants for arbitrary base changes.',r'The paragraph following the corollary proves this criterion by cancelling two vertical weak maps. It is sufficient, with no necessity claim.', 'Grothendieck, VI, Hypothesis 1 and the factorization argument.')
put([326],'reflection lifts','pp. 98–100',r'The comparison \(\rho:H_0\to H\) is left adjoint to \(j\) with unit \(i_X\). In case \(\mathrm{(B)}\) the two insertions agree by independence of lifts.',r'The unit requires naturality in \(H_0\). The extension squares repair the change of localization on p. 98.',reflectioncredit)
put([179,327],'path','pp. 101–104',r'For fibrant objects with functorial path factorization and pullback stability of trivial fibrations, \(X\times_{S,s}PS\to S\) gives functorial weak replacement.',r'The projection to \(X\) pulls back the trivial fibration \(s\). Retain weak pullback stability from pp. 102–103 when using the shorter summary on p. 112.',pathcredit)
put([180,328],'path','pp. 104–107',r'An endpoint-preserving composition with both unit laws gives a common weak retraction of the two insertions, hence their equality after localization with agreement on fibrants.',r'Check both equations on generalized elements. No associativity assumption is used.',pathcredit)
put([181,330],'coarse lifts','pp. 108–110',r'Under \(\mathrm{(A)}\) or \(\mathrm{(B)}\), every full intermediate category containing all fibrants gives the same coarse localization.',r'In the lifting case retain pullback and composition for \(F\), since the object mediating the right homotopy must be fibrant over \(S\).',coarsecredit)
put([182,331],'reflection coarse','pp. 110–113',r'With agreement on fibrant objects and either replacement hypothesis, \(H_0(X,CY)\cong H(X,Y)\), naturally. For fibrant \(Y\) one may use \(Y\) itself.',r'The functorial case needs no composition on paths. Cancellation in \(H\) followed by faithfulness on the localized fibrants permits passage to \(H_0\).',reflectioncredit)
put([183,332],'seven reflection coarse','pp. 113–115',r'For \(W_\infty\), all seven full subcategories yield the coarse localization and admit the comparison for either comma class using perfect representatives.',r'Thomason supplies a model structure. The separate perfect replacement and agreement on its values give the seven comparisons. No identification of all Grothendieck fibrations with model fibrations is made.','Grothendieck’s seven categories. Thomason and Cisinski supply distinct ingredients. The comparison is assembled here.')
put([184,333],'restriction','pp. 116–119',r'Restriction of strict presheaves gives \(f^*[X]_d\simeq[(\Phi X)_T]_d\). Strict pullback suffices for smooth objects and for the stated contractible-base test. Fibrations with all maps over \(S\) give the same localized category.',r'The split presentation uses chosen lifts. For arbitrary maps use the natural square of fibre inclusions. The Hot condition is made explicit by the test on maps of contractible categories.',finecredit)
put([185,334],'discrete','p. 118',r'The reading that every non-point base permits failure of strict inverse image for \(W_\infty\) is false. Pullback preserves the fine class over any discrete base, and can fail over \([1]\).',r'The SA32 objection is valid. The two-object discrete base settles the stronger reading without deciding the grammar.','Grothendieck’s parenthesis, corrected on the strong reading in SA32. The discrete example was reconstructed independently here.',refuted)
put([186,335],'counter restriction reflection','pp. 120, 127',r'For \(W_\infty\), the free split fibration computes arbitrary fine restriction. Perfect replacement computes restriction of the locally constant reflection. Already the identity on \([1]\) separates the two for \(X=\{0\}\).',r'The first formula stands. The second requires reflection, as on p. 127. The SA32 objection to the unrestricted formula is valid.','Grothendieck’s formulas and later qualification. SA32 gives the counterexample. Cisinski supplies the derivator context.',refuted)
put([322],'readings','pp. 82, 88–89, 91',r'The naturality square requires \(i_X,i_{X^\prime}\), and the common target of the insertions is \(C^2X\).',r'The diagrams fix these types. The grammatical alternatives are left open.',edcredit)
put([329],'readings path','pp. 92, 96, 103, 105–106',r'The second projection, fibration \(\bar g\), projection to \(X\), condition \(i_X\in W\), and path set \(\operatorname{Hom}(T,PX)\) follow by type. The names preceding the two displayed insertions occur in the reverse order.',r'The two maps are identified by the endpoint at which each inserts its unit.',edcredit)
put([36],'path coarse reflection','pp. 90–113',r'Fibrant replacement presents the coarse slice. Bilateral units of path composition retract both insertions.',r'Compare the former draft, POST, lines 2985–2992. The two-unit argument identifies the maps after localization without an associativity law.',pathcredit)
inv=read(book/'INVENTORY.tsv')
proposal=[{**r,**items[r['source_id']]} for r in inv if r['source_id'] in items]
assert len(items)==len(proposal)==34
write('INVENTORY.tsv',proposal)
events=[]
def event(k,t,kind,outcome,nums):
    for num in nums:
        r=next(r for r in proposal if (r['source_id']=='D36' if num==36 else r['source_id'].endswith('100'+str(num))))
        events.append((labels[k],t,who,kind,outcome,r['source_id']))
ind='independent re-proof'
target='targeted proof check'
cert='computation or formal certificate'
ref="refuted, with the refined statement’s id"
event('tests',seal,ind,'Separated the comma classes on the two inclusions of a vertex. Checked that the identity alone suffices at a fixed base.',[171,177])
event('lifts',seal,ind,r'Factored the diagonal over \(S\), lifted the pair and inverted the section between fibrant objects. The chosen extensions need not be equal.',[175])
event('coarse',seal,ind,r'The comparison on all full intermediate categories is obtained by restricting the replacement units. In the lifting case independence suffices for both functor laws.',[176,181])
event('reflection',seal,ind,r'Both triangles follow in the fine localization. Faithfulness on localized fibrant objects suffices in \(\mathrm{(A)}\). The weak-then-fibration factorization argument gives agreement with all tests under the stated stability.',[178,182])
event('universal',seal,ind,r'Factored the graph of a weak arrow between fibrants in the slice and pulled back its two trivial fibrations. Right properness is unnecessary.',[173])
event('path',seal,ind,'Checked the mapping path object, the two-sided retraction and the unequal insertions in arrow groupoids. Identity replacement realizes equality.',[172,179,180])
event('seven',seal,target,'Statement-only argument proved the full intermediate category criterion. The seven actual categories and the Hot conventions required subsequent source consultation.',[183])
event('restriction',seal,target,r'Independently derived the split equivalence, arbitrary-map comparison and smooth restriction. The precise Hot hypothesis remained to be matched to the manuscript.',[184])
event('discrete',seal,ind,r'A discrete base of size two has arbitrary pullback preserving weak equivalences, by the product formula. This refutes only the literal stronger reading.',[185])
event('counter',seal,ind,r'The point over \(0\) has empty restriction at \(1\), whereas a locally constant replacement with a unit has nonempty restriction there.',[186])
for row in proposal:
    sid=row['source_id']
    if sid=='D36':
        events.append((row['printed_label'],now,who,target,'Checked the old draft passage and its Moore path instance against the two unit laws. See COMPARISON.md.',sid))
        continue
    n=int(sid[-3:])
    outcome=row['reason'].replace(' The item reconstruction was compared after the independent arguments.','')
    typ=target
    if n in (185,186,334,335):
        typ=ref
        outcome+=' Refined statement at '+row['printed_label']+'.'
    events.append((row['printed_label'],now,who,typ,outcome,sid))
for k,n,msg in [
 ('tests',171,'Evaluated both comma directions for all four full subcategories of the arrow.'),
 ('lifts',175,'Enumerated the two endofunctors of the indiscrete groupoid extending the fixed point.'),
 ('coarse',181,'Compared reachability before and after restriction in 1,023 poset instances. This tests only existence of a morphism.'),
 ('reflection',182,'Confirmed the predicted nonemptiness comparison in 1,754 instances, including 164 nonidempotent replacements. Without agreement, 2,242 failures occurred.'),
 ('path',180,'Compared both orders in the two-object indiscrete groupoid and checked both unit equations for a three-element operation with four associativity failures.'),
 ('path',179,r'Checked the threshold weak class for \(2\to4\) and the pulled-back \(2\to1\). This tests the necessity of controlling pullback of the path source.'),
 ('restriction',184,'Checked the adjunction in 11,213 poset Hom comparisons and checked 2,346 unit components.'),
 ('discrete',185,'Checked the discrete-base object formula in 2,928 cases.'),
 ('counter',186,r'The outgoing comma sizes for \(\{0\}\) are \(1,0\), as in the returned example.')]:
    event(k,tested['checked_at'],cert,msg,[n])
write('CHECK_EVENTS.tsv',events)
sources={
 'GrothVIHotC2':('Alexander Grothendieck','VI, Montpellier 157-2'),
 'Hovey1999':('Mark Hovey',''),
 'QuillenLinear33':('Daniel G. Quillen',''),
 'Thomason1980':('Robert W. Thomason',''),
 'Cisinski1999Dwyer':('Denis-Charles Cisinski',''),
 'Cisinski2009LocallyConstant':('Denis-Charles Cisinski',''),
 'BrownBiloc33':('Kenneth S. Brown',''),
 'Maltsiniotis2020':('Georges Maltsiniotis',''),
 'StacksSplitC2':('The Stacks Project Authors','')}
methods=[]
provenance=[]
def prov(k,role,change,ms,other=''):
    ids=[]
    for key,loc0,method in ms:
        loc0=(sources[key][1]+' '+loc0).strip()
        methods.append((labels[k],key,loc0,method,'Method and locator checked at the proof or its introductory paragraph. No priority claim.'))
        ids.append((key,loc0))
    lit=' / '.join(dict.fromkeys(sources[key][0] for key,loc0 in ids))
    keys='; '.join(dict.fromkeys(key for key,loc0 in ids))
    locs=' / '.join(key+' '+loc0 for key,loc0 in ids)
    provenance.append((names.get(k,other+' ['+labels[k]+']'),role,lit,keys,locs,change,'records/C2_SA_NEXT/COMPARISON.md, SOURCE_RECEIPTS.tsv, BEFORE.md, tests.json. Same-model review. No human expert review recorded.',who,now))
g,h,q,b,t,c,j,m,s='GrothVIHotC2 Hovey1999 QuillenLinear33 BrownBiloc33 Thomason1980 Cisinski1999Dwyer Cisinski2009LocallyConstant Maltsiniotis2020 StacksSplitC2'.split()
prov('lifts','uses','Grothendieck’s argument works for any precomposing map having the required lifting property. Weakness of that map is unnecessary.',[(g,'ms. pp. 90–93, scans 145–148, ed. pp. 56–58','Factor the diagonal, lift the pair and identify both projections in the localized fibrant subcategory.'),(q,'Chapter I, §1, p. 19','Right homotopy by a path object.'),(h,'Definition 1.2.4(2),(4), pp. 8–9','Right homotopy with a factorization of the diagonal.')])
prov('coarse','uses','Grothendieck gives both cases. The proof checks the comparisons for changes of choices and retains closure of fibrations in the lifting case.',[(g,'ms. pp. 88–94, 108–110, scans 143–149, 163–165, Theorem–Scholium 2(I)','Restrict units and lift ordinary arrows using independence in the localized category.'),(h,'Proposition 1.2.3, p. 8','Restrict a functorial replacement and its natural comparison to the fibrant objects.')])
prov('reflection','extends','SA32 and the present check establish the extension to functorial replacement alone by using faithfulness after coarse localization. No new priority is claimed.',[(g,'ms. pp. 98–100, 110–113, scans 153–155, 165–168, Theorem–Scholium 2(II)','Compare two insertions inside the localized fibrants, then pass to the fine category.'),(h,'Lemma 1.2.2(iii), pp. 7–8','Descend naturality through the localization.')])
prov('universal','completes','The SA32 answer to Grothendieck’s universal test question combines the slice model structure with Ken Brown’s lemma. The proof before comparison gave the same graph factorization.',[(g,'ms. pp. 84–85, 95–97, scans 139–140, 150–152','Test by all base changes. Factor the base change to prove the separate sufficient condition.'),(h,'discussion after Proposition 1.1.8 p. 5 and Lemma 1.1.12 pp. 6–7','Use the slice structure and the dual of Ken Brown’s lemma.'),(b,'Part I, §4, Lemma 1, p. 428','Weak arrows between fibrants are controlled by trivial fibrations and their sections.')])
prov('path','uses','Grothendieck’s construction needs both unit laws and no associativity in this calculation. The strict distinction is realized here in groupoids.',[(g,'ms. pp. 69, 101–107, scans 124, 156–162, ed. pp. 63–67','Pull back the source endpoint of the mapping path object. Retract the two insertions by composition.')])
prov('restriction','completes','The proof spells out why arbitrary maps of fibrations are permitted after localization and states the explicit contractible-base test for Hot-fibrations.',[(g,'ms. pp. 49–57, 116–119, scans 104–112, 171–174','Transport an object of a split fibration along the arrow defining a comma object.'),(s,'Example 4.36.1, Definition 4.36.2 and Lemma 4.36.3, Tags 02XV, 02XW, 02XX','Present strict diagrams by split fibrations and their chosen lifts.'),(m,'Proposition 3.2.3 pp. 159–160, Corollary 3.2.4 p. 160 and Remark 3.2.19 p. 165','Compare both comma categories with the same fibre, in the smooth variance.')])
prov('counter','corrects','The SA32 counterexample separates fine restriction from restriction of the reflection. The later manuscript calculation states the corrected scope. The derivator reference puts the adjunction in context.',[(g,'ms. pp. 120, 127, scans 175, 182','Distinguish the two replacements by restricting the reflection.'),(j,'Theorem 3.13 and Remark 3.14, pp. 608–609','Use the locally constant subderivator and its adjoints for comparison.')])
prov('seven','uses','For ordinary weak homotopy equivalences one takes perfect representatives. Thomason’s theorem by itself gives only the model category alternative.',[(g,'ms. pp. 113–115, scans 168–170','Restrict to full subcategories containing common perfect representatives.'),(t,'CM5 pp. 318–320 and Theorem 4.9 p. 321','Provide the model structure and its factorizations.'),(c,'pp. 227–229, construction following Lemma 1','Avoid the erroneous claim of retract stability for Dwyer maps.')],'Chapter 34, §4, The seven full subcategories')
write('METHOD_CREDITS.tsv',methods)
write('PROVENANCE.tsv',provenance)
