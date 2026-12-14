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








F=H/'asph23';V=B/'records/asph23';anchor='records/independent_asph23/';stage=B/anchor;stage.mkdir(exist_ok=True)
import runpy
for file in F.iterdir():
 if file.is_file() and file.suffix in ('.py','.tsv','.json','.tex','.md','.txt','.bib'):
  shutil.copy2(file,stage/file.name)
body=(F/'asphericity_tests.tex').read_text()
W=B/'chapters/weights_excision.tex';weights=runpy.run_path(str(F/'adjust.py'))['extend_truncation'](W.read_text())
Fence=B/'chapters/strict_retractions.tex';fence=runpy.run_path(str(F/'adjust.py'))['extend_fence'](Fence.read_text())
E={x['eid']:x for j in ['comparison'] for x in rows(F/(j+'.tsv'))}
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv') if x['eid'] in E}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}

ks=body

start=r'These are fundamental localizers.'
part=weights[weights.index(start):weights.index(r'\begin{proposition}[Components and fundamental groups]')]
weights=weights.replace(part,'').replace(r'\paragraph{Truncation localizers.}\label{par:truncation-relative}'+'\n','').replace('The variance matters even for the fork.',r'''The variance matters even for the fork.
We recall the verification of the localizer axioms in
Lemma~\ref{par:truncation-relative}.''')
i=body.index(r'\begin{proposition}[Final images')
body=body[:i]+r'''\begin{lemma}[Truncation localizers]\label{par:truncation-relative}
For every integer \(n\geq0\), equivalences on components and on
all based homotopy groups through degree \(n\) form a fundamental
localizer \(W_n\). Its aspherical categories are precisely those
with nonempty \(n\)-connected classifying space.
\end{lemma}
\begin{proof}
'''+part[len(start):].strip()+'\n'+r'\end{proof}'+'\n\n'+body[i:]
body=body.replace(r'''\paragraph{Fixed points and exact abelian colimits.}
\label{par:fixed-point-exactness}''',r'''\begin{proposition}[Fixed points and exact abelian colimits]
\label{par:fixed-point-exactness}
For a small nonempty connected category, exactness of abelian
colimits implies the fixed-point property for every nonempty
connected action. The converse is false.
\end{proposition}
This is the correction of Ad\'amek, Koubek and Reiterman
\cite[\S A.4, p.~370]{AKR1981Action}.''')

ks=body
rx=r'\\begin\{(lemma|theorem|proposition|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
docs={}
for n,m in enumerate(re.finditer(rx,ks,re.S),152):
 env,title,label,st=m.groups()
 docs[n]=dict(n=n,label=label,title=title,env=env,statement=st.strip(),ids=[])

 docs[n]['ids']=[e for e,x in E.items() if x['label']==label]
 assert docs[n]['ids']
assert len(docs)==11
inv,prov,tiers,events,integr=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv']]
assert (len(inv),len(tiers),len(integr))==(5198,500,194)
ic={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
old={x['id']:x for x in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open()) if x['id'] in E}

rec='records/asph23/COMPARISON.md';anchor='records/independent_asph23/'
notes=[];leads={1:[]};status=[];admitted={};hist={}
def source(e):
 k=old.get(e,idx[e])
 return e+' '+(' '.join(str(k.get(x,'')) for x in ['date','model','run']) if e in old else k['source'])

rl=anchor
byn=docs
labels={n:d['label'] for n,d in byn.items()};assert len(byn)==11
num={v:k for k,v in labels.items()}
place='Chapter 1, Section 1.17, Tests for total asphericity'
body=ks


