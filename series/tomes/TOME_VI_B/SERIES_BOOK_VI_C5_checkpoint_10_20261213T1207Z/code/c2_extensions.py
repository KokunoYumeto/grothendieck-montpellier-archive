from c2_source48 import *
p=B/'chapters/32_cocones.tex'
a=p.read_text()
def change(t,w,m='after'):
 global a
 assert a.count(t)==1,t
 a=a.replace(t,{'after':t+'\n'+w,'before':w+'\n'+t,'instead':w}[m])
change('question. For sieves we give two composition criteria\nin terms of suspension.',r'''question in \S\ref{sec:sa47-open}. The complex first
homology of any proposed cover is flat of rank one with
zero dual. A norm construction satisfies that module
constraint. The space is still missing. In
\S\ref{sec:sa47-composition} the two classes of aspherical
functors of XII compose for ordinary weak equivalences.
For sieves the omission of empty slices can invalidate
composition in the presheaf version.''','instead')
change('are equivalences.\n\\end{enumerate}\nWe use modern',r'''are equivalences.
\item Lattice descent detects flatness. The finite character
orbits of factors of a given Laurent polynomial have bounded
\(p\)-parts, which excludes any nonzero functional.
For composition, the new slice is a pushout. Its homotopy
comparison tests the suspension of the attaching space.
\end{enumerate}
We use modern''','instead')
change('and computes the same categorical square.',r'''This explains the change of letters on pp.~165--167
(scans~216--218). The subobject called \(G\) in the first
diagram becomes \(F\), and the ambient \(F\) becomes \(G\).
The comparison at each \(x\) is consequently
\[
                G(x)\setminus F(x)\longrightarrow
                       G'(x)\setminus F'(x).
\]
Both separators express set difference. The slice calculation
on pp.~162--163 takes \(X'/x'\) to \(X/x\) for the image
\(x\) of \(x'\) under \(X'\to X\). In the subsequent
square of discrete fibrations the first input is \(X_1\),
so \(X_3=X_1\times_{X_0}X_2\). Indeed a lift to this
pullback is the unique compatible pair of lifts, by
uniqueness in \(X_0\). The suggestion about placement on
p.~159 now has a concrete explanation. Condition (d) of
Proposition~15 is the bijectivity test for the mixed arrows
in the ordinary gluing construction itself.''')
change('comparison after arbitrary change of base.',r'''Thus the intermediate term of Proposition~16 is
\(X'_0=X\amalg_S S'_0\) for \(S'_0=T_0\), with its
map to \(X'\). On pp.~232--233 take \(S\to S'\) as
in the pushout and its factorization. In the dual assertion
on p.~232 the first map factoring \(X\to Y\) starts at \(X\).''')
change("This also settles the wording of Grothendieck's",r'''On p.~235 Grothendieck compares the inclusion with the
composite through the last corner by a natural transformation.
The lemma on p.~2 (scans~285 and 53) gives two conclusions
here. Both sections of \(X\times[1]\to X\) are weak by
cancellation. Thus an arrow \(X\times[1]\to Y\) is weak
exactly when its restriction at either end is weak. The
two sections also have the same image in the localization
since both invert the projection. This proves equality there
without using saturation to infer membership in \(W\).
The comparison just obtained is the one of Definition~3,
p.~131 (scan~182).''','before')
change(r'fibrations by the dual of Proposition~\ref{prop:biloc33-enough},',r'fibrations by Proposition~\ref{prop:biloc33-enough},','instead')
change('pasting, and the forward weak-leg comparison.',r'''To read these comparisons in the notation of XII, let
\(h_{W,X}\) denote localization of the slice over \(X\).
Its argument in \(h_{W,X}(Y\to X)\) is the entire arrow.
In the fixed-base construction of pp.~241--246 the source
of the descended functor is
\[
        ((M/S)[W_S^{-1}])\times ((M/S)[W_S^{-1}]).
\]
Its value retains the projections from the product over \(S\).
For the moving-base problem on pp.~249--250 the original
cospan and square are diagrams in \(M\). Write
\(i:\Psi\to\widetilde\Psi\) for the inclusion on p.~243
before taking opposites. With \(p_1:X_1\to S\) intrinsic
the strict product suffices. Its completed diagram and the
unit \(Q\to i_*i^*Q\) belong to the localization on
\(\widetilde\Psi\). Restriction alone forgets the fourth
vertex.

In Proposition~19, p.~258, the targets of the three maps
from \(X_3\) are
\[
 \overline X_1\times_S X_2,\qquad
 \overline X_1\times_S\overline X_2,\qquad
 X_1\times_S\overline X_2.
\]
The outside terms map weakly to the middle one by the
intrinsic leg in each. For pasting on pp.~259--260 factor
\(X'_0\to X_0\) through \(\overline X'_0\), taking the
first arrow weak and the second an intrinsic fibration.
This is the arrow whose pullback computes the next corner.
The assertion on weak legs at p.~260 is the third corollary
in order. It has the same number as the preceding one.
With the indices of that last drawing, if \(p_1\) is weak
then the projection to \(X_2\) is weak. Indeed the replaced
first leg is a weak intrinsic fibration and its pullback
is weak. Compose with the weak comparison from \(X_3\).
Interchange the indices for the other implication.''')
change(r'On the arrow category of \(\SaCat\) take functorial',r'Work in a larger universe for the category of choices.','before')
change('The classifying map '+r'\(X\to BB\) induces a comparison',r'''The homotopy fibre of \(X\to BB\) is \(X_B\), by pulling
back the universal bundle. Only this fibre is assumed
\(k\)-acyclic. In particular we do not assume acyclicity
of \(BK\).''','before')
change('The nonzero third cohomology excludes a two-dimensional\nmodel.',r'The nonzero \(H^3(X;R)\) excludes a two-dimensional model.','instead')
change(r'\label{sec:sa47-composition}',r'''Compare the special case of
Proposition~\ref{prop:actions-sieve-compose} with the
obstructions at finite truncation levels in
Theorems~\ref{thm:weight21-five} and~\ref{thm:tn21-main}.
A suspension test and a realization with prescribed actions
occur in Proposition~\ref{prop:tn21-suspension} and
Theorem~\ref{thm:tn21-realization}. Here the question is
what happens before truncation.''')
ladder=r'''\paragraph{A different flat presentation.}
Here is the other construction of the same project
(GPT-6 Astra, OpenAI, ChatGPT Pro mode, December 2026).
It isolates the tensor calculation from the realization
question. Choose \(x\in B\setminus pB\) and put
\(D=B/(B\cap\mathbb Q x)\). The subgroup divided out is
pure, so \(D\) is torsion free of rank one, and \(D/pD=0\)
since \(x\) spans \(B/pB\). With \(0\ne\delta\in D\)
write
\[
 S=k[D],\qquad f_n=t^{\delta/p^n}-1,\qquad
 J=\bigcup_{n\ge0} f_n S,\qquad U=S[1/f_0],\qquad N=U/J.
\]
The ring is a domain by its exhaustion by Laurent polynomial
rings. The ideal \(J\) is flat as a directed union of free
ideals, and \(J^2=J\) by \(f_n=f_{n+1}^p\). It is proper
by augmentation. For a field receiving \(S\) in which
\(f_0\) vanishes, all the \(f_n\) vanish. The transition
maps on the free generators of the ideals are multiplication
by \(f_{n+1}^{p-1}\). Thus both \(J\) and \(U\) specialize
to zero. If \(f_0\) survives, \(J\to U\) becomes an
isomorphism. So all derived field fibres of \(N\) vanish,
although the class of \(1\) is nonzero.

Tensor the flat resolution \([J\to U]\), in degrees one
and zero, with \(N\). We have \(U\otimes_S N=0\).
In the sequence obtained by tensoring the presentation
with \(J\), multiplication identifies \(J\otimes_S J\)
with \(J^2\) by flatness and \(J\otimes_S U\) with \(U\).
Thus \(J\otimes_S N=N\), giving
\(N\otimes^{\mathbf L}_S N\simeq N[1]\) in homological
notation.

Over \(\mathbb Z[D]\) use the same expressions \(f_n\).
For the two sequences of free modules take horizontal maps
given above by \(u_n=\sum_{j=0}^{p-1} t^{j\delta/p^{n+1}}\)
and below by \(f_0\). The vertical maps \(v_n=f_0^n f_n\)
give commutative squares since \(f_{n+1}u_n=f_n\).
The top colimit maps to the ideal by \(f_n\) on stage \(n\),
the bottom to the localization by \(f_0^{-n}\), giving
the inclusion. Free orbits of wedged spheres of dimension
at least two realize these maps. Choose the degree vector
on one sphere and translate. Equality of the vectors gives
equivariant homotopies of the squares by the Hurewicz
isomorphism for the wedge. This calculation is over \(D\).
It gives neither the required comparison on symmetric
powers after change of rings nor the space \(X\).
The preceding proof uses the two-variable Koszul complex
to handle that comparison.'''
change('remaining issue for this construction.',ladder)
p.write_text(a)
p=B/'chapters/33_slices.tex';a=p.read_text()
change(r'only \(q_2\) separates the two intrinsic tests. Its point',r'''only \(q_2\) separates intrinsicity for \(W_1\) from
intrinsicity for \(W(\mathbb Q)\). Its point''','instead')
change('Over a prime field it must have bounded primary\nexponent at each point.',r'''In positive characteristic \(d\) it must be killed by
a power of \(d\) at each point.''','instead')
p.write_text(a)
