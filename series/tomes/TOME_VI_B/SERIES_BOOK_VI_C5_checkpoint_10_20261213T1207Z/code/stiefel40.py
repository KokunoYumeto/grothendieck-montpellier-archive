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
assert len(integr)==388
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

ch=28
unit,tag,dirn,filename,stem,prev,agent,nx,bibcnt,old,nnew='stiefel40','STIEFEL','RVD38','chapter.tex','stiefel','hopf','rectify33',23,20,1387,21
N=B/'records'/unit;N.mkdir(exist_ok=True);F=B/'records'/('independent_'+dirn)
record='records/'+unit+'/COMPARISON.md';num0=1;src='records/independent_'+dirn+'/'
who=BASE+agent+' and root, according to the individual check events'
assert len(tiers)==old and len(inv)==4729+old
for folder,name in [(F,a) for a in ['FIBER','FIFTYEIGHT','FIFTYNINE','FORTY','OPEN1','QUADRATIC','SIXTYONE','SPHERES','STAGES','THIRTYEIGHT']]:
 assert sha(folder/(name+'.md')) in (folder/(name+'.freeze')).read_text()
for r in (rows(F/'MANUSCRIPT.tsv') if (F/'MANUSCRIPT.tsv').exists() else []):assert sha(H/'source_b'/r['scan'])==r['sha256']
assert sha(F/filename)=='d63ba865b32e55fcd6628a5721af0d22bd897c31792be7afbb7c9996fdc4a6b8'
ks=(F/filename).read_text()
if (F/'SHORT.tsv').exists():
 for line in (F/'SHORT.tsv').read_text().splitlines():
  lab,short=line.split('\t')[:2]
  if 'rvd38-' not in lab:continue
  if r'}\label{'+lab+'}' in ks:
   ks=ks.replace(r'}\label{'+lab+'}',r'}['+short+r']\label{'+lab+'}')
for r in rows(F/'READING_FLAGS.tsv'):
 if r not in flags:flags.append(r)
for x in rows(B/'records/independent_STEM38/CHECK_ADD.tsv'):
 if x not in events:events.append(x)
v=B/'chapters/hopf.tex'
edit(v,r'\(6,8,9,12,13,15\); the Cartan sums',r'\(6,8,9,12,13,15\). The Cartan sums')
anchor='zero-degree boundary on that bottom is null on its sphere.'
edit(v,anchor,anchor+r"""
Alternatively, dualizing the defining degree-two triangle gives
\(D M_3\simeq\Sigma^{-7}M_3\) stably. Coevaluation gives the
middle class by nondegeneracy of the mod-two pairing.
Freudenthal realizes it on the unsuspended smash.""")
sub=re.search(r'\\chapter\{(.*?)\}',ks)[1]
opening=''
his=rows(B/'HIS_PASSAGES.tsv')
p=B/'chapters'/(stem+'.tex');assert not p.exists()
updates[p]=ks
a=r'\input{chapters/'+prev+'}'
edit(B/'TOME.tex',a,a+'\n'+r'\input{chapters/'+stem+'}')
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
assert len(labs)==nnew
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
assert len(newkeys)==bibcnt and not set(newkeys)&set(lr),newkeys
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
 entry['scope']=(entry['scope']+' '+sub+', Chapter '+str(ch)+'. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',rows(F/'PRIMARY_LOCATORS.tsv'))
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]

places=rows(F/'MAPPING.tsv')
back=[r for r in places if ic[r['eid']]['status']]
places=[r for r in places if not ic[r['eid']]['status']]
current={x['source_id'] for x in inv if x['source']=='printed statement'}
alllabels= set(re.findall(r'\\label\{([^}]+)\}',ks+opening+'\n'+'\n'.join(t.read_text() for t in (B/'chapters').glob('*.tex'))))
for v in places:
 e=v['eid']
 if e in idx:assert v['statement_at']==idx[e]['statement_at'] and (not idx[e]['proof_at'] or v['proof_at']==idx[e]['proof_at']),e
 assert set(v['printed_components'].split())<=alllabels,(e,set(v['printed_components'].split())-alllabels)
 assert v['label'] in current|set(labno) or v['label'].startswith(('par:dl36-','sec:dla39-')),v
