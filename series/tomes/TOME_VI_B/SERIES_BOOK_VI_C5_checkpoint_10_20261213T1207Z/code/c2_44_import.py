from c2_ch36 import *
from collections import Counter
D=A/'C2_XV44';sy=A/'C2_XV44_SYN'
c=(B/'chapters/44_constants.tex').read_text()
names=['INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS','SOURCE_TIERS']
iv,ev,pr,mc,fl,ti=tabs=tables(*names);ln=list(map(len,tabs))
ix={x['row_id']:x for x in iv};ms=numbered(c);mk={m[3]:m for m in ms}
assert len(ti)==1679 and len(ms)==6
dx={x['eid']:x for x in read(Path('input/B/index/ENTRIES_TOME.tsv'))}
def event(k,typ,msg,record,reviewer):
 ev.append(make(k,'records/C2_XV44'+record,typ,msg,reviewer))
def method(k,who2,where,body):
 mc.append(dict(label=k,precedent=who2,locator=where,method=body,status='Applied and compared with the stated scope.'))
for name,tab in zip(names[1:],tabs[1:]):
 for x in read(sy/(name+'_candidate.tsv')):
  if name=='CHECK_EVENTS':x['type']='targeted proof check'if x['type']=='targeted proof and source check'else x['type']
  if name=='PROVENANCE':
   x['names']=x['names'].split()[-1]
   x['checked_by']+=', comparison by '+who+' with blind37 on synthesis and the fibre case, coherent37 on labels'
   if '44.3' in x['statement']and x['names']=='Maltsiniotis':x['locators']='Lemma 1.1.19, p. 25, '+x['locators']
  if name=='METHOD_CREDITS' and x['label']=='ce:xv-constants' and 'Maltsiniotis2020'in x['precedent']:x['locator']='Lemma 1.1.19, p. 25, '+x['locator']
  if name=='SOURCE_TIERS'and x['printed_label']=='ce:xv-constants':x['human_inputs_access']+=' / a. Maltsiniotis2020 Lemma 1.1.19 p. 25.'
  tab.append(x)
dec=[]
for a in read(sy/'INVENTORY_candidate.tsv'):
 x=ix[a['row_id']];assert not x['status']and x['source_id']==a['source_id']
 x.update(a)
 if a['row_id']=='B-03479':s=c[c.index('The\nmargin refers to XIX'):c.index('For the distinction between the')]
 elif a['row_id']=='B-03482':s=c[c.index('Both occurrences of'):c.index('The bracket there')]
 else:s=mk[x['printed_label']][4]
 x['statement']=s.strip();x['checks']+=' Coordinating verification, '+who+' at '+now+'.'
 dec.append(x)
def pro(label,scope,name,src,loc,how,record,role='uses',reviewer='blind37'):
 pr.append(dict(statement=scope+' ['+label+']',role=role,names=name,sources=src,locators=loc,new_and_whose=how,read='Direct comparison, 11 December 2026, at the specified statement, construction and proof where used. See records/'+record,checked_by=who+', '+reviewer+' and coordinator',checked_at=now))
 method(label,name+' — '+src.split(' — ')[0],loc,how)
k='thm:xv-constant-labels'
M='Maltsiniotis2020 — Georges Maltsiniotis, La théorie de l’homotopie de Grothendieck, extended provisional edition, March 2020'
G='GrothendieckDerivateursXVwk — Alexander Grothendieck, Les Dérivateurs XV, Montpellier 157-4 and edition of 5 November 2010'
L='Theorem 44.4 (What constant diagrams still detect)'
sources=[
 ('Grothendieck',G,'Theorem 10.1(3a), manuscript p. 135 scan 265, edition p. 74 n. 60.','The marginal weakening is the problem under examination. The one-way detection theorem with two size bounds is a project addition.'),
 ('Maltsiniotis','Maltsiniotis2011ExactSquares — Georges Maltsiniotis, Carrés exacts homotopiques, et dérivateurs, author PDF, arXiv:1101.4144','§§1.2.4–5, p. 6.','In a model category, invariance of homotopy colimits on constants defines a fundamental localizer. Here the ambient marking need not define a derivator.'),
 ('Maltsiniotis',M,'Theorem 3.1.7, p. 155 and preceding construction pp. 151–154.','Use the adjunction with ordinary equivalences only after the labelled retraction.'),
 ('Hatcher','Hatcher2002 — Allen Hatcher, Algebraic Topology, Cambridge 2002','Theorem 2A.1, p. 166.','Abelianization of the fundamental group supplies the identity in dimension one. The first proof uses this to choose a label with large image.'),
 ('Quillen','Quillen1973 — Daniel Quillen, Higher algebraic K-theory I, LNM 341 (1973)','Proof of Theorem A, pp. 94–95.','For the alternative return map the bisimplicial construction compares total categories by slices. The proof uses the opposite orientation.')]
