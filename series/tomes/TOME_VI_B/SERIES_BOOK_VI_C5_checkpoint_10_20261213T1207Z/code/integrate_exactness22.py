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





F=B/'records/independent_total_counter20';V=B/'records/exactness22';V.mkdir(exist_ok=True)
E={r['eid']:r for r in rows(F/'mapping.tsv')+rows(F/'odd_mapping.tsv')}
assert len(E)==18
N={e:a['inventory_id'] for e,a in E.items()}
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv') if x['eid'] in E}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}

inv,prov,tiers,events,integr=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv']]
assert (len(inv),len(tiers),len(integr))==(5121,423,126)
ic={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
old={x['id']:x for x in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open()) if x['id'] in E}

rec='records/exactness22/COMPARISON.md';anchor='records/independent_total_counter20/'
notes=[];leads={1:[]};status=[];admitted={};hist={}
def source(e):
 a=old.get(e,idx[e])
 return e+' '+(' '.join(str(a.get(k,'')) for k in ['date','model','run']) if e in old else a['source'])
docs=json.loads((V/'statements.json').read_text())
body=(V/'strong_order.tex').read_text()
assert (V/'COMPARISON.md').is_file()
fresh=rows(V/'integrations.tsv')
assert len(fresh)==17 and not set(x['row'] for x in fresh)&set(x['row'] for x in integr)
integr+=fresh
rl='records/independent_orderblind22/'
labels={n:d['label'] for n,d in enumerate(docs,75)}
byn={n:d for n,d in enumerate(docs,75)}
num={u:n for n,d in byn.items() for u in d['ids']}
es={v:k for k,v in N.items()}
assert len(num)==len(es)==18
place='Chapter 1, Section 1.12, A total category with nonexact colimits'


