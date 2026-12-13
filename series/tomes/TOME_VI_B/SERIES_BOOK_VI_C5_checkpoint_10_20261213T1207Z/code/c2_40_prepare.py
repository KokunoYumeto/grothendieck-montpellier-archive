from c2_ch36 import *
d=A/'C2_XV40'
c=r'''\chapter{Which monomorphisms can one build from a set?}
\label{chap:xvmono}

Every graph is the union of its finite subgraphs.
Suppose that, at each attachment, an edge may end at
a new vertex only. Two vertices joined by edges in
both directions must then appear at the same step.
A complete graph can have any number of vertices.
This is one reason why a statement about filtered
colimits of arrows need not give a small family of
lifting tests.

We examine the proposed theorem of XV, pp.~76--84,
including the two parts of the proof that do survive.
One can select small pieces of a suitable inclusion
and take the colimit of its pushout comparisons. The
difficulty is to keep the remaining inclusion in the
prescribed class at each step. On pp.~86--98 a
cancellation property solves that problem. It gives
a direct construction with cells in the case of weak
monomorphisms. We distinguish the two uses of pushouts,
first inside a common object, then along arbitrary maps.

Throughout, the size, exactness and lifting conventions
are those of Chapters~\ref{chap:xv-cells} and
\ref{chap:xv-subobjects}. We count arrows up to
isomorphism when choosing representatives for cells.
For a set of cells, the construction and the retract
argument in the cocomplete case are those of Hovey
\cite[Theorem~2.1.14 and Corollary~2.1.15, pp.~32--33]{Hovey1999}.
Theorem~\ref{thm:xv-iteration} also covers the smaller
colimit assumptions of the manuscript.

'''+src('XV_MONO','mono.tex')+'\n\n'+src('XV_MONO','readings.tex')+'\n'
def change(a,b):
 global c
 assert c.count(a)==1,a
 c=c.replace(a,b)
