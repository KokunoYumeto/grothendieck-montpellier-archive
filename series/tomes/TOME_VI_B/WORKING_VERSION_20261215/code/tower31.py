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
assert len(integr)==355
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
unit=sys.argv[1]
N=B/('records/'+unit)
assert unit=='tower31'
F=B/'records/independent_tower31';blind=B/'records/independent_towerblind30'
N.mkdir(exist_ok=True)
textfile='tower.tex';num0=1;qty=17;nx=16;nbib=4
sub='Higher coefficients and changes of derivator'
tag='TOWER';who=BASE+'fibration30 with fibrationblind29 and root'
for k,ext in [('BEFORE','.md'),('BEFORE_REVLOC_G2','.tex'),('HDER5_RECOVERY','.md')]:assert sha(F/(k+ext)) in (F/(k+'.sha256')).read_text()
for k in ('E_G_CHECKS','DV_CHECK','LINEAR','RAISING'):assert sha(blind/(k+'.md')) in (blind/(k+'.freeze')).read_text()
assert sha(blind/'TOWER_INSERT_FINAL.tex') in (blind/'TOWER_INSERT_FINAL.freeze').read_text()
assert sha(F/'checks.out')==sha(H/'roottower31.out')
assert sha(blind/'tower_controls.out')==sha(H/'rootblind31.out')
shutil.copy2(F/'scope.txt',N/'scope.txt')
assert len(tiers)==891 and len(inv)==5620
src=str(F.relative_to(B))+'/'
record='records/'+unit+'/COMPARISON.md'
ks=(F/textfile).read_text().strip()+'\n'
for num,e in [('615.1','E:GALOIS:G.6'),('615.5','E:GALOIS:E.11')]:
 q=next(z for z in ks.splitlines() if z.startswith(r'\resultslibrary{'+num+'}'))
 assert ks.count(q)==1
 ks=ks.replace(q,q+'\n\\integratedlabel{'+e+'}')
ks=ks.replace(r'We give the proof in stages. We use Riehl and Verity',r'\noindent\textit{Proof.}\label{thm:tb30-weak-smothering:proof} We use Riehl and Verity')
assert 'thm:tb30-weak-smothering:proof' in ks
ks=ks.replace(r'For a control on the mate condition take',r'To see why the condition on the mate is necessary, take')
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==qty,[m[3] for m in ps]
labs={j+num0:m[3] for j,m in enumerate(ps)}
scope={s.split('|')[0]:s.split('|')[1:] for s in (N/'scope.txt').read_text().splitlines() if s}
assert [l.split('-',1)[1] for l in labs.values()]==list(scope),labs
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
 entry['scope']=(entry['scope']+' Chapter 9. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',[dict(key=k,locators=h['locator']) for k,h in lp.items()])
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]
places=rows(F/'PLACEMENT.tsv') if (F/'PLACEMENT.tsv').exists() else []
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
 if e in lib:
  assert e in ('E:GALOIS:G.6','E:GALOIS:E.11')
  nr=278 if e.endswith(':G.6') else 280
  assert si[nr]['eid']==e
  l=lib[e];assert r'\resultslibrary{'+l['library_number']+'}' in ks
  integr.append(dict(row=str(nr),source_id=e,integration_id=si[nr]['id'],result_number=l['library_number'],short_tag_in_library=l['as_tag'],printed_label=lab))
  for old in si[nr]['check_history']:event(lab,e,'historical: '+old['type'],old['outcome'],old['who'],old['date'])
  event(lab,e,'historical: '+si[nr]['check'][0],si[nr]['check'][1],si[nr]['check_by'],si[nr]['check_date'])
 else:assert not any(t.get('eid')==e for t in si.values())
 why=x['comparison']
 audit=who+' See '+src+' and '+str(blind.relative_to(B))+' and '+record+'. '+x['statement_at']+' / '+x['proof_at']+'.'
 comp=lab;st='proved'
 if e=='E:GALOIS:E.5':st='known, cited'
 if e=='E:GALOIS:E.6':
  st='false as stated for the literal higher axioms. Corrected comparisons proved'
  comp+='; prop:tower31-hder5; prop:tb30-strict-pseudo; thm:tb30-weak-smothering'
 if e=='E:GALOIS:G.6':
  st='proved for ordinary derivators. Nontrivial higher iteration false for literal whole-collage exactness'
  comp+='; thm:tower31-size; cor:tower31-hull; thm:tower31-hder4; thm:tb30-weak-smothering'
 if e=='E:GALOIS:E.11':
  st='proved with all pseudonatural morphisms and modifications and for the specified higher linear morphisms'
  comp+='; thm:tower31-functor; thm:tower31-rational'
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at']+' '+src+'PLACEMENT.tsv.',BASE+'fibration30')
 if e.startswith('E:GALOIS:'):
  k='RAISING' if e.endswith(':G.6') else 'LINEAR' if e.endswith(':E.11') else 'DV_CHECK' if e.endswith(':E.6') else 'E_G_CHECKS'
  event(lab,e,'independent re-proof','Separate same-model reconstruction. '+str(blind.relative_to(B))+'/'+k+'.md and '+record+'. '+why,BASE+'fibrationblind29',(blind/(k+'.freeze')).read_text().splitlines()[0])
 if e.endswith((':G.4',':G.5',':G.6',':E.4',':E.5',':E.6',':E.8',':E.9',':E.10',':E.11')):event(lab,e,'computation or formal certificate','Finite controls, rerun by root with exact output comparison. '+src+'checks.out and '+str(blind.relative_to(B))+'/tower_controls.out. No formal certification.')
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=why+' Literature, attachments, our papers, web and Hexagon search in '+src+' and '+record+'.',reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
for j in (5,6,7,12,13,14,15,16,17):
 l=labs[j]
 k='RAISING' if j<8 else 'E_G_CHECKS' if j==12 else 'LINEAR' if j==13 else 'DV_CHECK' if j in (14,15) else 'TOWER_INSERT_FINAL'
 if j==17:
  event(l,'E:GALOIS:E.6','independent re-proof','Root reconstructed from the assertion and primary definitions before seeing the worker proof. See records/hder30/BEFORE.md and BEFORE.freeze. Relative span and matching object argument. Same model.',WHO,'2026-12-11T00:11:07Z')
  event(l,'E:GALOIS:E.6','targeted proof check','The primary writer also supplied a reconstruction with a hint. '+src+'HDER5_RECOVERY.md.',BASE+'fibration30')
 else:
  event(l,'E:GALOIS:G.6' if j<8 else 'E:GALOIS:E.11' if j<14 else 'E:GALOIS:E.6','independent re-proof','Independent same-model account. See '+str(blind.relative_to(B))+'/'+k+('.tex' if k=='TOWER_INSERT_FINAL' else '.md')+' and '+record+' for exact limits.',BASE+'fibrationblind29',(blind/(k+'.freeze')).read_text().splitlines()[0])
 event(l,l,'computation or formal certificate','See the matched finite routines in '+src+'checks.py and '+str(blind.relative_to(B))+'/tower_controls.py. These test ingredients only.')
