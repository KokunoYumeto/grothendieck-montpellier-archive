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

unit='linear33';N=B/'records/linear33';F=B/'records/independent_linear33'
tag='LINEAR';record='records/linear33/COMPARISON.md';num0=1;nx=8
who=BASE+'linear33 and root'
assert len(tiers)==1002 and len(inv)==5731
for k,h in [('c9-independent','c9-freeze'),('c10-independent','c10-freeze'),('categorical-proof','categorical-proof'),('categorical-statement','categorical-statement')]:
 assert sha(F/(k+'.md')) in (F/(h+'.sha256')).read_text(),k
for k in ['BEFORE','CAT_BEFORE']:
 assert sha(N/(k+'.md')) in (N/(k+'.freeze')).read_text()
for k in ('strict_test','free_probe_test','pointed_test'):
 assert 'PASS' in (F/(k+'.out')).read_text()
ks=(N/'front.tex').read_text()+(N/'mid.tex').read_text()
point=(F/'pointed_paths.tex').read_text()
point=point.replace(r'\end{theorem}',r'''\end{theorem}
\resultslibrary{617.3}{c/0617/index.html\#e-paths-c-10}
\integratedlabel{E:PATHS:C.10}''',1)
point=point.replace(r'\begin{lemma}[Moving a zero]',(F/'walde.tex').read_text()+'\n'+r'\begin{lemma}[Moving a zero]')
ks+=point+(N/'end.tex').read_text()+(F/'free_probes.tex').read_text()
ks=ks.replace('Here is another construction of the linear composition of','Here is a finite free construction of the linear composition of')
ks=ks.replace('inclusion entails','inclusion entails')
updates[B/'chapters/linear.tex']=ks
t=B/'TOME.tex'
edit(t,r'\input{chapters/strata_f}',r'''\input{chapters/strata_f}
\input{chapters/linear}''')
edit(t,'of the numbers checked', 'of the numbers checked') if 'of the numbers checked' in t.read_text() else None
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/linear33/'
bib=''
for folder in (F,):
 b=(N/'addition.bib').read_text().strip()+'\n'+(F/'walde.bib').read_text()
 for part in re.split(r'(?=^@)',b,flags=re.M):
  if not part.strip():continue
  k=re.search(r'@\w+\{([^,]+),',part)[1]
  if '{'+k+'}' not in ks:print('non-cited addition',k);continue
  if 'keywords=' not in part and 'keywords =' not in part:part=part.rstrip()[:-1]+',\n keywords={verified}}'
  bib+=part.replace('arXiv:2611.01423v2','Hexagon 2611.01423v2').strip()+'\n'
if not (N/'scope.txt').exists():
 print('awaiting scopes');quit()
scope={s.split('|')[0]:s.split('|')[1:] for folder in (F,) for s in (N/'scope.txt').read_text().splitlines() if s.strip() and not s.startswith('#')}
assert set(scope)==set(labno),(set(labno)-set(scope),set(scope)-set(labno))
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==3 and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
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
  extra_locs={'Maltsiniotis2020':'Definition 3.2.1, Proposition 3.2.3, Theorem 3.2.15 and Remark 3.2.19, pp. 159–165, as used in Section smooth-projection-formulas', 'RiehlVerityTower31':'Proposition 3.3.4 and Corollary 3.3.5 pp. 24–25, Theorem 4.3.8 pp. 39–41, Lemma 4.4.2 and Theorem 4.4.18 p. 49','DiVittorioTower31':'Definition 3.2.12 pp. 36–37 and Definitions 3.2.19–20 p. 41, Conjecture 3.2.23 p. 42'}
  lp[k]=dict(locator=extra_locs[k] if k in extra_locs else lr[k]['scope'][:330])
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Pointed and linear paths, Chapter 11. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',[dict(key=k,locators=h['locator']) for k,h in lp.items()])
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]
places=[]
for folder in (F,):
 for v in rows(N/'assign.tsv'):
  e=v['eid']; key=e.split(':')[-1]
  assert key.startswith('C.')
  lab=v['label']; assert lab in labno,(e,lab)
  z=ic[e];assert not z['status'],e
  places.append(dict(eid=e,statement_at=idx[e]['statement_at'],proof_at=idx[e]['proof_at'] or 'Question or shorter entry.',row_id=z['row_id'],label=lab,comparison=v['comparison']))
assert len({v['eid'] for v in places})==len(places)==nx,len(places)
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter 11, 11.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 11.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 if not zlist:
  attribution+=(' Part of the linear comparison, checked against integration 282 and the separate proofs of C.9.' if lab in ('lem:linear33-raw','thm:linear33-probe') else ' Supplement to C.10 in integration 283. See the separate derivations and source comparison in records/independent_linear33/COMPARISON.md.')
 credit=attribution+' See '+src+'PLACEMENT.tsv, the local search in records/moduli33/corpus.tsv and '+record+'.'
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
 lab=x['label'];place='Chapter 11, 11.'+str(labno[lab])
 why=x['comparison']
 key=e.split(':')[-1]
 rank=idx[e]['text'].split('}{')[2]
 st={'Known':'known, cited','Proved':'proved','Refuted':'false as stated, with the counterexample and the corrected statement','Open':'proved'}[rank]
 if key=='C.7':st='false as stated, with the counterexample and the corrected statement'
 audit=who+' '+NOW+' See '+record+' and records/independent_linear33. '+x['statement_at']+' / '+x['proof_at']
 comp=lab
 for supplement in {'C.9':['lem:linear33-raw','thm:linear33-probe'],'C.10':['lem:linear33-zero','lem:linear33-move','thm:linear33-pointed','par:linear33-IX','par:linear33-whiskers','ex:linear33-strict']}.get(key,[]):comp+='; '+supplement
 if e in lib:
  i={'C.9':282,'C.10':283}[key];h=si[i];l=lib[e]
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
 event(lab,e,'independent re-proof' if key not in ['C.5','C.6'] else 'targeted proof check','Statement-only derivation, including prior exposure in records/linear33/BEFORE.md. Compare the exact versions and qualifications in '+record,WHO,(N/'BEFORE.freeze').read_text().splitlines()[0])
 if key=='C.10':
  event('ex:linear33-strict',e,'targeted proof check','Separate reconstruction after seeing the proposed example and invariant. See records/linear33/CAT_BEFORE.md.',WHO,(N/'CAT_BEFORE.freeze').read_text().splitlines()[0])
 if key in ('C.8','C.9','C.10'):
  event(lab,e,'computation or formal certificate','See records/linear33/TESTS.txt. Recomputed aggregate counts, matrix tests and Koszul controls.',WHO)
 credit=next(y['credited_to'] for y in inv if y['source_id']==lab)
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
events.extend(rows(F/'CHECK_EVENTS.tsv'))
integr.sort(key=lambda r:int(r['row']))
assert len(integr)==362
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Pointed paths and linear composition'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==1002+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'LINEAR_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
save(B/'INTEGRATION_LINKS.tsv',integr)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))



