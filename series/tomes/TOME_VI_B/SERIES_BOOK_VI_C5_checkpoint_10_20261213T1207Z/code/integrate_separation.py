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



V=B/'records/separation';D=B/'chapters/separation.tex';assert not D.exists()
body=(V/'assembly.tex').read_text()
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==5021 and len(tiers)==323
idx={x['source_id']:x for x in inv if x['source']=='index'}
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==4,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))

human={
 'G':('Grothendieck','GrothendieckPaths','157-2, VII ms.125–127. See COMPARISON.md for the transcription controls.'),
 'U':('Künzer, Malgoire and Maltsiniotis','GrothendieckDerivateursVIIEdition','Chapter VII, editors’ correction p.42, also pp.78–80.'),
 'B':('Chachólski and Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9 pp.59–63.'),
 'W':('Weibel','WeibelKBook','Proposition IV.3.6.1(i), diagonal comparison.'),
 'Q':('Quillen','Quillen1973','§1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.'),
 'S':('Shoikhet','Shoikhet2016v4','Theorem 1.8 p.8 and §3.2.1, Proposition 3.3 pp.25–26.'),
 'H':('Hatcher','Hatcher2002','Theorems 4.5 p.346, 4.41 p.376; Propositions A.1 p.520, A.14–15 pp.530–531.'),
 'K':('Hovey','Hovey1999','Lemma 3.1.8 p.77 and Theorems 3.6.5, 3.6.7 pp.98–99.')}



spec=[
 ('r','GH','For the four-object crown the half-interval inclusion is a weak equivalence without a right inverse modulo natural transformations.'),
 ('r','G','One-sign padding is invertible even modulo natural transformations. Its gluing is ordinary composition with the corresponding variance.'),
 ('r','G','One-sign paths on the marked crown lose all nonzero windings.'),
 ('o','G','Finite calculations check vertex and letter substitutions, run contractions, both padding squares and the separated-pair certificate.')]
original={'E:PATHS:C.P5':162,'E:INDLOCAL:C.5':163,'E:INDLOCAL:C.6':164,'E:INDLOCAL:C.10':165}
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,162)};notes=[];leads=[];status=[];admitted={}
rec='records/separation/COMPARISON.md'
for n,m in enumerate(ms,162):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-162];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/separation/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))

 for eid in ids:
  src=idx[eid];assert not src['status'],eid
  locs=[label];reason=scope;z=dict(data,source_title=src['source_title'])

  if eid=='E:PATHS:C.P5':
   z['status']='refuted';reason='Refutation of promotion to invertibility modulo natural transformations. The printed counterexample and the positive weak-equivalence clause are proved by independent methods.'
  if eid=='E:INDLOCAL:C.6':
   z['status']='refuted';reason='Refutation concerns computation of the all-type object, not existence of padding or gluing. Correct comparison in Proposition 4.163.'
   locs.append('prop:single-sign-uniform')
  if eid=='E:INDLOCAL:C.10': reason+=' The inherited 16 counts index pairs. There are 32 individual commuting squares, two per index pair.'
  z.update(reason=reason,printed_components='; '.join(locs))
  z['checks']+=' '+reason
  if eid in old:z['checks']+=' Inherited checks: '+json.dumps(old[eid].get('checks'),ensure_ascii=False)
  src.update(z);admitted[eid]=dict(row=src['row_id'],label=label,status=z['status'])
  event(label,eid,'targeted proof check',reason)
 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 credit+=BASE+'Independent same-model checks where recorded separately in CHECK_EVENTS.tsv. '
 credit+='Earlier index entries: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')










folder=B/'records/independent_separation'
event(labels[162],'E:PATHS:C.P5','independent re-proof','Frozen winding grid in records/independent_separation/separation.tex. Separate same-model check before reading supplied proof.',BASE+'separation',(folder/'frozen-utc.txt').read_text().splitlines()[0])
event(labels[163],'E:INDLOCAL:C.5','targeted proof check','Uniform two-transformation proof after comparison, not an independent proof of this stronger quotient. See comparison.tex.',BASE+'separation')
for e,n in original.items():
 event(labels[n],e,'computation or formal certificate','Finite controls only. records/independent_separation/controls.py and post_freeze_checks.py with logs; code/crown_lifts.py for the based paths.',BASE+'separation and root')
 if n==162 or n==164:event(labels[n],e,'refuted',idx[e]['reason'])
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),D:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'






edit(t,r'\input{chapters/cofinal}',r'''\input{chapters/cofinal}
\input{chapters/separation}''')
marker=r'\noindent\textit{Strict diagrams.}'
edit(t,marker,r'\noindent\textit{One-sided and one-sign comparisons.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)

assert len(admitted)==4
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## One-sided and one-sign comparisons — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(V/'SEPARATION_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(D)))
print(NOW,len(inv),len(tiers))