refs={'X':('GPT-6 Astra (OpenAI), ChatGPT Pro mode; Claude Fable 5.2 (Anthropic), effort max','ExactTotal2026','Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.'),
'Q':('Daniel Quillen','Quillen1973','Theorem A, Section 1, pp. 93 and 95–96, under-comma.'),
'E':('David M. Evans, Jan Hubička, Jaroslav Nešetřil','EvansHubickaNesetrilSparseGraphs2019','Theorem 2.6, preprint p. 8: existence and homogeneity for strong classes.'),
'A':('Jiří Adámek, Václav Koubek, Jan Reiterman','AKR1981Action','B.5 equations (5)–(7), pp. 377–378; B.6 equations (9)–(11), pp. 379–380.'),
'Y':('The Stacks Project Authors','StacksYoneda','Categories, Lemma 4.3.5, Tag 001P; representability by evaluation.')}
refsby=['XQ','XE','XQ','X','XE','XQ','XA','XY','XA','XY','A','A','AX']
for n,d in byn.items():
 lab=labels[n];scope=d['aim'];ids=[es[u] for u in d['ids']];title=d['title'];statuskey='r' if n==85 else 'o'
 names,sources,loci=['; '.join(v) for v in zip(*(refs[k] for k in refsby[n-75]))]
 who=BASE+'paths_match: proof and comparison; chronology by original entry in '+anchor+'mapping.tsv and odd_mapping.tsv. '
 if n in (75,76,77,82,84):who+=BASE+'blind_order22: statement-only reproof of the action and nonexactness theorem; row control and strong union estimates at '+rl+'. '
 what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
 inv.append(dict(row_id='B-PRINTED-ORDER-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status='proved',checks=WHO+' '+NOW+' targeted proof check. '+scope+' '+who+rec,credited_to='ours; inherited work and exact dependencies: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=scope+' '+who+' '+', '.join(map(source,ids))+'. See the source distinctions in '+rec,read=rec+'; '+anchor+'human.tsv, odd_human.tsv, hexagon.tsv. Only the stated human inputs are used.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(lab,';'.join(ids) or lab,'targeted proof check',scope+' '+rec)
 status.append(lab+'|'+statuskey+'|'+scope)
 notes.append('- '+what+' — proved. '+scope+' '+loci)
 leads[1].append(scope.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')


for e,x in E.items():
 original=ic[e];u=N[e];assert not original['status'] and original['row_id']==u
 n=num[u];lab=labels[n]
 parts={1313:[77,79,80,81],1783:[75,81,82],4469:[75,81,82],4539:[75,77,82],4552:[75,77,82],4571:[85],4590:[85],4546:[87,85,86]}.get(int(u[2:]),[n])
 st='proved'
 statement='\n'.join(byn[k]['statement'] for k in parts)
 reason=x['individual_argument']+' '+x['comparison']
 if e in old:
  hist[e]=dict(source=source(e),checks=old[e]['checks'],clean=old[e]['clean'])
 if x['integration_line']:
  a=si[int(x['integration_line'])]
  hist.setdefault(e,{})['assigned_check']=a['check']
 method=x['chronology']+' '+x['ai_check']+' '+reason
 event(lab,e,'targeted proof check',method,BASE+'paths_match')
 note=WHO+' '+NOW+' proof comparison and direct checks: '+rec+'. '+BASE+'paths_match. '+method+' Source: '+x['statement_at']+' / '+x['proof_at']+'. '+source(e)+'.'
 if e in hist:note+=' Prior actions and limits: records/exactness22/retained_checks.json, key '+e+'.'
 if n in (75,77,82):note+=' Independent same-model proof of totality and nonexactness: '+rl+'proof.tex, frozen 17:44:03 UTC.'
 if u in ('B-01783','B-04469'):
  st='false as stated, with the counterexample and the corrected statement'
  reason+=' The proposed converse fails; the historical statement of what the earlier text had not settled was accurate. Exactness suffices on a nonempty connected base, while the affine category need not be filtered under totality. The later project supplies this counterexample.'
  event(lab,e,'refuted',reason)
 original.update(dict(printed_label=lab,statement=statement,place=place,status=st,printed_components='; '.join(labels[k] for k in parts),checks=note,credited_to=source(e)+'; '+x['human_method']+'; comparison '+rec,reason=reason,processing_state='mathematics admitted; production tracked separately'))
 admitted[e]=dict(row=u,label=lab,status=st)
assert len(integr)==143 and len(admitted)==18


for n in (75,77,82):
 event(labels[n],';'.join(es[k] for k in byn[n]['ids']),'independent re-proof','Same-model derivation frozen 17:44:03 UTC. '+rl+'STATUS.md and proof.tex: the column direction was clarified after the initial statement admitted two readings. The action theorem and column proof were derived without proof exposure. The same file gives the row control.',BASE+'blind_order22','2026-12-10T17:44:03+00:00')
for n,text in [(76,'Strong free amalgamation uses restriction to the intersection with the base, including for a subset missing some base points.'),(84,'40,320 total orders on eight vertices, all 255 nonempty vertex sets, two differences of relations of determinant one.')]:
 event(labels[n],labels[n],'targeted proof check' if n==76 else 'computation or formal certificate',text+' '+rl,BASE+'blind_order22')
for n,text in [(75,'61,078 candidates through size 7; 31,178 positive including the 1- and 2-point edgeless cases.'),(82,'1,515 receiving targets and 3,485 columns. Unit-pivot peeling checked from the edge-family criterion. Parameter change and loss of order supply controls.'),(83,'Paths of lengths two and three. Coefficients in the range [-2,2] give the expected vector for all three pairs.')]:
 event(labels[n],labels[n],'computation or formal certificate',text+' code/incidence21.py and '+rec)
for n,text in [(77,'66,196 partial increasing self-maps through nine points. A transposition defeats the survival assertion.'),(85,'253 length pairs and 582,912 copy pairs; both printed mixed signs contradicted.'),(86,'9,412 ordered pairs of injections at the tested lengths, including empty source. Finite checks are not an order threshold.'),(87,'Verified occurrence intervals and repeated signs from the set quotient. No strength conclusion from finite cases alone.')]:
 event(labels[n],labels[n],'computation or formal certificate',text+' '+anchor+'tests.json and odd_tests.json.',BASE+'paths_match')

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'


D=B/'chapters/strong_order.tex';updates[D]=body
mk=r'\input{chapters/least_triangle}'
edit(t,mk,mk+'\n'+r'\input{chapters/strong_order}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,r'\noindent\textit{Strong embeddings and nonexact colimits.}'+'\n'+'\n\n'.join(leads[1])+'\n\n'+mk)
q=B/'TOME_references.bib';assert 'ExactTotal2026' not in q.read_text()
updates[q]=q.read_text().rstrip()+'\n\n'+(F/'sources.bib').read_text().strip()+'\n'
edit(B/'code/relations_links.py','len(res)==142','len(res)==160')
mk='then answer Grothendieck\'s filteredness question negatively.'
edit(B/'chapters/excision.tex',mk,mk+r"""
Exactness itself can fail on a total category. For strong
embeddings of sparse ordered triples, each action component
contracts after passage to labels with fixed supports, but
a vertex of degree one detects a nonzero relation module
whose inclusion becomes zero on colimits.""")
mk=' totality, although two point inclusions cannot be equalized.'
edit(B/'chapters/excision.tex',mk,mk+r"""
 For sparse triples, restrict a label to its least support
 to obtain totality; count incidences to rule out the
 simultaneous affine equalizer required by exactness.""")
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
js(V/'statements.json',docs)
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Strong embeddings and the failure of exactness — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'EXACTNESS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))

