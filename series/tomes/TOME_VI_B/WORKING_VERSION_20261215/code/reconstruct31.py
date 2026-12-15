from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'











rx=r'\\begin\{(lemma|theorem|proposition|corollary|counterexample|remark)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv')}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}
inv,prov,tiers,events,integr,lit=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv','LITERATURE.tsv']]
assert len(integr)==360
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
flags=rows(B/'READING_FLAGS.tsv')
updates={};receipts=[];nbib=0;status=[];sections=[];finds=[];parts=[]
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)




import sys
unit='reconstruct31';N=B/'records/reconstruct31'
F=B/'records/independent_galf30';G=B/'records/independent_reconstruct31';Q=B/'records/independent_rigidblind31';U=B/'records/independent_evalblind31'
src=str(F.relative_to(B))+'/'
tag='RECONSTRUCT';record='records/reconstruct31/COMPARISON.md';num0=18;qty=23;nx=8;nbib=8
who=BASE+'galois29, fibrationblind29, fibration30 and root'
assert len(tiers)==915 and len(inv)==5644
for p,k in [(U,'BEFORE'),(Q,'BEFORE'),(G,'BEFORE'),(G,'GRADED_BEFORE'),(G,'TWO_BEFORE'),(G,'FULL_EXPOSED')]:
 assert sha(p/(k+'.md')) in (p/(k+'.freeze')).read_text()
for k in ['BEFORE','F8_TWO_BEFORE','F8_BARE_BEFORE','F8_SHIFT_CHECK','F8_FULL_OVER_BEFORE']:
 assert sha(F/(k+'.md')) in (F/(k+'.sha256')).read_text()
assert sha(H/'rconstant31.out')==sha(U/'checks.out')
t=(G/'F_ORDINARY.tex').read_text()
a=t.index(r'\begin{proof}[A second proof by third kernels]');b=t.index(r'\end{proof}',a)+len(r'\end{proof}')
t=t[:a]+(F/'graded_alternative.tex').read_text().strip()+t[b:]
t=t.replace(r'\input{chapters/rigid_cogroup}',r'''\input{chapters/rigid_cogroup}
\input{chapters/constant_recovery}''')
t=t.replace(r'\subsection{The remaining linear question}',r'''\section*{Open question on the ordinary linear fibre}
\addcontentsline{toc}{section}{Open question on the ordinary linear fibre}''')
t=t.replace(r'\item The bare ordinary category',r'\item The bare ordinary category')
t=t.replace(r'\resultslibrary{615.3}{c/0615/index.html\#e-galois-f-8}'+'\n','')
q=t.index(r'\end{theorem}')+len(r'\end{theorem}')
t=t[:q]+'\n'+r'\resultslibrary{615.3}{c/0615/index.html\#e-galois-f-8}'+t[q:]
texts={'reconstruction':(F/'reconstruction.tex').read_text(),'F_ORDINARY':t,'space_recovery':(F/'space_recovery.tex').read_text(),'rigid_cogroup':(Q/'alternate.tex').read_text(),'constant_recovery':(U/'constant.tex').read_text()}
ks=texts['reconstruction']+'\n'+t
for k,v in texts.items():
 updates[B/'chapters'/(k+'.tex')]=v
 if k not in ('reconstruction','F_ORDINARY'):ks=ks.replace(r'\input{chapters/'+k+'}',v)
