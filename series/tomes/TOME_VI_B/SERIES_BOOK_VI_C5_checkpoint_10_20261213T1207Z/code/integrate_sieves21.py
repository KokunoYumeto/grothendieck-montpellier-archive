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





F=B/'records/independent_sieves21';V=B/'records/small_sieve21'
E={r['eid']:r for r in rows(F/'new_receipts.tsv')}
assert len(E)==15
N={e:a['inventory_id'] for e,a in E.items()}
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv') if x['eid'] in E}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}
body=(F/'book_fragment.tex').read_text()
def change(a,b,n=1):
 global body
 assert body.count(a)==n,(a,body.count(a))
 body=body.replace(a,b)
def cut(a,b,replacement,src):
 i=src.index(a);j=src.index(b,i+1)
 return src[:i]+replacement+src[j:]
change('Integral total asphericity of presheaves does not imply weak total asphericity','Acyclic weights and the failure of strict sieve composition')
for a,b in [('Example~2.38','p.~142'),('Theorem~4.32 and Corollary~4.33','pp.~366--367'),('Definition~4.1','p.~313'),('Theorem~1.38','p.~67'),('Theorem~2A.1','p.~166'),('Corollary~4.33','p.~367'),('Theorem~2C.1','p.~177')]:
 change('['+a+']','['+a+', '+b+']')
change(r'\S1, Theorem~A]',r'\S1, Theorem~A, p.~93]',2)
change('by the diagonal\nlemma.',r'by the diagonal lemma \cite[IV, Theorem~3.6.1(i), chapter PDF p.~29]{WeibelKBook}.')

body=cut(r'(\emph{Pushouts of Dwyer',', call a functor',r'\cite[Definition~3.4, p.~8]{HORR2022}',body)
body=cut(r'For $p:A\to C$ form',r'For sieves $A\subset B',r"""The assertion on functors is
Proposition~\ref{prop:actions-restrict-strict}.

""",body)
body=cut(r'For a full sieve $U\subset X$',r'A $W$-cofibration is',r"""We continue the conventions of
Proposition~\ref{prop:sieve-weights-actions}. Here the adjective
\emph{strict} specifies the condition on the nonempty weights,
and \emph{total} the condition on their categories of elements.
""",body)
tiny=(V/'initial.tex').read_text()
tiny= cut('First work on $C$.','Here is the entire construction',r"""Theorem~\ref{thm:weight21-ordinals} gives the criterion on $C$.
It is useful to make the attachment proof explicit for this small
category. Write $Y_i=C(i,-)$ and let $L$ be a covariant set on $C$.
""",tiny)
tiny=cut('For the first attaching map','For passage to $M$',r"""The two boundaries are $Y_0$ and $Y_1\amalg_{Y_0}Y_1$.
The second tensor injection is precisely the assertion that the
two degeneracy images in degree two meet along the constant
simplices. Indeed $s_0a=s_1b$ forces $a,b$ degenerate by applying
$d_0,d_2$. Thus the argument uses the constant part only at the
start, and then three stages of ordinary pushouts.

""",tiny)
tiny=tiny.replace('For passage to $M$',r'Now fix a presheaf $P$ on $C$. For passage to $M$').replace('The same unit argument works','The unit argument of Proposition~'+r'\ref{prop:weight21-actions} works')

