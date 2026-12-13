"""Integrate the remainder of chapter 34 and chapter 35 once from workspace root."""
from c2_31 import *
H=B/'records/C2_METHOD_1'; N=B/'records/C2_SA_NEXT'; F=B/'records/C2_FINMON_1'; C=B/'records/C2_RESTRICTION';D=B/'records/C2_R2527'
inv,ev,pr,tiers,mc,flags=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','SOURCE_TIERS','METHOD_CREDITS','READING_FLAGS')
idx={x['row_id']:x for x in inv}
raw={f'B-{i:05d}':x for i,x in enumerate(read('input/B/index/ENTRIES_TOME.tsv'),1)}
old=read(H/'METHOD_CREDITS.tsv')
assert all(x['label'] in [y['label']for y in old]for x in mc[:4])
for x in old:x['status']='Applied in the current edition. Audit at records/C2_METHOD_1, '+x['status']
mc=old+mc[4:]
def put(x):
 y=idx[x['row_id']]
 assert not y['status'] and x['source_id']==y['source_id'],(x['row_id'],y['status'],x['source_id'],y['source_id'])
 y.update(x)
for x in read(N/'INVENTORY.tsv'):put(x)
for p in N,F:
 for name,arr in [('PROVENANCE',pr),('CHECK_EVENTS',ev),('METHOD_CREDITS',mc)]:arr.extend(read(p/(name+'.tsv')))
def ref(f):
 return 'records/'+f.name+'/'
nr=ref(N)+'COMPARISON.md, BEFORE.md, TIERS.md, SOURCE_RECEIPTS.tsv, PDF_RECEIPTS.tsv and tests.json'
fr=ref(F)+'BEFORE.md, EXTRA_BEFORE.md, DECISIONS.tsv, BIB_VERIFIED.tsv, RECEIPTS.tsv, LIBRARY_VERIFIED.tsv and test logs'
cr=ref(C)+'BEFORE.md, COMPARISON.md and SOURCE_RECEIPTS.tsv. Independent even construction in records/C2_SA_NEXT/conservative.md'
orig=[];notes=[]
def printed(filename,ch,first,bas,classes,chk):
 matches=numbered((B/'chapters'/filename).read_text())
 assert len(matches)==len(classes)==len(bas),(filename,len(matches))
 for j,(m,basis,k) in enumerate(zip(matches,bas,classes)):
  typ,title,label,st=m.groups();n=str(ch)+'.'+str(first+j)
  pv=[z for z in pr if '['+label+']'in z['statement']]
  assert len(pv)>0 and n in pv[0]['statement'],(label,pv)
  a=' / '.join(dict.fromkeys(z['names']+' '+z['locators']for z in pv))
  assert not any(y['printed_label']==label for y in tiers)
  tiers.append(dict(printed_label=label,tier='a' if k=='k' else 'd',scope=title,human_inputs_access=('a. Additional Hovey material b. ' if 'Hovey' in a else 'a. ')+a,basis=basis,search_record=chk))
  inv.append(dict(row_id='B-PRINTED-C2-'+n.replace('.','-'),source='printed statement',source_id=label,kind=typ,statement=st.strip(),place='Chapter '+str(ch)+', '+n,printed_label=label,status='known, cited'if k=='k'else'proved',checks=who+' '+now+'. '+chk,credited_to=a+'. '+basis,reason=basis,processing_state='Mathematics checked. Edition checks recorded separately.',source_title=title,printed_components=label))
  ev.append(make(label,label,'targeted proof check',basis+' '+chk))
  orig.append('|'.join([label,k,basis]))
  notes.append('- '+n+' ['+label+'] '+basis)
printed('34_reflection.tex',34,5,[x['new_and_whose']for x in read(N/'PROVENANCE.tsv')[:7]],'rkrrkrr',nr)
dec=read(F/'DECISIONS.tsv')
for x in dec:
 i=x['row_id'];e=x['eid'];label=x['printed_label']
 assert raw[i]['eid']==e
 st=raw[i]['text'].strip();st=re.sub(r'\\begin\{\w+\}(\[[^\]]*\])?\s*(\\label\{[^}]+\})?\s*','',st,count=1)
 st=re.sub(r'\\end\{\w+\}\s*$','',st).strip()
 pt=x['exact_scope']+' '+x['decisive_step']+' '+x['comparison']
 z=dict(row_id=i,source_id=e,statement=st,printed_label=label,printed_components=label,place='Chapter 35, '+label,status='proved',checks=who+' '+now+'. '+fr+'. '+x['statement_locator']+' and '+x['proof_locator'],credited_to=x['precedents']+' and FINMON, GPT-6 Astra (OpenAI), ChatGPT Pro mode, November 2026. '+x['FINMON_original'],reason=pt,processing_state='Finite-category scope. Links and primary proof compared. '+x['status'])
 if i=='B-01005':
  z['reason']+=' The FINMON original has finite corners by convention. Without this hypothesis the indexed standalone wording fails. See 35.9 for both readings and the missing summand.'
  ev.append(make(label,e,'refuted, with the refined statement '+label,'Unrestricted interpretation of 608.5. With M trivial, N infinite cyclic and S a pair the pullback misses a one-dimensional summand. The FINMON convention is finite.'))
 put(z)