assert r'\input' not in ks
chapter=B/'chapters/tower.tex'
edit(chapter,'% TOWER31_F_INSERT',r'''\input{chapters/reconstruction}
\input{chapters/F_ORDINARY}''')
edit(chapter,r'of homotopy groups by an integral isomorphism.',r'''of homotopy groups by an integral isomorphism.

There is also a converse problem. Ordinary space-valued systems
determine their base, since a point and the category of its
fibres can be recognized and the ordinary homotopy category is
rigid. In linear systems the ordinary data still determine the
graded loop algebra in the simply connected field case. The
general question about its higher operations is open.''')
edit(chapter,'examined below.\n'+r'\end{enumerate}',r'''examined below.
\item Two free generators remove conjugation from the comparison
on groups. Acyclic resolutions then extend the comparison to spaces.
For linear systems three successive weak cokernels compare
translations on shifted generators.
\end{enumerate}''')
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==qty,[m[3] for m in ps]
labs={j+num0:m[3] for j,m in enumerate(ps)}
scope={s.split('|')[0]:s.split('|')[1:] for s in (F/'scope.txt').read_text().splitlines() if s}
scope.update({
 'ordinary':['o','Ordinary space-valued systems determine the base. Ordinary linear evaluation determines the underlying object and degree-zero algebra, with a naturality obstruction for the full product.','LearyKT'],
 'point':['o','The ordinary category singles out the point of each component. Its slice gives the category in which the ordinary fibre takes values.','Lurie2009HigherTopos'],
 'graded':['o','Over a field, an ordinary pair equivalence determines graded homology algebras of connective algebras with degree zero the field. The proof uses three weak cokernels.','MuroHeller31'],
 'formal':['o','For such ordinary data the full algebra follows when both algebras are formal or the graded algebra on one side is a tensor algebra.','MuroHeller31'],
 'constant':['o','Over a connected base, a lifting of the identity through ordinary evaluation is uniquely the constant system functor over the given identification.','LearyKT Hatcher2002'],
 'yoneda':['o','A comparison preserving ordinary evaluation recovers all constant systems, so their sets of sections recover the base by Yoneda.','LearyKT'],
 'centre':['o','The centre of the ordinary homotopy category consists of the identity and component collapse. The invertible comparison of autoequivalences is unique.','PursuingStacks134Hot']})
assert {l.split('-',1)[1] for l in labs.values()}==set(scope),labs
labno={v:i for i,v in labs.items()}
pm=rows(B/'HIS_PASSAGES.tsv')
bib=(F/'addition.bib').read_text().rstrip()
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==nbib and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},\s*(?:title|\n)',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x
lp={}
for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',ks):
 assert k in lr,k
 lp.setdefault(k,dict(locator=''))
 y=' '.join(y.split())
 if y not in lp[k]['locator']:lp[k]['locator']+=y+' / '
