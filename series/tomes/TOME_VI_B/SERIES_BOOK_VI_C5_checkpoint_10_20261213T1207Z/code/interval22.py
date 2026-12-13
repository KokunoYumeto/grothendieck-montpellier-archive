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








F=H/'interval22';V=B/'records/interval22';anchor='records/independent_interval22/';stage=B/anchor;stage.mkdir(exist_ok=True)
import runpy
for file in F.iterdir():
 if file.is_file() and file.suffix in ('.py','.tsv','.json','.tex','.md','.txt'):
  shutil.copy2(file,stage/file.name)
body=(F/'interval_sieves.tex').read_text()
W=B/'chapters/weights_excision.tex';weights=runpy.run_path(str(F/'adjust.py'))['extend_weights'](W.read_text())
E={x['eid']:x for j in ['comparison','SA32'] for x in rows(F/(j+'.tsv'))}
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv') if x['eid'] in E}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}

ks=body
rx=r'\\begin\{(lemma|theorem|proposition|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
docs={}
for n,m in enumerate(re.finditer(rx,ks,re.S),132):
 env,title,label,st=m.groups()
 docs[n]=dict(n=n,label=label,title=title,env=env,statement=st.strip(),ids=[])

 docs[n]['ids']=[e for e,x in E.items() if x['label']==label]
 assert docs[n]['ids']
assert len(docs)==9
inv,prov,tiers,events,integr=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv']]
assert (len(inv),len(tiers),len(integr))==(5178,480,176)
ic={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
old={x['id']:x for x in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open()) if x['id'] in E}

rec='records/interval22/COMPARISON.md';anchor='records/independent_interval22/'
notes=[];leads={1:[]};status=[];admitted={};hist={}
def source(e):
 k=old.get(e,idx[e])
 return e+' '+(' '.join(str(k.get(x,'')) for x in ['date','model','run']) if e in old else k['source'])

rl=anchor
byn=docs
labels={n:d['label'] for n,d in byn.items()};assert len(byn)==9
num={v:k for k,v in labels.items()}
place='Chapter 1, Section 1.15, Which sieve cofibrations survive the endpoint product?'
body=ks


scope={int(n):(credit,text) for n,credit,text in [x.split('|') for x in r"""132|G|Adjoining a greatest element to the ordered natural numbers gives a couniversal and totally generalized Dwyer sieve for every fundamental localizer. It is not a classical Dwyer sieve.
133|G|A point in a three-object category gives a discretely flat couniversal weak equivalence with a disconnected exterior slice.
134|G|A point in the parallel pair remains a cofibration under all changes of the complement for every fundamental localizer, despite the disconnected boundary.
135|G|A four-object couniversal weak equivalence of full sieves can fail discrete flatness: the doubled cone detects the failure.
136|C|Cisinski identifies containment of a truncation localizer by the asphericity of the sphere of the next dimension.
137|Q|A comparison from the Grothendieck span to its ordinary pushout is an equivalence on fundamental groupoids if a leg is injective on objects.
138|CH|If the two-sphere is aspherical for a fundamental localizer, every functor injective on objects is a cofibration for it.
139|GS|The endpoint product of the initial vertex of the walking arrow fails the classical Dwyer test even for the shortest interval. A surviving two-sphere rules out the cofibration condition.
140|GC|For any fixed interval length, all full sieves or only isomorphisms give the largest class of cofibrations stable under the endpoint product, according as the two-sphere is aspherical or not.""" .splitlines()]}


