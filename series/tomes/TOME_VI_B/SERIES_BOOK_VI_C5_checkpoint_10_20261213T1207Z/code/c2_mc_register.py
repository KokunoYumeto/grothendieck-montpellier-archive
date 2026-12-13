"""Chapter 34, first two sections. Run once from the restored working root."""
from c2_31 import *
M=B/'records/C2_MC';H=B/'records/C2_METHOD_1'
C=B/'chapters/34_choices.tex'
F=B/'chapters/34_reflection.tex'
L=['prop:choice-contract','ce:choice-vertical','ce:choice-parity','prop:choice-proper']
m=numbered(C.read_text());assert [x[3]for x in m]==L
recover={x['eid']:x for x in read('input/B/index/ENTRIES_TOME.tsv')}
records=[]
def receipt(k,p,l,url=None):
 p=Path(p)
 records.append(dict(key=k,source=url or str(p),format='PDF' if url else 'supplied source',sha256=digest(p),byte_count=p.stat().st_size,pages_or_locus=l))
G='GrothendieckDerivateursXIIc33'
receipt(G,'runtime/sources/XIIc','XII VI, ms.191–226 and 240–242, edition pp.126–143 and 155–156, note 120.','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIIc-30-03-03.pdf')
receipt('SegalMC','input/mc/SegalMC.pdf','Proposition 2.1 and proof, printed p.106.','https://www.numdam.org/item/PMIHES_1968__34__105_0.pdf')
receipt('EGNOMC','input/mc/EGNO.pdf','Proposition 2.2.10, p.26. Attribution in the notes on 2.1–2.2, p.46.','https://math.mit.edu/~etingof/egnobookfinal.pdf')
receipt('CisinskiSA42','input/primary/CisinskiSA42.pdf','Proposition 1.8, p.324.','https://www.numdam.org/item/BSMF_2010__138_3_317_0.pdf')
for k,source,l in [('Quillen1973','D11_C2_Quillen1973','§1 Propositions 1 and 2, pp.90 and 92.'),('Thomason1980','Thomason1980','Construction (4.8) pp.318–319, Theorem 4.9 p.321 and Corollary 5.5 p.323.'),('Maltsiniotis2020','Maltsiniotis2020','§3.2, pp.159–165, in particular Proposition 3.2.3 and Theorem 3.2.15.'),('Cisinski2006','Cisinski2006','Sorites 3.3.8(7), pp.145–146.')]:
 receipt(k,'input/B/library/'+source+'/'+source+'.txt',l)
for v,numbers,k in [(3,[104,*range(145,148),*range(159,165),*range(241,277),290],G),(2,[149,150,151,*range(163,169)],'GrothVIHotC2')]:
 for n in numbers:
  p='input/B/his_french/157-%d/157-%d_scan%03d.tex'%(v,v,n)
  receipt(k,p,'Montpellier 157-%s, scan %s. Working transcript for the reading at the indicated scan, original manuscript as authority.'%(v,n))