fpoints=[' '.join(x['exact_scope'] for x in dec if x['printed_label']==m[3])for m in numbered((B/'chapters/35_finite.tex').read_text())]
fpoints[1]+=' The count gives 2d²−1 in degree d.'
fpoints[8]+=' For unrestricted corners the missing summand is reduced degree-zero cohomology of the action space tensored with degree one of the other corner.'
G='GrothVIHotC2'
LC='Cisinski2009LocallyConstant'
A='Alexander Grothendieck'
M='VI, Montpellier 157-2, '
def credit(l,k,loc,method,state='Compared at the argument.'):
 mc.append(dict(label=l,precedent=k,locator=loc,method=method,status=state))
def prov(l,display,role,persons,k,loc,what):
 pr.append(dict(statement=display+' ['+l+']',role=role,names=persons,sources=k,locators=loc,new_and_whose=what,read=cr,checked_by=who,checked_at=now))
points=['Testing on split fibrations suffices because the comparison units are total equivalences. For necessity, invertibility must detect weakness.','The initial vertex commutes with reflection but fails the contractible test. A vertical contraction of the fork persists after pullback, while the outgoing comma at its other source becomes empty.','Transpose the replacement unit over the original base. Invert it there in the counit. Verify the second triangle on a fibred representative by naturality.','Coordinates have inverses but every reverse word lowers an integer height by at most one per letter. The odd and even constructions both have forward words of length three.']
cc=numbered((B/'chapters/34_change.tex').read_text());assert len(cc)==4
for i,m in enumerate(cc):
 typ,title,l,st=m.groups()
 loc=[M+'ms.123–127, scans 178–182.',M+'ms.124–128, scans 179–183.',M+'ms.134–147, scans 189–202.',M+'ms.130–132, scans 185–187. Lucatelli Nunes and Vákár, Remark 6.16 p.26.'][i]
 what=['Grothendieck suggests the test. SA32 compares the saturated formulation.','Two examples in the project commentary on VI, pp.126–128.','The corrected triangle check also occurs in the commentary on VI, p.145.','Odd fences in the commentary on VI, p.130. Separate cone and even fences by worker blind32 in this run.'][i]
 prov(l,typ.capitalize()+' 34.'+str(12+i)+' ('+title+')','corrects' if i in (2,3)else 'extends',A+(' / Fernando Lucatelli Nunes / Matthijs Vákár' if i==3 else ''),G+(' NunesWk27' if i==3 else ''),loc,points[i]+' '+what+' AI attribution for commentary and extension, GPT-6 Astra (OpenAI), ChatGPT Pro mode. '+who+'.')
 if i!=3:credit(l,G,loc,['Test total equivalences on representatives already good for inverse image.','Compare end inclusions and preservation of the two markings. The fork is a project example.','Use the ordinary transpose before localization. Test the triangles after changing representative.'][i])
 else:credit(l,'NunesWk27','Remark 6.16 p.26.','Use lengths in alternating fences to obstruct a word in a product. The bounded forward word is a further step.')
 if i in (0,1,3):
  ev.append(make(l,l,'independent re-proof',('Split representatives and preservation of units.' if i==0 else 'Fork and contraction only. The endpoint overlaps the known correction on scan 182.'if i==1 else 'Separate cone presentation on even fences from a bare statement. Compare odd fences after proof freeze.')+' See records/C2_SA_NEXT/'+('extension.md'if i!=3 else 'conservative.md')+'. Same model.','blind32'))