for author,source,where,part in sources:pro(k,L,author,source,where,part,'C2_XV44/COMPARISON.md and C2_XV44_CONST_BLIND',reviewer='coherent37')
method(k,who,'C2_XV44_SYN/H1_FIRST.md, C2_XV44/CONSTANTS_FIRST.md and GENERAL_FIRST.md, C2_XV44_CONST_BLIND/FIRST.md','Labels transported on components were developed by right43. The coordinator introduced the homological size bound and the general splitting. The component-count method, including both retractions in the second proof, is due to coherent37.')
ti.insert(ln[-1]+3,dict(printed_label=k,tier='d',scope=ms[3][2],human_inputs_access=' / '.join('a. '+s+' '+w for a,s,w,b in sources),basis='A retract on morphisms between constants. The tests by cardinality of homology and by component count work independently. The conclusion is necessary and is not claimed sufficient for an arbitrary marking.',search_record='XV 10.1(3a), VI Proposition 5, attached books and library, then author PDFs, arXiv and search for constant restrictions, localizers, and homotopy colimits. Searches and nearest arguments in records/C2_XV44/COMPARISON.md and C2_XV44_CONST_BLIND. No priority claim.'))
pro('sec:xv-revision','Chapter 44 §1, numbering and sources','Grothendieck',G,'§§8–9 and Theorem 10.1, scans 228–259, 261–265, edition pp. 56–74.','The 2010 edition corrects both quantifiers of 9.4. The distinction between saturation and construction uses the earlier results 7.19, 7.21 and 42.6.','C2_XV44/COMPARISON.md')
pro('par:xv-copr','Chapter 44 §1, the fibre variants','Grothendieck','GrothendieckDerivateursXII — Les Dérivateurs XII, Montpellier 157-3 and edited XIIa','Theorem 2, pp. 20–22, scans 71–73, edition pp. 17–18 n. 42, and W(4c′) p. 53, scan 104, edition p. 39.','The proof must check the restricted perfect maps. See the warning in the earlier commentary and the dichotomy proved in 7.','C2_XV44/COMPARISON.md')
pro('par:xv-collapse','Chapter 44 §1, the two failures of bijectivity','Maltsiniotis',M,'Propositions 2.1.3, 2.1.4, 2.1.9 and Lemma 2.1.7, pp. 112–115.','For the relative axiom, finite products and arbitrary sums of weak maps are weak. The formal finite product comparison for localization also works for coproducts by duality.','C2_XV44/COMPARISON.md')
method('par:xv-collapse',who,'Earlier DER XV-b commentary lines 533, 545–551, 609–627, and 635–648 for the model argument.','The typing of the summand test, the need for product stability and the combinatorial construction were already identified. Comparison here distinguishes the scope of each argument.')
o=c.split(r'\section{Which hypotheses')[0]
marks=list(re.finditer('^% B-(\\d+)$',o,re.M));paragraphs={int(m[1]):o[m.end():marks[i+1].start()if i+1<len(marks)else None].strip()for i,m in enumerate(marks)}
assert set(paragraphs)=={3420,3443,3444,3445,3484,*range(3455,3473)}-{3456}
for n in sorted(list(paragraphs)+[3456]):
 x=ix['B-%05d'%n];assert not x['status']
 orig=json.loads(dx[x['source_id']]['text'].strip().rstrip(','))
 lbl=('sec:xv-revision' if n in (3420,3443,3444,3455,3468) else 'par:xv-lists' if n in (3445,3469) else 'par:xv-copr' if n in (3457,3458,3459,3460) else 'par:xv-fold-sum' if n in (3467,3472,3484) else 'par:xv-collapse')
 refs={3420:'cor:xv-presheaf-model thm:xv-local-test prop:xv-cylinder-test',3444:'thm:wk27-perfect cor:wk27-connected',3445:'prop:wk27-brown thm:wk27-relative cor:xv-presheaf-model',3457:'thm:wk27-perfect',3459:'prop:wk27-sums ce:wk27-circle',3461:'cor:wk27-decompose',3465:'prop:wk27-chain par:wk27-product-repair',3466:'thm:wk27-retract ce:wk27-merge',3469:'prop:xv-four-tests prop:xv-synthesis',3470:'cor:wk27-decompose',3472:'prop:wk27-criteria',3484:'ce:wk27-merge ce:wk27-near'}.get(n,'')
 extra={3445:'The forward square implication gives strong saturation without a rank. Only the stated proof of model existence uses the generating family.',3457:'The replacement is over the coproduct. Correct the total domain as well. The target of the restriction in the 2010 edition must be the restricted second object.',3458:'The frozen label 5c′ and the revised 6c′ denote the same fibre family. The numeral on this leaf is overwritten. Do not impose a uniform original glyph.',3459:'The example detecting only nonemptiness separates preservation from reflection. Nonzero degrees give the reverse separation. The edition corrects the earlier quantifiers.',3466:'The designated arrow must fail bijectivity on components and both fixed objects must have different component cardinalities.',3469:'Compare the three lists with 8.4 and 8.5 and the actual combination of 7.19, 7.21 and 42.6.',3470:'The pointer to Pursuing Stacks has no definite locus and supports no mathematical use.',3472:'Use nonempty constants on each side. The argument proves invertibility of the fold in the localization only.',3484:'The two shifts realize the distinct defects in the same example. Neither gives the asserted unconditional collapse.'}.get(n,'')
 reason=orig['check_reason']+' '+extra
 if n in (3445,3458,3469,3470,3484):reason=extra
 loc='Montpellier 157-4, XV, scans '+', '.join(map(str,orig['scans']))+', '+orig['lines']+'.'
 credit='Alexander Grothendieck, '+loc+' See the 2010 edition, pp. 56–74. Previous record '+orig['id']+' ('+', '.join(orig['sources'])+'), SA32 agent b, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 27 November 2026, and DER XV-b commentary, same project model and mode.'
 if n in (3444,3457,3458,3468):credit+=' Compare XII pp. 20–22, 53–59 and edition pp. 17–18, 39.'
 if n in (3465,3472):credit+=' Maltsiniotis (2020) §§2.1.3–9 pp. 112–115.'
 status='proved' if n in (3445,3457,3459,3461,3462,3463,3464,3465,3466,3467,3470,3472,3484) else 'known, cited'
 st=paragraphs.get(n,'The cancellation leaves an adjacent repeated preposition on scan 245. There is no change to a mathematical assertion.')
 if n==3456:status='not printed, nonmathematical record';lbl='not printed'
 x.update(statement=st,place='Chapter 44 §1, '+loc if n!=3456 else loc,printed_label=lbl,status=status,checks=who+' with blind37, '+now+'. Targeted reading and proof check. See C2_XV44/COMPARISON.md, C2_XV44_REVIEW and exact antecedents there.',credited_to=credit,reason=reason.strip(),processing_state='Checked at the indicated scope.',printed_components='; '.join([lbl]+refs.split()))
 dec.append(x)
 event(x['source_id'],'targeted proof check',reason.strip(),'/COMPARISON.md, '+x['row_id'],'coordinator and blind37')
