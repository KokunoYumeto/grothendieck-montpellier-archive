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



V=B/'records/cofinal';D=B/'chapters/cofinal.tex';assert not D.exists()
body=(V/'assembly.tex').read_text()
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==5016 and len(tiers)==318
idx={x['source_id']:x for x in inv if x['source']=='index'}
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==5,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))

human={
 'G':('Grothendieck','GrothendieckPaths','157-2, VII ms.26–32, 48–58, 99–102, 109, 112. See COMPARISON.md for the transcription controls.'),
 'U':('Künzer, Malgoire and Maltsiniotis','GrothendieckDerivateursVIIEdition','Chapter VII, editors’ correction p.42, also pp.78–80.'),
 'B':('Chachólski and Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9 pp.59–63.'),
 'W':('Weibel','WeibelKBook','Proposition IV.3.6.1(i), diagonal comparison.'),
 'Q':('Quillen','Quillen1973','§1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.'),
 'S':('Shoikhet','Shoikhet2016v4','Theorem 1.8 p.8 and §3.2.1, Proposition 3.3 pp.25–26.'),
 'H':('Hatcher','Hatcher2002','Theorems 4.5 p.346, 4.41 p.376; Propositions A.1 p.520, A.14–15 pp.530–531.'),
 'K':('Hovey','Hovey1999','Lemma 3.1.8 p.77 and Theorems 3.6.5, 3.6.7 pp.98–99.')}


spec=[
 ('r','G','For every small test category the effects of words of diagrams compute the morphisms between constants, with the exact marking condition.'),
 ('r','G','A sequence works for all diagrams precisely when the run counts are unbounded; a bounded tail reduces to one alternating word.'),
 ('r','GB','The opposite type category fails total asphericity by an integral obstruction, whereas every actual sequence gives a filtered colimit.'),
 ('r','GQ','Contractible comma categories are necessary and sufficient for the comparison uniformly in all fibres.'),
 ('r','GQ','Reachability alone fails for the one-object base. The path comparison holds although the projection to the reachability preorder is neither smooth nor proper.')]
original={'E:INDLOCAL:C.20':157,'E:FINMON:F:C20-paths':157,'E:INDLOCAL:C.21':158,'E:FINMON:F:C21-sequences':158,'E:INDLOCAL:C.11':159,'E:INDLOCAL:C.22':159,'E:FINMON:F:C22-types':159,'E:INDLOCAL:C.23':160,'E:PATHS:A.3':160,'E:PATHS:A.4':161}
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,157)};notes=[];leads=[];status=[];admitted={}
rec='records/cofinal/COMPARISON.md'
for n,m in enumerate(ms,157):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-157];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/cofinal/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))

 for eid in ids:
  src=idx[eid];assert not src['status'],eid
  locs=[label];reason=scope;z=dict(data,source_title=src['source_title'])
  if eid=='E:INDLOCAL:C.23':
   locs.extend(['counter:cofinal-reach','thm:all-type-integral']);z['statement']+='\n'+ms[-1][4].strip()
  if eid=='E:PATHS:A.4':
   z['status']='refuted';reason='The general implication is false. The one-object base obstruction is already observed at VII p.109. The corrected uniform condition is Proposition 4.160.'
   locs.append('prop:cofinal-uniform')
  if eid=='E:INDLOCAL:C.11':reason='Letter maps, affine obstruction and integral homology in two calculations. The ordinary final-image test is checked separately.'
  if eid in ('E:INDLOCAL:C.20','E:FINMON:F:C20-paths'):reason+=' Along minus to empty, the path at the input is empty. Two proof methods and finite zigzag transport are printed.'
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









for n in range(157,162):
 folder=B/'records/independent_cofinal_independence'
 eids=';'.join(e for e,v in original.items() if v==n and not e.endswith('C.11'))
 event(labels[n],eids,'independent re-proof','Statement-first frozen proof, same model. Independent of the supplied proof, with prior related exposure documented in '+str(folder.relative_to(B))+'/scope.txt. Comparison supplement distinguishes the additional proofs.',BASE+'cofinal_independence',(folder/'frozen-utc.txt').read_text().splitlines()[0])
 event(labels[n],eids,'computation or formal certificate','Exact finite controls only. records/independent_cofinal_independence/checks.py, action_check.py with their two logs.')
event(labels[161],'E:PATHS:A.4','refuted','One-object group of order two. The uniform replacement is prop:cofinal-uniform.')

event(labels[159],'E:INDLOCAL:C.11','targeted proof check','Separate re-derivation of the affine obstruction and integral first homology. Full final-image supplement in records/independent_separation/comparison.tex.',BASE+'separation')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),D:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'






edit(t,r'\input{chapters/paths}',r'''\input{chapters/paths}
\input{chapters/cofinal}''')
marker=r'\noindent\textit{Strict diagrams.}'
edit(t,marker,r'\noindent\textit{Effect and cofinality.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)
edit(B/'TOME_references.bib','VII, ms.~1--98, 115--127','VII, ms.~1--102, 109, 112, 115--127')
edit(B/'code/relations_links.py','assert len(res)==68','assert len(res)==71')
passages=rows(B/'HIS_PASSAGES.tsv')
passages.append(dict(id='vii-single-object',cote='157-2',page_file='157-2_scan370.tex',first_line='6',last_line='10',why='VII p.109 records both the valid sequential comparison and his own objection to the general conclusion.',commentary=r'The first arrow goes from the restricted total category to the ordinary colimit. Its inverse exists in $\mathrm{Hot}$. The other arrow remembers the base. A single object can have a whole group of automorphisms, invisible to the preorder.'))
flags=rows(B/'READING_FLAGS.tsv')
flags.append(dict(cote='157-2',page_file='157-2_scan363.tex',line=16,transcription_has=r'C_{t_n}\mathrel{-}C_{t_{n\unsure{-|+}1}}',likely_reading=r'Index appears to read $n-1$; use $C_{t_{n-1}}\to C_{t_n}$ for the transition.',why='Short horizontal stroke in the facsimile. Direction follows from contravariance on pp.101–102. A typographical switch in the formula is possible.',how_sure='possible'))

assert len(admitted)==10
save(B/'READING_FLAGS.tsv',flags)
save(B/'HIS_PASSAGES.tsv',passages)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Effect of words and cofinality — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(V/'COFINAL_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(D)))
print(NOW,len(inv),len(tiers))