ev.append(make('ce:mc-detection','ce:mc-detection','computation or formal certificate','All even n through 200, including transitive composites and reverse formal letters, records/C2_SA_NEXT/test_fence.py, fence.json. No formal certificate.','blind32'))
groups=[
([2193,2433],'par:mc-coeff','pasting mates','The two base-change isomorphisms commute with the counit. For spaces evaluation gives the outgoing comma.'),
([2194,2434],'prop:mc-change','preservation on smooth representatives',points[0]),
([2195,2437],'ce:mc-change','contractible tests and raw restriction','Use the stated promotion from the contractible tests to total preservation. The fork separates this conclusion from fine preservation on all objects.'),
([2196,2438],'ce:mc-change','the corrected formula at 127','Evaluation at zero commutes with reflection but misses the opposite vertex. Compare ce:san-reflection on the corrected formula for C.'),
([2197,2439],'par:mc-lc','the pointwise axiom','The adjoint of an equivalence takes the point to a constant point. Pointwise extension in the larger category would give an empty value. Cisinski supplies both adjoints.'),
([2198,2440],'sec:mc-detection','finite versus infinite products','Interchange of different coordinates survives formal inversion. A countable family of fences lacks a uniform bound. In spaces use the homotopy derivator and Der 1.'),
([2199,2441],'ce:mc-detection','the question about Der 2',points[3]+' This refutes the universal assertion for arbitrary relative categories, not the Der 2 axiom for model categories.'),
([2200,2442],'par:mc-coeff','constant coefficients','Products with a space preserve colimits. For general coefficients only the colimit of the constant object is intended.'),
([2201,2443,2447],'prop:mc-adj','composition and unit','Pull back each discrete test. Composition is strict before passing to words. The ordinary transpose of the comparison gives the unit.'),
([2202,2444],'par:mc-lc','local constancy of left extension','Pulling back the map of undercategories gives the required equivalence for an intrinsic map. The two endpoints separate preservation from necessity.'),
([2203,2445],'par:mc-transport','strict choices of lifts','A swap with no fixed source forbids a strictly natural choice. Apply diagrams to the components instead.'),
([2204,2448,2449],'prop:mc-adj','counit and triangles',points[2]+' At the initial vertex the opposite choice of denominator can be empty to point.'),
([2205,2450],'par:mc-lc','reflective adjunction','Use the universal arrow into a local object twice. Mapping into a local object detects the reflected left adjoint.'),
([2206,2451,2453],'par:mc-products','products of smooth objects','Compare strict fibres on smooth representatives. A fixed raw factor yields an endofunctor, applied after replacing the other factor.'),
([2207,2452],'par:mc-products','the withdrawn one-sided product','The two end inclusions have empty strict product. Replacing the second by the interval makes it nonempty. The smooth case on both sides is valid.')]
maps=[]
for ns,l,theme,pt in groups:
 for n in ns:
  i=f'B-{n:05d}';v=raw[i]
  e=v['eid'];a=json.loads(v['text'].strip().rstrip(','));sc=str(a['scans'])
  status='false as stated, with the counterexample and the corrected statement' if n in [2199,2441,2207,2452] else 'proved'
  s=a['statement']
  if n in [2199,2441]:s='Does strong saturation alone imply pointwise detection for the localized category of arbitrary diagrams? The general affirmative assertion was withdrawn. The answer is negative.'
  creditline=A+', VI. Scans '+sc+' on '+str(a['cote'])+'. '+theme+'. See the printed comparison and records/C2_RESTRICTION. SA32 and commentary, GPT-6 Astra (OpenAI), ChatGPT Pro mode.'
  z=dict(row_id=i,source_id=e,statement=s,place='Chapter 34, '+('§6'if n in [2198,2440,2199,2441]else '§5'),printed_label=l,printed_components=l,status=status,checks=who+' '+now+'. '+cr,credited_to=creditline,reason=pt+' Comparison with '+e+' on scans '+sc+'.',processing_state='Checked in the specified theory. Verdict on the original claim where the return already corrects it.')
  if n in (2200,2442,2205,2450):
   ev.append(make(l,e,"used and rechecked in this run",pt+" Retain earlier printed placement. "+cr))
   continue
  put(z)
  ev.append(make(l,e,'refuted, with the refined statement '+l if status.startswith('false')else 'targeted proof check',pt+' '+cr))
  maps.append(dict(row_id=i,eid=e,label=l,scans=sc,topic=theme,status=status,comparison=pt))
for l,loc,pt in [('par:mc-coeff','120–122, 132–134','Compare counits by change of base and use pointwise left extensions.'),('par:mc-transport','128–130','Pass to strict diagrams to act on a transformation of base functors.'),('par:mc-lc','137–138, 147–151','Test local coefficients on the two undercategories, then use the reflective adjunction.'),('par:mc-products','151–155','For a fixed arbitrary factor, replace the varying one by smooth objects.'),('sec:mc-detection','130–132','Separate coordinates and compare by the interchange square.')]:
 credit(l,G,M+'ms.'+loc,pt)
 prov(l,'Chapter 34, '+l,'uses',A,G,M+'ms.'+loc,pt)
