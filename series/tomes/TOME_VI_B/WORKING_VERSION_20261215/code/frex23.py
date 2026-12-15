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








V=B/'records/frex23';F=B/'records/independent_frex22'
E={x['eid']:x for x in rows(F/'mapping.tsv')}
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv') if x['eid'] in E}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}
ks=(F/'predimension.tex').read_text()

rx=r'\\begin\{(lemma|theorem|proposition|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
docs={}
for n,m in enumerate(re.finditer(rx,ks,re.S),141):
 env,title,label,st=m.groups()
 docs[n]=dict(n=n,label=label,title=title,env=env,statement=st.strip(),ids=[])

 docs[n]['ids']=[e for e,x in E.items() if x['proposed_label']==label]
assert len(docs)==11
inv,prov,tiers,events,integr=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv']]
assert (len(inv),len(tiers),len(integr))==(5187,489,188)
ic={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
old={x['id']:x for x in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open()) if x['id'] in E}

rec='records/frex23/COMPARISON.md';anchor='records/independent_frex22/'
notes=[];leads={1:[]};status=[];admitted={};hist={}
def source(e):
 k=old.get(e,idx[e])
 return e+' '+(' '.join(str(k.get(x,'')) for x in ['date','model','run']) if e in old else k['source'])

rl=anchor
byn=docs
labels={n:d['label'] for n,d in byn.items()};assert len(byn)==11
num={v:k for k,v in labels.items()}
place='Chapter 1, Section 1.16, The cost of a hyperedge'
body=ks.replace('scans 140--141, Grothendieck considers changes of index and','scans 140--141, Grothendieck considers changes of index and').replace('in the two arrows of the preceding proof. In cote 157-1,',r'''in the two arrows of the preceding proof. In cote~157-1
\cite[scans 140--141, 174--177 and 190--192]{GrothendieckPredimension23},''')
body=body.replace('under the stated localizer\nhypothesis.',r'under the limit axiom \(\mathrm{Loc}(*)\) of Corollary~2.16.')
body=body.replace('This gives the first\nthreshold.',r'This gives the first threshold.')
body=body.replace('on the original basis','on the original basis')

assert (V/'COMPARISON.md').is_file()
scope={int(n):(credit,text) for n,credit,text in [x.split('|') for x in r"""141|IMEAD|A finite Ramsey target with the indicated palette yields an integral affine equalizer in that same target. For two arrows three colors suffice and two need not.
142|UHR|When the cost of an edge is at least the cost of all but one of its vertices, strong images consist of whole components. The ordered category is Ramsey and has exact colimits, and its limit group is extremely amenable.
143|R|Below this threshold an explicit finite hypergraph has only singletons as proper nonempty strong subsets and predimension at most half its vertex cost.
144|X|The corresponding column is split injective at every object and zero after passing to colimits. The failure of exactness holds over every nonzero unital ring.
145|R|The same threshold characterizes amenability of the ordered limit group. Below it the unordered limit group is also nonamenable.
146|R|The shadow of a positive hypergraph has a uniform linear edge bound precisely above the cost of all but two vertices. A sparse ternary relation can have a complete shadow on an arbitrarily large subset.
147|R|Below the exactness threshold neither ordered nor unordered limits admit a co-precompact amenable subgroup.
148|RG|The family is always totally aspherical and never filtered. No filtered category can map to it by a final functor.
149|X|Five triples can simultaneously equalize three point maps over the integers for the indicated costs even when exactness fails.
150|FX|For unordered ternary structures averaging solves the one-edge problem over the rationals. A rigid twelve-vertex witness obstructs exactness over every nonzero unital ring.
151|T|A Ramsey source with finite hom-sets and common successors cannot be final in the ordered ternary example. The first derived colimit of every ordinary left Kan extension from that source vanishes.""" .splitlines()]}