change(r'''The colimit of the \(\gamma_i\) is indeed invertible.''',r'''\hispassage{xv-remaining}
The colimit of the \(\gamma_i\) is indeed invertible.''')
change(r'''Section~\ref{subsec:xiii-small}. We use a graph in which''',r'''Section~\ref{subsec:xiii-small} and Rosick\'y
\cite[Introduction, p.~1, Example~3.7(2), p.~4]{RosickyXIII}.
For induced subgraphs compare Vasey
\cite[Remark~5.9, p.~39, Example~5.13(1)--(2), p.~42]{VaseyGraphsXV}
and Lieberman, Rosick\'y and Vasey
\cite[Example~3.2(2)--(3), p.~11]{LRVCellXV}.
Here the maps control every edge with a given target.
We use a graph in which''')
change(r'''\paragraph{The extra square.}''',r'''\paragraph{A second lifting test for the same class.}
Take a star with \(d^+\) leaves pointing to its centre.
Bound all the graphs in the test set by the infinite
cardinal \(d\). Retain all the leaves and replace the
centre by one copy for each set of at most \(d\) leaves,
receiving edges just from that set. Map this graph to the
star in the indicated way. In a square for one of the tests,
each new vertex over the centre has at most \(d\) predecessors.
Use the copy indexed by their images. All leaves have
unique lifts, and every edge ending at an old vertex was
already lifted. The discrete inclusion of the whole set
of leaves into the star belongs to \(C\) and has no lift,
since none of the copies receives all its edges.
This direct test was obtained in the comparison by GPT-6
Astra (OpenAI), ChatGPT Pro mode.

'''+src('XV40_GRAPH','variants.tex')+r'''

\paragraph{The extra square.}''')
change('The right maps are exactly the split epimorphisms.',r'''The weak factorization system here is the one of
Gambino, Henry, Sattler and Szumi{\l}o
\cite[after Definition~3.1, p.~14]{GHSSComponentsXV}.
The right maps are exactly the split epimorphisms.''')
k=r'\begin{counterexample}[Two attachments over one source]'
change(k,src('XV40_GRAPH','cutoff.tex')+'\n\n'+k)
change(r'''The same incomparability test applies''',r'''\paragraph{A test with a split inclusion.}
We give a direct proof of the last obstruction.
Use the complete bipartite graph and missing incidence
of Cox, Feigert, Kamsma, Mazari-Armida and Rosick\'y
\cite[Theorem~3.6 and proof, pp.~11--13]{CoxPureXV}.
Their proof uses a pure effective square. Here one can
test a single attachment in a cellular presentation.

Interpret a span as a bipartite graph whose edges form
the middle set. Bound all proposed pure cells by \(d\),
an infinite cardinal. Use \(d^+\) left vertices, one right
vertex and an edge from each left vertex to that right
vertex. Adjoin a second right vertex with the same
incidences. This inclusion splits, hence is pure.
If it were in \(lrI\) for the proposed set \(I\),
factor it by Theorem~\ref{thm:xv-iteration}. Lifting gives
a section of the right factor fixing the original graph.
The image of the second vertex must be new. In the complex
each new right vertex belongs at birth to a single cell
and is then incident with at most \(d\) old left vertices.
Even for simultaneous attachments the new elements in
different cells are disjoint, by the pointwise pushout.
A later pure inclusion cannot add a first edge between
two old vertices, since the existence of such an edge
is a finite system with two parameters. At a limit every
edge comes from an earlier stage. The section would have
to realize all \(d^+\) incidences, a contradiction.

The same incomparability test applies''')
change(r'''The same incomparability test applies''',r'''The incomparability test of Theorem~5.1 of
\cite[p.~22]{CoxPureXV} also applies''')
change(r'''The point here is to construct the small intersections''',r'''Compare the alternating subobjects in Cisinski
\cite[proof of Proposition~1.4.20(c), pp.~59--60]{Cisinski2006}.
There a countable interleaving controls the intersection
in an inverse image of a localizer.
The point here is to construct the small intersections''')
change(r'''The construction gives actual cells, whereas''',r'''For the converse criterion with the prescribed filtered
closure see Hu and Makkai
\cite[Theorem~2.1, p.~101, and 2.2, p.~106]{HuMakkaiXIII}.
The construction gives actual cells, whereas''')
change('Here pushout stability of',r'''We use the retract proof and the test in sets in the
commentary on XV, p.~98, by GPT-6 Astra (OpenAI),
ChatGPT Pro mode. Here pushout stability of''')
change('These hypotheses on '+r'\(W\) are those',r'''\paragraph{A test using only objects.}
There is an even shorter instance of the first alternative.
Take \(I=\{\varnothing\to 1\}\) in small categories and
let \(C=lrI\). Its members adjoin a discrete summand.
Indeed the cells do precisely this. The description is
closed under retracts, since a nonidentity incident with
a new object would lift to one at a new object in the
larger arrow. Full faithfulness and injectivity on
objects also survive a retract. These conditions survive
filtered colimits by the finite tests on objects and
arrows, since any object in the image remains there and
any identity remains an identity.

Test \(W\) by bijections on the pointed set of ordered
pairs of distinct objects, with coinciding images sent
to the base point. This functor collapses the diagonal
in the square of the object set. Thus it preserves
filtered colimits and the infinite size bounds, and the
bijection argument of Section~\ref{sec:xvmono-failure}
applies. The generator passes. Its pushout along itself
is the inclusion of one point into two discrete points,
which fails. With \(C\) all functors one has the second
alternative with the same example. Indeed the right
maps are the isomorphisms. A set of generators for all
functors consists of the object and arrow tests
\(\varnothing\to 1,\ \{0,1\}\to[1]\) and the folds of
two copies of \(1\) and of \([1]\), respectively, onto
one copy. Lifting gives surjectivity first on objects
and then on each hom set. The folds give injectivity.
This test was obtained in the comparison by GPT-6 Astra
(OpenAI), ChatGPT Pro mode.

These hypotheses on \(W\) are those''')
change('Neither example\nassumes','None of these examples\nassumes')
change('fails both tests for','fails all three categorical tests for')
change('from the check of 27 November 2026 by GPT-6 Astra','from the SA32 check B27 of 27 November 2026 by GPT-6 Astra')
change(r'''For a fixed set of generators in the cocomplete case,
the factorization and retract steps are those of
\cite[Theorem~2.1.14 and Corollary~2.1.15,
pp.~32--33]{Hovey1999}. For a full subcategory''',r'''For a full subcategory''')
change('In either case the stopping',r'''On scan~206, line~3, the bound is on the cardinality
of the ordinal \(\alpha\), by the distinctness of
the stages below it. It is not a bound on the size of
an object \(A_\alpha\). In either case the stopping''')
change('For presheaves this is Cisinski',r'''The existence of a small family and the factorization
for a topos are due to Cisinski
\cite[Definition~1.28, Proposition~1.29 and
Corollary~1.30, p.~50]{CisinskiToposXV}.
Here we specify the images and verify the cellular assertion.
For presheaves this is Cisinski''')
change('The presheaf form of the enlargement argument is',r'''For the enlargement by weak intersections in a topos see
Cisinski \cite[Lemma~1.27 and proof, pp.~49--50]{CisinskiToposXV}.
The presheaf form of the enlargement argument is''')
change(r'''The right maps are exactly the split epimorphisms.''',r'''For a failure of small generation of a split pair
in abelian groups compare Rosick\'y
\cite[Example~2.8, p.~5]{RosickySplitXV}.
The right maps here are exactly the split epimorphisms.''')
change(r'''giving \(1\to B\mathbb Z\), which fails the test.''',r'''giving \(1\to B\mathbb Z\), which fails the test.

For a two-object variant compare Teixeira
\cite[Proposition~2.10, pp.~5--6, proof on p.~6,
and Example~A.5, p.~24]{TeixeiraXV}.
In his example for isomorphism classes, two arrows
in opposite directions are subject to the first inverse
equation in one quotient, to the second in another.
The three input categories have discrete cores. In the
pushout the arrows become mutual inverses, so the
inclusion of either quotient fails the core test.''')
print(len(c),len(numbered(c)))
(d/'assembled.tex').write_text(c)