def flag(scan,line,text,change,why,conf='likely'):
 if any(t['page_file']=='157-4_scan%d.tex'%scan and t['line']==line for t in fl):return
 fl.append(dict(cote='157-4',page_file='157-4_scan%d.tex'%scan,line=line,transcription_has=text,likely_reading=change,why=why,how_sure=conf))
for entry in [
 (244,'12','Loc 7','Loc 8','The new heading denotes connectivity.'),
 (245,'15–19','Loc 7','Keep 7 as the manuscript reading. Compare 7 bis in the edition.','The implication for strong saturation and that used for small generation have different hypotheses.'),
 (245,'23','par par','One preposition suffices.','Local repetition beside cancellation, with no mathematical effect.','tentative'),
 (247,'11','X₁ → Y','X → Y before factorization','The next display gives a component for each summand. The first of these ends at X′₁.'),
 (248,'7','6c′','Fibre variant, 5c′ earlier, 6c′ in the edition','Overwriting makes the history of the glyph uncertain.','tentative'),
 (248,'20','f₁ and f₂ in W','Arbitrary functors','With a membership restriction, reflection is lost. The edition corrects this.'),
 (249,'18–21','Forward from membership of the sum','Biconditional for the equivalence','Compare the two independent examples and the edition p. 67.'),
 (249,'25','Extra closing parenthesis','No extra quantifier','The previous formula already states all indices.','tentative'),
 (252,'32','Loc 7','Loc 5b in the revised numbers','Restriction to a summand uses reflection.'),
 (253,'7–28','X × I','I × X for h or use the symmetry','Face and projection types.'),
 (253,'15','i₁ ∈ I','i₁ ∈ I₁','The two components must differ.'),
 (255,'20','Hot','Hot_W','This is equality after localization at the specified W.'),
 (256,'16','X,Y','X₀,Y₀','These are the preassigned objects.'),
 (257,'13,23','f₁ and final Hom argument','f₁:X=X₁ → Y₁ and Z(X₁)','Domains and codomains of the composite determine the indices.'),
 (258,'9.10','failure of surjectivity','failure of injectivity in the argument','The fold merges components. See p. 71 of the edition. Neither defect suffices here.')]:flag(*entry)
