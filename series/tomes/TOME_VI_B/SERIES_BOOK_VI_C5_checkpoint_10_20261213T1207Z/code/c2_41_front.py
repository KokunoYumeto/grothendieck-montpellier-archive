from c2_ch36 import *
p=B/'TOME.tex';s=p.read_text()
a=r'''\paragraph{Attaching cells.}
Simultaneous attachment gives the comparison by its
universal property (p.~\pageref{thm:xv-iteration}).
For presheaves the comparison is monic under the two
cancellation hypotheses (p.~\pageref{prop:xv-monic}).
An ordinal too short in cofinality can miss a lifting
problem (p.~\pageref{ce:xv-ordinal}).
Free diagrams give simultaneous bounds on the stages
and the indexing set (p.~\pageref{prop:xv-size-diagrams}).
The starting rank can fail (p.~\pageref{ex:xv-support}).
Counting isomorphism classes of arrows loses both the
number of scalar maps (p.~\pageref{ce:xv-field}) and the
possible global orbit types (p.~\pageref{ce:xv-orbit}).
Bounds on actual arrows repair the estimate
(pp.~\pageref{prop:xv-hom}, \pageref{thm:xv-bound}).
The examples on p.~\pageref{ce:xv-three} separate the
recognition tests. With the stated first lifting system,
solutions at the generators, a small second family of
cells and filtered presentations of weak arrows are
equivalent (p.~\pageref{thm:xv-selection}).

\paragraph{Bounded subobjects.}
A presenting family suffices to test least images
(p.~\pageref{prop:xv-least-images}). Bounds on quotients
and on subobjects differ (p.~\pageref{ex:xv-image-bounds}),
even with finite limits on the bounded part in the reverse
test (p.~\pageref{ex:xv-kernel-bounds}). A colimit of
subobjects need not be a cofinal family
(p.~\pageref{ex:xv-undirected}).
Counting arrows supplies the filtration for categories
(p.~\pageref{lem:xv-small-cat}).
The retract obstruction and the failure of closure of
the image of the monic stages require separate corrections
(pp.~\pageref{ex:xv-retract}, \pageref{ex:xv-nonclosed}).
Alternating between two presentations proves the corrected
membership criterion (p.~\pageref{prop:xv-membership}).
Regrouping filtered colimits gives the bounded closure
test and the generation theorem at a matching rank
(pp.~\pageref{prop:xv-filtered-total}, \pageref{thm:xv-envelope}).
The resulting correspondence for subobjects
(p.~\pageref{cor:xv-bounded-correspondence}) can fail
with asymmetric bounds (p.~\pageref{ex:xv-asymmetric})
or without exactness (p.~\pageref{ex:xv-last-constant}).
A support condition defeats the bounded test at a
fixed rank (p.~\pageref{ex:xv-support59}). The two
cardinal restrictions on intersections and unions
are sharp (p.~\pageref{ex:xv-operations}).

\paragraph{Monomorphisms.}
A class of inclusions of graphs has bounded filtered
presentations and no set of lifting generators
(p.~\pageref{ce:xvmono-graph}). A prescribed uniform
length bound fails even in the coherent case
(p.~\pageref{ce:xvmono-length}).
Amalgamation and composition give different tests
(pp.~\pageref{ce:xvmono-amalgams}, \pageref{ce:xvmono-loopless}).
Pure inclusions of spans separate filtered presentation
from small generation (p.~\pageref{prop:xvmono-pure}).
Strict extension consumes a new subobject or a new map
(p.~\pageref{lem:xvmono-extension}). A proper class of
possible steps need not give the conclusion
(p.~\pageref{ce:xvmono-large}).
A small family gives the slice test for injectives
(p.~\pageref{thm:xvmono-generation}), with explicit
cells on a site (p.~\pageref{cor:xvmono-topos}).
Effective unions alone need not suffice
(p.~\pageref{ce:xvmono-beke}). In small categories both
pushout stability and the union test can fail
(p.~\pageref{ce:xvmono-cat}).
For weak monomorphisms the bounded intersection argument
works by cancellation (p.~\pageref{thm:xvmono-weak}).
A solution set can supply the intersections
(p.~\pageref{prop:xvmono-interleave}).
The two systems then give the acyclic equalities
(p.~\pageref{cor:xvmono-model}). The unrestricted
intersection assertion fails even for small categories
(p.~\pageref{ce:xvmono-catintersection}).

\paragraph{Intrinsic cofibrations.}
All four intrinsic classes in a combinatorial model
category are accessible (p.~\pageref{thm:xv-intrinsic-access}).
For ordinary weak equivalences of categories, intrinsic
fibrations are closed under all filtered colimits
(p.~\pageref{cor:xv-intrinsic-ordinary}).
A single smaller localizer captures any small family of
intrinsic cofibrations and couniversal equivalences
(p.~\pageref{thm:xv-intrinsic-capture}).
The sphere tests in dimensions two and one decide
small lifting generation for intrinsic cofibrations
and weak equivalences respectively
(p.~\pageref{thm:xv-intrinsic-small}).
The couniversal class recovers the entire localizer.
For ordinary weak equivalences the factorization
to a point exists precisely for categories representing
\(1\)-types (p.~\pageref{thm:xv-intrinsic-recovery}).
Adding a second cone realizes the vanishing of maps of
groups (p.~\pageref{lem:xv-intrinsic-cones}).
For each of the five classes separately, accessibility
for every fundamental localizer is equivalent to
Vop\v{e}nka's principle (pp.~\pageref{thm:xv-intrinsic-vp},
\pageref{cor:xv-intrinsic-vp-right}).

'''
assert 'pageref{thm:xv-intrinsic-vp}'not in s
p.write_text(s.replace('% C2 END FINDINGS',a+'% C2 END FINDINGS'))