write(M/'SOURCE_RECEIPTS.tsv',records)
inv,ev,pr,tiers,mc,flags=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','SOURCE_TIERS','METHOD_CREDITS','READING_FLAGS')
entries={q['row_id']:q for q in inv}
auth='Alexandre Grothendieck, XII VI, 157-3, '
ref='records/C2_MC/COMPARISON.md, MAPPING.tsv, SOURCE_RECEIPTS.tsv, tests.json.'
chks=who+', '+now+'. '+ref
c1,c2,c3,c4=L
literal='par:choice-loci'
unit='prop:biloc33-replacement'
A='lem:biloc33-intrinsic';sat='prop:biloc33-saturation';quot='sec:choice-tests'
formal='thm:biloc33-comma';raw='prop:biloc33-raw';resp='thm:san-reflection'
data=[]
def compare(n,labels,text,why,negative=False):
 x=entries['B-%05d'%n];assert not x['status'],n
 r=recover[x['source_id']];q=json.loads(r['text'].strip().rstrip(','))
 assert all(('\\label{'+a+'}') in corpus for a in labels),labels
 assert q['cote']=='157-3'
 span=str(q['lines']);label=labels[0]
 evidence=auth+'scans '+','.join(map(str,q['scans']))+'. '+why
 status='false as stated, with the counterexample and the corrected statement' if negative else 'proved'
 if label==literal:place='Chapter 34, section 2, identification of the earlier comparison'
 elif label==c1 or label==c2:place='Chapter 34, section 1'
 elif label in (c3,c4,quot):place='Chapter 34, section 2'
 elif label==resp:place='Chapter 34, section 3'
 else:place='Chapter 12, section 1, with Chapter 34, section 2'
 x.update(statement=text,printed_label=label,printed_components='; '.join(labels),place=place,credited_to=evidence,checks=chks,status=status,reason=why,processing_state='Statement and scope checked. Textual corrections give the required types and do not silently amend the record.')
 data.append(dict(row=x['row_id'],eid=r['eid'],source_site=r['statement_at'],proof_at=r['proof_at'],source_locator=span,checked=now,statement_sha256=hashlib.sha256(q['statement'].encode()).hexdigest(),scope=text,judgment=status,labels='; '.join(labels),test=why))
 ev.append(make(label,r['eid'],'refuted, with the refined statement '+label if negative else 'targeted proof check',why+' '+ref))
