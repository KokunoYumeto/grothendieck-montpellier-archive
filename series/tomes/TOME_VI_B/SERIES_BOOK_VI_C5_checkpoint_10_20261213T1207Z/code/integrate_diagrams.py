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
dest=B/'chapters/diagrams.tex'
assert not dest.exists()
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==4975 and len(tiers)==277
idx={x['source_id']:x for x in inv if x['source']=='index'}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
def link(eid):
 a=lib[eid];return r'\resultslibrary{'+a['library_number']+'}{'+a['url'].replace('#',r'\#')+'}'


body=(R/'assembly.tex').read_text()

editor=R.parent/'independent_diagram_editor'
page=(editor/'page_commentary.tex').read_text()
def rep(x,y):
 global page
 assert page.count(x)==1,x;page=page.replace(x,y)
def his(key,near):
 rep(near,'\\hispassage{'+key+'}\n\n'+near)
his('vii-two-comparisons','For the left arrow Grothendieck')
his('vii-associativity','After the choice of padding')
his('vii-external-hom','The question about invariance returns')
his('vii-interval','The star on')
his('vii-translation','The argument about translation by two')
his('ix-comparison','The parenthesis on')
his('ix-adjunction','The notation recalled on')
his('ix-loop-test',r'On \href{https://grothendieck.umontpellier.fr/157-3.pdf\#page=25}{IX,')
his('ix-path-fibre',r'At \href{https://grothendieck.umontpellier.fr/157-3.pdf\#page=26}{IX,')
hisids=set(re.findall(r'\\hispassage\{([^}]+)\}',page))
passages=rows(B/'HIS_PASSAGES.tsv')
assert not set(q['id'] for q in passages)&hisids
for x in rows(R.parent/'independent_pagecheck_vii_ix/HIS_PASSAGES.tsv'):
 if x['id'] in hisids:passages.append(x)
assert hisids<={x['id'] for x in passages}
rep('The full subcategory \\(\\mathrm{Hot}_0\\) on',r'''The full subcategory \(\mathrm{Hot}_0\) on''')
rep('For the comparison proposed at',r'''\begin{proposition}[Components over a preorder]
\label{prop:diagram-preorder}
Let \(t\mapsto C_t\) be a contravariant diagram of categories on
\(T\) and \(C\) its fibred construction. Denote the induced
ind-object of \(\mathcal H\) by \(H_C\) when it exists on the
opposite of the reachability preorder. For the comparison proposed at''')
rep('Indeed the relations on components',r'''For finite \(S\) this set is \(\mathcal H(S,C_\infty)\),
where \(C_\infty\) is the filtered colimit along the chosen sequence.
\end{proposition}
\begin{proof}
Indeed the relations on components''')

rep(r'\(\pi_0 C=\pi_0 C_\infty=\pi_0 H_C\). The question on',r'''\(\pi_0 C=\pi_0 C_\infty=\pi_0 H_C\).
\end{proof}
The question on''')
rep(r'The right arrow is a weak equivalence. Write',r'''\begin{proposition}[Which leg cofinality controls]
\label{prop:diagram-leg}
The right arrow is a weak equivalence and induces an equivalence
from the localization at cartesian arrows. The left arrow need not
be a weak equivalence even when the reachability preorder is a point.
\end{proposition}
\begin{proof}
Write''')
rep('the extra base hypotheses considered on', 'the extra base hypotheses considered on')
rep('% C-SA32-400006',r'''\end{proof}
% C-SA32-400006''')
rep(r'The adjunction on',r'''\begin{proposition}[A represented group law]
\label{prop:diagram-represented-law}
The adjunction on''')
rep('in the localization. When the requisite finite products exist',r'''in the localization. With finite products the loop representative
is a group object, and with finite coproducts the suspension
representative is a cogroup object.
\end{proposition}
\begin{proof}
Naturality of the representing maps in the unrepresented variable
defines the functor on representatives uniquely by Yoneda
\cite{StacksYoneda}. Uniqueness gives composition and identities.
When the requisite finite products exist''')
rep('This only uses representability. The proposed',r'''This only uses representability.
\end{proof}
The proposed''')

