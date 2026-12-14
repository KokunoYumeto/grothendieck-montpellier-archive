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
assert len(integr)==362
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

unit='rectify34';N=B/'records/rectify34';F=B/'records/independent_pathD33'
tag='RECTIFY';record='records/rectify34/COMPARISON.md';num0=1;nx=26
who=BASE+'biloc33, linear33, rectify33 and root, according to the individual check events'
assert len(tiers)==1043 and len(inv)==5772
for a in rows(F/'BLIND_RECEIPTS.tsv'):
 p={'.':F,'../vp34':B/'records/independent_vp34','../linear33':B/'records/independent_linear33'}.get(a['directory'],B/'records/test33')
 assert sha(p/a['filename'])==a['sha256'],a
newflags=rows(F/'READING_FLAGS.tsv')
assert len(newflags)==1 and all(not any((x['page_file'],x['line'])==(y['page_file'],y['line']) for y in flags) for x in newflags)
flags.extend(newflags)

ks=(F/'rectification.tex').read_text()
assert ks.count('% FINITE_UPGRADE_33')==1
fn=(B/'records/test33/finite_upgrade.tex').read_text()
fn=fn.replace(r'and~\ref{thm:chains29-effect} their union computes $U$ by evaluation.',r'''and~\ref{thm:chains29-effect}, with the filtered comparison
\eqref{eq:collars-comparison}, their union computes $U$ by evaluation.''')
fn=fn.replace('inverts precisely those columns','inverts the backward columns')
ks=ks.replace('% FINITE_UPGRADE_33',fn)
initial=B/'records/independent_biB34/localfinite.md'
assert sha(initial) in (initial.with_suffix('.sha256')).read_text()
token=r'\begin{counterexample}[The countable discrete test]'
assert ks.count(token)==1
ks=ks.replace(token,(N/'dwyer.tex').read_text()+'\n'+token)
if r'\integratedlabel{E:PATHS:D.22}' not in ks:
 ks=ks.replace(r'\resultslibrary{617.6}{c/0617/index.html\#e-paths-d-22}',r'''\resultslibrary{617.6}{c/0617/index.html\#e-paths-d-22}
\integratedlabel{E:PATHS:D.22}''')
if ks.split(r'\end{enumerate}')[0].count(r'\item')==8:
 ks=ks.replace(r'\item Freely adjoining a zero object',r'Freely adjoining a zero object',1)
assert ks.split(r'\end{enumerate}')[0].count(r'\item')<=7
updates[B/'chapters/rectification.tex']=ks
t=B/'TOME.tex'
edit(t,r'\input{chapters/slices}',r'''\input{chapters/slices}
\input{chapters/rectification}''')
edit(B/'code/relations_links.py','len(res)==395','len(res)==396')
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/independent_pathD33/'
bib=''
for folder in (F,):
 b=(F/'addition.bib').read_text()
 for part in re.split(r'(?=^@)',b,flags=re.M):
  if not part.strip():continue
  k=re.search(r'@\w+\{([^,]+),',part)[1]
  if '{'+k+'}' not in ks:print('non-cited addition',k);continue
  if 'keywords=' not in part and 'keywords =' not in part:part=part.rstrip()[:-1]+',\n keywords={verified}}'
  bib+=part.replace('arXiv:2611.01423v2','Hexagon 2611.01423v2').strip()+'\n'
if not (F/'scope.txt').exists():
 print('awaiting scopes');quit()
scope={s.split('|')[0]:s.split('|')[1:] for folder in (F,) for s in (F/'scope.txt').read_text().splitlines() if s.strip() and not s.startswith('#')}
assert set(scope)==set(labno),(set(labno)-set(scope),set(scope)-set(labno))
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==8 and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x

lp={r['key'].replace('GrothendieckDER_II','GrothendieckDerivateursIIEdition'):dict(locator=r['locators']) for r in rows(F/'PRIMARY_LOCATORS.tsv')}
for k in set(t for args in scope.values() for t in args[-1].split()):assert k in lp,k
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Strict and coherent diagrams, Chapter 13. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',[dict(key=k,locators=h['locator']) for k,h in lp.items()])
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().replace('30 July 2026, pp. 332--336', '30 July 2026. Locators for the individual results are given at each use').rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]

places=rows(F/'MAPPING.tsv')
for x in places:
 if x['eid']=='E:PATHS:D.22':
  x['comparison']+=' The question for an indexed family up to equivalence without presentation remains separate and is retained as open. Integration row 286 and results library 617.6 include the regular cardinal bound, the two directions on fibrancy, and all six tests.'