tiny=tiny.replace('The integral cellular boundary',r'Use \cite[Proposition~1.26, p.~50, and Theorem~2.35, p.~139]{Hatcher2002}. The integral cellular boundary')
regular=(V/'regular.tex').read_text().replace('polygon construction below','polygon construction above')
tiny+='\n\n'+r"""
\paragraph{The polygon version.}
There is another useful cell structure, directly on the two words
in Lemma~\ref{lem:finite-acyclic-noncontractible-nerve}. Use one old
vertex, loops $a,b$, and the unreduced polygon boundaries
$a^5b^{-3}$ and $b^3(ab)^{-2}$. Cone each polygon from a separate
new vertex. Use one radial edge $r_i$ to each boundary position,
oriented outward. For a positive letter $c$ at position $i$ give
the triangle the edge labels $r_i,c,r_{i+1}$ in the order
$01,12,02$; for $c^{-1}$ exchange the two radial labels. Indices
are cyclic in each polygon. This is a subdivision of each attaching
disk before the identifications, so the same homology and fundamental
group calculation applies. There are three vertices, $2+8+7=17$
edges and $8+7=15$ triangles. Freely adjoining degeneracies thus
gives sizes $3,20,52$ and an element category over $M$ with $520$
arrows. The reduction to face occurrences in the proof above applies
word for word.

"""+'\n'+regular+r"""
\paragraph{A direct lower bound for the two splittings.}
In either example quotient the right module by its product with
the ideal spanned by the nonbijective endomorphisms of $[2]$.
The ideal condition follows from the rank of a composite. The
result has one free generator per nondegenerate triangle: every
nonbijective map factors through a smaller ordinal, and every
degenerate simplex is fixed by a nonbijective idempotent. On a
regular module the quotient has rank one. Since a split pair
remains split on passing to these quotients, even a splitting
constructed without using normalization must have at least seven
or fifteen regular summands, respectively.

\paragraph{Why splitting proves totality.}
It gives a second proof of the universal assertion for these weights.
Linearize \eqref{eq:weight21-bar} over $\mathbb Z$ and allow the
contravariant input to be an abelian presheaf $A$, replacing each
copy on a label by the group $A(u_q)$ itself. Include the augmentation
to $A\otimes_U\mathbb Z[L]$. For a free representable the augmentation
is a homology isomorphism, by the terminal object in each fibre over
an element of $L$ at the representing object. Direct sums and retracts
preserve this conclusion. For $A=\mathbb Z[H]$ we recover exactly the
integral chains of the bar and the free group on the set coend. This
proves the assertion by Proposition~\ref{prop:weight21-actions}.
"""
k=r'\subsection{Restriction, cones and one-point extensions}'
change(k,tiny+'\n\n'+k)
k='This conclusion concerns the strict sieve definition.'
change(k,r"""
\paragraph{Finite sizes.}
Take $V=M$ in place of $\cD$ and use either of the weights above,
of size $h=22$ or $52$. The one-target extension of $M$ has
$10+h+1$ arrows. After adjoining the initial object, the base
has twelve arrows and its extension has $12+(h+1)+1$.
The latter sieve fails discrete flatness: add a new source first
with the resolution of the action empty at the initial object
and singleton on $M$, then with the action itself as its outgoing
mapping spaces. The new source-to-target comparison after pushout
is $N(M/H)\to *$ by Proposition~\ref{prop:weight21-flatness}.
In the composition example the lower copy contributes ten internal
and ten crossing arrows, giving $32$ arrows before and
$32+2h+2$ after adjoining the target. Thus the three extended
categories have respectively $33,36,78$ arrows for the smaller
weight and $63,66,138$ for the polygon weight.
"""+'\n\n'+k)


k='For the last claim adjoin one target'
change(k,r"""An alternative argument uses the nerve comparison of Hackney,
Ozornova, Riehl and Rovelli \cite[Theorem~1.5, strengthened form,
p.~10]{HORR2022}. For a discretely flat inclusion the ordinary
pushout of nerves maps to the nerve of the pushout by a categorical
equivalence. On groupoid completion this gives a weak homotopy
equivalence: maps into every space invert categorical equivalences.
Since the nerve of a sieve inclusion is monic, the source computes
the homotopy pushout of nerves. The same forward invariance applied
to the two pushout diagrams proves the assertion for $W$.

"""+k)
change(r'\begin{theorem}\label{thm:tiny-sieve}',r'\begin{theorem}[Twenty-two labels]\label{thm:tiny-sieve}')
change(r'let $L$ be a covariant set on $C$.',r"""let $L$ be a covariant set on $C$. Use the triples
$(i,p,\ell)$, with $p\in P_i$ and $\ell\in L_i$, of
\eqref{eq:weight21-bar} for a presheaf $P$.""")


ms=list(re.finditer(r'\\begin\{(theorem|proposition|lemma|corollary|counterexample)\}(?:\[([^\]]+)\])?\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}',body,re.S))
labels={n:m[3] for n,m in enumerate(ms,58)}