rep('two distinct endomorphisms of the larger object and both','two distinct endomorphisms of the larger object and both')
body+= '\n'+page+'\n'
body=body.replace(r'\(L_X=M^X[(W^X)^{-1}]\)',r'\(L_X=\mathcal M^X[W_X^{-1}]\)').replace(r'of \(M\), and set',r'of \(\mathcal M\), and set').replace(r'in \(M\)',r'in \(\mathcal M\)').replace(r'for \(M\) the face',r'for \(\mathcal M\) the face').replace(r'to \((M,W)\)',r'to \((\mathcal M,W)\)').replace(r'with \((M,W)\)',r'with \((\mathcal M,W)\)')
body=body.replace(r'infinity-categorical sense',r'\(\infty\)-categorical sense')
pk=get_pk=(R.parent/'independent_two_letters/comparison.tex').read_text()
pk=pk[pk.index(r'\paragraph{A single map'):].replace(r'\paragraph{A single map to a wedge, after comparison.}',r'\paragraph{An injective comparison for a wedge.}')
body=body.replace(r'\paragraph{An embedding with an acyclic vertex subgroup.}',pk+'\n'+r'\paragraph{An embedding with an acyclic vertex subgroup.}')
body=body.replace('Graph of groups','Graph of groups')
body=body.replace(r'\\('+ 'F', r'\\('+'F')
body=body.replace('and give the same category on','and give the same category on')

ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==16,len(ms)
human={
 'C':('Cisinski','Cisinski2006','Corollaries 4.2.19 and 4.2.22 pp. 187–188; Theorem 5.2.12 p. 224; Proposition 2.3.20 pp. 116–117.'),
 'D':('Cisinski','Cisinski1999Dwyer','Lemma 4 and Proposition 2 p. 231.'),
 'T':('Thomason','Thomason1980','Proposition 2.4 p. 310; Theorem 4.9 p. 321.'),
 'B':('Chachólski and Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9 pp. 59–63.'),
 'Q':('Quillen','Quillen1973','Proposition 2 and Corollary 1 p. 92; Theorem A p. 93.'),
 'K':('Hovey','Hovey1999','Definition 1.2.4 pp. 8–9, Corollary 1.2.6 p. 11; Theorem 1.2.10 p. 13; Lemma 3.1.8 p. 77; Theorems 3.6.5 and 3.6.7 pp. 98–99.'),
 'R':('Raptis','Raptis2010Posets','Theorem 2.6 p. 217, Remark 4.9 p. 224; cosimplicial resolution.'),
 'S':('Schwede','Schwede2019Orbispaces','Construction 1.2 pp. 7–9 and Theorem 1.5 p. 10.'),
 'L':('Lurie','Lurie2009HigherTopos','Remark 1.2.2.5 p. 33, Corollary 4.2.1.8 p. 201, Lemma 4.2.4.3 proof p. 212, Corollary 4.4.4.9 p. 247, Proposition 5.1.3.2 p. 260.'),
 'A':('Lurie','LurieHA2017','Remark 1.1.2.8 and following display p. 24, Remark 1.3.4.2 p. 108, Propositions 1.3.4.20 and 1.3.4.25 pp. 117 and 119.'),
 'F':('Hatcher','Hatcher2002','Theorem 1B.11 and Examples 1B.12–13 pp. 92–95; Theorems 4.32 p. 366 and 4.57 pp. 393–394.'),
 'J':('Dror Farjoun','DrorFarjoun2004','Section 4.2, p. 15.'),
 'P':('Higman, Neumann and Neumann via Panagopoulos','Panagopoulos2008','Theorem 4.7 p. 233; integer-indexed relators.'),
 'E':('Grothendieck and Verdier','SGA4IAction','Exposé I, Proposition 2.8 pp. 15–16, formula (8.2.5.1) p. 72, Corollary 8.9.3 pp. 111–112.'),
 'I':('The Stacks Project Authors','StacksFiltered002W; StacksInd05PW','Categories Lemma 4.19.2, Tag 002W; Remark 4.22.4, Tag 05PW.'),
 'O':('Hovey','Hovey1999','Definition 6.1.1 and Lemma 6.1.2 p. 148, Corollary 6.1.6 p. 151.'),
 'N':('Lurie','Lurie2009HigherTopos','Proposition 6.1.2.11 pp. 436–437, Definition 7.2.2.1 p. 571.'),
 'H':('Dwyer and Kan','DwyerKan1980Calculating; DwyerKan1980Simplicial','Calculating §2.1, Proposition 2.2 p. 19, Propositions 3.1 and 3.3 pp. 20–21; Simplicial Localization §3.4 p. 272, Closure Lemma 5.1 p. 274.'),
 'V':('Hinich','Hinich2015DK','Sections 1.1.2–3 pp. 4–5 and Proposition 1.2.1 p. 6, applied after saturation.'),
 'G':('Grothendieck','GrothendieckDiagrams','Montpellier 157-2, V ms. 35–52 and VII ms. 99–156; 157-3, IX ms. 9–25. Pinpoint links beside each application.'),
 'Y':('The Stacks Project Authors','StacksYoneda','Lemma 4.3.5, Tag 001P.')}
