from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/height'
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
dest=B/'chapters/coherent_tests.tex'
assert not dest.exists()
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==4913 and len(tiers)==215
idx={x['source_id']:x for x in inv if x['source']=='index'}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
def link(eid):
 a=lib[eid];return r'\resultslibrary{'+a['library_number']+'}{'+a['url'].replace('#',r'\#')+'}'



W=H/'second_recovery/height_referee'
def draft(n):return next(R.glob('%02d_*.tex'%n)).read_text().strip()
def piece(n):return (W/(n+'.tex')).read_text().strip()
p=piece('coherent_bounds').replace('prop:height-telescope','prop:height-top')
p=p[:p.index('Use either of')] + r"""For either family let \(D_n(X,Y)\) be the space of coherent
transformations from \(R_n X\) to \(R_n Y\). """+p[p.index('We take the latter'):]
p=p.replace('a compatible point also form a limit.',r"""a compatible point also form a limit. For an exhaustion by
finite subcomplexes the comparison before truncation reads
\begin{equation}\label{eq:height-tower}
 \lim_i\operatorname{Map}(X_i,Y)\longrightarrow
 \lim_i\tau_{\le n-1}\operatorname{Map}(X_i,Y).
\end{equation}""")
f=piece('coherent_failures')
arr=piece('array_witness')
body='\n\n'.join([draft(1),draft(2),draft(3),p,f[:f.index(r'\begin{proposition}')].strip(),arr,f[f.index(r'\begin{proposition}'):]])+'\n'
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==8,len(ms)
human={
'F':('Freyd','Freyd1970Homotopy','Reprint, pp. 1, 3–5, 7, 9.'),
'H':('Hatcher','Hatcher2002','Propositions 1B.9 p. 90, A.1 p. 520; Examples 3F.7, 3F.9 and Theorem 3F.8 pp. 314–315, Theorem 4.57 p. 393.'),
'L':('Lurie','Lurie2009HigherTopos','Corollary 5.3.4.15, Remark 5.3.4.16, p. 329; Proposition 5.3.5.11 p. 333; Lemma 5.1.5.2 p. 263 and Corollary 5.1.5.8 p. 265.'),
'A':('Arlin; Christensen','ArlinChristensen2019','Theorem 4.3, p. 12.'),
'D':('N. Chen via Dicks, Kropholler, Leary and Thomas; Mukherjee and Sen','DKLTLocal; MukherjeeSenLocal','Corollary 6.10(2), p. 21 with p. 4; cocycle model §5, pp. 14–15 with correction to Proposition 5.9 p. 23.'),
'T':('Lurie; Hirschhorn','Lurie2009HigherTopos; HirschhornTower','Theorem 4.2.4.1 & Proposition 4.2.4.4 pp. 212–213, A.2.8.2 & A.2.8.7 pp. 654, 656–657; Theorem 2.1 pp. 1–2.')}
spec=[
('k','F','No small family of set-valued tests is faithful even on simply connected CW types of dimension at most four.'),
('r','H','The degree-two telescope has a class of infinite order invisible on finite-category nerves. Its finite stages are not jointly epic.'),
('r','LH','Both families are dense for space-valued tests. Only finite CW types among these two families give the indicated Ind-completion.'),
('k','A','Spheres already reflect equivalences with fundamental groupoid values.'),
('o','LH','The missing class can be in the highest retained homotopy group, not only above it.'),
('o','TH','Each successor cardinal of cells costs one further degree in the guaranteed finite CW comparison range.'),
('o','DL','Twisted rational classes give sharp source cardinalities for failure of injectivity and surjectivity in every retained degree on finite CW tests.'),
('o','DHL','At every finite height coherent tests can miss the failure of associativity and of the involution identity.')]
original={};parts={};components={}
def add(e,n,why,*others):
 original[e]=(n,why)
 if others:parts[e]=list(others)
for j,k in enumerate([79,80,81,81,82,83,84,85,86],5):
 reason=spec[k-79][2]
 if j==7:reason+=' Compactness is characterized by retracts, without asserting every retract is finite.'
 if j==8:reason+=' The category with one object and two arrows is the obstruction.'
 if j in [10,12]:reason+=' The negative theorem is proved. The source rubric refers to the positive question.'
 add('E:CATHOT:F.'+str(j),k,reason)
add('E:DER_FINDINGS_1110:s4',84,'V ms. 37–52, VII ms. 121–150, IX ms. 9–13. Density, the countable bound and the retained-degree failures answer the three tests together.',81,82,83,85)
for n,m in reversed(list(enumerate(ms,79))):
 links=[link(e) for e,a in original.items() if a[0]==n and e in lib and lib[e]['library_number'] and link(e) not in body]
 if links:body=body[:m.end()]+'\n'+'\n'.join(links)+body[m.end():]
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==8,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,79)};notes=[];leads=[];status=[];admitted={}
rec='records/height/COMPARISON.md'
for n,m in enumerate(ms,79):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-79];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a[0]==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/height/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 for eid in ids:
  assert not idx[eid]['status']
  _,reason=original[eid];details=dict(data,reason=reason)

  ks=parts.get(eid,components.get(n,[]))
  details['printed_components']='; '.join([label]+[labels[k] for k in ks])
  if ks:details['statement']+='\n'+'\n'.join(ms[k-79][4].strip() for k in ks)
  if eid in old:details['checks']+=' Inherited record: '+json.dumps(old[eid].get("checks"),ensure_ascii=False)
  details['checks']+=' '+reason
  idx[eid].update(details);admitted[eid]=dict(row=idx[eid]['row_id'],label=label,status=details['status'])
  event(label,eid,'targeted proof check',reason+' Printed at '+label+'.')

 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 if n>=83:credit+=BASE+'height_referee derived the height comparison independently. See records/independent_height_review.'
 credit+='Earlier AI material: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')





for n in [83,84,85,86]:
 event(labels[n],'E:CATHOT:F.'+str(n-73),'independent re-proof','Same model, proofs from statements. Tower and arrays recorded separately before inspecting the project solutions. See records/independent_height_review.',BASE+'height_referee')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),dest:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



edit(t,r'\input{chapters/compact_tests}',r'''\input{chapters/compact_tests}
\input{chapters/coherent_tests}''')
marker=r'\noindent\textit{Free classes and bounded tests.}'
edit(t,marker,r'\noindent\textit{Coherent tests.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)

edit(B/'chapters/strict_paths.tex','representative.\n\n'+r'\begin{enumerate}',r"""representative.

For ordinary maps the classifying space comparison asks how
many homotopies the tests retain. In the countable case one
degree of coherence can restore equality. With larger sources
the number of cells controls the range of comparison.

\begin{enumerate}""")
bib=B/'TOME_references.bib'
updates[bib]=bib.read_text().replace('Theorem 2.1, pp. 4--5','Theorem 2.1, pp. 4--5 and Theorem 4.3, p. 12')+r"""
@article{Freyd1970Homotopy,author={Freyd, Peter},title={Homotopy is not concrete},year={2004},journal={Reprints in Theory and Applications of Categories},volume={6},pages={1--10},url={https://tac.mta.ca/tac/reprints/articles/6/tr6.pdf},note={Reprinted from 1970},keywords={verified}}
"""+(W/'height.bib').read_text()
assert len(admitted)==10
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Coherent tests — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(R/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(R/'HEIGHT_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(dest)))
print(NOW,len(inv),len(tiers))



