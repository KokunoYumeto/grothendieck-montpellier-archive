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








F=H/'coefficient23';V=B/'records/coefficient23';anchor='records/independent_coefficient23/';stage=B/anchor;stage.mkdir(exist_ok=True)
import runpy
for file in F.iterdir():
 if file.is_file() and file.suffix in ('.py','.tsv','.json','.tex','.md','.txt','.bib','.sha256','.sh','.in') or file.name=='humanlog':
  shutil.copy2(file,stage/file.name)
body=(F/'coefficient.tex').read_text()
E={x['eid']:x for j in ['receipt'] for x in rows(F/(j+'.tsv'))}
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv') if x['eid'] in E}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}

ks=body
rx=r'\\begin\{(lemma|theorem|proposition|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
docs={}
for n,m in enumerate(re.finditer(rx,ks,re.S),165):
 env,title,label,st=m.groups()
 docs[n]=dict(n=n,label=label,title=title,env=env,statement=st.strip(),ids=[])

 docs[n]['ids']=[e for e,x in E.items() if x['label']==label]
 if n==177:docs[n]['ids']=['E:TOTEX2:A:uniform-finite-coefficients']
 if n==179:docs[n]['ids']=['E:TOTEX2:A:P1-torsion','E:TOTEX2:B:P1-rational','E:TOTEX2:B:triple-question']
 assert docs[n]['ids'],n
assert len(docs)==24
inv,prov,tiers,events,integr=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv']]
assert (len(inv),len(tiers),len(integr))==(5211,513,205)
ic={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
old={x['id']:x for x in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open()) if x['id'] in E}

rec='records/coefficient23/COMPARISON.md';anchor='records/independent_coefficient23/'
notes=[];leads={1:[]};status=[];admitted={};hist={}
def source(e):
 k=old.get(e,idx[e])
 return e+' '+(' '.join(str(k.get(x,'')) for x in ['date','model','run']) if e in old else k['source'])

rl=anchor
byn=docs
labels={n:d['label'] for n,d in byn.items()};assert len(byn)==24
num={v:k for k,v in labels.items()}
place='Chapter 1, Section 1.19, Columns, cycles and changes of coefficients'
body=ks

