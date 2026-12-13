from c2_41_prepare import *
def change(a,b):
 global c
 assert c.count(a)==1,a
 c=c.replace(a,b)
def splice(a,b,x):
 change(c[c.index(a):c.index(b,c.index(a))],x)
change('Kan--Thurston doubling in Leary\n\\cite[p.~3]{LearyKT} with the two large simple groups\nrequired there.',r"""sphere construction of Baumslag, Dyer and Heller
as described by Leary \cite[p.~3]{LearyKT},
using here the large simple acyclic overgroups of
Proposition~\ref{prop:lg-acyclic}.""")
change('Corollary~2.2, ms.~p.~9\n(Montpellier 157-4)','Corollary~2.2, ms.~p.~9\n(Montpellier 157-4, scan~279)')
change('In the groupoid completion the chosen paths',r'''In the groupoid completion, as in Quillen
\cite[\S1, Proposition~1, p.~90]{Quillen1973},
the chosen paths''')
change(r'\S2.1, pp.~114--115',r'Theorem~2.13, p.~114')
change(r'''\begin{theorem}[When the intrinsic class''',r'''\paragraph{A second proof of small capture.}
For \(f:A\to B\) and \(a:A\to X\), use the comparison
from the opfibred integral of \(B\leftarrow A\to X\)
to the ordinary pushout. This comparison belongs to
\(W\) for all \(a\) if and only if \(f\in P_W\).
Indeed if all the comparisons are weak, use the
objectwise invariance of the integral under a weak
change of \(X\), by Maltsiniotis
\cite[Proposition~2.3.1, pp.~85--86]{Malt2005CatXV},
then two out of three. Conversely for \(f\in P_W\)
push out the collapse from the integral for
\(A\leftarrow A\to X\) to \(X\), a nerve equivalence
under \(A\) by Proposition~\ref{prop:pog41-integrals}.
This gives precisely the required comparison.
In particular monotonicity follows directly.

Only finitely presented changes under \(A\) are needed
here in the relative sense. Take
\(A\to A\amalg_K H\) for \(K\to H\) between finitely
presentable categories, and all \(K\to A\).
Indeed a category is presented by its arrows, identity
and composition relations. Use finite graphs and finitely
many path relations in such a presentation, taking finite
sets of objects too. For a functor include the images of
the source objects and arrows, and impose the images of
the chosen relations in the target. These finite choices
form a filtered diagram presenting the arrow. Its terms
are finitely presentable, since the choices of images
and the equalities to verify are finite. Change all the
sources to \(A\) by the construction of H\'ebert
\cite[proof of Proposition~1.2, p.~272]{HebertCosliceEarlyXV}.
The two outputs of the comparison commute with this
filtered colimit. For the integral the objects and
arrows are given by the three tags and the Hom sets
in the target terms of the span arrows. For the
pushout use commutation of colimits. The same list
tests \(L_W\) by the inclusion of the new term in
the pushout. Generating by these outputs proves
simultaneous capture again.

\begin{theorem}[When the intrinsic class''')
change(r'''For a direct failure of \(b_\pi\)''',r'''There is a second choice of coefficients. Take all
subgroups of \(G_k\) of cardinality strictly less than
\(|G_k|\), for all \(k\). In this version use also that
every endomorphism of \(G_k\) is multiplication by an
integer. This follows from rigidity and Prze\'zdziecki
\cite[Theorem~3.14, p.~9]{PrzAbRect33}, with the identity
as the single basis element. Every nonzero such map is
injective by torsion freeness. Hence no \(G_j\) maps
nontrivially into a coefficient, even at its own index.
Choose \(|G_j|>d\), possible since the isomorphism
types of groups of bounded size form a small set. Every
subgroup used in the preceding argument is again a
coefficient. This avoids counting exceptional indices.

For a direct failure of \(b_\pi\)''')
change(r'''The same subgroup presentations by \(q_S\)''',r'''In the second choice of coefficients, take again
\(|G_j|>d\). The same subgroup presentations by \(q_S\)''')
change('Lemmas~1.2--1.3, p.~155]{BBIntrinsicXV}.',r"""Lemmas~1.2--1.3, p.~155]{BBIntrinsicXV}.
We test the conclusion of XV, \S6, on these classes
directly. In particular we do not assume that weak
equivalences are monomorphisms.""")
change(r'''The last argument uses the ordinal tests for \(W_\infty\).
The general proof for \(Q\) gives closure under sufficiently
filtered colimits.''',r'''There is also a proof using finite simplicial sets.
Write \(D(K)=\Delta/K\). For any category \(X\), the
last-vertex map \(D(NX)\to X\) is universally weak.
After pulling back along \(F:A\to X\), consider the comma
category of the projection over \(a\). Its objects are
strings ending at \(F(b)\) with an arrow \(b\to a\).
Append the image of this arrow, moving the end to \(a\).
Extend each simplex operator to take the new last vertex
to the new last vertex. The inclusions of the old strings
and of the last vertex give transformations into this
functor from the identity and from the constant string
at \(F(a)\), respectively. Use Quillen
\cite[\S1, Theorem~A, p.~93]{Quillen1973}.

We may therefore replace a weak arrow \(X\to Y\) over
the base by \(D(NX)\to D(NY)\), even after pullback.
Raptis and Rosick\'y
\cite[Theorem~4.2, p.~8 and Corollary~5.1, p.~11]{RaptisRosickyXV}
express the nerve arrow as a filtered colimit of weak maps
\(K\to M\) between finite simplicial sets. Applying \(D\)
preserves this colimit, by the description of arrows by
simplex operators. The maps \(D(K)\to D(M)\) are weak
by the last-vertex comparison
in the proof of Lemma~\ref{lem:bounded-patches-type}.
Each base map comes from a simplicial map from the
finite \(M\) to the nerve of the base, followed after
\(D\) by the last-vertex map. This simplicial map
factors through a stage. The preceding proof by passage
to stages now applies. The category \(D(M)\) itself
need not be finite.''')

