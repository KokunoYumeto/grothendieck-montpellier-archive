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





F=B/'records/independent_total_counter20';V=B/'records/exactness22';V.mkdir(exist_ok=True)
E={r['eid']:r for r in rows(F/'mapping.tsv')+rows(F/'odd_mapping.tsv')}
assert len(E)==18
N={e:a['inventory_id'] for e,a in E.items()}
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv') if x['eid'] in E}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}

r=(F/'counterexample.tex').read_text().split('\n',1)[1]+'\n'+(F/'odd.tex').read_text().split('\n',1)[1]
def sub(a,b):
 global r
 assert r.count(a)==1,a[:120]
 r=r.replace(a,b)
def before(a,p):
 sub(a,p+'\n'+a)
L={};spec=[]
def statement(env,label,title,st,orig,aim,insert=None):
 ids=['B-'+i for i in orig.split(' ') if i]
 assert all(i in N.values() and i not in L for i in ids)
 for i in ids:L[i]=label
 spec.append(dict(env=env,label=label,title=title,statement=st,ids=ids,aim=aim))
 if insert:
  body='\\begin{'+env+'}['+title+']\\label{'+label+'}\n'+st+'\n\\end{'+env+'}\n'
  before(insert,body)
def block(x):
 return r.split(x,1)[1].split('\n',1)[0]
sub(r"""The cokernel of the
two differences of the three vertex maps has first derived
colimit \(R\).""",r"""For the vertex maps \(v_i:V\to W\) from a point to
an ordered edge, put \(P_T=R[\mathcal C(T,-)]\) in the category
\(\mathcal C\) under consideration. The column
\[
 P_W\longrightarrow P_V\oplus P_V,\qquad
 g\longmapsto (gv_2-gv_1,gv_3-gv_1)
\]
is injective and its cokernel has first derived colimit \(R\).
In particular, the three maps have no common affine post-equalizer
over \(R\).""")
sub('The three vertex maps','Totality does not imply exactness')
statement('theorem','thm:tc20-example','Totality does not imply exactness',r.split(r'\label{thm:tc20-example}',1)[1].split(r'\end{theorem}',1)[0].strip(),'04539 04552 01783 04469','A countable total category without a weak terminal object has nonexact colimits over every nonzero unital ring. Its three vertex maps have no simultaneous affine equalizer.')
sub(r'every point and every hyperedge is strong for \(k=3,a=2,b=3\).',r'every point and every hyperedge is strong, again for all parameters.')
sub(r"""strength is transitive. The point and the ordered
single-edge triple belong to this subcategory, which
has discrete objects of unbounded size.""",r"""strength is transitive. The subcategory contains all finite
nonempty edgeless structures and hence has objects of
unbounded size. At \(k=3,a=2,b=3\) it also contains the
ordered triple with its single edge.""")
statement('lemma','lem:tc22-closure','Amalgamation over a strong subobject',r"""For every \(k,a,b\) as above, strong subobjects are
closed under intersection, restriction and composition.
Free amalgamation over a strong subobject is possible,
including over the empty set. It can be chosen functorially
in one factor with the other and the base fixed.""",'01305 04541','Submodularity gives restriction of strong embeddings. The free union formula gives strong amalgamation, functorially in a variable factor.',r'The function \(d\) is submodular.')
before(r'The function \(d\) is submodular.',r'\begin{proof}')
before(r'\paragraph{The point-and-edge variant.}',r'\end{proof}')
statement('theorem','thm:tc22-actions','Totality for all parameters',r"""In \(\mathcal C(k,a,b)\), and in its full subcategory
with strong points and edges, every component of the elements
of every covariant set action is weakly contractible. Both
categories are totally \(W_\infty\)-aspherical.""",'01313','A determining set for a label reduces its orbit to a nonempty cosieve of embeddings under a fixed base. This gives totality in every arity.',r'\paragraph{Two reductions for actions.}')
before(r'\paragraph{Two reductions for actions.}',r'\begin{proof}')
before('% B-04540 B-01313',r'\end{proof}')


def promote(start,end,env,l,t,ids,aim):
 a=r.index(start);b=r.index(end,a)
 v=r[a:b].strip()
 statement(env,l,t,v,ids,aim)
 sub(v,'\\begin{'+env+'}['+t+']\\label{'+l+'}\n'+v+'\n\\end{'+env+'}\n\n\\begin{proof}')