fence=fence.replace(r'one of the two objects is finite.',r'''one of the two objects is finite. Indeed the infinite fence on
the natural numbers, with arrows from each even vertex to its
immediate neighbours, realizes to a contractible space. Its identity
admits no finite zigzag to a constant, and the fence is not totally
\(W_\infty\)-aspherical.''')
scope={int(n):(credit,text) for n,credit,text in [x.split('|') for x in r"""152|Q|A mapping cylinder covered by two full sieves computes a one-point extension as a homotopy pushout. In the comma over the added point only the diagonal triples map to the last object.
153|G|Under the full square axiom, asphericity in the generated cosieve is equivalent to membership in the localizer after every change of complement. Testing the reached points suffices.
154|LC|The relative localizer axiom for truncations follows by comparing the two realizations of a bisimplicial category of strings.
155|CQ|When the two-sphere is aspherical, final functors preserve asphericity, so totality and asphericity agree on all small categories.
156|CG|For all presheaves the converse from totality to totality of the elements holds exactly when the two-sphere is aspherical.
157|CG|In this range either class of generalized Dwyer sieves composes precisely when every nonempty category is aspherical.
158|GY|The restricted Yoneda functor on the generated cosieve takes values in the ind-category exactly for filtered reached slices. Even the total weak sieve condition does not imply this test.
159|O|The three-label idempotent example gives a discretely flat strict sieve that is neither total nor equipped with an ind-right adjoint.
160|A|A unitized nonempty rectangular band is filtered or totally aspherical for weak equivalences or nonzero homology coefficients exactly when it has one column.
161|A|A natural endomorphism of a connected nonempty action of a weakly total category fixes a label somewhere. Invariant signed mass needs an additional transport argument.
162|AB|On a connected index the fixed-point property for connected representations is strictly weaker than exactness of abelian colimits.""" .splitlines()]}


