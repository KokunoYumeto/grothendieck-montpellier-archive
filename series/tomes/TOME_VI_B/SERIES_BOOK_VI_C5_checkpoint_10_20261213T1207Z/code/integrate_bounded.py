from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/patches'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/residue';I=H/'source_b/index'
dest=B/'chapters/bounded_patches.tex'
assert not dest.exists()
assert sha(H/'independent_patch_review/PATCHES_BLIND.md')=='6e4b9c40f30f85c204d59ea5b80f274b17b60a5cb193b3d7e58c2943dc9bf604'
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==4868 and len(tiers)==170
idx={x['source_id']:x for x in inv if x['source']=='index'}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
def link(eid):
 a=lib[eid];return r'\resultslibrary{'+a['library_number']+'}{'+a['url'].replace('#',r'\#')+'}'
p1,p2,p3,p4=[p.read_text() for p in sorted(R.glob('0[1-4]_*.tex'))]
p5=(A/'05_minimal_ideal.tex').read_text();p6=(A/'05_census.tex').read_text()
p1=p1.replace(r'and \(\mathcal V\)-small.',r'and \(\mathcal V\)-small, and is unbounded among the cardinals of \(\mathcal U\).').replace('thus supplies an equalizer in the\ndirection required for filteredness.', 'thus receives a morphism from the common target\ncoequalizing the two arrows.').replace(r'by the empty test.',r'by the empty test. The cardinal index contains every sufficiently large cardinal of \(\mathcal U\).')
p2=p2.replace('a fixed common size bound on the diagrams used after replacement.',r'''a fixed common size bound on the diagrams used after replacement.
Functoriality here is over the base and preserves the specified
split direction.''')
alt=(H/'independent_patch_review/PATCHES_ALTERNATIVES.tex').read_text()
alt=alt[alt.index(r'\subsection'):].replace('Stability of weak equivalences under pullback along Kan fibrations','Stability of weak equivalences under pullback along Kan fibrations\n'+r'\cite[Appendix~A.2.7]{Lurie2009HigherTopos}').replace('The diagonal lemma gives both weak equivalences.',r'The diagonal lemma \cite[IV.3.6.1(i)]{WeibelKBook} gives both weak equivalences.')
p4=p4.replace(r'\subsection{Filtered representatives on finite tests}',r'\section{Finite tests and the size of the index}').replace(r'\begin{theorem}[The sequential criterion]',r'''\paragraph{A second construction of the cocone.}
We can work with the space \(Y\) directly. Integrate the diagram
\(C\rightrightarrows D\) given by \(u,v\), with index the free
category on two parallel arrows. This gives a finite category with
two kinds of arrows from \(x\in C\) to \(y\in D\), namely
\(D(ux,y)\) and \(D(vx,y)\), tagged by the two edges. It gives
the two required transformations out of the copy of \(C\).
By the homotopy colimit comparison
\cite[Theorem~26.8 and Corollary~26.9, pp.~59--63]{ChacholskiScherer2001}
its classifying space is the realization of the simplicial
replacement up to natural weak equivalence. The comparison respects
the copy of \(BD\) by restriction to that vertex. Nondegenerate
index strings have length at most one, so the replacement consists
of \(BC,BD\) and two cylinders on \(BC\), glued by the identity
at one end and by \(Bu,Bv\) at the other. Choose a representative
\(d:BD\to Y\). On the common copy of \(BC\) use \(dBu\),
on the first cylinder the constant homotopy, and on the second
a homotopy from \(dBu\) to \(dBv\). This gives the required class
on the integral by inverting the comparison. Thus the copy of
\(D\) gives a coequalizing arrow of elements. The argument
also works among finite categories in which every endomorphism
is invertible: the new arrows have no arrows back.

\begin{theorem}[The sequential criterion]''').replace(r'\end{theorem}',r'\end{theorem}'+'\n'+link('E:S2COUNT:CD:sequential'),1)
p5=p5.replace('band '+r'\(R\) with identity. Its classifying space has type \(S^2\).',r'''band \(R\) with identity, given by
\(x_{ij}x_{kl}=x_{il}\) for \(i,j,k,l\in\{0,1\}\).
Its classifying space has type \(S^2\). Every other class in this
range has the classifying space of a finite group up to homotopy.
The numbers of isomorphism classes in orders one to five are
\(1,2,7,35,228\), respectively.''').replace(r'\end{proposition}',r'\end{proposition}'+'\n'+link('E:S2COUNT:B:smallmonoids')+r'''

Fiedorowicz gives the sphere example
\cite[\S4, p.~323]{Fiedorowicz1984} and proves its homotopy type
\cite[Lemma, pp.~33--34]{Fiedorowicz2002}.
The group alternative follows from Sweeney's minimal ideal argument
\cite[Theorem~7.3 and Lemma~7.4, p.~11]{Sweeney2025vOne};
compare the revised argument
\cite[Theorem~2.7, Corollary~2.8, p.~7, and \S4, p.~15]{Sweeney2026vTwo}.
Distler gives the isomorphism counts
\cite[Appendix~A.3, Table~A.18, p.~140]{Distler2010}.
We spell out the equality case in the size bound and give a
test on the tables that records the reducing maps.''')
p6=p6.replace('We count isomorphisms,','We count isomorphism classes,').replace('The second enumeration\nuses independently verified prefix exclusions.',r'''For an independent enumeration, a rejected partial table
is certified by a triple whose two products are fixed and unequal;
we check coverage at each node and recompute the relabelling orbits.''')
p6+=r'''
Transposing representatives and returning to the least row word
gives \(1,2,5,19,84\) classes fixed by opposition. Hence allowing
opposition gives \(1,2,6,27,156\) classes, by taking half the sum
with the ordinary counts. These agree with
\cite[Table~3, p.~27]{Sweeney2026vTwo}.

\paragraph{Reduction through a proper corner.}
There is a second way to read the enumeration. We can use a
nonidentity idempotent \(e\) satisfying \(Me=eMe\) or \(eM=eMe\)
even when \(eMe\) is not a group. Form a category \(T\) on \(1,e\)
with \(T(x,y)=yMx\), with multiplication as composition and \(x\)
as identity at \(x\). Consider the inclusion of \(1\) and its
comma categories of arrows into each object. Over \(1\) the
identity is terminal. Over \(e\) the objects are \(m\in eM\);
an arrow \(m\to m'\) is \(a\in M\) with \(m'a=m\).
The arrows \(m:m\to e\) give a natural transformation to a
constant functor. Thus the inclusion induces a weak equivalence
by Quillen's Theorem~A \cite[\S1, p.~93]{Quillen1973}.

If \(Me=eMe\), the analogous comma category for the inclusion
of \(e\) over \(1\) has terminal object \(e\), since the equation
\(ea=m\), for \(a\in eMe\), has the unique solution \(a=m\)
for each \(m\in Me\). Over \(e\) use the identity. For \(eM=eMe\)
apply the same proof to opposites. We obtain
\[
         B(\mathbf B M)\longrightarrow BT
                          \longleftarrow B(\mathbf B(eMe))
\]
with both arrows weak equivalences. The corner is proper since
\(1\in eMe\) would imply \(e=1\).

In each table we form \(eMe\) for every nonunit idempotent,
test the two equalities separately and put each admissible corner
back in the enumeration with \(e\) labelled \(0\). Of the \(677\)
pairs of a representative and an idempotent other than \(1\),
\(662\) pass at least one test. Reading the tables in increasing
order, assign to a reducible table the union of the terminal sets
of its admissible corners, and to an irreducible one its singleton.
The terminal sets are singletons throughout. Their distribution is
\[
\begin{array}{c|rrrrrrr}
  \text{terminal monoid}&1&C_2&C_3&C_4&C_2\times C_2&C_5&R\\ \hline
  \text{classes}&228&33&6&2&2&1&1 .
\end{array}
\]
Here \(C_m\) denotes the cyclic group of order \(m\); in order
four the existence of an element of order four distinguishes the
two groups. For any nonidentity idempotent of \(R\), the corner
is a singleton but both principal ideals have two elements.
Omitting the two tests would therefore lose the sphere.
'''
ft=(H/'independent_finite_tests_review/independent_finite_tests.tex').read_text()
def part(a,b):return ft[ft.index(a):ft.index(b,ft.index(a))].strip()
p4=p4.replace('The canonical map sends','The canonical map sends').replace(r'\begin{theorem}[The sequential criterion]',r'''\paragraph{Gluing the two halves directly.}
Write \(A=C\), \(f_0=u\), \(f_1=v\), and choose
\(y:BD\to Y\) representing \(d\).
'''+part(r'For \(s=0,1\), form \(E_s\)',r'The canonical map')+'\n\n'+r'\begin{theorem}[The sequential criterion]')
p4=p4.replace(r'\begin{theorem}[The exact universe obstruction]',r'''\paragraph{Detection in the first higher degree.}
For the size obstruction it suffices to work in the least
degree \(m\geq2\) with nonzero homotopy in the chosen component.
Use a CW model for that component. Its universal cover is
\((m-1)\)-connected. Any nonzero class in degree \(m\) lifts
to a class detected by integral homology by Hurewicz
\cite[Theorem~4.32, pp.~366--367]{Hatcher2002}. The quotient
of the torus by its fat wedge has degree one up to sign,
by the single top cell. A free nullhomotopy of their composite
would lift to a homotopy to a map into a discrete fibre, thus to a
constant. This is impossible on homology. The same records of
arrows now give the exponent \(2^{m-1}\), which suffices even
if the first degree specified was larger.

\begin{theorem}[The exact universe obstruction]''')
p4+='\n'+r'''\paragraph{A test with an elementary abelian group.}
There is also a finite poset test for the sphere. '''+part(r'Take \(A\) to be the poset',r'Finally, apply D.1')+'\n'
body='\n\n'.join(s.strip() for s in [p1,p2,p3,alt,p4,p5,p6])+'\n'
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==16,len(ms)
human={
 'Q':('Quillen','Quillen1973','Theorem A p. 93; Theorem B and its corollary pp. 96–97.'),
 'W':('Weibel','WeibelKBook','IV.3.6.1(i), diagonal comparison.'),
 'M':('Hovey','Hovey1999','Corollary 1.2.6 and Theorem 1.2.10(ii), pp. 12–13.'),
 'R':('Raptis','Raptis2010Posets','Theorem 2.2 p. 215; Proposition 3.4 and Theorem 3.5 pp. 219–220.'),
 'C':('Chachólski; Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9, pp. 59–63.'),
 'L':('Lurie','Lurie2009HigherTopos','Appendix A.2.7 on properness and Proposition A.2.8.2, pp. 830–832 on diagram structures.'),
 'H':('Hatcher','Hatcher2002','Theorem 4.32 and Corollary 4.33 pp. 366–368; Theorem 4.57 pp. 393–394; §4.3, sequences (2) and (3), pp. 398–399.'),
 'S':('Sweeney','Sweeney2025vOne; Sweeney2026vTwo','Version 1: Theorem 7.3 and Lemma 7.4 p. 11. Version 2: Theorem 2.7 and Corollary 2.8 p. 7, §4 p. 15 and Table 3 p. 27.'),
 'F':('Fiedorowicz','Fiedorowicz1984; Fiedorowicz2002','1984, §4 closing example p. 323; 2002, unnumbered lemma pp. 33–34.'),
 'D':('Distler','Distler2010','Appendix A.3, Table A.18 p. 140.')}
