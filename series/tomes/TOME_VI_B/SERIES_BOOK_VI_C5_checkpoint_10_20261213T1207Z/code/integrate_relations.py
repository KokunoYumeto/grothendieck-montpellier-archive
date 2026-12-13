from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/relations'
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
dest=B/'chapters/relations.tex'
assert not dest.exists()
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==4946 and len(tiers)==248
idx={x['source_id']:x for x in inv if x['source']=='index'}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
def link(eid):
 a=lib[eid];return r'\resultslibrary{'+a['library_number']+'}{'+a['url'].replace('#',r'\#')+'}'


def piece(n):
 return next(R.glob('%02d_*.tex'%n)).read_text().strip()
body='\n\n'.join(piece(k) for k in [2,3,1,5,4])+'\n'
def replace(a,b):
 global body
 assert body.count(a)==1,a
 body=body.replace(a,b)
replace('We shall see what is left of this last property for a\nsmall family of categories, with all the relations between them.',r"""For a small diagram of categories, the difference is measured by
the comparison with the diagram of their fundamental groupoids.""")
replace(r'If \(H_K\) inverts all ordinary units',r"""\hispassage{ind-unit}

If \(H_K\) inverts all ordinary units""")
replace(r'by Proposition~\ref{prop:relations-unit}.',r"""by Proposition~\ref{prop:relations-unit}. One can also recover
the inverse directly: lift the inverse to \(Bq_K\) by locality
at \(\Pi_1K\). The two composites have the right realizations;
locality at \(K\) and groupoid locality give the two identities.""")
replace('cofibrant. Hence on',r"""cofibrant
\cite[Theorems~3.6.5 and~3.6.7, pp.~98--99; Lemma~4.2.2 and
Proposition~4.2.8, pp.~108--110]{Hovey1999}. Hence on""")
replace(r'A right adjoint would represent even \(F_{S^2}\), a contradiction.',r"""More precisely, a specified representation identifies the
universal element with the realization of the Yoneda isomorphism
to the groupoid, followed by the chosen equivalence to \(Y\).
A right adjoint would represent even \(F_{S^2}\), a contradiction.
For instance, the fibrant replacement of the face poset of a
tetrahedron boundary still has type \(S^2\), and cannot be local.""")
replace(r'\begin{theorem}[Arbitrary relations among the stages]',r"""
There is a second argument when a cofinal family of the \(BK_i\)
are \(1\)-types. Proposition~\ref{prop:relations-descend} identifies
the presheaf with the colimit of \([BX,BK_i]\). On the cofinal
family the units induce equivalences on classifying spaces.
Groupoid locality identifies the resulting colimit with that of
the groupoid representables, by exactly the original comparison.
If the descended presheaf is represented by a space \(Y\),
Theorem~\ref{thm:patch-size} forces \(Y\) to be a \(1\)-type and
the ind-object is constant up to isomorphism. By contrast, allowing
a larger indexing universe gives the invariant presentation of
\(F_{K(\mathbb Z/2,2)}\) in
Corollary~\ref{cor:bounded-patches-filtration}. No ind-groupoid
can give this functor, by the tetrahedron boundary test.

\begin{theorem}[Arbitrary relations among the stages]""")
replace(r'\begin{proposition}[Two local unions]',r"""
\subsection{Returning to the unions}
At Montpellier 157-2, Chapter~V, ms.~47--49, the comparison
between ind-objects has to control the actual unions.
Here is a sufficient condition.

\begin{proposition}[Two local unions]""")
passages=rows(B/'HIS_PASSAGES.tsv')
passages.append(dict(id='ind-unit',cote='157-2',page_file='157-2_scan044.tex',first_line='4',last_line='8',why='The inserted implication separates the tests on constants from the unit of the ind-object. Checked on scan 044, manuscript 42.',commentary=r"""The gap between the tests is bridged by one limit. Its index is the index of the source, so we need no interchange of limits with filtered colimits."""))
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==9,len(ms)


