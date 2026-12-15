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
unit='dimension32';N=B/'records/dimroot32'
F=B/'records/independent_dimension31';G=B/'records/independent_intrinsic32'
src=str(F.relative_to(B))+'/'
tag='DIMENSION';record='records/dimroot32/COMPARISON.md';num0=41;qty=5;nx=0;nbib=1
who=BASE+'fibrationblind29, intrinsic32, galois29, fibration30 and root'
assert len(tiers)==938 and len(inv)==5667
for folder,k,suffix in [(F,'dimension','tex'),(F,'sharpness','tex'),(F,'STRONG','md'),(G,'STRONG','md'),(G,'OPERATION','md'),(G,'DIMENSION_ALT','tex')]:
 p=folder/((k+'_BEFORE' if k=='STRONG' and folder==F else k)+'.'+suffix)
 assert sha(p) in (folder/(k+'.freeze')).read_text(),p
assert (N/'CHECKS.txt').read_text().count('different scalar Ext')==12
t=(F/'dimension.tex').read_text()
u=(F/'sharpness.tex').read_text().strip()
u=u.replace('The uniform range',r'''\begin{proposition}[Failure one degree beyond the uniform range]
\label{prop:dim32-sharp}
The uniform range''').replace('Fix '+r'\(p\ge1\).',r'''\end{proposition}
\begin{proof}
Fix \(p\ge1\).''')+'\n'+r'\end{proof}'
u=u.replace(r'is sharp for its two pieces of homology data, even if we',r'cannot be extended to \(3p+3\) for \(r=2p\) using only its two pieces of homology data, even if we')
v=(G/'DIMENSION_ALT.tex').read_text()
v=v.replace('Call a nonzero object', 'Call a nonzero object')
m=r'\subsection{A second comparison of tensor presentations}'
k=r'\subsection{A second proof through dimension five}'
assert m in t and k in t
ks=t.replace(m,u+'\n\n'+m).replace(k,v+'\n\n'+k)
updates[B/'chapters/dimension.tex']=ks
p=B/'chapters/F_ORDINARY.tex'
m=r'\section*{Open question on the ordinary linear fibre}'
edit(p,m,r'''\input{chapters/dimension}

'''+m)
edit(p,'settle the cases stated there. The example',r'''settle the cases stated there. Corollary~\ref{cor:dim32-space}
also settles the question when the positive cohomology lies in
\([p+1,3p+2]\) for some \(p\ge1\).
Proposition~\ref{prop:dim32-sharp} separates the weaker data of
truncated homology from the ordinary pair. The example''')
edit(p,'graded multiplication. A comparison of the higher operations on',r'''graded multiplication. Theorem~\ref{thm:dim32-operation} recovers
one further operation with a common choice of primitives.
A comparison of all the higher operations on''')
m=r'\section{Varying shapes and varying truncation levels}'
edit(B/'chapters/reconstruction.tex',m,(B/'records/independent_galf30/intrinsic_cover.tex').read_text().strip()+'\n\n'+m)
edit(B/'chapters/tower.tex','graded loop algebra in the simply connected field case. The\ngeneral question about its higher operations is open.',r'''graded loop algebra in the simply connected field case. In a
range of dimensions they also determine the associative derived
algebra. The range comes from the degree of the shortest possible
product with a generator killing a relation. The general question
remains open.''')
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==qty,[m[3] for m in ps]
labs={j+num0:m[3] for j,m in enumerate(ps)}
scope={
'minimal':['r','The last-letter calculation identifies the numbers of generators in a minimal tensor presentation from scalar Ext.','BKSDim32'],
'range':['o','For connected associative algebras with positive homology from degree p and relations from degree r, a bound of r plus p plus two on scalar Ext gives recovery from the stated finite homology data.','BKSDim32'],
'space':['o','Over a field the ordinary pair recovers associative loop chains for simply connected finite complexes with positive cohomology in degrees p plus one through three p plus two, in particular through degree five.','HatcherSerreSS'],
'sharp':['o','One extra degree of scalar Ext defeats the two truncated homology tests, even if both cutoffs are raised by one. The ordinary pairs in the examples are distinguishable.','BKSDim32'],
'operation':['o','The ordinary pair over a field determines the graded scalar Ext algebra and, when degree two is finite dimensional, a triple operation modulo a single simultaneous change of primitives.','BKSDim32']}
assert {l.split('-',1)[1] for l in labs.values()}==set(scope),labs
labno={v:i for i,v in labs.items()}
pm=rows(B/'HIS_PASSAGES.tsv')
bib=(F/'addition.bib').read_text().rstrip()
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==nbib and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},\s*(?:title|\n)',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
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
  extra_locs={'RiehlVerityTower31':'Proposition 3.3.4 and Corollary 3.3.5 pp. 24–25, Theorem 4.3.8 pp. 39–41, Lemma 4.4.2 and Theorem 4.4.18 p. 49','DiVittorioTower31':'Definition 3.2.12 pp. 36–37 and Definitions 3.2.19–20 p. 41, Conjecture 3.2.23 p. 42'}
  lp[k]=dict(locator=extra_locs[k] if k in extra_locs else lr[k]['scope'][:330])
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Linear range, Chapter 9. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',[dict(key=k,locators=h['locator']) for k,h in lp.items()])
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]
places=[]
e='E:GALOIS:F.8'
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];key="types-failure" if lab=="ce:coeff29-types" else lab.split('-',1)[1];role,a,extra=scope[key];head=m[2];place='Chapter 9, 9.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 9.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 credit=attribution+' See '+src+'searches.tsv, AFTER.md and '+record+'.'
 audit=who+' '+NOW+' targeted proof check. See '+record+', '+src+'AFTER.md and CHECK_EVENTS.tsv at '+lab+'.'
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
row=ic[e];assert row['status'].startswith('open')
row['reason']+=' The ordinary linear question is also proved over any field in the range of Corollary 9.43. The two truncated homology tests alone fail beyond the indicated bound. The higher operation of Theorem 9.45 is available independently of that dimension bound.'
row['checks']+=' '+record
row['printed_components']+='; '+'; '.join(labs.values())
for j,l in labs.items():
 if j!=44:
  q='OPERATION' if j==45 else 'STRONG'
  event(l,e,'independent re-proof','Same-model independent proof of the '+('joint change of primitives by compatible cone maps.' if j==45 else 'minimal generator and range calculation, including the first possible relation overlap.')+' See records/independent_intrinsic32/'+q+'.md.',BASE+'intrinsic32',(G/(q+'.freeze')).read_text().splitlines()[0])
 if j in (42,43):
  for n,author,loc in [('dimblind31','fibration30','BEFORE.md'),('galf30','galois29','F8_LOW_BEFORE.md')]:
   event(l,e,'independent re-proof','Dimension five special case. Separate tensor argument, records/independent_'+n+'/'+loc+'.',BASE+author)
 event(l,e,'computation or formal certificate','Finite diagnostics only. Replayed the four-field calculations. Independent Smith forms verify the relevant primitive integral inclusions. See records/dimroot32/CHECKS.txt.')
event('thm:galf31-topos','E:GALOIS:F.4','targeted proof check','Second proof via connected covers and splitting of sections of constant groupoid stacks, records/independent_galf30/intrinsic_cover.tex. The distinct torsor check is recorded separately.')
p=B/'code/build_statement_status.py';marker='\n"""\n\ndef read(path)'
edit(p,marker,'\n'+'\n'.join(status)+marker)
sub='Linear recovery and its dimension bounds'
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
print(len(inv),len(tiers),len(events),len(labs),len(places),labs)
assert len(tiers)==943 and len(inv)==4729+len(tiers) and not admitted
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
assert not (N/'DIMENSION_RECEIPT.json').exists()
if '--admit' not in sys.argv:quit()
assert (N/'COMPARISON.md').exists()
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv'],[inv,prov,tiers,events,lit]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)

js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))