spec=[
('r','QH','For a presheaf, the relevant actions on its elements must come from the base. Integral acyclicity on those actions and weak contractibility of the elements suffice for weak totality.'),
('o','G','On the simplex category and its truncations every covariant element outside the constant part has a unique smallest face support.'),
('o','G','The union of noninjective maps remains embedded after tensoring with any simplicial presheaf, including truncated ones.'),
('r','QH','For every simplex truncation, acyclicity of the elements alone detects homological totality. The weak analogue holds too.'),
('r','H','An acyclic presentation complex gives a counterexample to the implication from integral to weak totality already on three objects.'),
('r','HQ','A presheaf with twenty-two labels on the ten endomorphisms of the ordered triangle is integrally total but has nonsimply connected elements.'),
('o','H','For a finite acyclic two-dimensional complex the minimum number of regular modules in a splitting is determined by its vertices and triangles. It is seven and fifteen in the two examples.'),

('r','GH','Nonempty cosieve restrictions preserve homological totality by extending actions by the empty set and doubling.'),
('o','H','Adjoining an initial object with a singleton label turns an integrally total weight into a weakly total one.'),
('r','H','One-target extension by a presheaf is a couniversal weak equivalence exactly for integrally total weights. Cyclic covers detect the image of the attaching homomorphism.'),
('r','G','The cosieve test proves composition of strict sieves in the homological case.'),
('r','DW','For a sieve the exact discrete flatness test is weak contractibility of every component of every restricted action on each crossing weight.'),
('r','DQ','All discretely flat sieves are intrinsic for every fundamental localizer; even for weak equivalences the converse fails for a single new point.'),
('r','GD','The five general presheaf and sieve assertions are equivalent and false. A single pair of finite inclusions refutes strict composition in every positive truncation.'),
('r','QH','Two last-vertex replacements represent each sphere in the classifying space of a category by a functor on a finite face poset.'),
('o','QH','To test actions it suffices to kill the universal lifts from triangulated spheres, with the same variance for the restricted version.')
]


assert len(ms)==len(spec)==16
extra={'B-01784':[63,64],'B-04515':[63,64],'B-04513':[63,64]}
parts={e:a['root_labels'].split()+[labels[i] for i in extra.get(N[e],[])] for e,a in E.items()}
docs=[]
for n,m in enumerate(ms,58):
 env,title,lab,statement=m.groups()
 o,h,scope=spec[n-58]
 docs.append(dict(chapter=1,number='1.'+str(n),environment=env,label=lab,title=title,statement=statement.strip(),sources=list(h),origin=o,scope=scope,ids=[e for e in E if parts[e][0]==lab],locator='',place='Acyclic weights and the failure of strict sieve composition'))
hum=dict(G=('A. Grothendieck','Les Dérivateurs XII','Montpellier 157-3, manuscript pp. 88–89 and 109; definitions of the weight tests only. The support argument is not attributed to the manuscript.'),
 Q=('D. Quillen','Quillen1973','§1, Theorem A, p. 93. The homological comparison in §1 follows the bisimplicial argument.'),
 H=('A. Hatcher','Hatcher2002','Proposition 1.26 p. 50; Theorem 1.38 p. 67; Theorem 2.35 p. 139; Example 2.38 p. 142; Theorem 2A.1 p. 166; Theorem 2C.1 p. 177; Theorem 4.32 and Corollary 4.33 pp. 366–367 as applicable.'),
 D=('Philip Hackney, Viktoriya Ozornova, Emily Riehl and Martina Rovelli','HORR2022','Definition 3.4, p. 8; general form of Theorem 1.5, p. 10.'),
 W=('Charles A. Weibel','WeibelKBook','IV.3.6.1(i), chapter PDF p. 29.'))
inv,prov,tiers,events,integr=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv']]
assert (len(inv),len(tiers),len(integr))==(5104,406,118)
ic={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
old={x['id']:x for x in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open()) if x['id'] in E}

rec='records/small_sieve21/COMPARISON.md';anchor='records/independent_sieves21/'
notes=[];leads={1:[]};status=[];admitted={};hist={}
def source(e):
 a=old.get(e,idx[e])
 return e+' '+(' '.join(str(a.get(k,'')) for k in ['date','model','run']) if e in old else a['source'])


for n,d in enumerate(docs,1):
 env,title,label,stmt,o,scope,ids,ch=[d[k] for k in ['environment','title','label','statement','origin','scope','ids','chapter']]
 names,sources,loci=['; '.join(v) for v in zip(*(hum[k] for k in d['sources']))]
 if d['locator']:loci+=' '+d['locator']
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' '+d['number']+' ['+label+']'
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and '+anchor+'mapping.tsv for comparison, pre-comparison arguments and records of prior checks.'
 data=dict(statement=stmt,place='Chapter '+str(ch)+', '+d['place'],printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-SIEVE-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '+BASE+'blind_strict, same-model derivation before comparison. The 22-label theorem and the two numerical splittings were also re-derived by tiny_reproof from the stated targets only. '
 credit+='Earlier index entries: '+(', '.join(map(source,ids)) or 'supporting arguments; see the detailed crosswalk')+'.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Individual locators and status in '+anchor+'COMPARISON_AND_GAPS.md, mapping.tsv and '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids),'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads[ch].append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')