change(r'''\section{Changing the source of a test}''',r'''For arbitrary fundamental localizers the answer to the
accessibility question for either class separately is
equivalent to Vop\v{e}nka's principle. The obstruction
to a small family of cells is already visible on a
sphere. The two arguments meet in the following steps.
\begin{enumerate}
\item Push a test out to the prescribed source, then
factor it. Testing the right factor suffices by lifting,
and the change of source can be made on small diagrams.
\item For small categories the Thomason right class works
for every localizer. The small tests for any given set
of cofibrations therefore take values in a single
small-generated sublocalizer.
\item If a set generates the intrinsic cofibrations by
lifting, this smaller localizer admits a model with all
objects cofibrant. The large groups over the sphere
force the two-sphere to become aspherical.
\item A cylinder detects weak maps by couniversal maps.
Lifting against the latter gives strict representatives
of maps into the receiving object. The same groups then
force its classifying space to be a \(1\)-type.
\item Under the principle Cisinski's localizers are all
small-generated. When the principle fails, a second cone
turns homomorphisms between abelian groups into classes
in degree two. They obstruct even a solution set for one
fixed arrow.
\end{enumerate}

\section{Changing the source of a test}''')
change('In particular '+r'\(W_\infty\) and \(P_{W_\infty}\) satisfy','In particular '+r'\(W_\infty\) and \(P_{W_\infty}\) satisfy')
(d/'final.tex').write_text(c)
assert len(numbered(c))==8
t=B/'TOME.tex'
bfile=B/'TOME_references.bib'
s=bfile.read_text()
for a,bx in [('Theorem3.1 p8','Theorem 3.1, p.~8'),('Version1, 30 September2025; Theorem1.5 and its first proof, Lemma2.3, Theorem3.2','Version 1, 30 September 2025. Theorem 1.5 and its first proof, Lemma 2.3, Theorem 3.2'),('sections1.5.3 and1.5.5, pp.7--8. arXiv metadata: first submission21January2011','sections 1.5.3 and 1.5.5, pp.~7--8. First submission 21 January 2011')]:
 assert a in s,a
 s=s.replace(a,bx)
for a,z in [('XV41','extra.bib'),('XV41','pure.bib'),('XV_INTRINSIC','intrinsic-alt.bib'),('XV41_CAT','extra.bib'),('XV41_FREQ','frequency.bib')]:
 extra=src(a,z)
 for k in re.findall(r'@\w+\{([^,]+),',extra):assert '{'+k+','not in s,k
 s+='\n'+extra+'\n'
lit=read(B/'LITERATURE.tsv')
old=next(x for x in lit if x['key']=='CTBis37')
new=next(x for x in lit if x['key']=='CisinskiTabuadaDL36')
for key in ('scope','reading_record','how_used'):new[key]+=' / '+old[key]
lit.remove(old)
q=re.search(r'(?ms)^@article\{CTBis37,.*?(?=^@)',s)
assert q and q[0].count('10.1112/S0010437X11005380')==1 and s.count('10.1112/S0010437X11005380')==2
s=s[:q.start()]+s[q.end():]
passages=read(B/'HIS_PASSAGES.tsv')
passages.append(dict(id='xv-access',cote='157-4',page_file='157-4_scan211.tex',first_line=3,last_line=3,why='XV p.85 poses both tests and the intersection question. Two raised signs affect the identity of the second class.',commentary=r'''The twice repeated marking on the manuscript appears to be \(W^{\mathrm{univ}}\), as on p.~40. The passage as printed here suggests \(W\) itself. In this chapter both readings lead to an affirmative answer on accessibility for \(W_\infty\), and to a negative answer on generation by cells.'''))
if '--apply'in sys.argv:
 assert '41_intrinsic' not in t.read_text()
 (B/'chapters/41_intrinsic.tex').write_text(c)
 j=r'\input{chapters/40_mono}'
 assert t.read_text().count(j)==1
 t.write_text(t.read_text().replace(j,j+'\n'+r'\input{chapters/41_intrinsic}'))
 bfile.write_text(s)
 write(d/'MERGED_BIB_KEY.tsv',[old,new])
 write(B/'LITERATURE.tsv',lit)
 for name in ['chapters/kan_duality.tex','PROVENANCE.tsv','SOURCE_TIERS.tsv','METHOD_CREDITS.tsv','INVENTORY.tsv']:
  p=B/name
  if 'CTBis37' in p.read_text():p.write_text(p.read_text().replace('CTBis37','CisinskiTabuadaDL36'))
 p=B/'chapters/40_mono.tex';p.write_text(p.read_text().replace('In the preceding example require in addition that each',r'In the graph of Counterexample~\ref{ce:xvmono-graph} require in addition that each'))
 write(B/'HIS_PASSAGES.tsv',passages)
 print('integrated',len(c))