for i,r,m,g in [
 (1,'_REVIEW/FIRST.md, FIRST_ADDENDUM.md and GATES_R.md','To pass from the absolute axioms to relative Theorem A, use the forward implication, simplicial replacements and filtered closure. The recognition theorem does not use accessibility. Independent reconstruction then gave the same shifted Kan comparisons.','independent re-proof'),
 (5,'_REVIEW/FIRST.md and GATES_R.md','Recovered the dichotomy by looping the fibres, checking against Thomason fibrations. The representable pointed at i gives a second check of the orientation.','independent re-proof'),
 (3,'_CONST_BLIND/REFEREE.md','The extra point makes label loss functorial. The maps out of the one distinguished summand can be computed after applying the marking functor. Lemma 1.1.19 is the specific antecedent for the projections.','targeted proof check'),
 (4,'_CONST_BLIND/FIRST.md','Unexposed to the first construction, the reader used a discrete coefficient larger than the bound, then a retraction using slices rather than the adjunction. Both arguments printed.','independent re-proof'),
 (4,'/GENERAL_FIRST.md','The inclusion at each point marks a nonzero copy, independent of the point on that component. The retraction is natural in shape even across backward arrows of a zigzag.','targeted proof check'),
 (2,'_REVIEW/controls.py','5,705 discrete restriction checks of the extension and retraction argument. Checked both directions and the empty exception.','computation or formal certificate'),
 (3,'_CONST_BLIND/controls.py','Verified both twisted projections on 192 and 384 triangles. Degree 2 on both opposites rules out the factorization.','computation or formal certificate'),
 (4,'_CONST_BLIND/controls.py','18,036 label transfer tests, 1,704 tests of naturality and splitting. Reran independently.','computation or formal certificate'),
 (4,'/controls.py','Verified 97,980 label transfers and 12,288 linear postcomposition tests, including loss of a label and persistence of zero.','computation or formal certificate'),
 (6,'_SYN/controls.py','Reran homogeneous bar contraction and the differences between regular and trivial actions. No change to output.','computation or formal certificate')]:
 event(ms[i-1][3],g,m,r,('blind37' if 'REVIEW' in r else 'coherent37'if 'BLIND'in r else'right43'if 'SYN'in r else 'coordinator')+' with comparison by coordinator')
event('par:xv-fold-sum','computation or formal certificate','Projection over nonempty sets forces a singleton. The component argument fails if the second set is empty. Independent enumeration of 960 composites in the reader controls and rerun.','/controls.py, C2_XV44_REVIEW/controls.py','coordinator and blind37')
assert len(dec)==27
sc=[];findings=[]
for i,m in enumerate(ms,1):
 k=m[3];nr='44.'+str(i);rows=[x for x in pr[ln[2]:] if x['statement'].endswith('['+k+']')]
 assert rows and all(nr in x['statement']for x in rows),rows
 t=next(x for x in ti if x['printed_label']==k)
 kind='o'if i in (3,4)else'r'
 desc='proved'if i not in (3,6)else'false as stated, with the counterexample and the corrected statement'
 why=t['basis']
 ref=' / '.join(x['sources']+' '+x['locators']for x in rows)
 iv.append(dict(row_id='B-PRINTED-C2-'+nr.replace('.','-'),source='printed statement',source_id=k,kind=m[1],statement=m[4].strip(),place='Chapter 44, '+nr,printed_label=k,status=desc,checks=who+' with same-model section and comparison readers, '+now+'. '+t['search_record'],credited_to='Combined scope, '+who+'. '+ref,reason=why,processing_state='Checked at stated scope.',source_title=m[2],printed_components=k))
 sc.append('|'.join([k,kind,why.replace('\n',' ')]));findings.append('- '+nr+' ['+k+'] '+desc.capitalize()+'. '+why)
for x in dec:
 if x['printed_label']!='not printed':
  assert x['statement']in c,x['row_id']
assert all(all(set(x)==set(table[0])for x in table)for table in tabs)
print(ln,list(map(len,tabs)),Counter(x['status']for x in dec),Counter(x['tier']for x in ti),[x['row_id']for x in dec])
if '--apply'in sys.argv:
 update(*zip(names,tabs))
 for n,table,pre in zip(names,tabs,ln):write(D/('INSERTED_'+n+'.tsv'),table[pre:])
 write(D/'DECISIONS.tsv',dec)
 insert_scopes('\n'.join(sc));add('NEW_FINDINGS.md','## Chapter 44. Which equivalences do constant diagrams detect?\n\n'+'\n'.join(findings))