corpus='\n'.join(p.read_text()for p in (C,F,B/'chapters/slices.tex',B/'chapters/33_slices.tex'))
compare(2533,[c1],'A weak unit makes a replacement preserve and reflect weakness. Two choices compare through their composite, fibrewise under the fibre condition.','Cancel the two unit components, then use naturality at the second unit. An endpoint inclusion shows why unrestricted strict fibres fail.')
compare(2534,[c1,c2],'The nonempty replacement category is contractible. The filteredness proposed on p.201 fails over every nonempty base in the ordinary intrinsic theory.','The six ordered-subword comparisons are accounted for by interchange. The vertical-arrow evaluations force a loop to become trivial under any proposed equalizer. The group example requires commutativity.')
compare(2535,[A,unit,quot,c3],'Intrinsic fibrations compose and pull back. Replacement gives a localized equivalence. Axiom (a) gives equality of strong saturations, while (b) asserts equality before saturation.','Postcompose a changed test to prove stability. Restricting the natural unit gives the inverse. Reflection of isomorphisms says precisely which morphisms are inverted.')
compare(2537,[c4,sat,formal,raw],'Opposition interchanges the two comma classes. Enlarging a testing family by universally compatible pullbacks preserves its tests. Proper and smooth objects present the corresponding theories of categories.','The identity test gives the upper bound. Compose after any preliminary pullback for the converse. Ordinary opposition exchanges lifts. The proposal in other ambient models is explicitly separate.')
compare(2975,[c1],'The comparison between two replacements induces equivalences of fibres when weak maps between allowed objects are fibrewise weak.','Both legs over the same base are weak. Only these legs, not the original units, have both ends allowed.')
compare(2976,[c1,c2],'Composition gives common targets, with natural maps from the projections and associative multiplication.','Horizontal composition preserves the triangular equation. Common targets do not coequalize parallel arrows.')
compare(2977,[c1],'The fundamental groupoid of a nonempty category of replacements is equivalent to the terminal groupoid.','Fix either factor and use the two nerve homotopies. A groupoid with several named objects need not be literally terminal. The manuscript uses equivalence.')
compare(2978,[c1],r'After \(t_X\) the component is \(r_{TX}\).','The first leg lands at TX. Inserting RX instead changes the source of the next arrow.')
compare(2979,[c1],r'The unit \(r_X\) points from \(X\) to \(RX\).','The other direction could not be precomposed as in the formula above the square.')
compare(2980,[c1],'The diagram defining a map of choices is a triangle.','It has the identity endofunctor and two replacements as its three vertices.')
compare(2984,[c1],r'Both composite units agree, \((Rt)r=(rT)t\).','Evaluate the naturality equation at each component of t.')
compare(2985,[c1,quot,unit],'The ordered comparison is coherent. The inclusion of fibrants becomes an equivalence for the induced weak maps. The universal marking gives a separate localization axiom.','Interchange resolves the subwords. The restriction of the natural unit computes the inverse only after the relevant marking comparison.')
compare(2986,[c1],'All ordered-subword comparisons by inserting units agree.','Compose an identity or a unit in each place. Horizontal and vertical composition interchange. The test with a misplaced insertion fails.')
compare(2987,[c1],'The one-object group example is monoidal for arbitrary groups. Correct it by requiring an abelian group, nontrivial for the failure of simple connectivity.','The endomorphisms of the unit commute. The product on C2 works while 648 interchange equations fail for the multiplication on S3.',True)
compare(2988,[unit,quot],'The induced marking on the fibrant subcategory gives an equivalent localization. A prescribed fibrewise marking requires compatibility.','The unit restricts by fullness. It supplies the two isomorphisms only in the indicated localizations.')
compare(2989,[A,c3],'Intrinsic fibrations contain isomorphisms and are stable under composition and pullback.','Postcomposition changes a test over the new base to one over the old base. The separate retract assertion fails for parity.')
compare(2990,[quot,sat],'Universal weakness implies underlying weakness. Equivalence in (a) identifies strong saturations. Clause (b) asks for actual equality.','Use the identity change of base, followed by reflection of isomorphisms under an equivalence.')
compare(2992,[quot,A],'Generalized points are all maps to the base. Evaluation on an intrinsic object sends weak changes of generalized point to isomorphisms after localization.','Pulling back such a change along the intrinsic object preserves its weak status. The other variable uses universal weakness.')
compare(2993,[quot,A],r'For \(X\to Y\) the inverse image sends \(W_Y\) into \(W_X\).','Domain and codomain of inverse image force this order.')
compare(2994,[quot],r'For \(S^\prime\to S\) the target is the slice over \(S^\prime\).','The pulled-back object projects to the new base.')
compare(2995,[quot],r'The universal marking in the new slice is \(W^u_{S^\prime}\).','The immediately following display uses this order of the indices.')
compare(2996,[quot],r'The selected fibrant subcategory has index \(S\).','Its objects have target S, as in the same line of the manuscript.')
compare(2997,[quot,unit],'The equivalence is the functor induced by inclusion. The composite from the original slice need not be an equivalence.','Localization identifies the two different endpoint sections of the interval projection.')
compare(2998,[c2,quot],'Thomason factorization yields intrinsic replacements for nerve equivalence. Identification of the two fibration classes is not assumed.','Thomason pp.318–319 takes all squares. Theorem 4.9 and Corollary 5.5 yield the intrinsic test on each pullback.')
compare(2999,[literal,resp],'The comparison on pp.108–113 is VI, Theorem–Scholium 2, not the material at the same numbers in XII.','VI scans 163–168 give both hypotheses and comparison maps. The same XII sequence treats Dwyer inclusions.')
compare(3000,[literal,c1,'thm:rc42-fibre'],'The original W(4a) concerns changes along fibrations and W(4b) compares fibres. These are different from the two later axioms.','Compare scan 104 with the hesitation on 266 and the factorization on 290. No inference from the speculation is used.')
compare(3003,[c4],'Ordinary opposition exchanges the over-comma and under-comma equivalence classes over opposite bases.','Reverse the defining triangle. A fundamental localizer is closed under opposition by Cisinski 3.3.8(7).')
compare(3004,[resp,sat,quot],'The intermediate class lies between universal and underlying weakness, with equality on intrinsic objects under (b). The locally constant inclusion is fully faithful under the replacement assumptions.','Intersect pullback preimages. For the embedding use the two triangles in the finer category under (A) or (B), not just the inclusions of markings.')
compare(3005,[formal,sat,c4],'The maximal universally compatible enlargement of the discrete fibrations is exactly the smooth class. Its tests are unchanged.','The interval changed along a specified arrow enforces the incoming lift criterion. The converse uses the coaspherical comma projection after any base change.')
compare(3006,[c4,formal,raw],'Proper and smooth representatives give the two claimed localizations. Requiring a complementary class for raw restriction at just one base is too strong. It is necessary after all preliminary base changes.','The parallel pair and one chosen edge pass the emptiness test at the given base. Pullback by the other edge fails it. For the positive assertion the free opfibration supplies a natural replacement.',True)
compare(3011,[literal,resp],'The matching theorem is VI, Theorem–Scholium 2. The two chapter references on XII pp.218 and 226 differ.','Check the coarse localization and the finer adjunction on VI, scans 163–168. This is an identification by content, not a new transcription.')
compare(3012,[c4],'Proper objects present the over-comma localization.','An outgoing lift computes the under-category for the fibre inclusion, agreeing with the displayed subcategory on p.223.')
compare(3013,[c4,sat],'Both target markings on p.226 use the new base.','Composite tests land in the old base. The restriction itself takes values over the new one.')
compare(3016,[literal,c2],'The comparison with choosing model-category structure proposes additional data.','The explicit factorization appears on p.240. The analogy on p.217 supplies none of its hypotheses.')
compare(3017,[literal,'thm:rc42-fibre',resp],'The forward reference on p.218 reaches the left factorization on p.240. The earlier adjunction occurs in VI pp.108–113.','In scan 290 a weak map precedes the fibration. In VI the second marking must have the prescribed agreement on fibrant objects.')
compare(3018,[literal,'par:san-tests'],'The test-family reference on p.219 fits VI pp.94–96.','The actual class occurs in 157-2, scans 149–151. Total asphericity in 157-3, scans 145–147 does not match it.')
compare(3019,[literal,resp],'The adjunction referred to on p.226 fits Part II in VI.','The finer and coarser markings in VI make the same comparison. The printed XII chapter number is left in the source record.')
write(M/'MAPPING.tsv',data)
print('candidate scopes',len(data))
tests=json.loads((M/'tests.json').read_text())
assert len(tests['arr'])==12 and tests['interchange_failures']==[0,648]
aux=(B/'build/C2/TOME.13.aux').read_text()
loci=[
('r','The coaugmentation determines the comparison. The two product homotopies contract the entire choice category.','Alexandre Grothendieck, Graeme Segal, Daniel Quillen, Pavel Etingof, Shlomo Gelaki, Dmitri Nikshych and Victor Ostrik',G+' SegalMC Quillen1973 EGNOMC','XII ms.191–204, 157-3 scans 241–254, print pp.126–133. Segal Prop.2.1 p.106. Quillen Props.1–2 pp.90,92. Tensor Categories Prop.2.2.10 p.26, attribution p.46.','texruntime','C2_METHOD_1/reproof.md'),
('o','Identifying the vertical evaluations would kill the unit on the fundamental group of a constant one-object group.','Alexandre Grothendieck, Robert W. Thomason, Daniel Quillen and Graeme Segal',G+' Thomason1980 Quillen1973 SegalMC','XII ms.198–201, 157-3 scans 248–251. Thomason pp.318–319, Thm.4.9 p.321, Cor.5.5 p.323. Quillen Props.1–2 pp.90,92. Segal Prop.2.1 p.106.','texruntime','C2_METHOD_1/relative.md'),
('o','The parity marking preserves two out of three but retracting one fibre changes the parity of the pullback of the empty test.','Alexandre Grothendieck',G,'XII ms.208, 157-3 scan 258, printed p.135 note 120. Finite-set construction from the 10 November commentary, p.209.','coordinator','C2_MC/tests.json'),
('r','On proper objects, over-comma and universal tests both reduce to testing strict fibres. The dual handles smooth objects.','Alexandre Grothendieck, Georges Maltsiniotis and Denis-Charles Cisinski',G+' Maltsiniotis2020 Cisinski2006','XII ms.219–226, 157-3 scans 269–276. Maltsiniotis Prop.3.2.3 pp.159–160, Thm.3.2.15 pp.163–164 and Remark 3.2.19 p.165. Cisinski Sorites 3.3.8(7) pp.145–146.','blind31','C2_FINMON_1/proper.md')]
cases=['The ternary lattice has 3 singleton and 3 pair positions. A wrong terminal insertion fails. Interchange fails 648 times in S3 and never in C2.','Arrow squares over cyclic groups of orders 1 through 12 have just the zero strict equalizer among endomorphisms. It is an isomorphism only at order one.','12325 tests with fibre sizes at most twelve. The odd-odd map passes each one. Its retract fails 6084.','357 ordered posets on five numbered vertices, 22737 comma objects, 9010 failures with the comparison reversed. The raw test fails after the second parallel arrow.']
orig=[];notes=[]
for j,o in enumerate(m):
 typ,title,label,st=o.groups();order,pt,a,keys,loc,worker,fl=loci[j]
 assert (B/'records'/fl).exists()
 n='34.'+str(j+1);assert '\\newlabel{'+label+'}{{'+n+'}' in aux
 refer=ref+' records/'+fl+'.'
 inv.append(dict(row_id='B-PRINTED-C2-'+n.replace('.','-'),source='printed statement',source_id=label,kind=typ,statement=st.strip(),place='Chapter 34, '+n,printed_label=label,status='proved',checks=chks+' '+worker+' records/'+fl,credited_to=a+'. '+loc+' '+pt,reason=pt,processing_state='Mathematics checked at the stated scope. Production assessed separately.',source_title=title,printed_components=label))
 ev.append(make(label,label,'targeted proof check',pt+' '+refer))
 if worker!='coordinator':ev.append(make(label,label,'independent re-proof',pt+' Same model, independent argument at records/'+fl,worker))
 ev.append(make(label,label,'computation or formal certificate',cases[j]+' b/code/c2_mc_tests.py, records/C2_MC/tests.json.'))
 origin=pt
 if j==2:origin+=' Counterexample by GPT-6 Astra (OpenAI), ChatGPT Pro mode, commentary on XII p.209 of 10 November 2026.'
 if j==1:origin+=' Concrete obstruction worked out in this continuation by '+who+' and independently by the same model.'
 pr.append(dict(statement=f'{typ.capitalize()} {n} ({title}) [{label}]',role='extends'if j!=3 else 'idea',names=a,sources=keys,locators=loc,new_and_whose=origin,read=refer,checked_by=who,checked_at=now))
 tiers.append(dict(printed_label=label,tier='a' if j==3 else 'd',scope=title,human_inputs_access='a. '+loc,basis=pt,search_record=refer))
 orig.append('|'.join([label,order,pt]));notes.append('- '+n+' ['+label+'] Proved. '+pt+' '+loc)
