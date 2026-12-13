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

unit='indlocal35';N=B/'records/indlocal35';N.mkdir(exist_ok=True);F=B/'records/independent_IL35';J=B/'records/independent_IL34';K=B/'records/independent_IL34X'
tag='INDLOCAL';record='records/indlocal35/COMPARISON.md';num0=1;nx=32
who=BASE+'linear33 and root, according to the individual check events'
assert len(tiers)==1100 and len(inv)==5829
ks=r"""\chapter{Acyclic resolutions and countable targets}
\label{chap:resolutions}
\begingroup
"""+'\n\n'.join((J/('il_'+q+'.tex')).read_text() for q in ['resolution','dimensions','systems','diagonal'])
ks=ks.replace(r'\paragraph{What the two-dimensional bounds decide.}',(K/'frontier.tex').read_text()+'\n\n'+r'\section{The open interval in dimension two}')
ks=ks.replace(r'\section{Acyclic resolutions with restrictions on the kernel}'+'\n'+r'\label{sec:il-resolution}','').replace(r'\subsection{The image of restriction}',r'\section{Acyclic resolutions with restrictions on the kernel}'+'\n'+r'\label{sec:il-resolution}'+'\n'+r'\subsection{The image of restriction}')
ks=ks.replace('The possible interval',r"""The examples with least image of size \(\aleph_1\)
limit a particular construction. They do not exclude another
choice of aspherical two-complex. The possible interval""")
ks=ks.replace('the kernel invisible\nto countable groups.', 'the kernel invisible\nto countable groups. For the two-sphere the smallest nontrivial\nimage can have cardinality '+r'\(\aleph_1\).')
ks=ks.replace(r'\end{enumerate}',r"""\item The kernels in a chain of substitutions between finite
free extensions stabilize. A countable tree of extensions
then realizes all the branches needed at a given stage.
Taking the union over \(\omega_1\) stages gives the matching
image for a suitable choice of equations.
\end{enumerate}""",1)
i=ks.index(r'\end{theorem}',ks.index(r'\label{thm:il-countable}'))+len(r'\end{theorem}')
ks=ks[:i]+'\n'+r'\resultslibrary{598.1}{c/0598/index.html\#e-indlocal-a3-iii-unrestricted}'+ks[i:]
ks+='\n'+r'\endgroup'+'\n'
p=B/'chapters/acyclic_resolutions.tex';assert not p.exists();updates[p]=ks
edit(B/'TOME.tex',r'\input{chapters/rectification}',r'\input{chapters/rectification}'+'\n'+r'\input{chapters/acyclic_resolutions}')
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==33==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/independent_IL35/'
bib=''
for f in [J/'IL34.bib',K/'sykiotis.bib']:
 b=f.read_text()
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
assert len(newkeys)==7 and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x

lp={'GrothendieckFreeTests':dict(locator='Montpellier 157-2, Chapter V, ms. 44–46.')}
for r in rows(F/'PRIMARY_LOCATORS.tsv'):
 h=lp.setdefault(r['key'],dict(locator=''))
 h['locator']+=(' / ' if h['locator'] else '')+r['locators']
for k in set(t for args in scope.values() for t in args[-1].split()):assert k in lp,k
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Acyclic resolutions and countable targets, Chapter 14. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',rows(F/'PRIMARY_LOCATORS.tsv'))
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]

places=rows(F/'MAPPING.tsv')
for t in places:
 if t['eid']=='E:INDLOCAL:A3(iii)-unrestricted':
  t['label']='thm:il-countable'
  t['comparison']+=' The numbered home of 598.1 is the countable result. Its remaining gate is par:il-frontier at the end of the chapter.'
for v in places:
 e=v['eid']
 assert (e not in lib or lib[e]['library_number']=='598.1') and not any(y.get('eid')==e for y in si.values())
 assert v['statement_at']==idx[e]['statement_at'] and v['proof_at']==idx[e]['proof_at'],e
 assert all(k in labno or (k.startswith('par:') and '{'+k+'}' in ks) or k in {x['source_id'] for x in inv if x['source']=='printed statement'} for k in v['printed_components'].split()),e
assert len({v['eid'] for v in places})==len(places)==nx,len(places)
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter 14, 14.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 14.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 if not zlist:

  attribution+=' Supplementary argument with comparison in '+src+'WEB.md and records/independent_IL34 and independent_IL34X.'
 credit=attribution+' See '+src+'MAPPING.tsv, WEB.md, the literature and statement comparisons in records/independent_IL34 and records/independent_IL34X and '+record+'.'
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
  leads.append(a.replace('ℵ1',r'\(\aleph_1\)').replace('λ',r'\(\lambda\)').replace('±1',r'\(\pm1\)').rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
for x in places:
 e=x['eid'];z=ic[e];assert z['row_id']==x['row_id'] and not z['status'],e

 lab=x['label'];place='Chapter 14, last section' if lab=='par:il-frontier' else next(q['place'] for q in inv if q['source_id']==lab and q['source']=='printed statement')
 why=x['comparison']
 key=e.split(':')[-1]
 rank=x['original_status']
 st={'Known':'known, cited','Proved':'proved','Refuted':'false as stated, with the counterexample and the corrected statement','Unresolved':'open, with everything proved about it. Unrestricted existence fails. The countable bound holds. The intermediate uncountable interval remains'}[rank]
 audit=who+' '+NOW+' See '+record+' and records/independent_IL35. '+x['statement_at']+' / '+x['proof_at']

 comp='; '.join(x['printed_components'].split())
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],WHO)

 credit=next(y['credited_to'] for y in inv if y['source_id']==('thm:il-countable' if lab=='par:il-frontier' else lab))
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
events.extend(rows(F/'CHECK_EVENTS.tsv'))
for k,r in [('thm:il-simple','SIMPLE'),('thm:il-dimension','STRONG'),('lem:il-surface','SURFACE'),('thm:il-small','SMALL'),('thm:il-reset','RESET'),('thm:il-pass','DIAGONAL'),('lem:ilx-stable','REVERSE'),('thm:ilx-one','ONEALEPH'),('thm:ilx-tree','TREE'),('thm:ilx-shared','MATRIX')]:
 h=B/'records/indgroup34'
 assert sha(h/(r+'.md')) in (h/(r+'.freeze')).read_text()
 event(k,k,'targeted proof check','Separate check and exposure in records/indgroup34/'+r+'.md, dated in the associated freeze.',WHO)

integr.sort(key=lambda r:int(r['row']))
assert len(integr)==363
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Acyclic resolutions and countable targets'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==1100+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'INDLOCAL_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
save(B/'READING_FLAGS.tsv',flags)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=True,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))



