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




V=B/'records/strict20';V.mkdir(exist_ok=True);F=B/'records/independent_ind_strict'
D=B/'chapters/strict_higher.tex';assert not D.exists()
orig={a['eid']:a for a in rows(F/'SOURCE_MAP.tsv')}
assert len(orig)==8
body='\n\n'.join((F/p).read_text().split('\n\n',1)[1].strip() for p in ['strict.tex','integral.tex'])+'\n'
body=body.replace(r'We first identify the comparison which detects this failure, then'+'\n'+r'show that a small colimit of representables invariant under Street'+'\n'+r'weak equivalences depends only on the fundamental groupoid.',r'In every strict dimension a small colimit of representables invariant'+'\n'+r'under Street weak equivalences depends only on the fundamental groupoid.')
body=body.replace('We give their proofs for integral coefficients, including the size\nof the construction.','For the version in one fixed universe, the relative presentation\ncan be confined to dimensions one through three and the group\nconstruction to countable maps. We include these size arguments.')
body=body.replace(r'\begin{remark}[A proof by bounded ordinary categories]'+'\n'+r'\label{rem:strict-split}'+'\n'+r'There is another proof of the first implication, independent of'+'\n'+r'the acyclic resolutions.',r'\paragraph{A proof by bounded ordinary categories.}\label{rem:strict-split}'+'\n'+r'The first implication also follows without acyclic resolutions.').replace(r'\end{remark}','')
body=body.replace(r'The first implication also follows without acyclic resolutions.',r'The first implication in Theorem~\ref{thm:strict-ind} also follows without acyclic resolutions.')
ms=list(re.finditer(r'\\begin\{(theorem|proposition|lemma|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}',body,re.S))
assert len(ms)==10,len(ms)
labels={i:m[3] for i,m in enumerate(ms,1)}
original={e:next(n for n,l in labels.items() if l==a['labels'].split()[0]) for e,a in orig.items()}
S={r['eid']:r for r in rows(I/'ENTRIES_TOME.tsv') if r['eid'] in orig}
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==5070 and len(tiers)==372
idx={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))




hrows=[x for x in rows(F/'READINGS.tsv') if x['role'].startswith('human primary')]
names_=['Gagna','Ara and Maltsiniotis','Ara','Steiner','Ara and Maltsiniotis','Bousfield','Hatcher','Hovey','Hatcher']
human={s:(n,x['item'],x['read']) for s,n,x in zip('GFASTBPHC',names_,hrows)}
assert human['B'][1]=='Bousfield1975Integral' and human['T'][1]=='AraMaltsiniotis2020Gray'
spec=[
('r','GFATH','The two Gray cylinders give the localization of strict categories modulo transformations by the directed simplex diagonal.'),
('r','CH','Reflection into groupoids computes the first truncation for every strict dimension and all three transformation conventions.'),
('r','FSH','There is one strict functor to the indicated strict two-groupoid but two homotopy classes of maps to its nerve.'),
('o','TA','For bounded targets a quotient invisible to small groups preserves the full category of transformations by its action on squares.'),
('r','CP','Unpointed classes extend uniquely along a connected acyclic map exactly when they kill its fundamental group kernel.'),
('o','GTCP','In every strict dimension the invariant small colimits of representables reduce to groupoids on the given index. The acyclic and bounded-category proofs use different tests.'),
('r','GCH','The representable spaces are precisely the one-types, and the local representing objects are isomorphic in the quotient to groupoids.'),
('r','BC','The integral group criterion is realized by a relative presentation in dimensions one through three with the given source.'),
('r','B','Countable restrictions and their folds construct the integral group reflection in the same universe.'),
('r','BGC','Integral homology invariance reflects the isotropy groups in this description without changing the index, including for disconnected sources.')]
notes=[];leads=[];status=[];admitted={};old={}
rec='records/strict20/COMPARISON.md'
for n,m in enumerate(ms,1):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-1];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n+182)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/independent_ind_strict/SOURCE_MAP.tsv for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-STRICT-'+str(n),source='printed statement',source_id=label,kind=env,**data))

 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 credit+=BASE+'collar_methods, same-model derivation before assigned source proof comparison using the known ordinary case and the declared premises. '
 credit+='Earlier index entries: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')












prior={x['source_id']:x for x in inv if x['source']=='printed statement'}
for e,n in original.items():
 src=idx[e];assert not src['status']
 lab=labels[n];p=prior[lab];a=orig[e];st='proved';reason=a['review']
 parts=a['labels'].split()
 if e=='E:INDLOCAL:E.1':
  reason+=' The receipt is for the proved count and counterexample. It is the proposed two-type generalization that fails.'
  event(lab,e,'refuted','The proposed generalization fails as shown by '+lab+'. The counts are proved.')
 who=BASE+'collar_methods'
 kind='Independent derivation from the assigned statement with previously known ordinary groupoid and acyclic comparison premises, then comparison. No independent R3 credit; see EXPOSURE.md and VERIFICATION.md.'
 event(lab,e,'targeted proof check',kind+' '+reason,who)
 note=p['checks']+' '+who+'. '+kind+' '+reason+' Source: '+a['proof_at']+'.'
 statement='\n'.join(prior[l]['statement'] for l in parts if l in prior)
 src.update(dict(printed_label=lab,statement=statement,place=p['place'],status=st,printed_components='; '.join(parts),checks=note,credited_to=p['credited_to']+'; earlier AI text: '+S[e]['source'],reason=reason,processing_state='mathematics admitted; production tracked separately'))
 admitted[e]=dict(row=src['row_id'],label=lab,status=st)
for i,u in [(1,'Signed simplex diagonal, 6427 ordinal maps and boundary identity.'),(3,'Two cocycles, one coboundary and 16 interchange equations; horn projections through dimension five.'),(4,'Square groups of orders 8, 4 and 4. Projection test and object-only failure.'),(6,'Colimit of parallel pairs destroys the injection, two classes against one.')]:
 event(labels[i],labels[i],'computation or formal certificate',u+' See records/independent_ind_strict/checks.out.',BASE+'collar_methods')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),D:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'
mk=r'\input{chapters/categorical19}'
edit(t,mk,mk+'\n'+r'\input{chapters/strict_higher}')
mk=r'\noindent\textit{Finite models and local groups.}'
edit(t,mk,r'\noindent\textit{Strict higher categories.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
q=B/'TOME_references.bib';before=q.read_text();bib=(F/'BIB_ADDITIONS.bib').read_text().split('\n\n',1)[1]
assert not set(re.findall('@\\w+\\{(\\w+),',bib))&set(re.findall('@\\w+\\{(\\w+),',before))
updates[q]=before.rstrip()+'\n\n'+bib

for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Strict higher categories — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'STRICT_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(D)))
print(NOW,len(inv),len(tiers))

