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

unit='bisite34';N=B/'records/bisite34';F=B/'records/independent_biA33'
tag='BISITE';record='records/bisite34/COMPARISON.md';num0=1;nx=44
who=BASE+'biloc33, linear33, rectify33 and root, according to the individual check events'
assert len(tiers)==1016 and len(inv)==5745
for a in rows(F/'BLIND_RECEIPTS.tsv'):
 p=F if a['directory']=='.' else B/'records/cube34'
 assert sha(p/a['filename'])==a['sha256'],a
newflags=rows(F/'READING_FLAGS.tsv')
assert len(newflags)==4 and all(not any((x['page_file'],x['line'])==(y['page_file'],y['line']) for y in flags) for x in newflags)
flags.extend(newflags)
flags.append(dict(cote='157-4',page_file='157-4_scan064.tex',line='10',transcription_has='Object components in C(I), TC(I)',likely_reading='Object components in C, TC',why='The component is an arrow in the coefficient category. Source definition 1(a), manuscript page 57. Retain the text and correct only the interpretation.',how_sure='likely'))
ks=r'''\chapter{Universal tests over a base}
\label{chap:bisite34}

'''+(F/'slices.tex').read_text()
pieces=[(r'\subsection{Variance of the lifting pairs}','pushout'),('The projection '+r'\(d_i\)'+' is a discrete fibration.','thin'),('For a discrete countable index','full')]
for token,name in pieces:
 assert ks.count(token)==1
 ks=ks.replace(token,(N/(name+'.tex')).read_text()+'\n'+token,1)
ks=ks.replace(r'''The coproduct condition is automatic for actual inclusions
\(d_i\). All existence conditions hold for finite posets.''',r'''If all \(d_i\) are actual inclusions, the ordinary adjoint
alone ensures both existence conditions. All existence
conditions hold for finite posets.''')
ks=ks.replace(r'\begin{theorem}[Admissibility and the pointwise formula]',r'''In XIII, Definition~1(a) on p.~57, the membership test on an
individual component must use \(C,TC\). The diagram classes
printed there contain natural transformations. Moreover,
closedness and exactness on the point already imply the extra
equality in Definition~1(b), by Proposition~\ref{prop:biloc33-exact}.
The limit required in the finite case on p.~59 is an inverse
limit, as in scan~066. A direct limit in that parenthesis
would have the wrong variance.

\begin{theorem}[Admissibility and the pointwise formula]''')
ks=ks.replace('This gives the asserted limits for all diagrams.',r'''This gives the asserted limits for all diagrams. In particular
it proves the ordinary existence needed for the converse
in the margin of p.~59 when \(I\) is ordered. The uniform
hypothesis gives admissibility both for \(u\) and for each
of the comma shapes in the domain.''')
updates[B/'chapters/slices.tex']=ks
t=B/'TOME.tex'
edit(t,r'\input{chapters/linear}',r'''\input{chapters/linear}
\input{chapters/slices}''')
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/independent_biA33/'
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
scope['thm:biloc33-uniform'][1]='An ordinary right adjoint to restriction is pointwise if every comma projection is an inclusion and the target has an initial object. Uniform diagram structures then give the derived formula.'
assert set(scope)==set(labno),(set(labno)-set(scope),set(scope)-set(labno))
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==2 and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x

lp={r['key'].replace('GrothendieckDER_II','GrothendieckDerivateursIIEdition'):dict(locator=r['locators']) for r in rows(F/'PRIMARY_LOCATORS.tsv')}
for c,key in [('XII','GrothendieckDerivateursXII'),('XVI','GrothendieckDerivateursXVI'),('XIII','GrothendieckDerivateursXIII'),('II','GrothendieckDerivateursIIEdition')]:
 g=[v for v in rows(F/'ARCHIVE.tsv') if v['chapter']==c]
 scans=sorted(set(int(q['scan']) for q in g))
 blocks=[]
 for j in scans:
  if blocks and j==blocks[-1][1]+1:blocks[-1][1]=j
  else:blocks.append([j,j])
 lp.setdefault(key,dict(locator=''))
 lp[key]['locator']+=(('. ' if lp[key]['locator'] else '')+'Montpellier '+g[0]['cote']+', chapter '+c+', scans '+', '.join(str(a)+('–'+str(z) if z>a else '') for a,z in blocks)+'.')
for k in set(t for args in scope.values() for t in args[-1].split()):assert k in lp,k
for lab in ['prop:biloc33-transport','prop:biloc33-principal','ce:biloc33-transport']:
 scope[lab][-1]+=' GrothendieckDerivateursIIEdition'
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Universal tests over a base, Chapter 12. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',[dict(key=k,locators=h['locator']) for k,h in lp.items()])
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]

places=rows(F/'MAPPING.tsv')
for v in places:
 if v['eid']=='E:BISITE:A.28':
  v['comparison']='All clauses hold for actual inclusions. A natural section argument proves the missing existence of the comma limits. Treating a general projection as an inclusion is false, even for a fully faithful functor. See thm:biloc33-uniform and ce:biloc33-pointwise, records/cube34/THIN.md and records/independent_biB34/thin.md.'
for v in places:
 e=v['eid']
 assert e not in lib and not any(y.get('eid')==e for y in si.values())
 assert v['statement_at']==idx[e]['statement_at'] and v['proof_at']==idx[e]['proof_at'],e
 assert all(k in labno or k in {x['source_id'] for x in inv if x['source']=='printed statement'} for k in v['printed_components'].split()),e
assert len({v['eid'] for v in places})==len(places)==nx,len(places)
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter 12, 12.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 12.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 if not zlist:

  attribution+=' Supplementary argument with comparison in '+src+'CREDIT.md.'
 credit=attribution+' See '+src+'MAPPING.tsv and CREDIT.md, the local search in '+src+'credit.tsv, web.tsv and '+record+'.'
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
 st={'Known':'known, cited','Proved':'proved','Refuted':'false as stated, with the counterexample and the corrected statement','Open':'proved'}[rank]
 audit=who+' '+NOW+' See '+record+' and records/independent_biA33. '+x['statement_at']+' / '+x['proof_at']

 comp='; '.join(x['printed_components'].split())
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],WHO)

 if e=='E:BISITE:A.28':
  event(lab,e,'targeted proof check','Supplementary proof for actual inclusions. See records/cube34/THIN.md.',WHO,'2026-12-11T02:51:54+00:00')
  event(lab,e,'independent re-proof','Statement-only proof of the new actual-inclusion assertion after previous work on the adjacent question. See records/independent_biB34/thin.md.',BASE+'biloc33','2026-12-11T02:52:31+00:00')
 if e=='E:BISITE:A.33':
  event('prop:biloc33-cube' if key=='A.33' else lab,e,'independent re-proof','Derived the corrected version with the auxiliary hypotheses indicated before reading the supplied proof. See records/cube34/BEFORE.md.',WHO,rows(F/'BLIND_RECEIPTS.tsv')[-1]['frozen_utc'])
 credit=next(y['credited_to'] for y in inv if y['source_id']==lab)
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
events.extend(rows(F/'CHECK_EVENTS.tsv'))
integr.sort(key=lambda r:int(r['row']))
assert len(integr)==362
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Universal tests over a base'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==1016+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'BISITE_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
save(B/'READING_FLAGS.tsv',flags)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))

