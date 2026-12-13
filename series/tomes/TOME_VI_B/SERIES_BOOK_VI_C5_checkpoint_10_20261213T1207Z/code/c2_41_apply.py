from c2_ch36 import *
D=A/'C2_XV41';names=['INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS','SOURCE_TIERS']
inv,ev,pr,mc,fl,ti=items=tables(*names);lens=list(map(len,items));assert lens==[6384,10064,2144,629,209,1655],lens
c=(B/'chapters/41_intrinsic.tex').read_text();env=numbered(c);assert len(env)==8
ix={x['row_id']:x for x in inv};sc=[];findings=[];ad=[]
keys=[m[3]for m in env];key=lambda i:keys[i-1]if isinstance(i,int)else i
y='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
def event(i,txt,source='C2_XV41/REVIEW.md',worker='coordinator',kind='targeted proof check'):
 ev.append(make(key(i),source,kind,txt,worker))
def credit(ns,author,ref,loc,body,role='idea'):
 for n in ns:
  k=key(n);m=env[n-1]
  title=m[1].capitalize()+' 41.'+str(n)+' ('+m[2]+') ['+k+']'
  pp=dict(statement=title,role=role,names=author,sources=ref,locators=loc,new_and_whose=body+' Contribution at the scope of 41.'+str(n)+' by '+who+'.',read='Read in human sources at the indicated locations. Primary text and comparison records in C2_XV41, C2_XV_INTRINSIC, C2_XV41_CAT, C2_XV41_FREQ, C2_XV41_VP and earlier records at the cited labels.',checked_by=who+', coordinator and '+workers[n-1][0],checked_at=now)
  pr.append(pp)
  if role=='idea':mc.append(dict(label=k,precedent=ref,locator=loc,method=body,status='Read and compared at the stated scope.'))
  event(n,loc+'. '+body,ref.split(' — ')[0],workers[n-1][0]+' and coordinator')