human={
'M':('Grothendieck','GrothendieckFreeTests','Montpellier 157-2, Chapter V, ms. 37–42, scans 039–044, Propositions 1 and 2 and the intervening corollary.'),
'G':('Grothendieck','GrothendieckFreeTests','Montpellier 157-2, Chapter V, ms. 44–49, scans 046–051; the local stages and the unions.'),
'I':('The Stacks Project Authors','StacksInd05PW','Categories, Remark 4.22.4, Tag 05PW.'),
'Y':('The Stacks Project Authors','StacksYoneda','Categories, Lemma 4.3.5, Tag 001P.'),
'T':('Thomason','Thomason1980','Proposition 2.4 with the preceding identification of the fundamental groupoid, p. 310, Theorem 4.9 p. 321.'),
'H':('Hovey','Hovey1999','Lemma 3.1.8 p. 77; Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.'),
'Q':('Quillen','Quillen1973','Section 1, Theorem A p. 93, used in the proof of the last-vertex comparison.'),
'F':('Hatcher','Hatcher2002','Proposition A.1 p. 520; Proposition 1B.9 p. 90, Theorem 4.57 pp. 393–394.')}
spec=[
('k','MY','The unit of a reflection is invertible at an object as soon as it has a retraction.'),
('k','MIY','For an ind-object one can test ordinary units by taking a limit over its source index.'),
('r','MQYH','The image of every representing diagram represents the descended presheaf; no right adjoint is required.'),
('r','THY','The local categories are the groupoids up to categorical homotopy, and the reflector is fundamental groupoid completion.'),
('o','MTHF','The inclusion of local categories has no right adjoint, and even a contractible fibrant category can fail locality.'),
('o','GIT','Every small invariant ind-object has a presentation by groupoids on its original index.'),
('o','TYQF',r'With \(\mu\) bounding the stages, tests through \(\mu^+\) detect the canonical groupoid comparison for colimits of arbitrary shape, and the bound is sharp.'),
('r','ITY','For a larger localizer the remaining conditions are extension and eventual equality of conjugacy classes of group maps.'),
('o','GIT','An ind-isomorphism coming from a functor on full unions gives an isomorphism modulo natural transformations if both unions are local.')]
original={}
parts={}
def add(e,n,why,*others):
 original[e]=(n,why)
 if others:parts[e]=list(others)
