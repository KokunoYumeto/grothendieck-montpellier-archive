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








F=H/'limits23';V=B/'records/limits23';anchor='records/independent_limits23/';stage=B/anchor;stage.mkdir(exist_ok=True)
import runpy
for file in F.iterdir():
 if file.is_file() and file.suffix in ('.py','.tsv','.json','.tex','.md','.txt','.bib'):
  shutil.copy2(file,stage/file.name)
body=(F/'compact_patterns.tex').read_text()+'\n\n'+(F/'positive_truncations.tex').read_text()
body=body.replace(r'''\paragraph{Minimum target sizes.}\label{par:compact-graph-minimum}
The two sizes are minimal over \(\mathbb Z\). Here is the complete
finite test.''',r'''\begin{proposition}[Minimum target sizes]\label{par:compact-graph-minimum}
For the ordered three-vertex path, the minimum target sizes for
integral affine equalizers of its three vertex maps and of its
two edge maps are respectively six and seven.
\end{proposition}
\begin{proof}
We test the corresponding rational and modular systems.''')
body=body.replace('the structural Ramsey theorem above.','the structural Ramsey theorem above.\n'+r'\end{proof}')
body=body.replace(r'\paragraph{The two comma categories.}\label{par:limits-typing}',r'''\begin{lemma}[The two comma categories]\label{par:limits-typing}
The ordinary finality test for \(f:X\to Y\) uses
\(y\downarrow f\). For an exterior object \(t'\) inducing the
presheaf \(H'\) on \(U'\), the comparison of the slice with
elements is \(U'/t'\simeq U'/H'\) over \(U'\).
\end{lemma}
\begin{proof}''')
body=body.replace('simplex preserves the homotopy type.','simplex preserves the homotopy type.\n'+r'\end{proof}')
body=body.replace('We treat the tests together.',r'\label{prop:limits-truncation-test:proof}We treat the tests together.')

E={x['eid']:x for j in ['comparison'] for x in rows(F/(j+'.tsv'))}
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv') if x['eid'] in E}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}


body=body.replace(r'\href{https://stacks.math.columbia.edu/tag/08ZU}{Stacks Project, Tag~08ZU}',r'\cite[Theorem~5.14.4, Tag 08ZU]{Stacks08ZU}').replace(r'\href{https://stacks.math.columbia.edu/tag/086J}{Stacks Project, Tag~086J}',r'\cite[Lemma~4.21.7, Tag 086J]{Stacks086J}')
j=body.index('Extensions exist by divisibility.');k=body.index("Zorn's lemma gives the extension.")+len("Zorn's lemma gives the extension.")
body=body[:j]+r'''Extensions exist since the circle group is divisible,
hence injective \cite[Lemma~15.55.1, Tag 01D7]{Stacks01D7}.'''+body[k:]
j=body.index('(Montpellier 134-5,');k=body.index(' concerns',j)
body=body[:j]+r'''\cite[Montpellier 134-5, Proposition~1(iii), typescript p.~214,
sheet~27, and Proposition~3, p.~227, sheet~40]{PursuingStacks134Limits}'''+body[k:]

ks=body
rx=r'\\begin\{(lemma|theorem|proposition|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
docs={}
for n,m in enumerate(re.finditer(rx,ks,re.S),211):
 env,title,label,st=m.groups()
 docs[n]=dict(n=n,label=label,title=title,env=env,statement=st.strip(),ids=[])

 docs[n]['ids']=[e for e,x in E.items() if x['label']==label]
 if n==219:docs[n]['ids']=['E:TOTEX2:OG:vertex-certificate','E:TOTEX2:OG:edge-certificate']
 assert docs[n]['ids'],(n,title,label)
assert len(docs)==13
inv,prov,tiers,events,integr=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv']]
assert (len(inv),len(tiers),len(integr))==(5257,559,241)
ic={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
old={x['id']:x for x in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open()) if x['id'] in E}

rec='records/limits23/COMPARISON.md';anchor='records/independent_limits23/'
notes=[];leads={1:[]};status=[];admitted={};hist={}
def source(e):
 k=old.get(e,idx[e])
 return e+' '+(' '.join(str(k.get(x,'')) for x in ['date','model','run']) if e in old else k['source'])

rl=anchor
byn=docs
labels={n:d['label'] for n,d in byn.items()};assert len(byn)==13
num={v:k for k,v in labels.items()}
place='Chapter 1, Section 1.21, Compact limits and finite patterns'
body=ks