spec=[
 ('k','CBQ','Nerve equivalences form the minimal fundamental localizer. Relative slices suffice to identify naturally transformed functors.'),
 ('k','TDCRK','The subdivision cylinder realizes the precise equivalence relation on functors with replaced source and target.'),
 ('o','SRK','A single finite source and countable fibrant target can fail both the component comparison and fibrancy of the functor category.'),
 ('r','QGK','For a single arrow evaluation gives the correct total space; an endpoint fibre can still be wrong.'),
 ('r','CBGF','A genuine filtered colimit has the type of the total category. Isomorphic diagrams of homotopy types can give colimits with fundamental groups of different sizes.'),
 ('r','LAG','With rectification on the shapes in use, the external hom between constants is represented by the derived mapping space.'),
 ('o','FL','One group of successor cardinality makes the set of coherent classes strictly larger than the set of strict classes whenever a mapping space has a nonzero higher group.'),
 ('o','PFJL','A fixed group on two generators detects higher homotopy by at least continuum many classes and tests every presentation of size less than the continuum.'),
 ('r','QIEG','Finite products and the ordinary component category pass through the indicated functors, but restricted sets of tests do not reflect equality or invertibility.'),
 ('r','IG','The initial finite segments of the natural numbers have a colimit in the homotopy category without defining a constant ind-object.'),
 ('r','GY','Five arrows suffice for the pointed representability and external hom tests before finite products are imposed.'),
 ('r','ANOK','The two derived mapping formulas agree on loop multiplication; a cofibration alone cannot replace the first weak equivalence.'),
 ('k','HVAC','Kan replacement of the hammock complexes gives coherent composition and presents the relative localization without a comparison to a prescribed path colimit.'),
 ('r','IG','The components of the total category of fibrewise functors are the indicated colimit on the reachability preorder.'),
 ('r','CBG','The restricted sequence gives the specified localization at cartesian arrows; preorder cofinality alone cannot compare it to the whole base.'),
 ('k','YEG','The representing isomorphisms give the adjunction and transfer the group and cogroup laws whenever the relevant products exist.')]
original={}
parts={}
def c(k,n,why,*others):
 e='E:CATHOT:'+k
 original[e]=(n,why)
 if others:parts[e]=list(others)
c('A.2',130,'The over-slice convention makes the cylinder projection a weak equivalence for every such localizer. Its two sections agree in the localization.')
c('A.5',131,'The precise cylinder is stated by Raptis. His Remark 4.9 occurs twice consecutively in the supplied proof; one attribution suffices.')
c('A.6',132,'Both proposed universal properties of a fibrant target fail. One pair realizes both failures, and the two separate witnesses remain. Replace the source as well and use the subdivision cylinder.',131)
c('E.8',134,'Only actual diagrams have this projection. The two uncountable-index diagrams have isomorphic images on homotopy classes but inclusions with different colimit groups.')
c('E.9',135,'The representing space is computed conditionally. The two group tests show that one can dispense with the additional countable path hypothesis when the comparison holds on all small shapes.',136,137)
c('E.10',133,'Evaluation compares the total spaces for a single arrow. Its strict endpoint fibre need not be derived. The same finite source supplies both failures in the arbitrary-source part.',132,131)
c('E.11',138,'The loss at the level of sets invalidates a general inference, not the geometric conclusion. See the separate comparison for the actual path construction.')
c('E.12',138,'The second map of IX ms. 9–10 is restricted Yoneda by type. Products and components pass forward. The negative full-faithfulness answer includes the ind-extension.')
c('E.13',139,'The refutation concerns the universal necessity claim only. The parenthesis at IX ms. 10 is qualified and specific to a proposed system. A nonstationary discrete system supplies the counterexample.')
c('E.14',140,'The finite example refutes the proposed obstruction for the tests alone; IX ms. 22–23 raises a doubt, not a theorem. The later finite-product hypothesis does force triviality.')
c('E.15',141,'The two representabilities follow from the same simplicial diagram. A path-object guarantee needs a weak equivalence, although a single fibre can accidentally agree.')
c('E.19',142,'The ordinary and coherent localizations use different comparison results. Saturation is justified before invoking the coherent theorem. No raw path-colimit comparison follows.')
components={}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,130)};notes=[];leads=[];status=[];admitted={}
rec='records/diagrams/COMPARISON.md'
for n,m in enumerate(ms,130):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-130];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a[0]==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/diagrams/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 for eid in ids:
  assert not idx[eid]['status']
  _,reason=original[eid];details=dict(data,reason=reason)

  ks=parts.get(eid,components.get(n,[]))
  details['printed_components']='; '.join([label]+[labels[k] for k in ks])
  if ks:details['statement']+='\n'+'\n'.join(ms[k-130][4].strip() for k in ks)
  if eid=='E:CATHOT:E.8': details['status']='proved'
  if eid in {'E:CATHOT:A.6','E:CATHOT:E.13','E:CATHOT:E.14'}:
   details['status']='false as stated, with the counterexample and the corrected statement'
   details['reason']+=' This verdict concerns the universal affirmative reading, not the proved negative statement or past uncertainty.'
   event(label,eid,'refuted, with the refined statement’s id','Universal affirmative reading excluded at '+label+'. '+reason)
  if eid in old:details['checks']+=' Inherited record: '+json.dumps(old[eid].get("checks"),ensure_ascii=False)
  details['checks']+=' '+reason
  idx[eid].update(details);admitted[eid]=dict(row=idx[eid]['row_id'],label=label,status=details['status'])
  event(label,eid,'targeted proof check',reason+' Printed at '+label+'.')

 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 credit+=BASE+'Independent same-model checks where recorded separately in CHECK_EVENTS.tsv. '
 credit+='Earlier AI material: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')