workers=[('intrinsic','C2_XV_INTRINSIC/BLIND.md'),('intrinsic','C2_XV_INTRINSIC/CHECKS.md'),('cat41','C2_XV41_CAT/FIRST.md'),('cat41','C2_XV41_CAT/FIRST.md'),('lcyl','C2_XV41_LL/FIRST.md'),('vp41','C2_XV41_VP/FIRST.md'),('vp41','C2_XV41_VP/FIRST.md'),('vp41','C2_XV41_VP/FIRST.md')]
G='GrothendieckDerivateursXVwk — Alexander Grothendieck, Les Dérivateurs XV'
C='Cisinski2006 — Denis-Charles Cisinski, Les préfaisceaux comme modèles des types d’homotopie'
M='Malt2005CatXV — Georges Maltsiniotis, La théorie de l’homotopie de Grothendieck, Astérisque 301'
H='Hatcher2002 — Allen Hatcher, Algebraic Topology'
V='Hovey1999 — Mark Hovey, Model categories'
L='Low2016Heart — Zhen Lin Low, The heart of a combinatorial model category'
BB='BBIntrinsicXV — Michael Batanin and Clemens Berger, Homotopy theory for algebras over polynomial monads'
R='RaptisRosickyXV — George Raptis and Jiří Rosický, The accessibility rank of weak equivalences'
Q='Quillen1973 — Daniel Quillen, Higher algebraic K-theory I'
F='ChacholskiScherer2001 — Wojciech Chachólski and Jérôme Scherer, Homotopy theory of diagrams'
credit([1,3,4,5,7],'Grothendieck',G,'Montpellier 157-4, XV, ms. pp. 40, 66, 76–77, 84–85, scans 166, 192, 202–203, 210–211. Edition 5 November 2010, pp. 27 and 46',r'Accessibility and generation question for \(\operatorname{Cof}_W\) and \(W^{\mathrm{univ}}\). We also treat \(W\) itself. The proposed inclusion is distinct from equality for a class lacking stability under pushout.','completes')
credit([1,3,7],'Grothendieck',G,'Proposition 4.4.2 and Corollary 4.4.3, ms. p. 40, scan 166','The comparison restricts a fixed test along every incoming stage and then takes its colimit. Equality of the intersection with the couniversal class requires more.')
credit([1,3,5],'Batanin;Berger',BB,'Definition 1.1 p.154, Lemmas 1.2–1.3 p.155 and Lemma 1.10 p.160',r'The \(h\)-cofibration criterion and the left proper calculation identify the weak intersection when applicable.')
credit([3],'Batanin;Berger',BB,'Proposition 1.6, pp.156–157','Compare their homotopy pushout characterization. The opfibred integral yields a test with no model chosen for the given localizer.')
credit([1],'Adámek;Rosický','ARPureXV — Jiří Adámek and Jiří Rosický, On pure quotients and pure subobjects','Introduction (a)–(c) p.623 and square (1) p.624','The pure-subobject criterion. We transport each intrinsic test through a presentation with fixed domain.')
credit([1],'Positselski','PositselskiPureXV — Leonid Positselski, On pure monomorphisms and pure epimorphisms in accessible categories','Lemma 3.1 p.11, Theorem 3.4 pp.12–13 and Corollary 3.5 p.13, version 4','Split monomorphisms and pure subobjects. Here pushouts keep the source fixed without claiming the fixed source presentable.')
credit([1,3],'Hébert','HebertCosliceEarlyXV — Michel Hébert, Algebraically closed and existentially closed substructures in categorical context','Proof of Proposition 1.2 p.272','Change the sources of all arrows of a presentation to a single source by pushout.')
credit([1,3],'Hébert','HebertCosliceXV — Michel Hébert, K-purity and orthogonality','Proof of Proposition 2.6 pp.359–360','The coslice construction is used before taking the trivial fibration factor. Weakness of the raw pushout is unnecessary.')
credit([1],'Adámek;Borceux;Lack;Rosický','ABLRFamilyXV — Adámek, Borceux, Lack and Rosický, A classification of accessible categories','Examples 3.2(iii) p.18 and 3.7(iv) p.20','Comparison for finitely accessible input. We prove the family construction at arbitrary regular rank and allow the index to vary.')
credit([1,3],'Low',L,'Lemma 2.5, Propositions 2.6–2.7 p.9, Proposition 2.16(ii) p.13, Propositions 5.6–5.7 p.26 and Corollary 5.10 p.29','Choose common ranks for finite diagrams, factorization and weak maps. Inverse image at a larger strong rank gives the second proof.','uses')
credit([1],'Hovey',V,'Lemma 1.1.9 p.5','Retract over a fixed target. Lifting against the original trivial fibration also respects the prescribed under-object.')
credit([1],'Raptis;Rosický',R,'Section 2, p.3, before Example 2.1','Replacement under a fibration, compared with the test after extension of the source.')
credit([2],'Rezk','Rezk1998Sharp — Charles Rezk, Fibrations and homotopy colimits of simplicial sheaves','Section 2 p.3 and Theorem 4.1(1),(4) pp.8–9','Sharpness, a notion credited by Rezk to Hopkins. Simplicial tests descend to a stage of any ordinary filtered diagram in categories.')
credit([2],'Raptis;Rosický',R,'Theorem 4.2 p.8 and Corollary 5.1 p.11','Finite simplicial presentations give an alternative that needs no finite simplex categories.')
credit([2],'Quillen',Q,'Section 1 Theorem A p.93','The last-vertex comparison stays weak after arbitrary base change by the operation of adjoining one more vertex.')
credit([3],'Maltsiniotis;Cisinski',M,'Introduction pp.14–15, explicitly crediting Cisinski',r'Equivalence of the two accessibility notions for \(W\) is known. Simultaneous control of \(P_W,L_W\) in one sublocalizer is the further issue.','uses')
credit([3,4,7,8],'Cisinski',C,'Theorems 5.2.12, 5.2.15 pp.224–225, Corollary 4.2.22 p.188, Theorem 6.1.18 p.242','Thomason cofibrations can be fixed across small-generated localizers. Their right class is always weak. Filtered closure passes the bounded tests to colimits.','uses')
credit([3,4,5],'Cisinski',C,'Proposition 4.2.4 p.183 and paragraph 4.2.10 p.185','Saturation, retracts and generation by functors in the ambient localizer.','uses')
credit([4,5],'Hovey',V,'Theorem 2.1.14 and Corollary 2.1.15 pp.32–33','The cellular argument extends containment of the given generating set to its left class.')
credit([4],'Smith;Beke','Beke2000 — Tibor Beke, Sheafifiable homotopy model categories','Theorem 1.7 pp.8–10 and Proposition 1.15 p.12, author version','Smith recognition in the proof by Beke yields the all-cofibrant model only after capture in a smaller localizer.')
credit([4],'Cisinski',C,'Examples 3.3.4–3.3.6 pp.144–145, Proposition 9.3.2 and Remark 9.3.3 pp.371–373','Classification beyond the component test and generators for gross localizers.','uses')
credit([4,5],'Cisinski',C,'Corollary 9.2.15 and Proposition 9.2.17 pp.369–370','The circle and the two-sphere detect inclusion of the two truncated localizers.','uses')
credit([4],'Grothendieck','GrothendieckDerivateursXVI — Alexander Grothendieck, Les Dérivateurs XVI','Montpellier 157-4 scan 279, Corollary 2.2 ms. p.9, edition p.5','Coproduct with a fixed summand and cofibrancy of all objects. Compare the direct calculation by the discrete integral.')
credit([3,4,5],'Maltsiniotis',M,'Proposition 2.3.1, paragraph 2.3.2, Proposition 2.3.3 and proof pp.85–89','Objectwise invariance and the tagged span with one weak leg, including contraction by two transformations. We use it as a test recovering the localizer.')
credit([5],'Thomason','Thomason1980 — Robert W. Thomason, Cat as a closed model category','Theorem 4.9 p.321','Nerve model of the homotopy category, with the correction recorded separately.','uses')
credit([5],'Cisinski','Cisinski1999Dwyer — Denis-Charles Cisinski, La classe des morphismes de Dwyer n’est pas stable par rétractes','Proposition 2 p.231','Use the corrected Thomason equivalence.','uses')
credit([5],'Cisinski',C,'Theorem 5.2.12 p.224','The corrected model identifies morphisms after inverting nerve equivalences.','uses')
credit([5],'Baumslag;Dyer;Heller;Leary','LearyKT — Ian Leary, A metric Kan–Thurston theorem','p.3, sphere construction there credited to Baumslag, Dyer and Heller','Apply the doubling with the two large simple overgroups of the earlier group theorem.')
credit([5],'Hatcher',H,'Theorem 1.20 p.43, Theorem 2.13 p.114 on the mapping cylinder pair and Corollary 4.33 pp.367–368','The homotopy cofiber of the map to the sphere is simply connected and acyclic, hence contractible.','uses')
credit([6],'Grothendieck','GrothendieckDerivateursIIEdition — Alexander Grothendieck, Les Dérivateurs II','Montpellier 157-1 scan 179, II §2.20, ms. p.36 bis','Presheaf for adjoining an object with only incoming arrows. The orbits must be taken over the given action.')
credit([6],'Grothendieck','GrothendieckDerivateursXII — Alexander Grothendieck, Les Dérivateurs XII','Montpellier 157-3 scans 163–164, XII ms. pp.112–113, proof of Theorem 3 and Corollary 3, edition p.77','Mixed arrows in the cobase change compute the orbit presheaf used to carry the second cone.')
credit([6],'Hatcher',H,'Propositions 0.17, 0.18 pp.15–16 and 1B.9 pp.90–91, loop adjunction p.395','The old cone gives a homotopy to a constant map. The new summand is a suspension and its mapping space tests homomorphisms.')
credit([6],'Quillen',Q,'Section 1 Proposition 1 p.90','The edge calculation takes place in the groupoid obtained by inverting all arrows.','uses')
credit([6,7,8],'Thomason;Chachólski;Scherer',F,'Theorem 26.8 and Corollary 26.9 p.63, Thomason comparison as stated there','Compute comma diagrams and restricted cones by homotopy colimits before mapping into coefficient spaces.')
credit([7,8],'Cisinski',C,'Scholies 1.4.6 and 4.2.17 pp.54 and 187','The principle implies accessibility for all fundamental localizers in the indicated universes.','uses')
credit([7],'Maltsiniotis',M,'Introduction p.15','Comparison with the discussion of the principle and the absence of measurable cardinals.','uses')
credit([7,8],'Przeździecki','PrzGraphsRect33 — Adam Przeździecki, An almost full embedding of the category of graphs into the category of groups','Section 8 (V1) p.20','Use the rigid family formulation only for graphs, then pass to abelian groups by the separate functor.','uses')
credit([7,8],'Przeździecki','PrzAbRect33 — Adam Przeździecki, An almost full embedding of the category of graphs into the category of abelian groups','Definition 3.1, Remark 3.4 and Theorem 3.14 pp.5–6 and 9','Vanishing between distinct terms. In the second construction scalar endomorphisms suffice to exclude maps into smaller subgroups.')
credit([7,8],'Cox','CoxTorsionXV — Sean Cox, Vopěnka’s Principle, Maximum Deconstructibility, and Singly-Generated Torsion Classes','Theorem 1.1 pp.2–3, proof pp.4–6. Dickson criterion via p.4 before Fact 2.1','Use the rigid groups as in Cox, now with shared subgroups to obstruct factorizations of a single square. Dickson is read through Cox, and the short torsion argument is included.')
credit([8],'Cisinski',C,'Sorites 3.3.8(2) p.145','Product stability puts the arrows to the point in the intrinsic fibration class. They and identities detect the two ambient colimits.','uses')
reason=[
r'Extending an arbitrary outgoing test before factoring it preserves split approximations. The right factor restores weakness. This proves accessibility of all four full arrow classes.',
r'The ordinal criterion for a sharp nerve map is finite at the base. It yields ordinary filtered closure for intrinsic fibrations at \(W_\infty\).',
r'Thomason trivial fibrations suffice uniformly for all localizers. The set of outputs on bounded relative diagrams generates a common sublocalizer.',
r'For \(P_W\), small lifting generation is equivalent to \(W_1\subseteq W\). For equality with \(W\) itself the threshold is \(W_0\subseteq W\).',
r'The cylinder recovers \(W\) from \(L_W\). Right lifting against the ordinary couniversal maps forces a \(1\)-type. Completion gives the converse for replacement, and the single sphere detects \(W_1\subseteq W\).',
r'An old cone makes the attaching map nullhomotopic after every change of source. A second vertex thus detects exactly the vanishing of the indicated groups of homomorphisms.',
r'One finitely presentable arrow detects failure of a solution set for each of \(P,L,W\), even after the two stated restrictions. Universal accessibility is equivalent to Vopěnka’s principle.',
r'One finitely presentable cone projection suffices for \(Q,U\). Existing colimits of \(Q\) are ambient, which is enough and does not assert that all filtered colimits exist there.']
tests=[
'The raw change of source can destroy weakness. Split stages stay split after factorization and both tests then become functorial. Incoming weak maps are presented over the base, never pulled back indiscriminately.',
'The simplex category of a finite simplicial set need not be finite. The map of that set into the nerve factors at a stage. The alternate proof uses the identity cover in sharpness.',
'Apply the model generated by one weak map to that very map. Inclusion of right maps and pushout of trivial cofibrations give monotonicity before any global accessibility argument.',
'Capture the generators before applying recognition. The fold is needed when all object maps must lift. The circle dies on pushing out the interval collapse.',
'The right polar for the ordinary localizer is the larger right class. A free nullhomotopy suffices by extending the map over a ball and contracting to its boundary basepoint. A strict retraction of an injective equivalence gives the converse.',
'The action on an incoming Hom set need not be free. Representatives only give surjectivity on the fundamental group, which suffices. Dropping the old cone loses the nullhomotopy.',
'The two branches for an intervening map differ. For an intrinsic map pull back the coefficient class to the pushout and descend it along the cone collapse. For a weak map its restriction alone suffices.',
'The middle square must be pulled back along its base map from the ordinal. The lift in degree two then extends over a contractible space. The single test must be specified. An identity would be vacuous.']
for n,m in enumerate(env,1):
 k=m[3];w,fo=workers[n-1];test=tests[n-1];result=reason[n-1]
 links=[a for a in pr[lens[2]:]if a['statement'].endswith('['+k+']')]
 assert links and w and k in c
 refs=' / '.join(a['sources']+' '+a['locators']for a in links)
 event(n,test)
 event(n,'Same-model '+('targeted alternative proof after consultation of sources' if n==2 else 'separate reconstruction before comparing with the proposed proof')+'. '+test+(' The exact criterion at all ordinary types and the converse for the single sphere were developed after comparison.'if n==5 else ''),fo,w,'targeted proof check'if n==2 else'independent re-proof')
 check=who+', '+now+' and separate same-model check by '+w+' in records/'+fo+'. See records/C2_XV41/REVIEW.md for scope, ordered comparison and decisive controls. No human review.'
 search='Earlier material and related searches checked in records/C2_XV41/REVIEW.md and '+('records/C2_XV_INTRINSIC/CHECKS.md'if n<3 else'records/C2_XV41_CAT/GATES_CAT.md'if n<=5 else'records/C2_XV41_VP/GATES_VP.md')+'.'
 inv.append(dict(row_id='B-PRINTED-C2-41-'+str(n),source='printed statement',source_id=k,kind=m[1],statement=m[4].strip(),place='Chapter 41, 41.'+str(n),printed_label=k,status='proved',checks=check,credited_to='Ours, '+who+'. '+refs,reason=result,processing_state='Checked at printed scope. '+search,source_title=m[2],printed_components=k))
 ti.append(dict(printed_label=k,tier='d',scope=m[2],human_inputs_access='a. '+refs,basis=result,search_record=search))
 sc.append('|'.join([k,'r'if n in [2,3]else'o',result]))
 findings.append('- 41.'+str(n)+' ['+k+'] Proved. '+result)