promote(r'Let'+'\n'+r'\(B,C\leq P\)', 'Here is one consequence','lemma','lem:tc22-bridge','Alternating agreement on two subobjects','04540','Agreement on the intersection of two strong subobjects extends to a finite chain alternating agreement on the two subobjects.')
before('% B-01313 B-04550 B-04547',r'\end{proof}')
statement('proposition','prop:tc22-stabilizers','Intersection and least supports',r"""Let \(M\) be the countable strong homogeneous limit for
either category and \(G=\operatorname{Aut}(M)\), with the topology
of pointwise convergence. For finite strong subsets let \(G_B\)
denote the pointwise stabilizer. Then
\[
 \operatorname{Fix}_M(G_B)=B,\qquad
 \langle G_B,G_C\rangle=G_{B\cap C}.
\]
Every open subgroup is \(G_F\) for a least finite strong support
\(F\), possibly empty. Here \(F\subseteq B\) whenever \(G_B\)
is contained in the subgroup.""",'04550 04547','Alternating agreement gives algebraic generation of the intersection stabilizer. The order forces each open subgroup to be a pointwise stabilizer.','Include the empty structure temporarily.')
before('Include the empty structure temporarily.',r'\begin{proof}')
before('% B-04549 B-04552 B-01313',r'\end{proof}')


statement('proposition','prop:tc22-orbit','The open subgroup criterion',r"""For either ordered category above, the assertion that every
open subgroup is the pointwise stabilizer of some finite
strong subset suffices for totality. The action may have
arbitrary sets as values and noninjective transition maps.""",'04549','Passing to fixed subsets of a discrete group action recovers all components up to weak equivalence, including those of noninjective actions.','Here is the second proof of totality')
before('Here is the second proof of totality',r'\begin{proof}')
before('% B-04548 B-01313',r'\end{proof}')
statement('proposition','prop:tc22-pair','Affine equalization of a parallel pair',r"""Both categories are quasi-filtered. In particular, for each
\(f,g:P\to X\) there exist an object \(Y\) and a finite integral
combination \(t\) of arrows \(X\to Y\) with augmentation one
such that \(tf=tg\).""",'04548','A walk with zero signed length yields affine equalization of any two ordinary arrows with common source and target.','The total categories just proved')
before('The total categories just proved',r'\begin{proof}')
before('% B-04536 B-04539 B-04552 B-04553',r'\end{proof}')