for k in set(t for args in scope.values() for t in args[-1].split()):
 assert k in lr,k
 if k not in lp:
  extra_locs={'RiehlVerityTower31':'Proposition 3.3.4 and Corollary 3.3.5 pp. 24–25, Theorem 4.3.8 pp. 39–41, Lemma 4.4.2 and Theorem 4.4.18 p. 49','DiVittorioTower31':'Definition 3.2.12 pp. 36–37 and Definitions 3.2.19–20 p. 41, Conjecture 3.2.23 p. 42'}
  lp[k]=dict(locator=extra_locs[k] if k in extra_locs else lr[k]['scope'][:330])
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Reconstruction, Chapter 9. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',[dict(key=k,locators=h['locator']) for k,h in lp.items()])
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]
places=rows(F/'PLACEMENT.tsv')
e='E:GALOIS:F.8'
places.append(dict(eid=e,statement_at=idx[e]['statement_at'],proof_at=idx[e]['proof_at'] or 'Original entry records a question.',row_id=ic[e]['row_id'],label='thm:re31-ordinary',comparison='The space assertion is proved for bare ordinary categories. In the field case with trivial degree-zero ambiguity the graded algebra is recovered without assuming suspension data. A specified natural comparison can fail. Full determination of an arbitrary loop-chain algebra remains open.'))
assert ('--stage' in sys.argv or len(places)==nx)
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];key="types-failure" if lab=="ce:coeff29-types" else lab.split('-',1)[1];role,a,extra=scope[key];head=m[2];place='Chapter 9, 9.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 9.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 credit=attribution+' See '+src+'source registers, PLACEMENT.tsv and '+record+'.'
 audit=who+' '+NOW+' targeted proof check. See '+record+', '+src+'PLACEMENT.tsv and CHECK_EVENTS.tsv at '+lab+'.'
 st='known, cited' if role=='k' else 'proved'
 fields=dict(statement=stxt,place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=a,processing_state='mathematical scope recorded; production tracked separately',printed_components=lab)
 inv.append(dict(row_id='B-PRINTED-'+unit.upper()+'-'+str(num),source='printed statement',source_id=lab,kind=m[1],source_title=head,**fields))
 event(lab,lab,'targeted proof check',a+' '+record,WHO)
 prov.append(dict(statement=what,role='uses' if role=='k' else 'extends',names='; '.join(lr[k]['authors'] for k in ss),sources='; '.join(ss),locators=loc,new_and_whose=attribution+' '+a,read=src+'PRIMARY_LOCATORS.tsv, '+record,checked_by=who,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='a' if role=='k' else 'd',scope=head,human_inputs_access='a: '+loc,basis=attribution+' '+a,search_record=record))
 status.append(lab+'|'+role+'|'+a)
 if role!='k':
  notes.append('- '+what+' — proved with the stated hypotheses. '+a+' '+credit)
  leads.append(a.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
for x in places:
 e=x['eid'];z=ic[e];assert z['row_id']==x['row_id'] and not z['status'],e
 lab=x['label'];place='Chapter 9, 9.'+str(labno[lab])
 why=x['comparison']
 audit=who+' See '+record+', '+src+', records/independent_reconstruct31, records/independent_rigidblind31, records/independent_evalblind31 and the central CHECK_EVENTS register. '+x['statement_at']+' / '+x['proof_at']
 comp=lab;st='proved'
 if e.endswith((':F.1',':F.4',':F.5')):st='known, cited'
 if e.endswith(':F.4'):comp+='; thm:galf31-torsors'
 if e.endswith(':F.8'):
  st='open for general ordinary linear reconstruction. Bare space reconstruction proved. Graded and conditional linear results proved'
  comp+='; '+'; '.join(l for i,l in labs.items() if i>=27)+'; subsec:re31-open'
  assert labno[lab]==26 and lib[e]['library_number']=='615.3'
 else:assert e not in lib
 assert not any(t.get('eid')==e for t in si.values())
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],BASE+'galois29')
 if not e.endswith('F.8'):
  event(lab,e,'independent re-proof','Separate same-model statement reconstruction. See records/independent_reconstruct31/BEFORE.md for the argument and exact scope, including the distinction between previously known and additional claims.',BASE+'fibrationblind29',(G/'BEFORE.freeze').read_text().splitlines()[0])
 credit=next(y['credited_to'] for y in inv if y['source_id']==lab)
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
for j,l in labs.items():
 if j<26:continue
 k=l.split('-',1)[1]
 if k in ('ordinary','point','space-bare','rigidity','groups','fixed'):
  event(l,'E:GALOIS:F.8','independent re-proof','The rigidity step is separately proved by the marked cogroup argument. The acyclic amalgam attempt was discarded. The point and evaluation are also treated in the independent F.8 notes. Scope limited to the relevant space assertions.',BASE+'fibrationblind29',(Q/'BEFORE.freeze').read_text().splitlines()[0])
 if k in ('ordinary','space-over','space-bare','constant','yoneda','plus'):
  event(l,'E:GALOIS:F.8','independent re-proof','Statement-only space reconstruction with specified evaluation by extending from constants, a distinct method. The rigidity step is checked separately. See records/independent_evalblind31/BEFORE.md.',BASE+'fibration30',(U/'BEFORE.freeze').read_text().splitlines()[0])
 if k in ('ordinary','graded','formal'):
  event(l,'E:GALOIS:F.8','independent re-proof','Two calculations of graded multiplication only. The third kernel calculation and the weak cokernel calculation were frozen separately. No general claim on higher operations.',BASE+'galois29',(F/'F8_SHIFT_CHECK.timestamp').read_text().strip())
  event(l,'E:GALOIS:F.8','targeted proof check','Weak cokernel calculation. See records/independent_reconstruct31/GRADED_BEFORE.md.',BASE+'fibrationblind29',(G/'GRADED_BEFORE.freeze').read_text().splitlines()[0])
 if k in ('groups','fixed','word','rigidity','plus','space-bare'):
  event(l,'E:GALOIS:F.8','targeted proof check','The coslice variant in records/rigidroot31/BEFORE.md was derived after learning the recognition of one-types, epimorphisms and the suggested descent step, before reading the group argument.',WHO)
 if k in ('action','space-over','space-bare','rigidity','groups','centre','constant','yoneda','plus','ordinary'):
  event(l,'E:GALOIS:F.8','computation or formal certificate','Finite controls of cyclic words, group actions, quotient extension or component collapse in records/independent_evalblind31/checks.out. Same output on replay. These controls do not certify the universal claims.')
event('thm:galf31-torsors','E:GALOIS:F.4','targeted proof check','Additional reconstruction from the assertion, with earlier exposure quoted in records/reconstruct31/F4_TARGET.md.')
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Reconstruction and ordinary homotopy types'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==389','len(res)==390')
print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==938 and len(inv)==4729+len(tiers) and len(admitted)==8
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'RECONSTRUCT_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