for ns,path,worker,body in [
([1,2,6],'C2_XV41/controls.py','coordinator','All 35 models on the four-element chain and 23 on the diamond checked. Two strict failures on each side, three failures of raw extension and of raw restriction. Normalized relative cochain control for eighteen cyclic pairs.'),
([3,4,5],'C2_XV41_CAT/controls_cat.py','cat41','60 functors of indiscrete groupoids, 1209 poset maps and 173341 cobase changes for the tagged span. The one-arrow control and the generator collapse both distinguish the alternatives.'),
([6,7,8],'C2_XV41_FREQ/controls.py','intrinsic','Normalized nerve checks include 183 cyclic pushout tests, 43 weak changes of a failing original, 18 right-side tests.'),
([6,7,8],'C2_XV41_VP/controls_vp.py','vp41','Spanning tree and explicit cycles agree on eight counts. Eighteen more nonabelian cases checked. No set-theoretic principle is computationally tested.')]:
 for n in ns:event(n,body,path,worker,'computation or formal certificate')
for k,line,has,readas,why,sure in [
 (211,3,r'\(W\)-même, twice',r'\(W^{\mathrm{univ}}\), twice',r'Two raised dotted signs on scan 211 agree with the notation of Corollary 4.4.3 on scan 166. Edition 5 November 2010 pp.27 and 46 agrees. Here it is the couniversal class.','likely'),
 (202,20,'5.13 or 5.17','5.12(2), conditions (a) and (a′)','The mathematical reference is Definition 5.12(2) on 192 and its continuation on 193. The 2010 edition uses 5.12. Corollary 5.11 is a cofinality assertion and Proposition 5.13 treats unions and intersections. The final handwritten digit itself is uncertain.','likely')]:
 fl.append(dict(cote='157-4',page_file='157-4_scan%d.tex'%k,line=str(line),transcription_has=has,likely_reading=readas,why=why,how_sure=sure))