for a in rows(F/'INHERITED.tsv'):
 e=a['source_id']; l=admitted[e]['label']
 if not any((x['original_statement_id'],x['date'],x['who'],x['outcome'])==(e,a['date'],a['who'],a['scope']) for x in events):
  event(l,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
for a in rows(F/'CHECK_EVENTS.tsv'):
 e=a['original_statement_id']; l=admitted[e]['label']
 assert a['statement_id']==l
 if e=='E:REVLOC:G.2' and a['type'].startswith('independent'):event(l,e,'independent re-proof',a['outcome'],BASE+'fibrationblind29',(blind/'E_G_CHECKS.freeze').read_text().splitlines()[0])
event('prop:hot30-tests','E:GALOIS:D.1','targeted proof check','Adjoining every weak equivalence to the nonreplete example preserves both individual pullback tests. Neither empty-to-nonempty failure is a weak equivalence.')
integr.sort(key=lambda x:int(x['row']))
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path)'
assert v.count(marker)==1
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
p=B/'chapters/hot_fibrations.tex'
edit(p,'disjoint from pairs. Take the\nmaps from the empty category',r'''disjoint from pairs. Take the
union of \(W_\infty\) with the maps from the empty category''')
edit(p,'by the two operations.','''by the two operations.
Both maps also preserve weak equivalences on pullback, since
one takes a disjoint union of two copies and the other gives
an isomorphic diagram.''')
edit(p,'In condition (b) on scan~87 the transcription has invariants','The display in condition (b) on scan~87 has invariants')
supp=(B/'records/independent_hot30/P119.md').read_text().split('~~~tex')[1].split('~~~')[0].strip()
marker=r'\subsection{Spaces and model fibrations}'
edit(p,marker,supp+'\n\n'+marker)
event('thm:hot30-unit','E:GALOIS:D.7','targeted proof check','The explicit converse on Montpellier 157-1 p. 119 is the unit comparison on constants after every base change. The terminal-point formula proves it. No additional row counted.')
edit(B/'TOME.tex',r'\input{chapters/coefficient_tests}',r'\input{chapters/coefficient_tests}'+'\n'+r'\input{chapters/tower}')
updates[B/'chapters'/textfile]=ks
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
assert len(tiers)==891+qty and len(inv)==4729+len(tiers) and len({r['row_id'] for r in inv})==len(inv) and len(admitted)==len(places)
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
print(len(inv),len(tiers),len(events),len(labs),len(places))
import sys
if '--stage' in sys.argv:
 temp=H/('stage_'+unit)
 temp.mkdir(exist_ok=True)
 for d in ['code','chapters']:
  shutil.copytree(B/d,temp/d,dirs_exist_ok=True)
 for suffix in ('*.tex','*.bib','*.sty','*.tsv','*.aux','*.bbl','*.toc','*.out'):
  for file in B.glob(suffix):
   if file.is_file():shutil.copy2(file,temp/file.name)
 (temp/'records').mkdir(exist_ok=True)
else:
 assert '--admit' in sys.argv
 assert (N/'COMPARISON.md').exists() and ((F/'REGISTER.json').exists() or unit=='spectral30')
 temp=B
 assert len(integr)==357 and len(places)==16
save(temp/'LITERATURE.tsv',lit)
save(temp/'HIS_PASSAGES.tsv',pm)
save(temp/'READING_FLAGS.tsv',flags)
for p,a in updates.items():(temp/p.relative_to(B)).write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv'],[inv,prov,tiers,events,integr]):save(temp/n,a)
if temp!=B:quit()
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