scope={int(n):(credit,text) for n,credit,text in [x.split('|') for x in """165|W|For a row of differences the kernel augmentations measure the first two derived colimits of its action quotient.
166|I|For the transposed column, the quotient by all augmentations of simultaneous annihilators measures the obstruction in degree one.
167|I|With common successors in each component, testing a single relation of augmentation zero detects exactness over a nonzero commutative ring.
168|C|A zero class in an abelian colimit with common successors admits a finite presentation by differences at a single target.
169|I|On a quasi-filtered index, equality in the set colimit admits an affine equalizer. For equality in the abelian colimit the analogous test is equivalent to exactness.
170|G|Even on an exact total category the surjection from a set colimit of underlying sets to the underlying abelian colimit can fail to be injective.
171|G|Marking a generator of a Boolean algebra can destroy an equality upon passage to the additive colimit over the marked component.
172|W|The quotient by the sum of the two separate kernels has the same first obstruction as the simultaneous column on a total category.
173|W|For three arrows the obstruction measures the kernel on passing from cycles involving two colours to all cycles in the colimit.
174|C|An obstructing triple requires mixed cycles and at least two differences in every presentation of the indicated zero class.
175|EI|Among total categories, three arrows are necessary and sufficient to obstruct simultaneous affine equalization over each nonzero unital ring.
176|D|The rationals and all prime fields together detect exactness of abelian colimits on every small category.
177|W|Acyclicity of the overlying comma categories through degree one suffices for the derived comparison through degree one.
178|DQ|Uniformly bounded finite values force vanishing in degree one on a quasi-filtered category and in every positive degree on a total category.
179|D|Even agreement in degree one with an obstructing column can be impossible for diagrams built by the specified operations on permutation modules.
180|D|A finite filtered example has torsion of order three in a column, ruling out membership in the permutation class over the integers.
181|D|An automorphism obstructs membership even for a torsion-free integral column and its rationalization on a filtered category.
182|E|A loose path of length three can be attached strongly without assuming its pair of endpoints strong.
183|E|In every loose cycle of length at least four, each point and each edge is strong.
184|EQ|Attaching loose paths to a common centre defines an endofunctor with natural maps from the identity and a constant.
185|Q|The category of elements contracts for every quotient of the binary action in the full predimension examples.
186|EW|The binary kernel has only the augmentation in its colimit, in contrast to the protected cycles of the stage construction.
187|IJ|A finite number of colours depending on the pattern suffices for integral affine equalization even with infinite hom-sets.
188|M|Independent linear and cyclic orders give a simply connected category with infinite cyclic second homology. Five arrows obstruct simultaneous equalization over all nonzero unital rings.""".splitlines()]}
refs={'Q':('Daniel Quillen','Quillen1973','Section 1, Proposition 1 p. 90 and Proposition 2 p. 92, transport and homotopies.'),
'I':('John R. Isbell','Isbell1968Exact','Section 1, pp. 569–571, integral finite relations.'),
'G':('Alexander Grothendieck','GrothendieckDerivateursIIEdition','II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23; via 1.37.'),
'E':('GPT-6 Astra (OpenAI), ChatGPT Pro mode; Claude Fable 5.2 (Anthropic), effort max','ExactTotal2026','Hexagon 2611.01026v1, Proposition 3.2, p. 7; Theorem 4.10 p. 13. For the strong embedding argument see also 1.75 and 1.76.'),
'C':('The Stacks Project Authors','Stacks002P','Tag 002P, Lemma 4.14.12, coequalizer formula.'),
'D':('The Stacks Project Authors','Stacks00DB','Tag 00DB, Lemma 10.8.8, directed colimits of modules.'),
'J':('The Stacks Project Authors','Stacks01D7','Tag 01D7, Lemma 15.55.1, injectivity and divisibility.'),
'M':('Nikolai Mnëv','Mnev2024Circular','Theorem 1, p. 3, simplicial realization as comparison only.'),
'W':('Charles Weibel','WeibelKBook','IV.3.5–3.7, chapter pp. 28–30; simplicial replacement via 1.27.')}
for n,d in byn.items():
 lab=labels[n];sourceset,aim=scope[n];ids=d['ids'];title=d['title'];statuskey='r' if n in [167,169,177,187,188] else 'o'
 names,sources,loci=['; '.join(v) for v in zip(*(refs[k] for k in sourceset))]
 who=BASE+'deterministic22, separate same-model derivations before proof comparison. Exposure to prior dependencies and the proof content in some numeric entries is detailed in '+rl+'BLIND.md and '+rec+'. '
 what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
 inv.append(dict(row_id='B-PRINTED-CF23-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status='proved',checks=WHO+' '+NOW+' targeted proof check. '+aim+' '+who+rec,credited_to=('ours; inherited work and exact dependencies: ')+names+'; comparison: '+rec,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=aim+' '+who+' '+', '.join(map(source,ids))+'. See the source distinctions in '+rec,read=rec+'; '+rl+'source_matches.tsv; '+rl+'receipt.tsv. Only the stated human inputs are used.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d',scope=title,human_inputs_access='a: '+rec,basis=aim,search_record=rec))
 event(lab,';'.join(ids) or lab,'targeted proof check',aim+' '+rec)
 status.append(lab+'|'+statuskey+'|'+aim)
 notes.append('- '+what+' — proved. '+aim+' '+loci)
 leads[1].append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')


for n,d in byn.items():
 who=BASE+'deterministic22; see BLIND.md for the statement inputs and earlier adjacent reading.'
 if n in (178,185):event(labels[n],';'.join(d['ids']),'independent re-proof','Reproved from the statement and listed dependencies before comparison. See '+anchor+'BLIND.md and receipt.tsv.',who)
 if n in (171,173,175,178,180,181,182,183,184,185,186,188):event(labels[n],';'.join(d['ids']),'computation or formal certificate','Finite controls only. See '+anchor+'checks.json, checks.py and certificate_sources.tsv.',who)
match={k['eid']:k for k in rows(F/'matches.tsv')}
printed={x['source_id']:x for x in inv if x['source']=='printed statement'}
for e,x in E.items():
 u=x['row_id'];original=ic[e];assert original['row_id']==u
 lab=x['label'];pr=printed[lab]
 alt=x.get('related_labels','').split(',') if x.get('related_labels') else []
 reason=x['reason']+' '+x['comparison']+' '+x['status']+'.'
 assert original['status']==''
 st='proved';assert x['status'].startswith('proved')
 if match[e]['line_in_STACKS_INTEGRATION']:
  i=int(match[e]['line_in_STACKS_INTEGRATION']);a=si[i];g=lib[e]
  assert a['id']==x['integration_id'] and a['eid'] in (e,'') and a['action']=='keep'
  if not a['eid']:
   fn,q=x['statement_at'].split('/sections/')[-1].split(':')
   lo,hi=map(int,q.split('-'))
   loc=next(j['locator'] for j in a['source'] if j['ref']=='TotEx2Archive')
   assert 'sections/'+fn+', '+e[9:]+' (line ' in loc and lo<=int(re.search(r'\(line (\d+)\)',loc)[1])<=hi,(e,loc)
  integr.append(dict(row=i,source_id=e,integration_id=a['id'],result_number=g['library_number'],short_tag_in_library=g['as_tag'],printed_label=lab))
  hist[e]=dict(check=a['check'],locator=a['source'])
 if e in old:hist.setdefault(e,{})['earlier']=old[e]['checks']

 fname=anchor+'receipt.tsv'
 note=WHO+' '+NOW+' targeted comparison with the derivations and claims. '+rec+'. '+BASE+'deterministic22, '+fname+', key '+e+', '+idx[e]['statement_at']+'. '+reason
 cred=source(e)+'; '+x['AI_source']+'; '+x['human_bibliography']+'; '+rec
 original.update(printed_label=lab,statement='\n'.join(printed[z]['statement'] for z in [lab]+alt),place=pr['place'],status=st,printed_components='; '.join([lab]+alt),checks=note,credited_to=cred,reason=reason,processing_state='mathematics admitted; production tracked separately')
 admitted[e]=dict(row=u,label=lab,status=st)
 event(lab,e,'targeted proof check',reason+' '+fname)
assert len(integr)==224 and len(admitted)==23
V.mkdir(exist_ok=True)

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



D=B/'chapters/coefficient.tex';updates[D]=body
q=B/'TOME_references.bib';assert 'Mnev2024Circular' not in q.read_text()
updates[q]=q.read_text().rstrip()+'\n\n'+(F/'sources.bib').read_text()
for tag,title,loc in [('002P','Colimits by coproducts and coequalizers','4.14.12'),('00DB','Exactness of directed colimits','10.8.8'),('01D7','Injective abelian groups','15.55.1')]:
 updates[q]+='\n@misc{Stacks'+tag+', author={{The Stacks Project Authors}}, title={The Stacks Project: '+title+'}, year={2026}, note={Lemma '+loc+', Tag '+tag+'}, url={https://stacks.math.columbia.edu/tag/'+tag+'}, keywords={verified}}\n'
 target=r'(\href{https://stacks.math.columbia.edu/tag/'+tag+r'}{Stacks Project, Tag~'+tag+'})'
 assert target in updates[D]
 updates[D]=updates[D].replace(target,r'\cite[Tag~'+tag+']{Stacks'+tag+'}')
mk=r'\input{chapters/compact_convex}'
edit(t,mk,mk+'\n'+r'\input{chapters/coefficient}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,r'\noindent\textit{Columns, cycles and changes of coefficients.}'+'\n'+'\n\n'.join(leads[1])+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==228','len(res)==247')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
js(V/'statements.json',list(docs.values()))
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Columns, cycles and changes of coefficients — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'COLUMN_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))

