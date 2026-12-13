from c2_ch36 import *
p=B/'chapters/40_mono.tex'
c=p.read_text()
def change(a,b):
 global c
 assert c.count(a)==1,a
 c=c.replace(a,b)
change('inclusion of either quotient fails','canonical functor from either quotient fails')
change('Proposition~2.10, pp.~5--6, proof on p.~6,\nand Example~A.5, p.~24','Proposition~2.10, pp.~5--6, proof on p.~6')
change('selecting its first object.',r'''selecting its first object.
For both sets of generators used here compare Teixeira
\cite[Example~A.5, p.~24]{TeixeiraXV}.''')
change(r'''A section supplies a lift on the disjoint summand.''',r'''A section supplies a lift on the disjoint summand.
We use the large loopless graph argument in Borceux and
Rosick\'y \cite[Example~2.7(1), p.~10]{BRPureXV}.
There it forces a loop in the putative pure injective.
Here we need a simultaneous choice over all vertices of
a given graph.''')
change('and Theorem~5.1, p.~22]{CoxPureXV}',r'''Theorem~5.1, p.~22,
and Example~5.3(3), p.~23]{CoxPureXV}''')
change('Theorem~3.6 and proof, pp.~11--13]{CoxPureXV}',r'''Definition~3.2, p.~10, and Theorem~3.6 with proof,
pp.~11--13]{CoxPureXV}''')
change(r'''Definition~1.28, Proposition~1.29 and
Corollary~1.30, p.~50''',r'''Remark~1.23, Definition~1.28, Proposition~1.29 and
Corollary~1.30, pp.~49--50''')
change(r'''The presheaf form of the enlargement argument is''',r'''In condition (c) there take \(Z\) and \(T\) in the
target \(Y\), as in the choice inside \(L\) on p.~50.
It is the intersection \(T\cap X\) that uses the source.
This agrees with the later presheaf formulation.
The presheaf form of the enlargement argument is''')
change(r'''\begin{counterexample}[Effective unions do not imply pushout stability]''',r'''The separation below already occurs in Lieberman,
Positselski, Rosick\'y and Vasey
\cite[pp.~5, 10--11, Example~4.1]{LPRVPureXV}.
Their reflective category of quiver representations is
locally finitely presentable. Subobjects and directed
colimits there are computed in the ambient module
category. Thus unions inside a fixed object have monic
comparison and transfinite composites of monos are monic.
Their pushout \(E_2\to E_1\) is zero with nonzero source.
They require the union comparison on regular subobjects
to be regular too, which explains their negative conclusion
about effective unions. We apply the example to the
all-monomorphism convention and give a two-sorted proof.

\begin{counterexample}[Effective unions do not imply pushout stability]''')
change('The existence of a small family and the factorization\nfor a topos are due to Cisinski','Cisinski proves the existence of a small family and the\nfactorization for a topos')
change(r'''Compare the alternating subobjects in Cisinski
\cite[proof''',r'''Compare the alternating subobjects in Cisinski
\cite[proof of Proposition~3.13, pp.~70--71]{CisinskiToposXV}
and \cite[proof''')
print(len(c))
if '--apply'in sys.argv:
 p.write_text(c)
 ref=B/'TOME_references.bib'
 for f in ['extra.bib','extra2.bib']:
  with ref.open('a')as out:out.write('\n'+src('XV40_MID',f)+'\n')