refs={'Q':('Daniel Quillen','Quillen1973','Section 1, Proposition 1 p. 90, groupoid completion.'),
'G':('Alexander Grothendieck','GrothendieckDerivateursXII','Montpellier 157-3, scans 158–162 (Theorem 3 and Corollary 2), 164–165, especially 165:6–11.'),
'S':('Alexander Grothendieck','GrothendieckDerivateursXII','Appendix 2.6, Montpellier 157-3 scans 345–347, the four-object sphere.'),
'C':('Denis-Charles Cisinski','Cisinski2006','Corollary 9.2.15 p. 369 and Proposition 9.2.17(a)–(b) pp. 369–370.'),
'H':('Philip Hackney, Viktoriya Ozornova, Emily Riehl and Martina Rovelli','HORR2022','Proof of Theorem 1.6 p. 9, the second degree-one argument.')}
for n,d in byn.items():
 lab=labels[n];sourceset,aim=scope[n];ids=d['ids'];title=d['title'];statuskey='k' if n==136 else ('r' if n in (134,139,140) else 'o')
 names,sources,loci=['; '.join(v) for v in zip(*(refs[k] for k in sourceset))]
 who=BASE+'interval22, same-model derivation and source comparison. Input scope, partial attempts, corrections and supplement: '+rl+'READ_ME.md and '+rec+'. '
 what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
 inv.append(dict(row_id='B-PRINTED-INT22-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status='proved' if n!=136 else 'known, cited',checks=WHO+' '+NOW+' targeted proof check. '+aim+' '+who+rec,credited_to=('ours; inherited work and exact dependencies: ' if n!=136 else '')+names+'; comparison: '+rec,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=aim+' '+who+' '+', '.join(map(source,ids))+'. See the source distinctions in '+rec,read=rec+'; '+rl+'proofs.tsv; '+rl+'comparison.tsv. Only the stated human inputs are used.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d' if n!=136 else 'a',scope=title,human_inputs_access='a: '+rec,basis=aim,search_record=rec))
 event(lab,';'.join(ids) or lab,'targeted proof check' if n!=136 else 'used and rechecked in this run',aim+' '+rec)
 status.append(lab+'|'+statuskey+'|'+aim)
 if n==136:continue
 notes.append('- '+what+' — proved. '+aim+' '+loci)
 leads[1].append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')


events.extend(rows(F/'events.tsv'))
printed={x['source_id']:x for x in inv if x['source']=='printed statement'}
for m in re.finditer(rx,weights,re.S):
 env,title,lab,st=m.groups()
 if lab in ('prop:weight-cobase-excision','prop:actions-sieve-compose'):
  pr=printed[lab];pr['statement']=st.strip()
  pr['checks']+=' '+WHO+' '+NOW+' enlarged scope and checked again with '+rec+'.'
  for v in prov:
   if '['+lab+']' in v['statement']:
    v['new_and_whose']+=' Additional split axioms or explicit six-object bound: '+rec+'. '+NOW+'.'
for e,x in E.items():
 u=x['row_id'];original=ic[e];assert original['row_id']==u
 lab=x['label'];pr=printed[lab]
 alt=x.get('related_labels','').split(',') if x.get('related_labels') else []
 reason=x['scope']+' '+x['reason']+' '+x.get('comparisons',x.get('prior_assessment',''))
 if u=='B-02867':
  assert original['status']=='proved'
  original['checks']+=' '+NOW+' '+WHO+' '+rec+'. '+reason
  continue
 assert original['status']==''
 st=x['status']
 if st=='false as stated':
  st+=', with the counterexample and the corrected statement'
  event(lab,e,'refuted','Ordinary recognition fails even on the two parallel arrows, with both comparison variants: '+reason)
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
 event(lab,e,'targeted proof check' if u!='B-04518' else 'used and rechecked in this run',reason+' '+fname)
e='E:TOTAL_ASPHERICITY:F:open';u='B-04513';o=ic[e];assert not o['status'] and o['row_id']==u
alt=[x.strip() for x in o['printed_components'].split(';')]+['prop:actions-restrict-strict','prop:actions-sieve-compose','thm:endpoint-sieve-dichotomy']
assert all(z in printed for z in alt)
o.update(statement='\n'.join(printed[z]['statement'] for z in alt),place='Chapter 1: composition, recognition and endpoint products.',status='proved',printed_components='; '.join(alt),credited_to='TOTAL_ASPHERICITY, historical questions at F.tex:1572–1594; resolutions in weight21, tn21 and interval22, precise credit in PROVENANCE.tsv for each component.',processing_state='mathematics admitted; production tracked separately')
o['reason']=o['reason'].split(' The separate C048')[0]+' C048 is answered for all interval lengths by 1.140. The source is a bundle of questions. Proved refers to their answers, not to the false closure assertions or to a retrospective claim of openness.'
o['checks']+=' '+WHO+' '+NOW+' checked F.tex:1572–1594 against all printed components. See '+rec+'.'
event(o['printed_label'],e,'targeted proof check',o['reason'])
admitted[e]=dict(row=u,label=o['printed_label'],status=o['status'])
assert len(integr)==188 and len(admitted)==18

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



D=B/'chapters/interval_sieves.tex';updates[D]=body;updates[W]=weights
mk=r'\input{chapters/kstar}'
edit(t,mk,mk+'\n'+r'\input{chapters/interval_sieves}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,r'\noindent\textit{The endpoint product of sieves.}'+'\n'+'\n\n'.join(leads[1])+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==194','len(res)==206')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
js(V/'statements.json',list(docs.values()))
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## The endpoint product of sieves — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'ENDPOINT_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))