lr={row['bibkey']:row for row in rows(F/'literature.tsv')}
refs={k:(lr[v]['author_work'],v,lr[v]['locator']) for k,v in zip('RUHETXADIMF',('EvansHubickaNesetrilSparseGraphs2019','EHNFreeFx22','HNClosuresFx22','EvansPermutationFx22','Stacks0130','ExactTotal2026','ExactAmenFx22','DyadicFx22','Isbell1968Exact','Mitchell1973Oberwolfach','FruchtFx22'))}
refs['G']=('Alexander Grothendieck','GrothendieckPredimension23','Montpellier 157-1, scans 140–141, 174–177 and 190–192, especially Proposition 2.15 and Corollaries 2.16–2.18.')
for n,d in byn.items():
 lab=labels[n];sourceset,aim=scope[n];ids=d['ids'];title=d['title'];statuskey='r' if n in (141,142,145,146,147) else 'o'
 names,sources,loci=['; '.join(v) for v in zip(*(refs[k] for k in sourceset))]
 who=BASE+'frex_general, same-model derivation and source comparison. Input scope, partial attempts, corrections and supplement: '+rl+'SEARCHES.md and '+rec+'. '
 what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
 inv.append(dict(row_id='B-PRINTED-FX23-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status='proved',checks=WHO+' '+NOW+' targeted proof check. '+aim+' '+who+rec,credited_to='ours; inherited work and exact dependencies: '+names+'; comparison: '+rec,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=aim+' '+who+' '+', '.join(map(source,ids))+'. See the source distinctions in '+rec,read=rec+'; '+rl+'records.tsv; '+rl+'literature.tsv. Only the stated human inputs are used.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d',scope=title,human_inputs_access='a: '+rec,basis=aim,search_record=rec))
 event(lab,';'.join(ids) or lab,'targeted proof check',aim+' '+rec)
 status.append(lab+'|'+statuskey+'|'+aim)
 notes.append('- '+what+' — proved. '+aim+' '+loci)
 leads[1].append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')


for e,x in E.items():
 original=ic[e];u=x['inventory_id'];assert original['row_id']==u and not original['status']
 lab=x['proposed_label'];n=num[lab];st='proved'
 reason=x['individual_argument']+' '+x['statement_faithfulness']+' '+x['comparison']
 if u=='B-01311':
  event(lab,e,'refuted','The strict strengthening in the proof fails for the empty set; the indexed non-strict 2-sparsity statement is correct. For nonempty subsets the incidence calculation proves it. For arbitrary sparse ternary relations the asserted linear shadow bound fails already at eight base points.')
 if u=='B-01306':event(lab,e,'refuted','Proposed identification with the first derived colimit of an ordinary Kan extension fails since the bidegree (1,0) term vanishes. The corrected statement is proved.')
 if x['integration_line']:
  i=int(x['integration_line']);a=si[i];g=lib[e]
  assert a['id']==x['integrated_id'] and (a['eid']==e or (i==174 and not a['eid'])) and a['action']=='keep'
  integr.append(dict(row=i,source_id=e,integration_id=a['id'],result_number=g['library_number'],short_tag_in_library=g['as_tag'],printed_label=lab))
  hist[e]=dict(check=a['check'],locator=a['source'])
 if e in old:hist.setdefault(e,{})['earlier']=old[e]['checks']
 note=WHO+' '+NOW+' editorial comparison and proof check. '+rec+'. '+x['ai_check']+' '+anchor+'mapping.tsv, key '+e+', '+idx[e]['statement_at']+'. '+reason+' Test: '+x['tests']+'.'
 original.update(printed_label=lab,statement=byn[n]['statement'],place=place,status=st,printed_components=lab,checks=note,credited_to=source(e)+'; '+x['human_method']+'; '+rec,reason=reason,processing_state='mathematics admitted; production tracked separately')
 admitted[e]=dict(row=u,label=lab,status=st)
 event(lab,e,'targeted proof check',reason+' '+anchor+'mapping.tsv',BASE+'frex_general')
 if e.startswith('E:FREX:D:'):
  event(lab,e,'independent re-proof','Same-model derivation as specified before proof comparison. Extent and limits: '+x['frozen_derivation']+' '+anchor+'FREEZE.md. Scope changes explicitly excluded. '+x['comparison'],BASE+'frex_general','2026-12-10T17:53:59Z')
 if x['tests']:event(lab,e,'computation or formal certificate','Finite controls as specified in '+anchor+'mapping.tsv: '+x['tests']+'. No formal proof.',BASE+'frex_general')
assert len(integr)==194 and len(admitted)==11


idea=next(x for x in inv if x['source']=='idea' and x['source_id']=='VI-col-predimension')
assert not idea['status']
idea.update(printed_label=labels[148],statement=byn[148]['statement']+'\n'+body.split('The distinction from filtered presentations')[1].split(r'\subsection')[0].strip(),place=place,status='proved',printed_components='; '.join(list(labels.values())+['lem:tc22-closure','thm:tc22-actions','lem:tc22-bridge','prop:tc22-stabilizers']),checks=WHO+' '+NOW+' manuscript and status comparison, '+rec+'. '+anchor+'inputs.tsv, SEARCHES.md. Prior title sec:col-predimension.',credited_to='Alexander Grothendieck, Montpellier 157-1 scans 140–141, 174–177 and 190–192 for the historical index comparison. Parameter problem and results: FREX and the AI-produced comparison in the cited papers. '+rec,reason='The hyperedge cost question is the parameter table of 1.148. The final-functor argument immediately below it compares Grothendieck’s filtered presentations. The three-vertex control is 1.75 and 1.82.',processing_state='mathematics admitted; production tracked separately')
idea['statement']=idea['statement'].replace('\noccurs already','\nThe distinction from filtered presentations occurs already')
event(labels[148],idea['source_id'],'targeted proof check',idea['reason'])
admitted[idea['source_id']]=dict(row=idea['row_id'],label=labels[148],status=idea['status'])

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



D=B/'chapters/predimension.tex';updates[D]=body
q=B/'TOME_references.bib';assert 'FruchtFx22' not in q.read_text()
updates[q]=q.read_text().rstrip()+'\n\n'+(F/'sources.bib').read_text().strip()+r"""
@misc{GrothendieckPredimension23,
 author={Grothendieck, Alexander},
 title={Les D\'erivateurs},
 note={Montpellier 157-1, scans 140--141, 174--177 and 190--192. Transcription consulted},
 url={https://grothendieck.umontpellier.fr/157-1.pdf}, keywords={verified}}
"""
mk=r'\input{chapters/interval_sieves}'
edit(t,mk,mk+'\n'+r'\input{chapters/predimension}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,r'\noindent\textit{The cost of a hyperedge.}'+'\n'+'\n\n'.join(leads[1])+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==206','len(res)==217')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
js(V/'statements.json',list(docs.values()))
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## The cost of a hyperedge — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'PREDIMENSION_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))