spec=[
('o','QW',r'The category of nonempty contractible patches recovers the value even before Kan replacement.'),
('r','WMR',r'A category of at most \(2^\lambda\) arrows represents maps to a Kan complex of size at most \(\lambda\) on tests with at most \(\lambda\) arrows.'),
('k','RM',r'Raptis supplies the enlarged class of cofibrant categories. The five-object cylinder identifies the induced comparison with zigzags of transformations.'),
('o','WM',r'The inclusions at all cardinal bounds present the global functor as a filtered colimit in a larger universe.'),
('o','QW',r'Integrating patches gives cocartesian transport. A trivial Kan fibration on each edge gives the other lifts by pullback.'),
('o','Q',r'A missed vertex in an equivalence of contractible Kan complexes prevents both adjoints to patch transport.'),
('o','CW',r'Two strict reversals of transport admit natural comparisons by factoring the legs of spans or by subdividing all spans.'),
('o','LQWC',r'Every locally constant system admits an ordinary bifibration on a base of monomorphisms or of epimorphisms, in particular on any poset.'),
('r','QW',r'Truncation of the values at degree one allows groupoid fibres, with functorial comparison on strict models.'),
('k','QWC',r'Over a base of homotopy type truncated at degree one, strict isomorphisms of categories suffice for all transports.'),
('o','CWM',r'On finite tests all targets admit filtered presentations by finite categories, by a finite integral of a diagram with four vertices or by two cylinders.'),
('o','CWM',r'A sequential presentation exists exactly for countable values on finite tests, equivalently for a countable locally finite representative there.'),
('o','H',r'For each nonzero higher homotopy group, torus restrictions distinguish the images of an arbitrarily large family of parallel arrows.'),
('o','HWM',r'A small colimit of representables suffices globally precisely for \(1\)-types. Higher homotopy also prevents a finite representative on finite tests.'),
('o','HFM',r'On finite tests \(K(\mathbb Z/2,2)\) admits a countable locally finite representative, although no finite one works.'),
('r','QSF D'.replace(' ',''),r'The first monoid base with higher homotopy is unique in order five. We compare the two counting conventions and certify all proper corner reductions.')]
original={
'E:STRATA:E.5':(34,'Every simplex category over a patch is contractible, whether or not the target has horn fillers.'),
'E:CATHOT:D.1':(35,r'The displayed comparison is defined on all tests. Choose \(\lambda\) above both the target size and the test bound; the size estimate is Lemma 4.34.'),
'E:CATHOT:D.9':(36,r'The endpoints generate a retracting cosieve. The generating Dwyer inclusion gives the claimed comparison for every \(\mu\)-presentable source.'),
'E:CATHOT:D.7':(37,r'Every test eventually lies in the bijective range; the index contains a whole tail of the small cardinals. The arrow in the category of elements coequalizes, without a universal property.'),
'E:STRATA:E.6':(38,'Postcomposition yields opcartesian arrows; pullback stays small, nonempty and weakly contractible under the fibration hypothesis. Opposites give the presheaf case.'),
'E:STRATA:E.7':(39,r'The literal counterexample is true. The earlier negative verdict concerns universal existence of adjoints. The two distinct vertices prevent a map in either direction, even after enlarging the nonempty domains.'),
'E:STRATA:E.10':(41,'The represented maps are monic on the appropriate side. Double reversal handles epic arrows. Functoriality is over the base with the indicated split direction.'),
'E:STRATA:E.8':(42,'Taking the edge groupoid respects all maps. Its transport equivalences admit adjoints with no choices needed for the resulting category.'),
'E:STRATA:E.9':(43,'Completion of the base induces a weak equivalence. Each comma integral is acted on by actual isomorphisms and recovers the original diagram, including the three stated classes of bases.'),
'E:RESIDUE:A.6':(43,'The comma diagram treats all components simultaneously, including empty values. On a connected component its explicit covering gives the descent argument.'),
'E:CATHOT:D.3':(44,'The finite category of the cocone may have an infinite-dimensional nerve. Tagged parallel arrows give the second argument.'),
'E:CATHOT:D.4':(45,'Every composable word lifts once the finitely many endpoint equations hold. The transition functors need not be injective.'),
'E:S2COUNT:CD:sequential':(45,'Filteredness and density are Proposition 4.44. The diagonal list of pairs proves finality for countable values; finite stages recover every zigzag.'),
'E:CATHOT:D.8':(47,r'A common bound on the summands contradicts the torus test even for a colimit with arbitrary small shape. Groupoid completion gives sufficiency.'),
'E:CATHOT:D.2':(48,r'The sphere test detects integral degree. Theorem 4.47 applies to both targets, including the limit cardinal lower bound for \(K(\mathbb Z/2,2)\).'),
'E:CATHOT:D.5':(48,'Finite cochain groups in degree two imply countability. The criterion produces the sequence and its locally finite colimit, while higher homotopy excludes a global small representative.'),
'E:RESIDUE:A.5':(49,'The four normalized corners leave room only for the unit. Distler counts ordinary classes. All tables, alternative tests, side conventions and every proper reduction are verified.'),
'E:CATHOT:G.9':(49,r'The multiplication and sphere type are literally the example of Fiedorowicz, with \(x_{ij}=e_{ij}\).'),
'E:S2COUNT:B:smallmonoids':(49,'For every nonexceptional table a finite group is obtained, either directly by the minimal ideal or by the descending corner calculation.')}
components={35:[34],37:[35],38:[34],41:[38,40],42:[38],43:[38],44:[35],45:[44],47:[46],48:[35,45,47]}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={};notes=[];leads=[];status=[];admitted={}
rec='records/patches/COMPARISON.md'
for n,m in enumerate(ms,34):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-34];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a[0]==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/patches/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 for eid in ids:
  assert not idx[eid]['status']
  _,reason=original[eid];details=dict(data,reason=reason)
  if eid in ('E:CATHOT:G.9','E:S2COUNT:B:smallmonoids'):
   details.update(status='known, cited',credited_to='Fiedorowicz' if 'G.9' in eid else 'Fiedorowicz; Sweeney')
  details['printed_components']='; '.join([label]+[labels[k] for k in components.get(n,[])])
  idx[eid].update(details);admitted[eid]=dict(row=idx[eid]['row_id'],label=label,status=details['status'])
  event(label,eid,'targeted proof check',reason+' Printed at '+label+'.')
  if n==39:event(label,eid,'refuted, with the refined statement’s id','Refuted assertion: all weak-equivalence transports have adjoints. The indexed negative statement itself holds. Correction: prop:patch-integration; obstruction: ex:patch-no-adjoint.')
 credit=scope+' '+WHO+' reconstructed the proof and its variants. '
 if n<=43 and n!=36:credit+=BASE+'patches_blind supplied independent details and alternatives. '
 if 44<=n<=48:credit+=BASE+'patches_blind supplied a post-draft review of the finite tests. '
 if n==49:credit+=BASE+'finite_monoids_census independently proved uniqueness, certified the enumeration and compared prior human sources. '
 credit+='Earlier AI material: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')
