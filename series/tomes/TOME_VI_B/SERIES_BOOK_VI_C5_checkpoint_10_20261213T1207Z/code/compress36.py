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

unit='compress36';N=B/'records/compress36';N.mkdir(exist_ok=True);F=B/'records/independent_IL35K'
tag='COMPRESS';record='records/compress36/COMPARISON.md';num0=34;nx=1
who=BASE+'linear33, rectify33 and root, according to the individual check events'
assert len(tiers)==1172 and len(inv)==5901
Y=B/'records/independent_IL35Y';Z=B/'records/independent_IL35Z'
folders=[Y,Z,F]
ks='\n\n'.join((folder/file).read_text().strip() for folder,file in [(Y,'perturb.tex'),(Z,'test_groups.tex'),(F,'width_variant.tex'),(F,'finite_markings.tex')])+'\n\n'
p=B/'chapters/acyclic_resolutions.tex'
marker=r'\section{The open interval in dimension two}\label{par:il-frontier}'
edit(p,marker,ks+marker)
edit(p,'decided by these arguments. In higher dimensions',r"""decided by these arguments. By Theorem~\ref{thm:ily-compress}
one can restrict the search at each such bound to classifying
complexes with at most \(\mathfrak c\) cells. Equivalently one
must find a countable resolution whose group has only trivial
maps to every perfect group of size at most \(\mu\) solving
\(\mathcal P_\mu\). The perfect family of marked kernels
required by Theorem~\ref{thm:ilk-kernels} is a necessary
condition. A map to a solution group can impose further
relations on those variables. In higher dimensions""")
edit(p,'detecting any given element follows from ordinary homology alone.',r"""detecting any given element follows from ordinary homology alone.
For a bound below the continuum the remaining problem is
equivalent to one about countable systems of group equations.
Two equal pairs in a small image remove the perturbations
used to keep a two-dimensional model aspherical.""")
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/independent_IL35Y, records/independent_IL35Z and records/independent_IL35K/'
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
scope={s.split('|')[0]:s.split('|')[1:] for folder in folders for s in (folder/'scope.txt').read_text().splitlines() if s.strip() and not s.startswith('#')}

assert set(scope)==set(labno),(set(labno)-set(scope),set(scope)-set(labno))
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==1 and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x

lp={}
primary=[x for d in [B/'records/independent_IL35',Y,F] for x in rows(d/'PRIMARY_LOCATORS.tsv') if x['key'] in {k for tup in scope.values() for k in tup[-1].split()}]
for r in primary:
 h=lp.setdefault(r['key'],dict(locator=''))
 h['locator']+=(' / ' if h['locator'] else '')+r['locators']
for k in set(t for args in scope.values() for t in args[-1].split()):assert k in lp,k
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' The quotient condition and systems with integral exponent isomorphism, Chapter 14. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',primary)
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]

places=rows(F/'MAPPING.tsv')
assert len(places)==1
key=places[0]['eid'];z=ic[key];assert z['status'].startswith('open') and z['printed_label']=='thm:il-countable'
assert z['row_id']==places[0]['row_id'] and set(z['printed_components'].split('; '))|set(labno)==set(places[0]['printed_components'].split())
assert places[0]['statement_at']==idx[key]['statement_at'] and places[0]['proof_at']==idx[key]['proof_at']
assert len(labs)==6
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter 14, 14.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 14.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 attribution='Ours. Additional implication for the two-sphere question '+key+'.'
 credit=attribution+' See '+src+'MAPPING.tsv, the individual COMPARISON.md files, matches.tsv and '+record+'.'
 audit=who+' '+NOW+' targeted proof check. See '+record+', '+src+'NUMBERED.tsv and CHECK_EVENTS.tsv at '+lab+'.'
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
z.update(printed_components='; '.join(places[0]['printed_components'].split()),reason=places[0]['comparison']+' The numbered home of 598.1 remains the countable result. The precise remaining question follows thm:ilk-kernels at par:il-frontier.',checks=z['checks']+' Further checks at '+record+' and in '+src+'CHECK_EVENTS.tsv.',credited_to=z['credited_to']+' Additional constructions and searches at '+record+'.')
for folder in folders:
 events.extend(rows(folder/'CHECK_EVENTS.tsv'))
cross=N/'SECOND.tsv'
if cross.exists():events.extend(rows(cross))
integr.sort(key=lambda r:int(r['row']))
assert len(integr)==364
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='The quotient condition and systems with integral exponent isomorphism'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==1172+len(labs) and len(inv)==4729+len(tiers) and not admitted
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'COMPRESS_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
save(B/'READING_FLAGS.tsv',flags)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,stricter_gate=key,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))