for row,num,a,b,lab,components,title,why,status in [
 ('B-03387','200753','Read the raised sign','For the final','thm:xv-intrinsic-vp','thm:xv-intrinsic-access; thm:xv-intrinsic-capture; thm:xv-intrinsic-small; thm:xv-intrinsic-recovery; thm:xv-intrinsic-vp; ce:xvmono-catintersection','pp.84–85, scans 210–211 and p.40, scan 166',r'The scan and electronic edition support the couniversal class. Both readings have affirmative answers at \(W_\infty\). Over all localizers the assertions are equivalent to Vopěnka’s principle. The separate intersection question fails even in small categories by 40.15. Compare the prior commentary XV-b, whose superscript agrees with the manuscript.','proved at the stated scopes, with a counterexample to the intersection assertion'),
 ('B-03391','200757','For the standing hypotheses use XV','\\section{Changing','par:xv-intrinsic-reading','par:xv-intrinsic-reading; par:xv-absolute-envelope; thm:xv-envelope','pp.44–46, 64–67 and 76, scans 170–172, 190–193, 202','The equivalence is Definition 5.12(2) and the continuation, not Corollary 5.11. The reference concerns the absolute rank, whose generation criterion is proved in Chapter 39.','false as stated, with the corrected reference')]:
 x=ix[row];assert not x['status']
 st=c[c.index(a):c.index(b,c.index(a))].strip()
 if row=='B-03387':st=env[6][4].strip()
 x.update(statement=st,place='Chapter 41, XV '+title,printed_label=lab,status=status,checks=who+', '+now+'. Compared the questioned signs with Montpellier leaves, the 2010 edition, the indexed record and its mathematical dependencies. See records/C2_XV41/REVIEW.md.',credited_to='A. Grothendieck, Montpellier 157-4 XV '+title+'. SA32, agent b, B-item-'+num+', 27 November 2026, '+y+'. Present decisions by '+who+'.',reason=why,processing_state='Adjudicated with manuscript comparison and printed correction.',printed_components=components)
 ad.append(x);event(lab,why,x['source_id'])
assert all(x['statement']in c for x in inv[-8:]+ad)
for a in items:assert all(set(x)==set(a[0])for x in a)
print(lens,list(map(len,items)))
if '--apply'in sys.argv:
 update(*zip(names,items))
 for n,x,t in zip(names,items,lens):write(D/('INSERTED_'+n+'.tsv'),x[t:])
 write(D/'DECISIONS.tsv',ad)
 insert_scopes('\n'.join(sc))
 add('NEW_FINDINGS.md','## Chapter 41. The intrinsic classes\n\n'+'\n'.join(findings))
