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
assert len(integr)==374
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

unit='count37';N=B/'records/count37';N.mkdir(exist_ok=True);F=B/'records/independent_S2C36'
tag='COUNT';record='records/count37/COMPARISON.md';num0=1;nx=71
who=BASE+'linear33 and root, according to the individual check events'
assert len(tiers)==1201 and len(inv)==5930
for name in ['finite','groups','binary']:assert sha(F/(name+'.out'))==sha(N/(name+'.root.out'))
for x in rows(F/'MANUSCRIPT.tsv'):assert sha(H/'source_b'/x['scan'])==x['sha256']
ks=(F/'finite_tests.tex').read_text()
for num,chapter,lab,kind in [('644.16','acyclic_resolutions','prop:il-natural','proposition'),('644.33','finite_models','cor:bounded-monoid','corollary')]:
 marks=re.search(r'\\resultslibrary\{'+re.escape(num)+r'\}[^\n]*\n\\integratedlabel\{[^}]+\}\n',ks)[0]
 ks=ks.replace(marks,'')
 p=B/'chapters'/(chapter+'.tex')
 t=p.read_text();j=t.index(r'\end{'+kind+'}',t.index(r'\label{'+lab+'}'))
 j=t.index('\n',j)+1
 updates[p]=t[:j]+marks+t[j:]
start=ks.index(r'\resultslibrary{644.6}')
stop=ks.index('The two-sphere admits a resolution',start)
opp=ks[start:stop];ks=ks[:start]+ks[stop:]
j=ks.index(r'\begin{proof}',ks.index(r'\label{thm:s36-criterion}'))
ks=ks[:j]+opp+ks[j:]
p=B/'chapters/finite_tests.tex';assert not p.exists()
updates[p]=ks
edit(B/'TOME.tex',r'\input{chapters/open_images}',r'\input{chapters/open_images}'+'\n'+r'\input{chapters/finite_tests}')
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/independent_S2C36/'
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
assert len(newkeys)==9 and not set(newkeys)&set(lr),newkeys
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
 entry['scope']=(entry['scope']+' Finite categories, sphere colimits and two-dimensional resolutions, Chapter 17. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',rows(F/'PRIMARY_LOCATORS.tsv'))
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]

places=rows(F/'MAPPING.tsv')
current={x['source_id'] for x in inv if x['source']=='printed statement'}
alllabels= set(re.findall(r'\\label\{([^}]+)\}',ks+'\n'+'\n'.join(t.read_text() for t in (B/'chapters').glob('*.tex'))))
for v in places:
 e=v['eid']
 assert v['statement_at']==idx[e]['statement_at'] and (not idx[e]['proof_at'] or v['proof_at']==idx[e]['proof_at']),e
 assert set(v['printed_components'].split())<=alllabels,e
 if v['label']=='par:s36-tests':
  v['printed_components']='prop:s36-ranges par:s36-tests';v['label']='prop:s36-ranges'
 if v['label']=='sec:s36-open':v['label']='thm:s36-criterion'
 if e in ['E:S2COUNT:E:E2','E:S2COUNT:TASK.E2']:v['label']='prop:s36-ranges'
 assert v['label'] in current|set(labno),v
assert len({v['eid'] for v in places})==len(places)==nx,len(places)
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter 17, 17.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 17.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 if not zlist:

  attribution+=' Supplementary argument with comparison in '+src+'COMPARISON.md.'
 credit=attribution+' See '+src+'MAPPING.tsv and COMPARISON.md, the local search in '+src+'matches.tsv, archive.tsv and '+record+'.'
 audit=who+' '+NOW+' targeted proof check. See '+record+', '+src+'MAPPING.tsv and CHECK_EVENTS.tsv at '+lab+'.'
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
 key=e[len('E:S2COUNT:'):]
 rank=x['original_status']
 st='proved'
 if key in ['E:E3gap','E:E4gap','TASK.E3','TASK.E4']:st='open in part, countable endpoint proved and remaining cardinal intervals reduced to the solver criterion'
 elif key in ['E.1','E:source']:st='known, cited with its exact use and earlier proof checks'
 if key in ['E.9','E:tests']:why+=' The precise qualification follows the proposition on bounds in the paragraph on two-dimensional tests.'
 if key.startswith('TASK.'):why='Task '+key[5:]+'. '+why
 elif key.startswith('E:'):why=key[2:]+'. '+why
 if e in lib:
  l=lib[e];te='\n'.join(s for p,s in updates.items() if p.suffix=='.tex')
  assert not l['survivor'] and te.count(r'\resultslibrary{'+l['library_number']+'}')==1,e
  for i,h in si.items():
   if h.get('eid')!=e:continue
   assert h['action']=='keep' and not any(int(a['row'])==i for a in integr)
   assert te.count(r'\integratedlabel{'+h['id']+'}')==1
   ilab='prop:s36-ranges' if i==302 else lab
   integr.append(dict(row=i,source_id=e,integration_id=h['id'],result_number=l['library_number'],short_tag_in_library=l['as_tag'],printed_label=ilab))
   event(ilab,e,'historical: integration and source-proof inventory','Integration row '+str(i)+'. '+str(h.get('check',''))[:1440],h.get('check_by','AI-integrated Stacks, audit as recorded in original source'),h.get('check_date','2026-12-07'))
 audit=who+' '+NOW+' See '+record+' and records/independent_S2C36. '+x['statement_at']+' / '+x['proof_at']

 comp='; '.join(x['printed_components'].split())
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],WHO)

 credit=next(y['credited_to'] for y in inv if y['source_id']==lab)
 statement=idx[e]['text']
 if re.fullmatch(r'E\.\d+[a-z]?',key):
  statement=' '.join(re.split(r'\\emph\{Proof\.?\}|\\begin\{proof\}| Indeed | This is precisely | \\emph\{Proof\.\}',statement)[0].split())
  if len(statement)>1180:statement=next(y['statement'] for y in inv if y['source_id']==lab)
  if key in ('E.1','E.10','E.11','E.12','E.13','E.14','E.15','E.16','E.16a','E.17','E.18','E.18a','E.19','E.20','E.21','E.22') and ('Proof' in statement or len(statement)>950 or len(statement)<40):statement=next(y['statement'] for y in inv if y['source_id']==lab)
  if key=='E.9':statement=ks.split(r'\label{par:s36-tests}')[1].split(r'\section{')[0].strip()
 z.update(statement=statement,place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
for x in rows(F/'CHECK_EVENTS.tsv'):
 e=x['original_statement_id']
 if e in admitted and x['statement_id'] in ('sec:s36-open','par:s36-tests'):
  x['outcome']+=' Adjacent paragraph or open section '+x['statement_id']+'.'
  x['statement_id']=admitted[e]['label']
 events.append(x)
integr.sort(key=lambda r:int(r['row']))
assert len(integr)==384,len(integr)
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Finite categories, sphere colimits and two-dimensional resolutions'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==1201+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'COUNT_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
save(B/'READING_FLAGS.tsv',flags);save(B/'INTEGRATION_LINKS.tsv',integr)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=True,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))




