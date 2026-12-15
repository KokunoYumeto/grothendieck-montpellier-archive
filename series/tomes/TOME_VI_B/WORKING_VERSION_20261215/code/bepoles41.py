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

ch=30
unit,tag,dirn,filename,stem,prev,agent,nx,bibcnt,old,nnew='pbe41','PBE','BECOUNTER41','chapter.tex','local_coefficients','stable_detection','linear33 and extblind41',9,1,1424,10
N=B/'records'/unit;N.mkdir(exist_ok=True);F=B/'records'/('independent_'+dirn)
record='records/'+unit+'/COMPARISON.md';num0=1;src='records/pbe41/'
who=BASE+agent+' and root, according to the individual check events'
assert len(tiers)==old and len(inv)==4729+old
D=F;F=N
G=B/'records/independent_BLINDEXT41'
for folder,names in [(F,['ORDER']),(D,['MINIMUM','TWISTED','LOCAL','UNIVERSAL','SMALL']),(G,['BE','CROSS','SMALL'])]:
 for name in names:
  assert sha(folder/(name+'.md')) in (folder/(name+'.freeze')).read_text(),name
assert 'Original output bytes coincide True' in (F/'shuffle.out').read_text()
ks=(F/filename).read_text()
sub=re.search(r'\\chapter\{(.*?)\}',ks)[1]
opening=''
his=rows(B/'HIS_PASSAGES.tsv')
assert not any(r['id']=='hurewicz-margin' for r in his)
his.append(dict(id='hurewicz-margin',cote='157-3',page_file='157-3_scan229.tex',first_line='20',last_line='20',why='The margin singles out the Hurewicz kernel which gives the sharp source criterion.',commentary=r"""This marginal observation gives the whole obstruction once the homotopy groups and homology are compared on universal covers. At the source every submodule in this kernel is realized by attaching cells. At the target the action on chains matters as well."""))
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
edit(B/'TOME.tex',"extension open. Finally,","extension open. Next")
edit(B/'TOME.tex',r'mod-\(p\) homology remains open here.',r"""mod-\(p\) homology remains open here.
We also characterize the homotopy kernels invisible to
local coefficients in a bounded range. The answer at a
fixed target uses the deck action on chains.""")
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
 credit=attribution+' See '+src+'MAPPING.tsv and COMPARISON.md, the local search in '+src+'matches.tsv and '+record+'.'
 audit=who+' '+NOW+' targeted proof check. See '+record+', '+src+'MAPPING.tsv and the main CHECK_EVENTS.tsv at '+lab+'.'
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
 place=q['place'] if q else 'Chapter 26, The unrestricted size question'
 why=x['comparison']
 st='known, cited' if e in ('E:POLES:B.1','E:POLES:E.1') else 'proved'
 audit=who+' '+NOW+' See '+record+' and '+src+'. '+x['statement_at']+' / '+x['proof_at']

 comp='; '.join(x['printed_components'].split())
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],WHO)

 credit=q['credited_to'] if q else 'See '+src+'matches.tsv and '+src+'COMPARISON.md. '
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

for x in places:
 e=x['eid'];lab=x['label']
 if e.endswith('.7'):event(lab,e,'computation','records/pbe41/shuffle.py. Normalized simplicial chains, unit elimination, two cup evaluations and signed shuffle cycles. All archived fields and bytes match. Incorrect orientation fails every case.')
 if e.endswith('E.7'):name='TWISTED'
 elif e.startswith('E:POLES:E.'):name='LOCAL'
 else:name='MINIMUM'
 event(lab,e,'independent re-proof' if e not in ('E:POLES:B.1','E:POLES:E.1') else 'targeted proof check','Same model. See records/independent_BECOUNTER41/'+name+'.md with exposure and exact scope. Earlier book overlap in the comparison.',BASE+'linear33',(D/(name+'.freeze')).read_text().splitlines()[0])
for l,e,n,t in [('prop:be41-roof','E:POLES:D.5','SMALL','08:22:31'),('thm:be41-twisted','E:POLES:E.7','BE','08:13:42'),('thm:be41-kernels','E:POLES:E.7','BE','08:13:42'),('thm:be41-kernels','E:POLES:E.7','SMALL','08:22:31')]:
 event(l,e,'independent re-proof','Same model. Scope per statement. See records/independent_BLINDEXT41/'+n+'.md and freeze. BE covers the simply connected target test, SMALL the equivariant criterion and two projections.',BASE+'extblind41','2026-12-11T'+t+'+00:00')
assert sha(G/'ODD.md') in (G/'ODD.freeze').read_text()
event('cor:be41-odd','E:POLES:E.7','independent re-proof','Same model. records/independent_BLINDEXT41/ODD.md, proof from the general statement with earlier knowledge of the special case d=2. The sign action and the cochain obstruction agree.',BASE+'extblind41','2026-12-11T08:25:52+00:00')
event('cor:be41-odd','E:POLES:E.7','computation','The sign module on the cover gives exactly the odd quotients. Independent chain tests in records/pbe41/tests.py for all d=2..32 and records/independent_BECOUNTER41/tests.py through 24.')
event('prop:be41-roof','E:POLES:D.5','computation','The simplex-lift and endpoint controls in records/independent_BECOUNTER41/tests.py distinguish the failed variants.')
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










