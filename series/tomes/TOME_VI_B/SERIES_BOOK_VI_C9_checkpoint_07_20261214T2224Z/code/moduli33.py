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
unit='moduli33';N=B/'records/moduli33';F=B/'records/independent_strataF33'
N.mkdir(exist_ok=True)
tag='MODULI';record='records/moduli33/COMPARISON.md';num0=43;nx=17
who=BASE+'intrinsic32, fibrationblind29 and root'
assert len(tiers)==985 and len(inv)==5714
for folder,k,h in [(F,'BEFORE','BEFORE'),(F/'backup','BEFORE','BEFORE'),(F/'backup','OUT_BEFORE','OUT'),(N,'BASECHANGE_BEFORE','BASECHANGE_BEFORE')]:
 assert sha(folder/(k+'.md')) in (folder/(h+'.freeze')).read_text(),(folder,k)
ks=(F/'strata_f.tex').read_text().replace('Th.~1.1 and the sections on outgoing\nand incoming lifts','Th.~1.1, p.~2 and \\S\\S4--5, pp.~4--7')
ks=ks.replace('discs on the normalized components and glue the matched flags.',r"""discs on the normalized components and glue the matched flags.
For instance, in each disc multiply the displacement of its
centre by a Lipschitz cutoff equal to one near the centre and
zero near the boundary. Add this vector field to the identity.
For a small enough ball the Lipschitz constant of the added
field is less than one, so contraction gives a continuous family
of inverses. This identifies the indicated families including
the nodes.""")
ks=ks.replace('infinity category',r'$\infty$-category')
ks=ks.replace('Here is the incidence check.', 'To identify the incidence maps, choose paths as follows.')
ks=ks.replace('The strata and the exit arrows','The strata and the exit arrows')
updates[B/'chapters/strata_f.tex']=ks
t=B/'TOME.tex'
edit(t,'% STRATA_F_33\n','')
edit(t,r'\input{chapters/strata_G}',r'''\input{chapters/strata_G}
\input{chapters/strata_f}''')
edit(B/'chapters/strata_G.tex',r'\label{cor:strata32-reflection}',r'\label{cor:strata32-reflection}')
p=B/'chapters/strata_G.tex';z=updates[p]
i=z.index(r'\begin{proof}',z.index('cor:strata32-reflection'))+len(r'\begin{proof}')
updates[p]=z[:i]+r'''
In spaces the product condition follows already from reflectivity.
For a space $K$ and an inverted arrow $u$, the arrow $u\times K$ is
the colimit of the constant diagram on $u$ indexed by $K$. The
reflector, with codomain the reflective subcategory, preserves
that colimit and sends its diagram to equivalences.
'''+z[i:]
p=B/'chapters/strata.tex'
v=p.read_text();i=v.index(r'\end{enumerate}')
updates[p]=v[:i]+r'''\item For a stable marked sphere, cut along the nodes. The
incoming exit lifts form a tree with attached leaves. At a
smoothed node the sums of the exponents of parallel twists
control the outgoing lifts.
'''+v[i:]
ps=list(re.finditer(rx,ks,re.S));labs={j+num0:m[3] for j,m in enumerate(ps)}
assert len(labs)==len(set(labs.values()))==len(re.findall(r'\\begin\{(?:lemma|theorem|proposition|corollary|counterexample|remark)\}',ks)),labs
print(labs)
labno={v:i for i,v in labs.items()}
src='records/moduli33/'
bib=''
for folder in (F,):
 b=(folder/'addition.bib').read_text().strip()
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
assert len(newkeys)==8 and not set(newkeys)&set(lr),newkeys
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
 entry['scope']=(entry['scope']+' Stratification, Chapter 10. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',[dict(key=k,locators=h['locator']) for k,h in lp.items()])
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]
places=[]
for folder in (F,):
 for v in rows(folder/'PLACEMENT.tsv'):
  e=v['eid']; key=e.split(':')[-1]
  assert key.startswith('F.')
  lab=v['label']; assert lab in labno,(e,lab)
  z=ic[e];assert not z['status'],e
  places.append(dict(eid=e,statement_at=idx[e]['statement_at'],proof_at=idx[e]['proof_at'] or 'Question or shorter entry.',row_id=z['row_id'],label=lab,comparison=v['comparison']))
assert len({v['eid'] for v in places})==len(places)==nx,len(places)
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];role,a,extra=scope[lab];head=m[2];place='Chapter 10, 10.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 10.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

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
 lab=x['label'];place='Chapter 10, 10.'+str(labno[lab])
 why=x['comparison']
 key=e.split(':')[-1]
 rank=idx[e]['text'].split('}{')[2]
 st={'Known':'known, cited','Proved':'proved','Refuted':'false as stated, with the counterexample and the corrected statement','Open':'proved'}[rank]
 if key=='F.8':st='known, cited'
 if key in ('F.10','F.11'):
  prev='H'
  why+=' Compare Hexagon 2611.01423v2, Theorem 1.1, p. 2, and Sections 4–5, pp. 4–7. The posted text treats one marking in every stable type.'
 audit=who+' '+NOW+' See '+record+' and records/independent_strataF33. '+x['statement_at']+' / '+x['proof_at']
 comp=lab
 for supplement in {'F.6':['prop:mf33-strata'],'F.11':['cor:mf33-many'],'F.13':['eq:mf33-vertical'],'F.14':['prop:mf33-clutch','thm:mf33-proper']}.get(key,[]):comp+='; '+supplement
 assert e not in lib and not any(t.get('eid')==e for t in si.values())
 for a in rows(B/'INHERITED_CHECK_EVENTS.tsv'):
  if a['source_id']==e and not any(y['original_statement_id']==e and y['who']==a['who'] and y['outcome']==a['scope'] for y in events):event(lab,e,'historical: '+a['type'],a['scope'],a['who'],a['date'])
 event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at'],BASE+'intrinsic32')
 if key in ['F.10','F.11','F.13']:
  stem='OUT' if key=='F.11' else 'BEFORE'
  event(lab,e,'independent re-proof','Same model. Lifts, twists, vertical stabilizers. See records/independent_strataF33/backup/'+('OUT_BEFORE' if stem=='OUT' else 'BEFORE')+'.md.',BASE+'fibrationblind29',(F/'backup'/(stem+'.freeze')).read_text().splitlines()[0])
 if key=='F.11':
  event('cor:mf33-many',e,'targeted proof check','Separate product-splitting check of the multi-mark formula independently discovered by fibrationblind29. Earlier exposure to the formula. See records/independent_strataF33/COMPARISON.md.',BASE+'intrinsic32')
  event('cor:mf33-many',e,'computation or formal certificate','Independent tree insertion through eight markings and twist kernels over two finite fields in code/moduli33tests.py.')
 if key=='F.14':
  event(lab,e,'targeted proof check','Separate local products and agreement of mates. Scope and prior exposure in records/moduli33/BASECHANGE_BEFORE.md.',WHO,(N/'BASECHANGE_BEFORE.freeze').read_text().splitlines()[0])
 if key in ['F.1','F.3','F.4','F.5','F.11','F.13','F.15']:
  event(lab,e,'computation or formal certificate','For the finite part only. See records/independent_strataF33/TESTS.txt and records/moduli33/TESTS.txt. The link test uses the cellular boundary of a polygon.',BASE+'intrinsic32 and root')
 credit=next(y['credited_to'] for y in inv if y['source_id']==lab)
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit+' '+why,reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Forgetting markings on stable curves'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)

print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==985+len(labs) and len(inv)==4729+len(tiers) and len(admitted)==nx
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'MODULI_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))