statement('proposition','prop:tc22-column','The projective resolution',r"""The column in Theorem~\ref{thm:tc20-example} is a split
injection at each object, with free cokernel there. As a
diagram the cokernel has projective dimension one and its
only nonzero positive derived colimit is \(R\), in degree one.""",'04536 04553','At a vertex incident to just one support edge the column has a unit pivot. Its cokernel is objectwise free but has first derived colimit equal to the coefficient ring.',r'Let \(V\) be the point and \(W\) the ordered triple')
before(r'Let \(V\) be the point and \(W\) the ordered triple',r'\begin{proof}')
before(r'\paragraph{A sharp bound for each pair.}',r'\end{proof}')
sub(r'\paragraph{A sharp bound for each pair.}\label{par:tc20-sharp}',r'\phantomsection\label{par:tc20-sharp}')
promote(r'For the same \(V,W\)',r'Indeed, form a graph','proposition','prop:tc22-sharp','A sharp bound for each pair','','For every pair of vertex inclusions the minimum integral affine support is five arrows and the minimum target has ten vertices. Both bounds are attained together.')
sub('Indeed, form a graph','Form a graph')
before('% B-04469 B-01783',r'\end{proof}'+'\n'+r"""
\paragraph{The two differences in a row.}\label{par:tc22-row}
The direction of the map matters. Write \(P_T=R[A(T,-)]\)
and \(\partial_j(g)=gv_j-gv_1\). In either category, replacing
the column by the row \(D'=(\partial_2,\partial_3):P_W^2\to P_V\)
gives
\[
 L_1\operatorname{colim}_A(\operatorname{coker}D')=0 .
\]
Indeed, form a cycle on four vertices \(x_i\), with indices
modulo four, and a new private vertex \(y_i\) for each
edge. The only triples are \(\{x_i,x_{i+1},y_i\}\).
Every nonempty proper selection of \(r\) triples covers at
least \(2r+1\) vertices, and the four together have
predimension four. With no edges the predimension is twice
the cardinality. A triple has predimension three, and every
proper extension has predimension at least four.
Thus every point and triple is strong, for any ordering.

In a given order write each difference \(x_{i+1}-x_i\)
in the free vertex module as the image under \(D'\) of
a combination of the two generators belonging to the
increasing embedding of that triple. The sum of the four
lifts belongs to \(\ker D'\). Fix \(x_0<x_1\) and vary only
\(y_0\), placing it below, between, or above these two vertices.
The other three summands have the same images in
\(\operatorname{colim} P_W^2=R^2\), whereas the first contributes,
respectively,
\[
 (-1,1),\qquad (0,1),\qquad (1,0).
\]
The pairwise differences span \(R^2\). Hence the map from
\(\operatorname{colim}\ker D'\) onto this module is surjective,
so \(\operatorname{colim}\operatorname{im}D'=0\) by right exactness.
The exact sequence with projective middle term \(P_V\)
now gives the asserted vanishing.
""")
promote('The direction of the map matters.',r'Indeed, form a cycle','proposition','prop:tc22-row','The row of differences','','The row made from the same two differences has cokernel with zero first derived colimit. A cycle on four vertices supplies both generators of the relations after colimit.')
sub('Indeed, form a cycle','Form a cycle')
before('% B-04469 B-01783',r'\end{proof}')
sub(r'\paragraph{The two differences in a row.}\label{par:tc22-row}',r'\phantomsection\label{par:tc22-row}')
before('% B-04546',r"""
A second way of ordering the quotient uses one extra change
of coordinates. On each interval of the complement of the
fixed set of \(h\), either \(h(t)>t\) everywhere or the reverse
holds everywhere. Each forward orbit there tends to the
corresponding end, since any interior limit would be fixed.
Thus for all sufficiently large \(k\), in every such interval
meeting \(g(S)\) the points of \(h^{2k}g(S)\) there lie strictly
beyond all the points of \(f(S)\cup g(S)\) there, in the
direction of motion. The same \(k\) works on all intervals,
by finiteness. We may prescribe an increasing homeomorphism
\(w\) by interpolation so that
\[
 w g=f,\qquad w h^{2k}g=h^{2k}g.
\]
Indeed the two prescriptions respect order on each interval,
and agree at fixed points. Place copy \(i\) by \(h^i\) for
\(i\leq2k\) and by \(w h^{4k+1-i}\) for \(i>2k\).
On each chain the internal joins agree by \(hf=g\).
The two end joins agree by the two conditions on \(w\),
respectively at indices \(4k\) and \(2k\).
The quotient therefore has a real coordinate strictly increasing
on each copy. Breaking ties between distinct points preserves
all these orders.
""")
statement('lemma','lem:tc22-quotient','The quotient and all coincidences',r"""For injections of finite sets whose partial bijection has no
nonconstant cycles, use a pair of chains of lengths \(2k+1,2k\),
with \(k\) at least the maximum number \(L\) of vertices on
a nonconstant path, and \(k\geq1\). The path coordinates below
give precisely their set colimit. The subsets on which distinct
copy maps agree number at most \(2L-1\); they are exactly the
ones described below.""",'04590 04571','Using the true length of each path gives the set quotient and the complete list of coincidence subsets of distinct copies.',r'\paragraph{The set quotient.}')
before(r'\paragraph{The set quotient.}',r'\begin{proof}')
before('% B-04592',r'\end{proof}')
statement('proposition','prop:tc22-order','Order on the signed construction',r"""For increasing injections \(f,g\) between finite ordered sets,
the same quotient admits an order making all the copy maps
increasing for every sufficiently large \(k\).""",'04592','Comparison of finitely many forward orbits orders the two chains compatibly for every sufficiently large length.','For linearly ordered finite sets and increasing injections,')
before('For linearly ordered finite sets and increasing injections,',r'\begin{proof}')
before('% B-04546',r'\end{proof}')
promote(r'Now take \(f,g\) in \(\mathcal C_\delta\)', 'Indeed every point outside','lemma','lem:tc22-growth','A length bound for strength','04546','The interval of occurrences of a nonfixed vertex bounds the predimension loss on closing a chain. The two chains give a second affine equalizer construction.')
sub('Indeed every point outside','Every point outside')
before(r'\paragraph{The signed sum.}',r'\end{proof}')
assert len(spec)==13 and set(L)==set(N.values())


sub(r'\cite[\S1, Theorem~A]{Quillen1973}',r'\cite[\S1, Theorem~A, pp.~93, 95--96]{Quillen1973}')
sub(r'\cite[Proposition~3.2]{ExactTotal2026}',r'\cite[Proposition~3.2, p.~7]{ExactTotal2026}')
sub(r'\cite[Theorem~2.6]{EvansHubickaNesetrilSparseGraphs2019}',r'\cite[Theorem~2.6, preprint p.~8]{EvansHubickaNesetrilSparseGraphs2019}')
sub(r'\cite[Proposition~3.2 and Theorem~4.10]{ExactTotal2026}',r'\cite[Proposition~3.2, p.~7, and Theorem~4.10, p.~13]{ExactTotal2026}')
sub(r'\cite[\S\S B.4--B.6, pp.~376--380]{AKR1981Action}',r'\cite[\S B.5, (5)--(7), pp.~377--378, and \S B.6, (9)--(11), pp.~379--380]{AKR1981Action}')
prefix='https://kokunoyumeto.github.io/results-library/'
integr=[];es={v:k for k,v in N.items()}
for x in spec:
 label=x['label'];lines=[]
 for u in x['ids']:
  e=es[u];v=lib[e];assert not v['survivor'] and v['url'].startswith(prefix)
  lines.append(r'\resultslibrary{'+v['library_number']+'}{'+v['url'].removeprefix(prefix).replace('#',r'\#')+'}')
  i=E[e]['integration_line']
  if not i:
   assert u=='B-04469';continue
  z=si[int(i)]
  assert z['eid']==e or (i=='181' and not z['eid'] and e=='E:TOTEX2:A:coefficients' and z['id']=='homology-additions-lemma-a-coefficients')
  assert z['action']=='keep'
  lines.append(r'\integratedlabel{'+z['id']+'}')
  integr.append(dict(row=i,source_id=e,integration_id=z['id'],result_number=v['library_number'],short_tag_in_library=v['as_tag'],printed_label=label))
 i=r.index(r'\label{'+label+'}')
 mark=r'\end{'+x['env']+'}'
 j=r.index(mark,i)+len(mark)
 if lines:r=r[:j]+'\n'+'\n'.join(lines)+r[j:]