def method(label,k,where,argument):
 mc.append(dict(label=label,precedent=k,locator=where,method=argument,status='Comparison complete at proof site. See records/C2_MC/COMPARISON.md.'))
for row in [(c1,G,'XII ms.194–203, pp.128–132','Composite of two replacements and naturality at the other unit.'),(c1,'SegalMC','Proposition 2.1 p.106','Natural comparison as a functor on a cylinder.'),(c1,'Quillen1973','§1 Proposition 2 p.92','Nerve homotopies from natural transformations.'),(c1,'EGNOMC','Proposition 2.2.10 p.26 and historical notes p.46','Eckmann–Hilton interchange on endomorphisms of the unit.'),(c1,'DER_XIIc-a','Commentary p.200, GPT-6 Astra (OpenAI), ChatGPT Pro mode','Fix the second factor to contract the space of choices.'),(c2,'Thomason1980','Diagram (4.8), pp.318–319','Attach cells for all lifting squares to make the factorization functorial.'),(c2,'SegalMC','Proposition 2.1 p.106','The two relative cylinder maps remain homotopies under all pullbacks.'),(c2,'SERIES_BOOK_VI_C2',who+', records/C2_METHOD_1/relative.md','Strict identification of the vertical endpoint functors forces triviality on the loop group.'),(c3,'DER_XIIc-a','Commentary on ms.209, GPT-6 Astra (OpenAI), ChatGPT Pro mode','Cardinalities modulo two make retract failure detectable on the empty test.'),(c4,G,'XII ms.219–224, 157-3 scans 269–274','Pass from the whole relative category to proper representatives.'),(c4,'Maltsiniotis2020','Proposition 3.2.3 pp.159–160, Theorem 3.2.15 pp.163–164','Outgoing lifts for the strict fibre comparison.')]:method(*row)
def flag(scan,line,source,reading,reason):
 f='157-3_scan%03d.tex'%scan
 assert len(Path('input/B/his_french/157-3/'+f).read_text().splitlines())>=line
 if not any(x['page_file']==f and x['line']==str(line)for x in flags):
  flags.append(dict(cote='157-3',page_file=f,line=str(line),transcription_has=source,likely_reading=reading,why=reason+' Type or context only. The original may have the same slip. The transcript remains unchanged.',how_sure='likely'))