prior={x['source_id']:x for x in inv if x['source']=='printed statement'}
defns={}
for key,text in re.findall(r'\\paragraph\{[^}]*\}\\label\{(par:weight21-[^}]+)\}(.*?)(?=\\begin\{(?:proposition|lemma)\})',body,re.S):defns[key]=text.strip()
assert len(defns)==2
for e,x in E.items():
 original=ic[e];assert not original['status'] and original['row_id']==N[e]
 lab=parts[e][0]
 st='proved'
 if e=='E:RESIDUE:F.6':st='false as stated, with the counterexample and the corrected statement'
 if x['status']=='definition' or e=='E:TOTAL_ASPHERICITY:F:DFh':st='known, cited'
 statement='\n'.join(prior[a]['statement'] if a in prior else defns[a] for a in parts[e])
 reason=x['individual_argument']+' '+x['comparison']
 if e in old:
  hist[e]=dict(source=source(e),checks=old[e]['checks'],clean=old[e]['clean'])
 if x['integration_line']:
  r=si[int(x['integration_line'])]
  assert r['eid']==e and lib[e]['library_number']==x['library_number'] and r['id']==x['integration_id']
  integr.append(dict(row=x['integration_line'],source_id=e,integration_id=r['id'],result_number=x['library_number'],short_tag_in_library=x['as_tag'],printed_label=lab))
  hist.setdefault(e,{})['assigned_check']=r['check']

 method='Assigned statement re-derived by the same model before comparison; freeze 17:08:49 UTC 2026-12-10. '+x['ai_check']+' '+reason
 event(lab,e,'targeted proof check',method,BASE+'blind_strict')
 note=WHO+' '+NOW+' proof comparison, direct checks and source limits: '+rec+'. '+BASE+'blind_strict. '+method+' Source: '+x['statement_at']+' / '+x['proof_at']+'. '+source(e)+'.'
 if e in hist:note+=' Prior events and limits: records/small_sieve21/retained_checks.json, key '+e+'.'
 if x['status']=='partial':
  js(V/'partial.json',dict(eid=e,checked=statement,outstanding='Total sieve composition for finite truncations n>=2 without the finite-base hypothesis; full compound decision held.',reason=reason))
  original.update(dict(printed_components='; '.join(parts[e]),checks=note,reason=reason,processing_state='partial; strict cases settled; total sieve question outstanding'))
  continue
 if x['status']=='refuted':
  reason+=' The implication is false. Integral totality plus simple connectedness of the elements suffices by the restricted action test and homology Whitehead. Prior resolution already in the later integration. The historical open report was accurate at its date.'
  event(lab,e,'refuted',reason)
 original.update(dict(printed_label=lab,statement=statement,place='Chapter 1, '+docs[0]['place'],status=st,printed_components='; '.join(parts[e]),checks=note,credited_to=source(e)+'; '+x['human_method']+'; comparison '+rec,reason=reason,processing_state='mathematics admitted; production tracked separately'))
 admitted[e]=dict(row=original['row_id'],label=lab,status=st)
assert len(integr)==126 and len(admitted)==14


for n,msg in [(63,'All 2,200 laws, exact matrix, order-60 permutation image, negative determinant control and independent categorical H1 by 177 unit pivots.'),(64,'Explicit equivariant integral splittings for 22 and 52 labels using seven and fifteen regular copies. Independent worker constructed eight and eighteen as well.')]:
 event(labels[n],labels[n],'computation or formal certificate',msg+' '+rec)
 event(labels[n],labels[n],'targeted proof check','Same-model statement-only re-proof. '+msg+' '+rec,BASE+'tiny_reproof')

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'

D=B/'chapters/acyclic_weights.tex';updates[D]=body
mk=r'\input{chapters/weights_excision}'
edit(t,mk,mk+'\n'+r'\input{chapters/acyclic_weights}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,r'\noindent\textit{Acyclic weights and strict sieve composition.}'+'\n'+'\n\n'.join(leads[1])+'\n\n'+mk)
q=B/'TOME_references.bib';assert 'HORR2022' not in q.read_text()
updates[q]=q.read_text().rstrip()+r"""

@misc{HORR2022,
 author={Philip Hackney and Viktoriya Ozornova and Emily Riehl and Martina Rovelli},
 title={Pushouts of Dwyer maps are {$(\infty,1)$}-categorical},
 year={2022}, howpublished={arXiv:2205.02353}, url={https://arxiv.org/abs/2205.02353},
 keywords={verified}, annotation={Definition 3.4, p. 8; Theorem 1.5, p. 10 (general form).}}
"""
edit(B/'code/relations_links.py','len(res)==132','len(res)==141')

assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
js(V/'statements.json',docs)
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Acyclic weights and sieve composition — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'WEIGHTS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))

