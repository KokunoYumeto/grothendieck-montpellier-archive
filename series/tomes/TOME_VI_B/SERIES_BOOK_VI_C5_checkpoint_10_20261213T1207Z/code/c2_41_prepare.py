from c2_ch36 import *
d=A/'C2_XV41'
c='\n\n'.join([src(a,b) for a,b in [('XV41','start.tex'),('XV_INTRINSIC','intrinsic-alt.tex'),('XV41','capture.tex'),('XV41','end.tex'),('XV41_FREQ','frequency.tex')]])+'\n'
def change(a,b):
 global c
 assert c.count(a)==1,a
 c=c.replace(a,b)
def splice(a,b,x):
 change(c[c.index(a):c.index(b,c.index(a))],x)
splice('An arrow can be small','\\hispassage',r'''When we write a functor as a filtered colimit of small
functors, we may use the same arrow at many stages
and identify its images later. Attaching cells gives
less freedom. In \emph{Les D\'erivateurs}, XV, ms.~pp.~84--85
(Montpellier 157-4, scans~210--211), Grothendieck tests
the difference on two classes in the category of small
categories. For ordinary weak equivalences of nerves
the answer in both examples is the same. There are
bounded pieces giving filtered presentations. No set of
cells suffices, even allowing retracts.

''')
change(r'''The lattice is complete and finitely presentable
as a category of objects generated under filtered colimits
by its finitely presentable elements.''',r'''This finite complete lattice is locally finitely
presentable, since each of its elements is finitely
presentable.''')
change(r'''\begin{theorem}[Small sublocalizers''',r'''For \(W\) itself the equivalence of ordinary accessibility
with generation as a fundamental localizer is due to
Cisinski, as stated by Maltsiniotis
\cite[Introduction, pp.~14--15]{Malt2005CatXV}.
See also Remark~\ref{rem:cisinski-book-thesis}.
The common choice of a smaller localizer for
\emph{intrinsic} tests needs a further argument.

\begin{theorem}[Small sublocalizers''')
change('In its model structure factor',r'''Here generation and inclusion are as in
Cisinski \cite[\S4.2.10, p.~185]{Cisinski2006}.
In its model structure factor''')
change(r'''by the small object
argument, using pushouts''',r'''by Hovey's small object
argument \cite[Theorem~2.1.14 and Corollary~2.1.15,
pp.~32--33]{Hovey1999}, using pushouts''')
change(r'''since adjoining a fixed disjoint summand preserves
\(V\).''',r'''since adjoining a fixed disjoint summand preserves
\(V\) by objectwise invariance of the Grothendieck
construction on a discrete base
\cite[Proposition~2.3.1, pp.~85--86]{Malt2005CatXV}.
Compare Grothendieck, XVI, Corollary~2.2, ms.~p.~9
(Montpellier 157-4).''')
splice('Membership is tested','Now apply\nSmith',r'''By Cisinski's classification
\cite[Examples~3.3.4--3.3.6, pp.~144--145,
Proposition~9.3.2 and Remark~9.3.3, pp.~371--373]{Cisinski2006},
the only possibilities are \(W_0\), the test that the
two categories be simultaneously empty or simultaneously
nonempty, and all maps. Indeed a strict enlargement
of \(W_0\) fails to preserve components and so falls
under his proposition. All three are small-generated
as localizers. Use the circle for \(W_0\), the fold of
two points for the intermediate class, and the map
from the empty category to the point for all maps.
For the circle see Proposition~\ref{prop:localizer-sphere-test}.
Each class is stable under pushout since components
preserve colimits and a pushout adjoining a nonempty
set along a nonempty set has a nonempty old term.
''')
change('preserve colimits and a pushout adjoining a nonempty\nset along a nonempty set has a nonempty old term.',r'''preserve colimits. For the middle test, if the old
term is empty then so is the common source, hence also
the term being adjoined. In all other cases the
pushout is nonempty.''')
change('They have a set of lifting generators.', 'They have a set of lifting generators.')
change('If \\(X\\to *\\) factors as a map in \\(W\\) followed by a\nmap in \\(rL_W\\), then \\(W_1\\subseteq W\\).',r'''The map \(X\to *\) factors as a map in \(W\) followed
by a map in \(rL_W\) if and only if \(W_1\subseteq W\).
The same equivalence holds with \(rL_{W_\infty}\)
in place of \(rL_W\). At \(W_\infty\), for an arbitrary
category \(Z\), the factorization for \(Z\to *\)
exists exactly when its classifying space is a \(1\)-type.''')
splice(r'Suppose now that \(X\to Y',r'If \(L_W=lrJ\)',r'''Here is another verification of the cylinder test,
using the opposite direction of the two structure
arrows. For \(u:A\to E\), take copies of \(E,A\)
with additional morphisms from \(e\) to \(a\) given
by \(E(e,ua)\). Glue this category along \(A\) to
its counterpart for \(q\). This is the pushout of
the construction with \(u=1_A\) along \(u\) on the
outer copy, by the description of functors out as pairs
with a transformation into the middle functor. No string
of arrows meets both outer ends. Its nerve is the union
of the two nerves along the nerve of \(A\), a homotopy
pushout since the inclusions are monic. Each half retracts
to its outer end by the right adjoint of the inclusion.
The calculation gives \(BE\amalg^h_{BA}BD\), with \(B\)
denoting classifying space. Localization preserves this
pushout by the proof of Proposition~\ref{prop:rect33-small}.
Together with saturation
\cite[Proposition~4.2.4, p.~183]{Cisinski2006}
this gives the same test on the other cylinder.

Suppose \(Y\to *\) belongs to \(rL_{W_\infty}\).
Every morphism from a category \(D\) to \(Y\) in
the ordinary localization at \(W_\infty\) has a strict
representative. Read a word in arrows and inverses from
the right. A functor \(A\to Y\) after a formal inverse
of \(q:A\to D\) in \(W_\infty\) can be replaced by a
functor \(D\to Y\). Extend \(A\to Y\) across \(i_q\)
by lifting and restrict to \(D\). Its composite with
\(q\) and the original functor are joined by the two
transformations in the span. Natural transformations
give equality in the localization because projection
off \([1]\) is a nerve equivalence. Ordinary letters
compose strictly. Induction proves the claim.
By the Thomason equivalence, this computes morphisms
in the homotopy category of spaces
\cite[Theorem~4.9, p.~321]{Thomason1980}
\cite[Proposition~2, p.~231]{Cisinski1999Dwyer}
\cite[Theorem~5.2.12, p.~224]{Cisinski2006}.

In fact \(BY\) is a \(1\)-type. Use the groups of
Theorem~\ref{thm:lg-sphere}, constructed by the
Kan--Thurston doubling in Leary
\cite[p.~3]{LearyKT} with the two large simple groups
required there. For \(n\geq2\) and an infinite
cardinal larger than the number of arrows of \(Y\)
we have an integral homology equivalence
\(h:BG\to S^n\). Every functor \(\mathbf B G\to Y\)
factors through the point, since each automorphism
group in \(Y\) is too small for a nontrivial
homomorphism from \(G\). Thus for every map
\(v:S^n\to BY\) the composite \(vh\) is nullhomotopic.
The nullhomotopy extends \(v\) over the homotopy cofiber
of \(h\). This cofiber is simply connected by van Kampen
and acyclic by the homology sequence, hence contractible
by homological Whitehead
\cite[Theorem~1.20, p.~43, \S2.1, pp.~114--115, and
Corollary~4.33, pp.~367--368]{Hatcher2002}.
Thus \(v\) extends over a ball up to homotopy, and so
also strictly by adjoining a collar. Contracting the
ball to the chosen boundary basepoint gives a based
nullhomotopy.

If \(X\to Y\) is weak for \(W\) and \(BX\simeq S^2\),
the map on classifying spaces is therefore constant
up to homotopy. In the localization at \(W\), which
inverts \(W_\infty\), an isomorphism factors through
\(X\to *\). This projection has a section, so is
invertible. Saturation and Cisinski's sphere criterion
\cite[Proposition~4.2.4, p.~183 and
Proposition~9.2.17, pp.~369--370]{Cisinski2006}
give \(W_1\subseteq W\). Conversely, under this inclusion
take \(X\to *\xrightarrow{1}*\).
As \(L_{W_\infty}\subseteq L_W\), the argument covers
both choices of right class.

For \(BZ\) a \(1\)-type take the groupoid completion
\(Z\to\Pi Z\) retaining objects. This belongs to
\(W_\infty\) by the edge and triangle presentation in
Lemma~\ref{lem:span-pushout-groupoids}. For every
\(i\in L_{W_\infty}\), Theorem~\ref{thm:po35-injections}
implies that \(i\) is injective on objects. Hence
\(\Pi i\) is an equivalence injective on objects.
It has a strict retraction. Choose isomorphisms to
objects of the image, identities on that image, and
transport each arrow back by full faithfulness.
Every functor from the source of \(i\) to a groupoid
therefore extends across \(i\), by factoring through
groupoid completion and using this retraction.
This proves sufficiency, including for the empty category.

''')
change(r'''Theorem~\ref{thm:xv-intrinsic-vp} at one finitely presentable
arrow.''',r'''Theorem~\ref{thm:xv-intrinsic-vp} at the fixed finitely
presentable arrow \(q_{\mathbb Z}:D_{\mathbb Z}^{\triangleright}
\to[1]\) which sends the new terminal vertex to \(1\)
and all old objects to \(0\).''')
change('by product stability of fundamental localizers.',r'''by product stability of fundamental localizers
\cite[Sorites~3.3.8(2), p.~145]{Cisinski2006}.''')
change('in XII, p.~113',r'in XII, pp.~112--113')
change('Corollary~3, edition p.~77','proof of Theorem~3 and Corollary~3, edition p.~77')
change('The positive implication uses Cisinski',r'''For the assertion about \(W\) see the discussion of
the principle and measurable cardinals by Maltsiniotis
\cite[Introduction, p.~15]{Malt2005CatXV}.
The positive implication uses Cisinski''')
change('from Grothendieck, XV, pp.~39--40.',r'''from Grothendieck, XV, pp.~39--40.
For arbitrary \(W\) we also have \(P_W\cap W=L_W\).
The Thomason factorization gives a member of \(P_W\)
followed by a weak equivalence, by the argument below
applied to \(W_\infty\) and then monotonicity.
Use Section~\ref{sec:xiii-intrinsic}.''')
(d/'assembled.tex').write_text(c)
print(len(c),re.findall(r'\\label\{([^}]+)\}',c))
