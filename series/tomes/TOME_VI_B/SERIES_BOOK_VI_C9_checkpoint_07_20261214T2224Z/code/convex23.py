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








F=H/'convex23';V=B/'records/convex23';anchor='records/independent_convex23/';stage=B/anchor;stage.mkdir(exist_ok=True)
import runpy
for file in F.iterdir():
 if file.is_file() and file.suffix in ('.py','.tsv','.json','.tex','.md','.txt','.bib'):
  shutil.copy2(file,stage/file.name)
body=(F/'compact_convex.tex').read_text()
E={x['eid']:x for j in ['comparison'] for x in rows(F/(j+'.tsv'))}
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv') if x['eid'] in E}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}

ks=body
rx=r'\\begin\{(lemma|theorem|proposition|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
docs={}
for n,m in enumerate(re.finditer(rx,ks,re.S),163):
 env,title,label,st=m.groups()
 docs[n]=dict(n=n,label=label,title=title,env=env,statement=st.strip(),ids=[])

 docs[n]['ids']=[e for e,x in E.items() if x['label']==label]
 assert docs[n]['ids']
assert len(docs)==2
inv,prov,tiers,events,integr=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv']]
assert (len(inv),len(tiers),len(integr))==(5209,511,203)
ic={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
old={x['id']:x for x in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open()) if x['id'] in E}

rec='records/convex23/COMPARISON.md';anchor='records/independent_convex23/'
notes=[];leads={1:[]};status=[];admitted={};hist={}
def source(e):
 k=old.get(e,idx[e])
 return e+' '+(' '.join(str(k.get(x,'')) for x in ['date','model','run']) if e in old else k['source'])

rl=anchor
byn=docs
labels={n:d['label'] for n,d in byn.items()};assert len(byn)==2
num={v:k for k,v in labels.items()}
place='Chapter 1, Section 1.18, Probability weights and compact convex limits'
body=ks

scope={163:('G','The sum of the two marginal distances is at least one plus three times the largest probability weight, for the ordered triples and the repaired categories of stages.'),164:('GB','Nonempty compact convex polytopes with affine transition maps can have empty inverse limit, even on a countable totally aspherical index.')}
refs={'G':('Michel X. Goemans','GoemansMatchingCC','Theorem 1.5, p. 6, Hall matching covering the left side.'),'B':('Stephen Boyd and Lieven Vandenberghe','BoydVandenbergheCC','Section 2.5.1, pp. 46–48, positive distance for two disjoint compact convex sets.')}
for n,d in byn.items():
 lab=labels[n];sourceset,aim=scope[n];ids=d['ids'];title=d['title'];statuskey='o'
 names,sources,loci=['; '.join(v) for v in zip(*(refs[k] for k in sourceset))]
 who=BASE+'interval22/convex23, separate same-model proof of the original estimate and example, then a strengthened bound. '+rl+'BEFORE.md and '+rec+'. '
 what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
 inv.append(dict(row_id='B-PRINTED-CVX23-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status='proved',checks=WHO+' '+NOW+' targeted proof check. '+aim+' '+who+rec,credited_to=('ours; inherited work and exact dependencies: ')+names+'; comparison: '+rec,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=aim+' '+who+' '+', '.join(map(source,ids))+'. See the source distinctions in '+rec,read=rec+'; '+rl+'proofs.tsv; '+rl+'comparison.tsv. Only the stated human inputs are used.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d',scope=title,human_inputs_access='a: '+rec,basis=aim,search_record=rec))
 event(lab,';'.join(ids) or lab,'targeted proof check',aim+' '+rec)
 status.append(lab+'|'+statuskey+'|'+aim)
 notes.append('- '+what+' — proved. '+aim+' '+loci)
 leads[1].append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')


events.extend(rows(F/'events.tsv'))
printed={x['source_id']:x for x in inv if x['source']=='printed statement'}
for e,x in E.items():
 u=x['row_id'];original=ic[e];assert original['row_id']==u
 lab=x['label'];pr=printed[lab]
 alt=x.get('related_labels','').split(',') if x.get('related_labels') else []
 reason=x['scope']+' '+x['reason']+' '+x.get('comparisons',x.get('prior_assessment',''))
 assert original['status']==''
 st=x['status']
 if x.get('integration_line'):
  i=int(x['integration_line']);a=si[i];g=lib[e]
  assert a['id']==x['integration_id'] and a['eid']==e and a['action']=='keep'
  integr.append(dict(row=i,source_id=e,integration_id=a['id'],result_number=g['library_number'],short_tag_in_library=g['as_tag'],printed_label=lab))
  hist[e]=dict(check=a['check'],locator=a['source'])
 if e in old:hist.setdefault(e,{})['earlier']=old[e]['checks']

 fname=anchor+('SA32.tsv' if e.startswith('E:SA32') else 'comparison.tsv')
 note=WHO+' '+NOW+' targeted comparison with the derivations and claims. '+rec+'. '+BASE+'interval22, '+fname+', key '+e+', '+idx[e]['statement_at']+'. '+reason
 cred=source(e)+'; '+x.get('source_locator',x.get('locator',''))+'; '+rec
 original.update(printed_label=lab,statement='\n'.join(printed[z]['statement'] for z in [lab]+alt),place=pr['place'],status=st,printed_components='; '.join([lab]+alt),checks=note,credited_to=cred,reason=reason,processing_state='mathematics admitted; production tracked separately')
 admitted[e]=dict(row=u,label=lab,status=st)
 event(lab,e,'targeted proof check',reason+' '+fname)
assert len(integr)==205 and len(admitted)==2
V.mkdir(exist_ok=True)

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



D=B/'chapters/compact_convex.tex';updates[D]=body
q=B/'TOME_references.bib';assert 'GoemansMatchingCC' not in q.read_text()
updates[q]=q.read_text().rstrip()+'\n\n'+(F/'addition.bib').read_text()
mk=r'\input{chapters/asphericity_tests}'
edit(t,mk,mk+'\n'+r'\input{chapters/compact_convex}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,r'\noindent\textit{Probability weights and compact convex limits.}'+'\n'+'\n\n'.join(leads[1])+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==226','len(res)==228')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
js(V/'statements.json',list(docs.values()))
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Probability weights and compact convex limits — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'CONVEX_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))