for n in (34,35,37,38,39,41,42,43):
 event(labels[n],labels[n],'independent re-proof',spec[n-34][2]+' Literal scope only; additional examples reviewed separately. See PATCHES_BLIND.md.',BASE+'patches_blind','2026-12-10T10:20:20.075287Z')
event(labels[49],labels[49],'independent re-proof','Minimal ideal, finite groups, exceptional sphere and prefix exclusions. See independent_monoids_review/frozen.sha256.',BASE+'finite_monoids_census','2026-12-10T10:07:49Z')
for name,scope in [('BASE_COMPARISON','Canonical tables and orbit sizes, before and after the side convention comparison.'),('PROPER_CORNERS','Every proper corner, admissibility and terminal sets. A singleton corner of the rectangle fails both ideal tests.')]:
 event(labels[49],'E:RESIDUE:A.5','computation or formal certificate',scope+' records/residue/'+name+'.json',WHO,json.loads((A/(name+'.json')).read_text())['at'])
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),dest:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'
edit(t,r'\input{chapters/strict_hopf_projection}',r'''\input{chapters/strict_hopf_projection}
\input{chapters/bounded_patches}''')
edit(t,r'\noindent\textit{Strict bifibrations.}',r'\noindent\textit{Representatives and finite tests.}'+'\n'+'\n\n'.join(leads)+'\n\n'+r'\noindent\textit{Strict bifibrations.}')
edit(t,'We also give a counterexample to their unrestricted faithful-base-change',r'''For posets the answer is positive. Contractible patches give
the two lifts after replacement. We compare the resulting size
bound with Raptis's model structures using Hovey's cylinder criterion.
Torus tests show why a single small category cannot represent
an arbitrary target on all small categories. We compare the counts for
the smallest monoid bases with Distler's census.
We give a counterexample to Clarke--Scherer--Zeilberger's unrestricted faithful-base-change''')
edit(t,"answering Grothendieck negatively. Levy's",r'''answering Grothendieck negatively.
On posets, contractible patches give both lifts. We compare Raptis's
model structures via Hovey's criterion and check the smallest monoid
bases against Distler's census. Levy's''')
edit(B/'chapters/strict_paths.tex','the path system from every bifibration.',r'''the path system from every bifibration. On posets use contractible
patches to obtain both transports. Test the size of a representing
category by restricting to tori.''')
bib=B/'TOME_references.bib'
updates[bib]=bib.read_text()+r'''
@article{Raptis2010Posets,author={Raptis, George},title={Homotopy theory of posets},
 journal={Homology, Homotopy and Applications},volume={12},number={2},pages={211--230},year={2010},
 url={https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/raptis-poset.pdf},keywords={verified}}
@article{Fiedorowicz1984,author={Fiedorowicz, Zbigniew},
 title={Classifying spaces of topological monoids and categories},
 journal={American Journal of Mathematics},volume={106},year={1984},pages={301--350},keywords={verified}}
@misc{Sweeney2026vTwo,author={Sweeney, Dennis},title={Homotopy Types of Small Semigroups},
 year={2026},howpublished={arXiv:2502.05276v2},url={https://arxiv.org/pdf/2502.05276v2},keywords={verified}}
@phdthesis{Distler2010,author={Distler, Andreas},
 title={Classification and Enumeration of Finite Semigroups},school={University of St Andrews},
 year={2010},url={https://hdl.handle.net/10023/945},keywords={verified}}
'''
assert sha(H/'independent_finite_tests_review/independent_finite_tests.tex')=='bfc7ecf9bc93f94919a5d217e2bd0cbb828aab8cc48bdb57d04a93c7f31826d4'
for n,eid,scope in [(44,'E:CATHOT:D.3','Gluing the two mapping cylinders.'),(45,'E:CATHOT:D.4','Final sequence and common-stage lifting.'),(47,'E:CATHOT:D.8','Minimal higher degree in the universal cover; the proof for a specified nonminimal class uses the separate suspension argument.'),(48,'E:CATHOT:D.2','Degree classes and symplectic cocycles.'),(48,'E:CATHOT:D.5','Finite normalized cochains; the global obstruction follows from the preceding argument.')]:
 event(labels[n],eid,'independent re-proof',scope+' See independent_finite_tests_review/independent_finite_tests.tex.',BASE+'finite_tests','2026-12-10T10:32:54Z')
for row in prov:
 if any(('['+labels[n]+']') in row['statement'] for n in range(44,49)):
  row['new_and_whose']+=' '+BASE+'finite_tests supplied a fresh proof of the indexed conclusions for finite tests using the first nonzero higher homotopy group.'
for n in range(34,50):print(n,labels[n],len(ms[n-34][4]))
body=updates[dest]=body.replace('4.33, p.~368','4.33, pp.~367--368')
assert len(admitted)==19
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Size of tests and existence of transports — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(R/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(R/'PATCHES_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(dest)))
print(NOW,len(inv),len(tiers))