assert len(integr)==17


before(r'\subsection{An alternating chain of embeddings}',r"""
\paragraph{A minimum intersection and the entire component.}
\label{par:tc22-minsupport}
We give a second finite argument for
Theorem~\ref{thm:tc22-actions}. It identifies a whole component
after the quotient by eventual equality, without first
replacing the component by an orbit.

Keep \(x\in K(P)\). To an equivalent pair \(f,g:P\to X\)
associate the increasing partial bijection \(g^{-1}f\) of \(P\).
Such partial bijections are closed under composition: glue the
targets freely over the second copy in the first pair and the
first copy in the next. By transitivity the outer copies are
equivalent; the intersection of the two targets is exactly the
identified copy, so even the domain of the composite is correct.
Choose a partial bijection \(t\) whose domain has least size.
The domain of \(t^2\) has the same size, so the range of \(t\)
is its domain. Thus \(t=1_S\) on a strong subset \(S\) of \(P\),
by order and restriction. For every partial bijection \(u\)
from an equivalent pair, \(1_S u 1_S\) has rank at least
\(|S|\), so it is the identity there. Every equivalent pair
agrees on \(S\).

For the converse suppose \(S\ne P\) and take \(f,g\) realizing
\(t\). This time use an even number \(n\geq2\) of blocks \(X\),
with \(n>d(P)-d(S)\), alternating the pairs \((f,g)\) and
\((g,f)\) at successive steps. As the two images intersect
precisely in their common \(S\), the end copies are free over
\(S\). All identifications preserve the original coordinate
in \(X\). We can therefore place all occurrences of each
coordinate in its own interval, the intervals in the order
of \(X\). The ends both correspond to \(f\); the two occurrences
of any doubled end vertex may be ordered either way.

The union of the ends is strong. In a proper enlargement, if
each block contributes a new selected point beyond the
preceding union, starting with \(P_0\), the predimension is
at least \(d(P)+n>2d(P)-d(S)\). Otherwise the first block
contributing no new selected point has outgoing seam meeting
the enlargement just in \(S\), since that seam outside \(S\)
was new. This cannot be the last block. Cutting at this seam
gives the same strict inequality by strength of the two ends
in their respective halves. Equality of labels therefore descends
to the ordered free pair. In the interpolation above use at
least two steps. Consecutive copies are then free over \(S\)
with strong union, since every intermediate copy is fresh.
They already have the allowed coordinate order, so no further
copy is needed. This proves sufficiency of agreement on \(S\).

For a label \(y\in K(Y)\) in the same component, take a common
successor \(f:P\to X,\ g:Y\to X\) with \(K(f)x=K(g)y\).
Duplicate \(X\) over \(gY\). The two induced copies of \(P\)
are equivalent, whence \(fS\subseteq gY\).
Thus \(s_y=g^{-1}f|_S:S\to Y\) is defined and strong.
Amalgamation over \(Y\) of two choices proves independence,
and amalgamation along \(h:Y\to Z\) gives
\(s_{K(h)y}=h s_y\). If \(s_y=s_z\) for two labels on \(Y\),
amalgamate their common successors over \(Y\). Agreement on
\(S\) makes the images of \(x\) equal and injectivity gives
\(y=z\). Hence this assignment identifies the component with
a full cosieve of \(A_S\): every further embedding transports
the label, uniquely by the last calculation. This contracts
the component.
""")
sub(r'The second proof uses a finite extension argument. \begin{lemma}',r'We turn to an extension property of strong embeddings.'+'\n'+r'\begin{lemma}')
sub('Here is the second proof of totality, using the classification','We now deduce totality from the classification')

js(V/'statements.json',spec)
save(V/'integrations.tsv',integr)
(V/'strong_order.tex').write_text(r)
print(len(spec),len(r),len(integr))