def oldresult(eid,labs,reason,verdict='proved',replacement=None):
 records={r['printed_label']:r for r in inv if r['source']=='printed statement'}
 src=idx[eid];assert not src['status'],eid
 lab=labs[0];u=records[lab]
 src.update(printed_label=lab,printed_components='; '.join(labs),statement=replacement or '\n'.join(records[l]['statement'] for l in labs),place='Chapter 4, Which comparisons the manuscript requires; '+u['place'],status=verdict,checks=WHO+' '+NOW+' targeted proof check. '+reason+' See '+rec,credited_to='See the human sources and separate model credit of '+', '.join(labs)+'; manuscript locators in the printed concordance.',reason=reason,processing_state='judged on the specifically indicated reading')
 admitted[eid]=dict(row=src['row_id'],label=lab,status=verdict)
 event(lab,eid,'refuted, with the refined statement’s id' if verdict.startswith('false') else 'targeted proof check',reason+' Printed at '+lab+'.')
false='false as stated, with the counterexample and the corrected statement'
oldresult('E:CATHOT:E.1',['prop:relations-local','prop:relations-unit','prop:relations-ind','cor:lg-k2','prop:diagram-cylinder','prop:bounded-patches-representation','prop:relations-descend'],'V ms. 37–44: adjunction results are formal under their hypotheses; for each category a local replacement exists exactly for 1-types. Every small category admits a fibrant replacement. The bounded-source representative and the descent of an invariant ind-presheaf are separate assertions.')
def cut(first,stop):
 assert first in page and stop in page,first
 return page[page.index(first):page.index(stop,page.index(first))].strip()
oldresult('E:CATHOT:E.16',['prop:diagram-leg','prop:diagram-forward','prop:diagram-escape','prop:diagram-discrete','prop:diagram-loops'],'The supplied 29-line concordance misses uses beginning on VII ms. 149 and misstates the scope at VII 136 and IX 10, 22. See the full line-by-line E16_audit.md in independent_diagram_editor. The printed concordance replaces the exhaustive claim, keeping the exact historical qualifications.',false,cut('The general propositions on','% A-C-SA32-100129')+'\n'+cut('On \\href{https://grothendieck.umontpellier.fr/157-2.pdf\\#page=397}', '% C-SA32-400026')+'\n'+cut('The parenthesis on','% B-item-200025')+'\n'+cut('At \\href{https://grothendieck.umontpellier.fr/157-3.pdf\\#page=24}', '% B-item-200030'))

