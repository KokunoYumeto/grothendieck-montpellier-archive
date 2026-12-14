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
assert len(integr)==363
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

unit='bare35';N=B/'records/bare35';N.mkdir(exist_ok=True);F=B/'records/independent_bare34'; J=B/'records/independent_IL34';K=B/'records/independent_bcheck35'
tag='BARE';record='records/bare35/COMPARISON.md';num0=31;nx=1
who=BASE+'rectify33, root, biloc33 and linear33, according to the individual check events'
assert len(tiers)==1096 and len(inv)==5825
for a in rows(F/'BLIND_RECEIPTS.tsv'):
 p=B/'records/independent_pathD33' if a['directory']=='../pathD33' else B/'records/test33'
 assert sha(p/a['filename'])==a['sha256'],a
for h in ['BEFORE','COMPLETE']:
 assert sha(K/(h+'.md'))==(K/(h+'.freeze')).read_text().split()[1]
ks=(F/'bare.tex').read_text().replace('% TOWER_34',(F/'extension.tex').read_text()+'\n'+(N/'alternative.tex').read_text())
il=(J/'second-initial.tex').read_text()
p=B/'chapters/rectification.tex'
t=p.read_text()
updates[p]=t[:t.index(r'\section{What remains open about the recognition criterion}')]+ks+'\n\n'+t[t.index('The representability question has a separate qualification.'):]
edit(p,'It does not give axioms on a\nfamily considered only up to equivalence without the map from\nordinary diagrams.',r"""Corollary~\ref{cor:rect34-intrinsic}
removes the map from ordinary diagrams.""")
edit(p,r'\begin{proposition}[Adjoining an initial object]',il+'\n\n'+r'\begin{proposition}[Adjoining an initial object]')
edit(p,'diagram theory to an equivalence of localizations. Even a fibrant',r"""diagram theory to an equivalence of localizations. The indexed
categories with their transformations already detect rectification.
Finite calculations lift through marked posets, and free loops
recover the based information missing from a tower of skeleta.
Even a fibrant""")
edit(p,'the control of basepoints needed to recognize mapping spaces.',r"""the control of basepoints needed to recognize mapping spaces.
For intrinsic recognition a single marked extension lifts a whole
equality of words. Over a finite category the abelian kernel in
the skeletal tower allows correction of the conjugator.""")
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/independent_bare34/'
bib=''
for f in [F/'addition.bib',J/'initial.bib']:
 b=f.read_text()
 for part in re.split(r'(?=^@)',b,flags=re.M):
  if not part.strip():continue
  k=re.search(r'@\w+\{([^,]+),',part)[1]
  if '{'+k+'}' not in ks+il:print('non-cited addition',k);continue
  if 'keywords=' not in part and 'keywords =' not in part:part=part.rstrip()[:-1]+',\n keywords={verified}}'
  bib+=part.replace('arXiv:2611.01423v2','Hexagon 2611.01423v2').strip()+'\n'
if not (F/'scope.txt').exists():
 print('awaiting scopes');quit()
scope={s.split('|')[0]:s.split('|')[1:] for folder in (F,) for s in (F/'scope.txt').read_text().splitlines() if s.strip() and not s.startswith('#')}

assert set(scope)==set(labno),(set(labno)-set(scope),set(scope)-set(labno))
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==4 and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x

lp={}
ilp=[dict(key=t['key'],locators=t['opened'],opened_source=t['url']+' SHA256 '+t['sha256'],application=t['use']) for t in rows(J/'initial-locators.tsv')]
locs=rows(F/'PRIMARY_LOCATORS.tsv')+ilp
for r in locs:
 h=lp.setdefault(r['key'],dict(locator=''))
 h['locator']+=(' / ' if h['locator'] else '')+r['locators']
for k in set(t for args in scope.values() for t in args[-1].split()):assert k in lp,k
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Recognition from the indexed categories and a subdivision proof for direct shapes, Chapter 13. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',locs)
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks+il))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]

places=rows(F/'MAPPING.tsv')
for v in places:
 e=v['eid']
 assert e=='E:PATHS:D.22' and lib[e]['library_number']=='617.6'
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
 credit=attribution+' See '+src+'MAPPING.tsv and CREDIT.md, the local search in '+src+'discovery.tsv, web.tsv and '+record+'.'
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
 e=x['eid'];z=ic[e];assert z['row_id']==x['row_id'] and z['status'].startswith('open'),e
 previous=z.copy()

 lab=x['label'];place=next(q['place'] for q in inv if q['source_id']==lab and q['source']=='printed statement')
 why=x['comparison']
 key=e.split(':')[-1]
 rank=x['original_status']
 st='proved under the stated shape and size hypotheses, with the negative cases and the equivalence to Vopěnka’s principle specified separately'
 audit=who+' '+NOW+' See '+record+' and records/independent_bare34. '+x['statement_at']+' / '+x['proof_at']

 comp='; '.join(x['printed_components'].split())
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],WHO)

 credit=z['credited_to'].split('The question for an indexed family')[0]+why+' See '+record+' and '+src+'CREDIT.md.'
 why=z['reason'].replace('The question for an indexed family up to equivalence without presentation remains separate and is retained as open.',why)
 audit=z['checks']+' '+audit
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st,previous_status=previous['status'])
events.extend(rows(F/'CHECK_EVENTS.tsv'))
events.extend(rows(J/'initial-events.tsv'))
for l in ['thm:rect34-bare','thm:rect34-tower']:
 event(l,'E:PATHS:D.22','independent re-proof','Finite assertions from statements and marked presentation as given lemma. Frozen records/independent_bcheck35/BEFORE.md, COMPLETE.md. Same model. Larger regular bounds received a later targeted check.',BASE+'biloc33','2026-12-11T03:41:03+00:00')
event('thm:rect33-least','E:PATHS:D.22','targeted proof check','Read the alternate argument on finite faces including the replacement category and the deleted-face test. Replayed the finite checks.',WHO)
z=next(x for x in prov if '[thm:rect33-least]' in x['statement'])
for r in ilp:
 k=r['key'];z['names']+='; '+lr[k]['authors'];z['sources']+='; '+k;z['locators']+=' / '+k+' '+r['locators']
z['read']+=' Also records/independent_IL34/initial-locators.tsv and '+record
z['new_and_whose']+=' Second proof by subdivision before completion. '+who
for x in inv:
 if x['source']=='printed statement' and x['source_id']=='thm:rect33-least':
  x['checks']+=' Second proof. '+who+' '+NOW+' records/independent_IL34/initial-report.md and '+record
 if x['source']=='printed statement' and x['source_id']=='thm:rect33-bounded':
  x['statement']=next(m[4].strip() for m in re.finditer(rx,updates[B/'chapters/rectification.tex'],re.S) if m[3]==x['source_id'])

integr.sort(key=lambda r:int(r['row']))
assert len(integr)==363
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Recognition from the indexed categories and a subdivision proof for direct shapes'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==1096+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'BARE_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
save(B/'READING_FLAGS.tsv',flags)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'previous.json',previous)
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))



