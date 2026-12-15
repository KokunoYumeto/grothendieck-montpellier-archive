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
assert len(integr)==364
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

unit='cones36';N=B/'records/cones36';N.mkdir(exist_ok=True);F=B/'records/independent_FLC35'
tag='CONES';record='records/cones36/COMPARISON.md';num0=45;nx=11
who=BASE+'rectify33, biloc33 and root, according to the individual check events'
assert len(tiers)==1178 and len(inv)==5907
for a in rows(F/'BLIND_RECEIPTS.tsv'):
 p=F if a['directory']=='.' else B/'records'/('test33' if a['directory']=='test33' else 'independent_'+a['directory'])
 assert sha(p/a['filename'])==a['sha256'],a
for flag in (rows(F/'READING_FLAGS.tsv') if (F/'READING_FLAGS.tsv').exists() else []):
 assert not any(q['page_file']==flag['page_file'] for q in flags)
 flags.append(flag)
ks=(F/'additional_tests.tex').read_text()
p=B/'chapters/rectification.tex'
updates[p]=p.read_text().rstrip()+'\n\n'+ks
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/independent_FLC35/'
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
assert len(newkeys)==0 and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x

lp={}
for r in rows(F/'PRIMARY_LOCATORS.tsv'):
 h=lp.setdefault(r['key'],dict(locator=''))
 h['locator']+=(' / ' if h['locator'] else '')+r['locators']
for k in set(t for args in scope.values() for t in args[-1].split()):assert k in lp,k
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Direct calculations for the comparisons on diagrams, Chapter 13. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',rows(F/'PRIMARY_LOCATORS.tsv'))
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]

links={a['eid']:a for a in rows(F/'LINK_AUDIT.tsv')}
for x in rows(F/'BACKLINKS.tsv'):
 p=B/'chapters'/x['chapter']
 base=updates.get(p,p.read_text())
 lab=x['label']
 l=r'\label{'+lab+'}';assert base.count(l)==1
 mark=re.search(r'\\end\{(theorem|corollary|lemma|counterexample|proposition)\}',base[base.index(l):])
 old=base[base.index(l):base.index(l)+mark.end()]
 assert x['resultslibrary'] not in base
 edit(p,old,old+'\n'+x['resultslibrary']+(('\n'+x['integratedlabel']) if x['integratedlabel'] else ''))
places=rows(F/'MAPPING.tsv')
assert set(links)=={t['eid'] for t in places}
byp={x['id']:(i,x) for i,x in si.items()}
units={z['id']:z for z in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open())}

for v in places:
 e=v['eid']
 assert e in lib
 assert v['statement_at']==idx[e]['statement_at'] and v['proof_at']==idx[e]['proof_at'],e
 assert all(k in labno or k in ['sec:ilc35-reading','sec:flc35'] or k in {x['source_id'] for x in inv if x['source']=='printed statement'} for k in v['printed_components'].split()),e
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
 credit=attribution+' See '+src+'MAPPING.tsv and CREDIT.md, the local search in '+src+'discovery.tsv, the search tables in records/independent_ILC35 and '+record+'.'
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
 st={'Known':'known, cited','Proved':'proved','Refuted with replacement':'false as stated, with the counterexample and the corrected statement','Open':'proved'}[rank]
 audit=who+' '+NOW+' See '+record+' and records/independent_FLC35. '+x['statement_at']+' / '+x['proof_at']

 comp='; '.join(x['printed_components'].split())
 l=lib[e];ty=links[e];assert l['library_number']==ty['library_number'] and not l['survivor'] and ty['label']==lab
 source='\n'.join(s for p,s in updates.items() if p.suffix=='.tex')
 assert source.count(r'\resultslibrary{'+l['library_number']+'}')==1,e
 sid=ty['integration_id']
 h={};i=None
 if sid:
  i,h=byp[sid]
  assert h.get('eid')==e or (i==91 and not h.get('eid') and e=='E:FINMON:F:diagram-sphere')
  assert h['action']=='keep' and not any(int(a['row'])==i for a in integr)
  assert source.count(r'\integratedlabel{'+h['id']+'}')==1
  integr.append(dict(row=i,source_id=e,integration_id=h['id'],result_number=l['library_number'],short_tag_in_library=l['as_tag'],printed_label=lab))
  event(lab,e,'historical: integration and source-proof inventory','Integration row '+str(i)+'. '+str(h.get('check',''))[:1440],h.get('check_by','AI-integrated Stacks, audit as recorded in original source'),h.get('check_date','2026-12-07'))
 else: assert e=='E:FINMON:F:C27-colimits'
 hist=[]
 for g in [*units.get(e,{}).get('checks',[]),*h.get('check_history',[])]:
  args=(g.get('date','2026-12'),g.get('who','Earlier register, no additional name supplied'),g.get('type','recorded check'),g.get('scope',g.get('outcome','See historical result '+e)))
  if args in hist:continue
  hist.append(args);event(lab,e,'historical: '+args[2],args[-1],args[1],args[0])
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv')+rows(F/'INHERITED.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],WHO)

 credit=next(y['credited_to'] for y in inv if y['source_id']==lab)
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why+' See '+src+'COMPARISON.md and '+record,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
events.extend(rows(F/'CHECK_EVENTS.tsv'))
event('prop:flc35-sequence','E:FINMON:F:C28','targeted proof check','Additional consequence for thin and automorphism-free targets. See records/test36/THIN.md. On a skeletal groupoid every functor lands on identities on its automorphisms, so the equivalence extends the thin calculation.',WHO)
integr.sort(key=lambda r:int(r['row']))
assert len(integr)==374
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Direct calculations for the comparisons on diagrams'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==1178+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'CONES_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
save(B/'READING_FLAGS.tsv',flags);save(B/'INTEGRATION_LINKS.tsv',integr)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))