for q in rows(editor/'SA32_mapping.tsv'):
 e=q['eid'];cl=q['classification'];k=e.split(':')[-1]
 if cl not in ('DIRECT','CHAPTER','FORMAL','SOURCE','POINTER'):continue
 reason=q['manuscript_pages']+': '+q['editorial_reason']
 verdict='proved'
 labs=q['local_labels'].split()
 repl=None
 if k in ('A-C-SA32-100137','A-SA32-100261'):
  labs=['prop:diagram-forward']
  repl=cut(r'The full subcategory \(\mathrm{Hot}_0\)','We use the full subcategory')
 if k in ('B-item-200035','B-item-200036'):
  labs=['prop:diagram-represented-law'];repl=cut('The notation recalled on','\\begin{proposition}[A represented group law]')
 if k in ('A-SA32-100253','A-C-SA32-100129'):
  repl=cut('Functorial trivial cofibrations','The replacements have transition functors')
 if k in ('C-SA32-300223','C-SA32-400001','SA32-400002'):labs=['prop:diagram-preorder']
 if k in ('SA32-400003','C-SA32-400003'):labs=['prop:diagram-leg']
 if k=='B-item-200025':labs=['prop:diagram-represented-law']
 if k in ('C-SA32-400003','C-SA32-400006','C-SA32-400010','C-SA32-400012','C-SA32-400015','C-SA32-400016','C-SA32-400026','B-item-200028'):
  verdict=false;reason+=' Verdict on the affirmative assertion or obstruction, not on the status of the manuscript question.'
 oldresult(e,labs,reason,verdict,repl)

print(len(admitted),len(inv),len(events),len(tiers),len(passages),len(body))

for n in [133,134,135,141,142]:
 event(labels[n],';'.join(e for e,a in original.items() if a[0]==n) or labels[n],'independent re-proof','Separate worker, same model; diagrams_blind. See independent_diagrams_blind/independent.tex and comparison.tex, especially the difference between E.10 before comparison and the finite simultaneous example after comparison. For the finite version this event covers only the original frozen scope.',BASE+'diagrams_blind','2026-12-10T13:51:20+00:00')
for n in [138,139,140]:
 event(labels[n],'E:CATHOT:E.'+str(n-126),'independent re-proof','Same model. Independent finite_relations derivation before comparison. Path contraction is an additional check after comparison, not part of the independent scope.',BASE+'finite_relations','2026-12-10T13:48:36.338420+00:00')
event(labels[136],'E:CATHOT:E.9','independent re-proof','The small-shape obstruction first written by root as a degreewise test was proved separately with a single larger test; frozen without disclosure of that proof, same model.',BASE+'tiny_shapes','2026-12-10T13:54:20+00:00')
event(labels[137],'E:CATHOT:E.9','independent re-proof','Separate same-model derivation by a free edge group before comparison with the acyclic vertex-group derivation; independent_two_letters/independent.freeze.',BASE+'two_letters','2026-12-10T13:58:52+00:00')
for n in [132,133,140]:
 event(labels[n],labels[n],'computation or formal certificate','Exact finite calculations in code/diagram_controls.py and code/diagram_replay.py compared with supplied program outputs, records/diagrams. The infinite argument is not certified by a finite run.')
event(labels[140],'E:CATHOT:E.14','computation or formal certificate','All five arrows, 34 composable triples and checks of path contraction with a failed vertical restriction. independent_finite_relations/comparison_checks.log.',BASE+'finite_relations')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),dest:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'




edit(t,r'\input{chapters/large_groups}',r'''\input{chapters/large_groups}
\input{chapters/diagrams}''')
marker=r'\noindent\textit{Large groups.}'
edit(t,marker,r'\noindent\textit{Strict diagrams.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)
bib=B/'TOME_references.bib'
updates[bib]=bib.read_text()+'\n'+(R.parent/'independent_two_letters/references.bib').read_text()+'\n'+(R.parent/'independent_diagrams_sources/BIBLIOGRAPHY_ADDITIONS.bib').read_text()+r'''
@misc{GrothendieckDiagrams,author={Grothendieck, Alexander},
 title={Les D\'erivateurs, chapitres V, VII et IX},
 howpublished={Archives de Montpellier, cotes 157-2 et 157-3},
 note={V, ms.~35--52; VII, ms.~82, 99--156; IX, ms.~9--25. Individual page links in the commentary},
 url={https://grothendieck.umontpellier.fr/archives-grothendieck/},keywords={verified}}
'''
assert len(admitted)==38,len(admitted)
assert labels[145]=='prop:diagram-represented-law'
save(B/'HIS_PASSAGES.tsv',passages)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Diagram comparisons — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(R/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(R/'DIAGRAMS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(dest)))
print(NOW,len(inv),len(tiers))