refs={'Q':('Daniel Quillen','Quillen1973','Section 1, Theorem A p. 93 and its comma dual.'),
'G':('Alexander Grothendieck','GrothendieckDerivateursXII','Chapter XII, manuscript pp. 84–85, Montpellier 157-3, scans 135–136, Proposition 7 and its corollary.'),
'C':('Denis-Charles Cisinski','Cisinski2006','Corollary 9.2.15, p. 369; Proposition 9.2.17(a)–(b), pp. 369–370.'),
'O':('Philip Hackney, Viktoriya Ozornova, Emily Riehl and Martina Rovelli','HORR2022','Theorem 1.6 p. 9, for the previous comparison to discrete flatness.'),
'L':('Jacob Lurie','Lurie2009HigherTopos','Higher Topos Theory, Proposition 5.5.6.18, p. 497 of the 9 April 2017 PDF.'),
'Y':('The Stacks Project Authors','StacksYoneda','Categories, Lemma 4.3.5, Tag 001P; filtered criterion via prop:actions-flat-extension.'),
'A':('Jiří Adámek, Václav Koubek and Jan Reiterman','AKR1981Action','A.2 and A.4, pp. 368–370; correction and comparison in C.1 and C.2, pp. 384–389.'),
'B':('Jiří Adámek and Jan Reiterman','AdamekReiterman1976','Section II.3, p. 100; the reverse implication is incorrect.') }
for n,d in byn.items():
 lab=labels[n];sourceset,aim=scope[n];ids=d['ids'];title=d['title'];statuskey='k' if n==162 else ('r' if n in (153,154,155,156,157,158,161) else 'o')
 names,sources,loci=['; '.join(v) for v in zip(*(refs[k] for k in sourceset))]
 who=BASE+'interval22/asph23, same-model targeted derivation and source comparison, disclosed prior exposure. Input scope, partial attempts, corrections and supplement: '+rl+'READ_ME.md and '+rec+'. '
 what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
 inv.append(dict(row_id='B-PRINTED-ASPH23-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status='proved' if n!=162 else 'known, cited',checks=WHO+' '+NOW+' targeted proof check. '+aim+' '+who+rec,credited_to=('ours; inherited work and exact dependencies: ' if n!=162 else '')+names+'; comparison: '+rec,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=aim+' '+who+' '+', '.join(map(source,ids))+'. See the source distinctions in '+rec,read=rec+'; '+rl+'proofs.tsv; '+rl+'comparison.tsv. Only the stated human inputs are used.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d' if n!=162 else 'a',scope=title,human_inputs_access='a: '+rec,basis=aim,search_record=rec))
 event(lab,';'.join(ids) or lab,'targeted proof check' if n!=162 else 'used and rechecked in this run',aim+' '+rec)
 status.append(lab+'|'+statuskey+'|'+aim)
 if n==162:continue
 notes.append('- '+what+' — proved. '+aim+' '+loci)
 leads[1].append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')


events.extend(rows(F/'events.tsv'))
printed={x['source_id']:x for x in inv if x['source']=='printed statement'}
for m in re.finditer(rx,fence,re.S):
 env,title,lab,st=m.groups()
 if lab=='prop:rigid-stage':
  pr=printed[lab];pr['statement']=st.strip()
  pr['checks']+=' '+WHO+' '+NOW+' enlarged scope and checked again with '+rec+'.'
  for v in prov:
   if '['+lab+']' in v['statement']:
    v['new_and_whose']+=' Infinite fence and failure of totality: '+rec+'. '+NOW+'.'
for e,x in E.items():
 u=x['row_id'];original=ic[e];assert original['row_id']==u
 lab=x['label'];pr=printed[lab]
 alt=x.get('related_labels','').split(',') if x.get('related_labels') else []
 reason=x['scope']+' '+x['reason']+' '+x.get('comparisons',x.get('prior_assessment',''))
 assert original['status']==''
 st=x['status']
 if u=='B-04466':event(lab,e,'refuted','The reverse implication in Adámek and Reiterman 1976, II.3, p.100, is false. See Adámek, Koubek and Reiterman 1981, A.4, p.370 and par:fixed-point-exactness.')
 if x.get('integration_line'):
  i=int(x['integration_line']);a=si[i];g=lib[e]
  assert a['id']==x['integration_id'] and a['eid']==e and a['action']=='keep'
  integr.append(dict(row=i,source_id=e,integration_id=a['id'],result_number=g['library_number'],short_tag_in_library=g['as_tag'],printed_label=lab))
  hist[e]=dict(check=a['check'],locator=a['source'])
 if e in old:hist.setdefault(e,{})['earlier']=old[e]['checks']

 fname=anchor+('SA32.tsv' if e.startswith('E:SA32') else 'comparison.tsv')
 note=WHO+' '+NOW+' targeted comparison with the derivations and claims. '+rec+'. '+BASE+'interval22, '+fname+', key '+e+', '+idx[e]['statement_at']+'. '+reason
 cred=source(e)+'; '+x.get('source_locator',x.get('locator',''))+'; '+rec
 if u=='B-04466':cred+='; Jiří Adámek, Václav Koubek and Jan Reiterman 1981'
 original.update(printed_label=lab,statement='\n'.join(printed[z]['statement'] for z in [lab]+alt),place=pr['place'],status=st,printed_components='; '.join([lab]+alt),checks=note,credited_to=cred,reason=reason,processing_state='mathematics admitted; production tracked separately')
 admitted[e]=dict(row=u,label=lab,status=st)
 event(lab,e,'targeted proof check' if u!='B-04466' else 'used and rechecked in this run',reason+' '+fname)
assert len(integr)==203 and len(admitted)==13
V.mkdir(exist_ok=True)

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



D=B/'chapters/asphericity_tests.tex';updates[D]=body;updates[W]=weights;updates[Fence]=fence
q=B/'TOME_references.bib';assert 'AdamekReiterman1976' not in q.read_text()
updates[q]=q.read_text().rstrip()+'\n\n'+(F/'addition.bib').read_text()
mk=r'\input{chapters/predimension}'
edit(t,mk,mk+'\n'+r'\input{chapters/asphericity_tests}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,r'\noindent\textit{Tests for total asphericity.}'+'\n'+'\n\n'.join(leads[1])+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==217','len(res)==226')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
js(V/'statements.json',list(docs.values()))
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Tests for total asphericity — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'ASPHERICITY_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))