scope={int(n):(refs,aim) for n,refs,aim in [l.split('|') for l in """211|T|On an index with common successors the compact inverse limit property is equivalent to a Ramsey test on finite patterns, even for infinite hom-sets.
212|TJ|The compact property alone gives exactness over every unital ring, with no directedness assumption.
213|L|Uniformly bounded nonempty finite presheaves on a quasi-filtered category have a compatible point.
214|E|Two colours on the vertices of each ordered hypergraph give a finite-valued diagram with empty limit over a countable total category. The fibre sizes are unbounded.
215|L|A smallest obstructing family on a total category stays pairwise distinct under every postcomposition and has no return arrow.
216|N|Finite ordered graphs and ordered directed relations have exact colimits over every unital ring.
217|N|The three point maps into an ordered path admit a signed equalizer on six vertices.
218|N|Two paths of distinct lengths between the same edges give an integral equalizer of the edge maps on seven vertices.
219|N|Six vertices for the point maps and seven for the edge maps are necessary for integral affine equalization of the ordered path.
220|GMP|The two comma tests use the source of the functor and the source of the presheaf, respectively.
221|IE|Among connected nonempty categories the implications from filteredness to exactness, totality and quasi-filteredness are all strict.
222|GI|On a connected nonempty total category either siftedness or preservation of a single positive level on abelian Eilenberg–Mac Lane diagrams detects filteredness.
223|QH|Preservation of one fixed positive truncation level is equivalent to filteredness of every universal covering category.""".splitlines()]}
refs={'Q':('Daniel Quillen','Quillen1973','Section 1, Proposition 1 p. 90 and Proposition 2 p. 92, transport and homotopies.'),
'I':('John R. Isbell','Isbell1968Exact','Section 1, pp. 569–571, integral finite relations.'),
'G':('Alexander Grothendieck','GrothendieckDerivateursIIEdition','II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23; via 1.37.'),
'E':('GPT-6 Astra (OpenAI), ChatGPT Pro mode; Claude Fable 5.2 (Anthropic), effort max','ExactTotal2026','Hexagon 2611.01026v1, Proposition 3.2, p. 7; Theorem 4.10 p. 13. For the strong embedding argument see also 1.75 and 1.76.'),
'C':('The Stacks Project Authors','Stacks002P','Tag 002P, Lemma 4.14.12, coequalizer formula.'),
'D':('The Stacks Project Authors','Stacks00DB','Tag 00DB, Lemma 10.8.8, directed colimits of modules.'),
'J':('The Stacks Project Authors','Stacks01D7','Tag 01D7, Lemma 15.55.1, injectivity and divisibility.'),
'M':('Nikolai Mnëv','Mnev2024Circular','Theorem 1, p. 3, simplicial realization as comparison only.'),
'W':('Charles Weibel','WeibelKBook','IV.3.5–3.7, chapter pp. 28–30; simplicial replacement via 1.27.')}