credit('par:mc-lc',LC,'Corollary 3.8, Proposition 3.10, Corollary 3.11 and Theorem 3.13, pp.607–608.','Transport locally constant diagrams across weak equivalences and use the adjoints inside local systems.')
prov('par:mc-lc','Chapter 34, two adjoints and Der 4','uses','Denis-Charles Cisinski',LC,'Corollary 3.8, Proposition 3.10, Corollary 3.11 and Theorem 3.13, pp.607–608.','The endpoint test explains why the domain of shapes matters.')
prov('sec:mc-detection','Chapter 34, products for the homotopy derivator','uses','Moritz Groth','Groth2012v2','Theorem 1.34, pp.24–25.','Der 1 for a model category presentation.')
printed('34_change.tex',34,12,points,'roro',cr)
printed('35_finite.tex',35,1,fpoints,'o'*11,fr)
assert len(set(x['row_id'] for x in inv))==len(inv)
print(len(inv),len(ev),len(pr),len(tiers),len(mc),len(orig))
write(C/'MAPPING.tsv',maps)
for z in read(D/'INVENTORY_candidate.tsv'):put(z)
ev.extend(read(D/'CHECK_EVENTS_candidate.tsv'))
mc.extend(read(D/'METHOD_CREDITS.tsv'))
for z in read(D/'METHOD_CREDITS.tsv'):
 k=z['precedent']
 names=dict(GrothendieckDerivateursI=A,Maltsiniotis2005Lifts='Georges Maltsiniotis',Quillen1973='Daniel Quillen',Maltsiniotis2020='Georges Maltsiniotis',Groth2012v2='Moritz Groth')
 pr.append(dict(statement='Chapter 34 ['+z['label']+']',role='idea',names=names[k],sources=k,locators=z['locator'],new_and_whose=z['method'],read=ref(D)+'READING.md, SCANS.tsv, SOURCES.sha256 and tests.out',checked_by=who+', texruntime',checked_at=now))
for l,s0 in [('ce:mc-detection','1,130 arrows and 15,070 triples, n odd through 19. Reverse distances n. Wrong inversion removes the bound.'),('ce:mc-change','1,789 changes of base on the fork. Contraction survives. Comma sizes zero and one.'),('par:mc-transport','Swap has no fixed lift among the two.'),('par:mc-products','Opposite strict vertices are disjoint. Replacing the terminal vertex changes the product.')]:
 ev.append(make(l,l,'computation or formal certificate',s0+' records/C2_RESTRICTION/second. No formal certificate.','blind31'))
# Retrospective sites and selected updates to new chapters.
credit('prop:finite-sphere-posets','FinKahle','Lemmas 5.2–5.3 and proof of Theorem 3.6, pp.14–15.','Induced support, links, count edges from a lower bound on degree.')
credit('prop:finite-sphere-posets','FinErmanYang','Lemma 2.4(1)–(2), pp.5–6.','Vertex and edge bounds on flag complexes with nonvanishing reduced homology.')
for z in mc[-2:]:
 pr.append(dict(statement='Earlier finite models ['+z['label']+']',role='idea',names='Matthew Kahle'if z['precedent']=='FinKahle'else'Daniel Erman and Jay Yang',sources=z['precedent'],locators=z['locator'],new_and_whose=z['method'],read=fr,checked_by=who+', blind31',checked_at=now))
ev.append(make('prop:finite-sphere-posets','prop:finite-sphere-posets','used and rechecked in this run','Rechecked the link bound and added the human precedents before using it in 35.2. '+fr,'blind31'))
print('totals',len(ev),len(pr),len(tiers),len(mc))
if '--apply' in sys.argv:
 assert (C/'COMPARISON.md').exists()
 update(('INVENTORY',inv),('CHECK_EVENTS',ev),('PROVENANCE',pr),('SOURCE_TIERS',tiers),('METHOD_CREDITS',mc))
 insert_scopes('\n'.join(orig))
 add('NEW_FINDINGS.md','## Restriction and finite models\n\n'+'\n'.join(notes))
 add('DECISIVE_STEPS.md','## Chapters 34 and 35\n\n'+'\n\n'.join(notes)+'\n\nFull step comparisons at '+nr+', '+cr+' and '+fr+'.')
 add('NOTATION.md',r'''## Chapters 34 and 35
The functor \(f_\#\) postcomposes the structure map. \(\Phi_S\) is the free split fibration. The intrinsic condition uses changing the entire base. It is distinct from a fibrewise test on one diagram. In Chapter 35 the budget counts identities, support means existence of an arrow, the two corner monoids are \(M,N\), and the nonempty set of cross arrows is an \((N,M)\)-biset. Cohomology in the collapse comparison is rational.''')
 add('REFEREE.md','## Chapters 34 and 35\n\n'+who+'. No independent human review. The blinded portions and the extent of earlier exposure are documented at '+nr+', '+cr+', '+fr+' and records/C2_R2527/READING.md. The second odd-fence test was a targeted audit with access to the written argument. The separate even construction preceded comparison.')
