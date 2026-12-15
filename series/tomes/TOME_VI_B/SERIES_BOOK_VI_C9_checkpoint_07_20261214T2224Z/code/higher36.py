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

unit='higher36';N=B/'records/higher36';N.mkdir(exist_ok=True);F=B/'records/independent_biC35'
tag='HIGHER';record='records/higher36/COMPARISON.md';num0=51;nx=10
who=BASE+'biloc33 and root, according to the individual check events'
assert len(tiers)==1145 and len(inv)==5874
for a in rows(F/'BLIND_RECEIPTS.tsv'):
 p=F if a['directory']=='.' else B/'records/cube34'
 assert sha(p/a['filename'])==a['sha256'],a
assert not rows(F/'READING_FLAGS.tsv')
ks=(F/'higher.tex').read_text()
mk0=r'\resultslibrary{618.2}{c/0618/index.html\#e-bisite-c-10}';assert mk0 in ks
ks=ks.replace(mk0,mk0+'\n'+r'\integratedlabel{E:BISITE:C.10}')
q=r'\subsection{The projection of a Street cone}'
assert ks.count(q)==1
ks=ks.replace(q,r"""We can see the obstruction on a tetrahedron. Orient a triangle
from its long edge to the composite of its short edges. On
\(x,x,x,y\) use the three edges \(03,13,23\) with values
\(g,f,g\). All arrows between the copies of \(x\) are identities.
Take identities on \(012,023\) and the given cell on \(123\).
The missing face \(013\) would require a cell \(g\Rightarrow f\).
There is also an obstruction on the other inner horn. On
\(x,y,y,y\) take \(01,02,03\) equal to \(g,f,g\), respectively.
Use the given cell on \(012\) and identities on \(013,123\).
The missing face \(023\) would again require \(g\Rightarrow f\).
With the other convention for triangles exchange \(f\) and \(g\)
on the edges in both constructions. Adjoining only identity
higher cells leaves the obstruction in every higher dimension.

"""+q)
q=r'\begin{lemma}[A resolution for the two directions]'
assert ks.count(q)==1
ks=ks.replace(q,r"""It is useful to distinguish the comparison we need from
straightening for lax transformations. Abellán, Gagna and Haugseng
treat four variances for fibrations of \((\infty,2)\)-categories
in \cite[Definition~3.5.1, p.~54, and Theorem~3.5.4,
p.~55]{AGH2025Straightening}. In their \((0,1)\) case the
maps preserve cartesian \(2\)-morphisms. Their marked variant
also imposes preservation of cocartesian arrows over the
marking \cite[Definition~3.5.6 and Proposition~3.5.7,
p.~56]{AGH2025Straightening}. Those equivalences are natural
under pullback in the base. Here we start with all strict
arrows over a fixed strict base and localize by the two
comma tests. We need to construct an inverse on that slice.

"""+q)
ks=ks.replace('the one proposed in','the one proposed in the AI preprint')
p=B/'chapters/slices.tex'
updates[p]=p.read_text().rstrip()+'\n\n'+ks
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/independent_biC35/'
bib=''
for folder in (F,):
 b=(F/'addition.bib').read_text()+r"""
@article{AGH2025Straightening,
 author={Abellán, Fernando and Gagna, Andrea and Haugseng, Rune},
 title={Straightening for lax transformations and adjunctions of {$(\infty,2)$}-categories},
 journal={Selecta Mathematica. New Series},
 volume={31},pages={85},year={2025},
 doi={10.1007/s00029-025-01084-z},keywords={verified}}
"""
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
assert len(newkeys)==5 and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x

lp={}
links=rows(F/'PRIMARY_LOCATORS.tsv')+[dict(key='AGH2025Straightening',locators='Definition 3.5.1 p. 54, Theorem 3.5.4 p. 55, Definition 3.5.6 and Proposition 3.5.7 p. 56',opened_source='Published PDF https://link.springer.com/content/pdf/10.1007/s00029-025-01084-z.pdf 81 pp. Opened 11 December 2026 UTC by root.',application='Comparison only. Four variances of straightening with the specified morphisms, including the marked variant.')]
for r in links:
 h=lp.setdefault(r['key'],dict(locator=''))
 h['locator']+=(' / ' if h['locator'] else '')+r['locators']
for k in set(t for args in scope.values() for t in args[-1].split()):assert k in lp,k
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Street nerves, strict lifts and Kan extension, Chapter 12. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',links)
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]

places=rows(F/'MAPPING.tsv')
for v in places:
 e=v['eid']
 assert (e in lib)==(e=='E:BISITE:C.10') and [i for i,y in si.items() if y.get('eid')==e]==([287] if e in lib else [])
 assert v['statement_at']==idx[e]['statement_at'] and v['proof_at']==idx[e]['proof_at'],e
 assert all(k in labno or k in {x['source_id'] for x in inv if x['source']=='printed statement'} for k in v['printed_components'].split()),e
assert len({v['eid'] for v in places})==len(places)==nx,len(places)
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter 12, 12.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 if 'ThomasonOpenAIBis35' in ss:ss.remove('ThomasonOpenAIBis35')
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part) if k!='ThomasonOpenAIBis35')+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split() if k!='ThomasonOpenAIBis35')
 what=m[1].capitalize()+' 12.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 if lab=='prop:bis35-model':attribution+=' The OpenAI preprint is AI material, consulted to state the hypothesis only. Its unverified general claim is not a dependency.'
 if not zlist:

  attribution+=' Supplementary argument with comparison in '+src+'COMPARISON.md.'
 credit=attribution+' See '+src+'MAPPING.tsv and COMPARISON.md, the local search in '+src+'credit.tsv, web.tsv and '+record+'.'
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
 if e=='E:BISITE:C.10':why+=' Integration 287 records the walking cell obstruction. Both inner horns and the independent right mapping space proof are given. The positive criterion resolves the remaining comparison problem in that row.'
 key=e.split(':')[-1]
 rank=x['original_status']
 st={'Known':'known, cited','Proved':'proved','Refuted':'false as stated, with the counterexample and the corrected statement','Open':'proved'}[rank]
 audit=who+' '+NOW+' See '+record+' and records/independent_biC35. '+x['statement_at']+' / '+x['proof_at']

 comp='; '.join(x['printed_components'].split())
 if e in lib:
  i={'C.10':287}[key];h=si[i];l=lib[e]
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

 credit=next(y['credited_to'] for y in inv if y['source_id']==lab)
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
events.extend(rows(F/'CHECK_EVENTS.tsv'))
event('thm:bis35-lift','E:BISITE:C.10','targeted proof check','Both orientations of the missing inverse and the mapping-space test. The integration record was compared after the first horn proof. The published lax straightening statement was read at pp. 54–56.',WHO)
event('lem:bis35-resolution','E:BISITE:C.10','targeted proof check','Two-stage resolution, with a second gluing argument. See records/cube34/FAT.md and independent_biC35.',WHO,'2026-12-11T04:03:45+00:00')
integr.sort(key=lambda r:int(r['row']))
assert len(integr)==364
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Street nerves, strict lifts and Kan extension'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==1145+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'HIGHER_RECEIPT.json').exists()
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