refs.update({'T':('The Stacks Project Authors','Stacks08ZU','Tag 08ZU, Theorem 5.14.4, Tychonoff theorem.'),'L':('The Stacks Project Authors','Stacks086J','Tag 086J, Lemma 4.21.7, the filtered finite-set test in its stated variance, and 1.213.'),'N':('Jan Hubička and Jaroslav Nešetřil','HNClosuresFx22','Corollary 4.3, p. 51, conventions pp. 3, 6. Structural Ramsey, not the new signed certificates or optimality.'),'M':('Alexander Grothendieck','GrothendieckDerivateursXII','Chapter XII, pp. 88–89, 157-3 PDF 139–140, edition 62–63.'),'P':('Alexander Grothendieck','PursuingStacks134Limits','134-5 pp. 214 and 227, Propositions 1(iii) and 3. Contrast only.'),'H':('Allen Hatcher','Hatcher2002','Theorems 4.32 pp. 366–367, 3B.6 p. 275, 4.57 pp. 393–394; Example 2.40 pp. 143–144.')})
for n,d in byn.items():
 if n==220:place='Chapter 1, Section 1.22, Filteredness and positive truncations'
 lab=labels[n];sourceset,aim=scope[n];ids=d['ids'];title=d['title'];statuskey='o'
 names,sources,loci=['; '.join(v) for v in zip(*(refs[k] for k in sourceset))]
 who=BASE+'interval22/limits23, derivation before comparison. For earlier exposure to related work see the first paragraph of '+rl+'BEFORE.md and '+rec+'. '
 what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
 inv.append(dict(row_id='B-PRINTED-LIM23-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status='proved',checks=WHO+' '+NOW+' targeted proof check. '+aim+' '+who+rec,credited_to=('ours; inherited work and exact dependencies: ')+names+'; comparison: '+rec,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=aim+' '+who+' '+', '.join(map(source,ids))+'. See the source distinctions in '+rec,read=rec+'; '+rl+'BEFORE.md; '+rl+'comparison.tsv. Only the stated human inputs are used.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d',scope=title,human_inputs_access='a: '+rec,basis=aim,search_record=rec))
 event(lab,';'.join(ids) or lab,'targeted proof check',aim+' '+rec)
 status.append(lab+'|'+statuskey+'|'+aim)
 notes.append('- '+what+' — proved. '+aim+' '+loci)
 leads[1].append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')

event(labels[219],';'.join(byn[219]['ids']),'computation or formal certificate','Dual field equations, enumeration and negative controls: '+anchor+'graphs.json, graphs.py.',BASE+'interval22, limits23')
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
  assert a['id']==x['integration_id'] and a['eid'] in (e,'') and a['action']=='keep'
  if not a['eid']:
   fn,q=idx[e]['statement_at'].split('/sections/')[-1].split(':')
   lo,hi=map(int,q.split('-'))
   loc=next(j['locator'] for j in a['source'] if j['ref']=='TotEx2Archive')
   assert 'sections/'+fn+', '+e[9:]+' (line ' in loc and lo<=int(re.search(r'\(line (\d+)\)',loc)[1])<=hi,(e,loc)
  integr.append(dict(row=i,source_id=e,integration_id=a['id'],result_number=g['library_number'],short_tag_in_library=g['as_tag'],printed_label=lab))
  hist[e]=dict(check=a['check'],locator=a['source'])
 if e in old:hist.setdefault(e,{})['earlier']=old[e]['checks']

 fname=anchor+'comparison.tsv'
 note=WHO+' '+NOW+' targeted comparison with the derivations and claims. '+rec+'. '+BASE+'interval22, '+fname+', key '+e+', '+idx[e]['statement_at']+'. '+reason
 cred=source(e)+'; '+x.get('source_locator',x.get('locator',''))+'; '+rec
 original.update(printed_label=lab,statement='\n'.join(printed[z]['statement'] for z in [lab]+alt),place=pr['place'],status=st,printed_components='; '.join([lab]+alt),checks=note,credited_to=cred,reason=reason,processing_state='mathematics admitted; production tracked separately')
 admitted[e]=dict(row=u,label=lab,status=st)
 event(lab,e,'targeted proof check',reason+' '+fname)
assert len(integr)==251 and len(admitted)==12
V.mkdir(exist_ok=True)

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



D=B/'chapters/compact_patterns.tex';updates[D]=body
q=B/'TOME_references.bib';assert 'Stacks08ZU' not in q.read_text()
updates[q]=q.read_text().rstrip()+'\n\n'+r"""@misc{Stacks08ZU, author={{The Stacks Project Authors}}, title={The Stacks Project: Tychonoff's theorem}, year={2026}, note={Theorem 5.14.4, Tag 08ZU}, url={https://stacks.math.columbia.edu/tag/08ZU}, keywords={verified}}
@misc{Stacks086J, author={{The Stacks Project Authors}}, title={The Stacks Project: Nonempty inverse limits}, year={2026}, note={Lemma 4.21.7, Tag 086J}, url={https://stacks.math.columbia.edu/tag/086J}, keywords={verified}}
@misc{PursuingStacks134Limits,author={Grothendieck, Alexander},title={Pursuing Stacks},year={1983},note={Montpellier 134-5, typescript pp. 214 and 227},url={https://grothendieck.umontpellier.fr/134-5.pdf},keywords={verified}}
"""
mk=r'\input{chapters/open_supports}'
edit(t,mk,mk+'\n'+r'\input{chapters/compact_patterns}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,r'\noindent\textit{Compact limits and positive truncations.}'+'\n'+'\n\n'.join(leads[1])+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==265','len(res)==275')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
js(V/'statements.json',list(docs.values()))
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Compact limits and positive truncations — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'LIMITS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))