def c(k,n,why,*others):add('E:CATHOT:'+k,n,why,*others)
c('A.1',114,'Whiskering gives composition; the two endpoint inclusions become the same inverse. The last-vertex comparison deals with the empty category as well.')
c('A.3',112,'This is Proposition 1 on manuscript pages 37–39 and its representability corollary continuing onto page 40. The right adjoint is an actual hypothesis.')
c('A.4',113,'The limit of restriction maps for the units, on the source index only, supplies the needed test on the ind-object of Proposition 2.',112)
c('A.7',114,'The presheaf Yoneda calculation retains the universal element and works for any small indexing category, not only a filtered one.')
c('C.1',115,'The displayed mapping object is the simplicial nerve of the actual functor groupoid in every degree; inverse arrows impose no extra naturality condition.')
c('C.2',116,'The exact universe obstruction and Yoneda identify the specified representing category, including the empty type.',115)
c('C.3',115,'The inverse is in the category modulo natural transformations. The contractible fence refutes detection solely by the classifying space.',116)
c('C.4',115,'The adjoint goes to groupoids, not arbitrary weak homotopy types. Completion also inverts the map of a two-sphere model to the point.',116)
c('C.5',116,'The inclusion would preserve the countable coproduct of points. The alternating ray rules this out and shows why contractibility alone cannot suffice.')
c('C.6',116,'The countable bifibrant counterexample has an isolated identity. For a nontrivial higher group every weakly equivalent category fails locality.',115)
c('E.17',117,'The historically open implication now follows from the common size bound. No change of index is made; the proof works for any small filtered diagram.',113,115,118)
c('E.18',120,'All one-object group tests are available on full inclusions. The assembly on components requires local unions rather than merely local stages.',115)
add('E:INDLOCAL:B.2',118,'The arbitrary diagram is retained, and all relations between stages lift by uniqueness. The empty index and the bounded converse are included.',115)
add('E:INDLOCAL:B.3',119,'The component reflection gives precisely the zero case; higher truncation equivalences preserve the whole fundamental groupoid.',113,115,117)
add('E:INDLOCAL:B.6',119,'The intersection takes place in presheaves on groupoids, with the extension and eventual-equality tests spelled out for a general filtered index.',117)
add('E:SA32:A-C-SA32-100126',112,'The ordinary criterion on Montpellier 157-2, scans 039–042 is Grothendieck’s Proposition 1, including the retraction test.')
add('E:SA32:A-SA32-100251',116,'The asserted global Kan representative at V ms. 37 would represent the sphere of dimension two. The unit test remains valid with a genuine adjunction.',112)
add('E:SA32:A-C-SA32-100127',116,'Companion negative adjudication of the proposed right adjoint on scan 039. The positive variant is the groupoid reflection, not a right adjoint to realization.',115)
add('E:SA32:A-SA32-100252',112,'The ordinary and ind criteria together require both manuscript propositions. The right adjoint acts in the reverse direction on diagrams as it does on stages.',113)
add('E:SA32:A-C-SA32-100128',113,'In scans 042–044 the adjunction on ind-objects uses the limit on the source index. No commutation with the colimit on the target is used.',112)
components={}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,112)};notes=[];leads=[];status=[];admitted={}
rec='records/relations/COMPARISON.md'
for n,m in enumerate(ms,112):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-112];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a[0]==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/relations/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 for eid in ids:
  assert not idx[eid]['status']
  _,reason=original[eid];details=dict(data,reason=reason)

  ks=parts.get(eid,components.get(n,[]))
  details['printed_components']='; '.join([label]+[labels[k] for k in ks])
  if ks:details['statement']+='\n'+'\n'.join(ms[k-112][4].strip() for k in ks)
  if eid in ['E:CATHOT:C.5','E:CATHOT:C.6','E:SA32:A-SA32-100251']:
   details['status']='false as stated, with the counterexample and the corrected statement'
   details['reason']+=' This verdict concerns the universal affirmative reading, not the negative theorem printed here or the fact of past uncertainty.'
   event(label,eid,'refuted, with the refined statement’s id','Universal affirmative reading excluded at '+label+'. '+reason)
  if eid in old:details['checks']+=' Inherited record: '+json.dumps(old[eid].get("checks"),ensure_ascii=False)
  details['checks']+=' '+reason
  idx[eid].update(details);admitted[eid]=dict(row=idx[eid]['row_id'],label=label,status=details['status'])
  event(label,eid,'targeted proof check',reason+' Printed at '+label+'.')

 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 if n==118:credit+=BASE+'higher_cathot supplied an independent derivation of the general bound from the cited sharp bound construction. '
 credit+='Earlier AI material: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')





event(labels[118],'E:INDLOCAL:B.2','independent re-proof','Starting from the earlier bounded test proposition only, derived the two-sided inverse for arbitrary colimits and the sharp size threshold. Includes the intermediate functors of every zigzag. See independent_higher_cathot/bounded_colimit.md.',BASE+'higher_cathot')
event(labels[118],'E:INDLOCAL:B.2','computation or formal certificate','Span of two representables glued over the square: two classes before completion, three on its groupoid; two after replacing the centre. A 28-arrow model also tests the invalid cancellation. See bounded_control.json.',BASE+'higher_cathot')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),dest:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



edit(t,r'\input{chapters/strict_retractions}',r'''\input{chapters/strict_retractions}
\input{chapters/relations}''')
marker=r'\noindent\textit{Retractions and paths.}'
edit(t,marker,r'\noindent\textit{Local representatives.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)

bib=B/'TOME_references.bib'
updates[bib]=bib.read_text().replace('157-2, manuscript pp. 44--52, scans 046--054','157-2, manuscript pp. 37--52, scans 039--054')+r"""
@misc{StacksYoneda,author={{The Stacks Project Authors}},title={The Stacks Project: Yoneda lemma},
year={2026},url={https://stacks.math.columbia.edu/tag/001P},
note={Lemma 4.3.5, Tag 001P, read 10 December 2026},keywords={verified}}
"""
assert len(admitted)==20,len(admitted)
assert labels[118]=='thm:arbitrary-bound'
assert labels[120]=='prop:relations-union'
save(B/'HIS_PASSAGES.tsv',passages)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Local representatives — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(R/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(R/'RELATIONS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(dest)))
print(NOW,len(inv),len(tiers))