for v in places:
 e=v['eid']
 assert e=="E:PATHS:D.22" or e not in lib and not any(y.get('eid')==e for y in si.values())
 assert v['statement_at']==idx[e]['statement_at'] and v['proof_at']==idx[e]['proof_at'],e
 assert all(k in labno or k in {x['source_id'] for x in inv if x['source']=='printed statement'} for k in v['printed_components'].split()),e
assert len({v['eid'] for v in places})==len(places)==nx,len(places)
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter 13, 13.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 13.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 if not zlist:

  attribution+=' Supplementary argument with comparison in '+src+'CREDIT.md.'
 credit=attribution+' See '+src+'MAPPING.tsv and CREDIT.md, the local search in '+src+'search.tsv, web.tsv and '+record+'.'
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

 lab=x['label'];place=next(q['place'] for q in inv if q['source_id']==lab and q['source']=='printed statement')
 why=x['comparison']
 key=e.split(':')[-1]
 rank=x['original_status']
 st={'Known':'known, cited','Proved':'proved','Refuted':'false as stated, with the counterexample and the corrected statement','Open':'open in part for the indexed-family criterion without presentation. Strict test criterion proved, remaining clauses settled with the stated universe and size hypotheses.'}[rank]
 audit=who+' '+NOW+' See '+record+' and records/independent_pathD33. '+x['statement_at']+' / '+x['proof_at']

 comp='; '.join(x['printed_components'].split())
 if e in lib:
  i={'D.22':286}[key];h=si[i];l=lib[e]
  assert h['eid']==h['id']==e and h['action']=='keep'
  assert '\\resultslibrary{'+l['library_number']+'}' in ks and '\\integratedlabel{'+h['id']+'}' in ks
  integr.append(dict(row=i,source_id=e,integration_id=h['id'],result_number=l['library_number'],short_tag_in_library=l['as_tag'],printed_label=lab))
  units={z['id']:z for z in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open())}
  hist=[]
  for g in [*units.get(e,{}).get('checks',[]),*h.get('check_history',[])]:
   args=(g.get('date','2026-12'),g.get('who','Earlier register, no additional name supplied'),g.get('type','recorded check'),g.get('scope',g.get('outcome','See integration row '+str(i))))
   if args in hist:continue
   hist.append(args);event(lab,e,'historical: '+args[2],args[-1],args[1],args[0])
  event(lab,e,'historical: integration and source-proof inventory','Integration row '+str(i)+'. '+str(h.get('check',''))[:1440],h.get('check_by','AI-integrated Stacks, audit as recorded in original source'),h.get('check_date','2026-12-07'))
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],WHO)


 if key in ['D.21','D.22']:
  event('thm:finite33-upgrade',e,'independent re-proof','Finite-shape mapping space theorem by free sphere tests and the boundary map for the arrow core. See records/test33/BEFORE.md and the account of exposure there.',WHO,(B/'records/test33/BEFORE.freeze').read_text().splitlines()[0])
 if key=='D.22':
  event('thm:rect33-finite-rep',e,'independent re-proof','New proof of the finite replacement by Dwyer inclusions. Prior context and details in records/independent_biB34/localfinite.md. See records/rectify34/dwyer.tex.',BASE+'biloc33','2026-12-11T03:04:57+00:00')
  event('thm:rect33-least',e,'independent re-proof','Independent derivation for the positive initial-vertex theorem using the uncompleted classifying diagram, including its follow-up shortening. See records/independent_IL34/initial-shape.md. Alternative text under separate verification.',BASE+'linear33','2026-12-11T03:06:40+00:00')
  event('thm:rect33-least',e,'computation or formal certificate','Both six-object controls recomputed from universal properties, including the nontrivial action. records/test33/cospan34.out and action_cospan34.out.',WHO)
  event(lab,e,'targeted proof check','Check after seeing the proof on the sphere. See records/test33/BK_CHECK.md. The countable shape and the finite sphere give different obstructions.',WHO)
 credit=next(y['credited_to'] for y in inv if y['source_id']==lab)
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)

for a in rows(F/'CHECK_EVENTS.tsv'):
 a['type']={'finite control':'computation or formal certificate','independent statement-based re-proof':'independent re-proof','independent proof':'independent re-proof'}.get(a['type'],a['type'])
 a['who']=a['who'].replace(', test33',', root (test33)')
 events.append(a)
integr.sort(key=lambda r:int(r['row']))
assert len(integr)==363
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Strict and coherent diagrams'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==1043+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'RECTIFY_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
save(B/'READING_FLAGS.tsv',flags)
save(B/'INTEGRATION_LINKS.tsv',integr)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))