assert len({v['eid'] for v in places})==len(places)==nx,len(places)
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter '+str(ch)+', '+str(ch)+'.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' '+str(ch)+'.'+str(num)+' ['+lab+']'
 stxt=re.sub(r'\\(?:resultslibrary|integratedlabel)\{[^}]*\}(?:\{[^}]*\})?', '', m[4]).strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 if not zlist:

  attribution+=' Supplementary argument with comparison in '+src+'COMPARISON.md.'
 credit=attribution+' See '+src+'MAPPING.tsv and COMPARISON.md, the local search in '+src+'search.tsv and '+record+'.'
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

 lab=x['label'];q=next((q for q in inv if q['source_id']==lab and q['source']=='printed statement'),None)
 place=q['place'] if q else 'Chapter 28'
 why=x['comparison']
 st='proved'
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
 audit=who+' '+NOW+' See '+record+' and '+src+'. '+x['statement_at']+' / '+x['proof_at']

 comp='; '.join(x['printed_components'].split())
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],WHO)

 credit=q['credited_to'] if q else 'See '+src+'search.tsv and '+src+'COMPARISON.md. '
 if e in idx:
  statement=idx[e]['text'].strip()
  statement=re.sub(r'^\\begin\{claim\}\{[^}]*\}\{[^}]*\}\{.*?\}\s*(?:\\label\{[^}]*\}\s*)?',r'',statement).split(r'\end{claim}')[0].strip()
  if e=='E:BISITE:F.18':statement=q['statement']
 else:
  r=next(r for r in rows(next((H/'source_b/draft').glob('*/IDEAS.tsv'))) if r['id']==e)
  statement=r['what_the_reader_learns']+' '+r['example_and_what_it_computes']
 assert statement,e
 z.update(statement=statement,place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
for x in rows(F/'CHECK_EVENTS.tsv'):
 e=x['original_statement_id']
 events.append(x)
for z in back:
 v=ic[z['eid']]
 note=z['comparison']
 v.update(printed_components='; '.join(dict.fromkeys(v['printed_components'].split('; ')+z['printed_components'].split())),checks=v['checks']+' '+NOW+' '+WHO+' '+note)
 event(v['printed_label'],z['eid'],'used and rechecked in this run',note)
bases={x['eid']:x['previous_record'] for x in rows(F/'EARLIER.tsv')}
for x in rows(F/'HISTORICAL.tsv'):
 e=x['eid']
 event(ic[e]['printed_label'],e,'historical: '+x['inherited_type'],x['source_group']+' row '+x['ordinal_in_pinned_table']+'. '+bases[e],x['who'],x['date'])
for lab,n,ty,test in [
 ('thm:rvd38-order',38,'targeted proof check','test39/EXT38.md and ext38.py. Separate calculation by Adams using the stated source. The prior indication of a skeleton splitting and a basis is recorded there.'),
 ('thm:rvd38-quadratic',43,'independent re-proof','test40/META.md. The signed swap, natural Moore normalization, lift to the nine-cell and the two empty stems. See METACHECK.md and meta.py for the comparison.'),
 ('thm:rvd38-universal',44,'targeted proof check','test40/UNIV.md, METACHECK.md, meta.py. Projection left a mixed term. Its coefficient was checked after reading the mixed Jacobi argument.'),
 ('thm:rvd38-universal',46,'computation or formal certificate','test40/meta.py. Both signs tested, and the separate summands cannot generate the suspension kernel on the sphere.'),
 ('cor:rvd38-loop',49,'targeted proof check','test39/BAR.md. Check of the adjoint and the zero integral Hurewicz value.'),
 ('thm:rvd38-integral',50,'targeted proof check','test39/BAR.md. Integral pairing with the mixed class.'),
 ('thm:rvd38-moore',61,'independent re-proof','test39/SECONDARY.md. Stable secondary operation on the bottom class and double suspension, using earlier low-degree data as specified there.')
]:
 event(lab,'E:REVLOC:D.2.'+str(n),ty,'Root, separate same-model calculation in records/'+test)
integr.sort(key=lambda r:int(r['row']))
assert len(integr)==388,len(integr)
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)

mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==old+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/(tag+'_RECEIPT.json')).exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
save(B/'HIS_PASSAGES.tsv',his);save(B/'READING_FLAGS.tsv',flags);save(B/'INTEGRATION_LINKS.tsv',integr)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places+back)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=True,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))