flag(247,12,'i at C(X)','i at C prime of X','The preceding arrow has target C prime of X.')
flag(247,16,'down-right unit from C(X)','up-left unit from X','A coaugmentation starts at X.')
flag(258,10,'W_X to W_Y','W_Y to W_X','Use the displayed pullback functor.')
flag(258,36,'target M/S','target M/S prime','The object projects to S prime.')
flag(261,8,'W_u with superscript S prime','W indexed by S prime with superscript u','Compare the next display.')
flag(263,13,'F_C','F_S','The same line identifies objects fibrant over S.')
flag(265,10,'leftward inclusion','rightward inclusion','The included category is the fibrant one.')
flag(273,14,'Liss_W','Prop_W','The class of representing objects is displayed underneath.')
flag(276,24,'XII, Theorem–Scholium 2','VI, Theorem–Scholium 2','Theorem and pages agree in VI, scans 163–168. This is an identification of the mathematical reference.')
assert len(set(x['row_id']for x in inv))==len(inv)
if '--apply'in sys.argv:
 assert (M/'COMPARISON.md').is_file()
 update(('INVENTORY',inv),('CHECK_EVENTS',ev),('PROVENANCE',pr),('SOURCE_TIERS',tiers),('METHOD_CREDITS',mc),('READING_FLAGS',flags))
 insert_scopes('\n'.join(orig))
 add('NEW_FINDINGS.md','## Chapter 34. Comparisons and the two markings\n\n'+'\n'.join(notes))
 add('DECISIVE_STEPS.md','## Chapter 34. Replacements and proper representatives\n\n'+'\n\n'.join(notes[j]+' '+cases[j]for j in range(4))+'\n\nSee code/c2_mc_tests.py and records/C2_MC/tests.json. Finite checks supplement the arguments, which apply in all sizes.')
 add('NOTATION.md',r'''## XII, pp.191–226, and VI, pp.94–113
The two replacements \(C,C'\) are \(R,T\), their coaugmentations \(i,i'\) are \(r,t\). The composite is \(RT\), in that order. \(W_S\) is the total marking. \(W_S^u\) tests every change of base. Neither is implicitly the fibre marking \(W_S^f\). In Chapter 34 the ordered pair \(W_S^g,W_S^d\) uses the over-comma and under-comma tests. \(VY\) is the category of vertical arrows in \(Y\), distinct from the finer marking \(V\) in the later sections.''')
 add('REFEREE.md','## Replacement comparisons\n\n'+who+'. '+ref+' Independent same-model checks of the contraction, vertical obstruction and proper representatives. Targeted parity proof check. The scope of the latter includes no assertion beyond the counterexample to retract closure. No human review recorded.')
 print('applied',len(inv),len(ev),len(pr),len(tiers),len(mc))
