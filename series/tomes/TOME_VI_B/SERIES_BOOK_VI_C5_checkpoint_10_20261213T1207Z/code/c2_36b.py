from c2_diff_late import *
p=B/'chapters/32_cocones.tex'
a=p.read_text()
c=(late/'extension.tex').read_text()
def change(src,t,w):
 assert src.count(t)==1,t
 return src.replace(t,w)
c=change(c,'The complementary\nchains still vanish','The complementary\nchains are still acyclic')
c=change(c,r'''by expansion of the symmetric
algebra of a direct sum. By the shuffle equivalence it''',r'''by expansion of the symmetric
algebra of a direct sum. By the shuffle equivalence of
Eilenberg and Zilber, in the formulation of Schwede and
Shipley \cite[\S2.3, pp.~294--295]{SchwedeShipleyMonoidalCoeff30},
it''')
c=change(c,r'by the projective model argument above. This gives the',r'''by the projective model argument above. Indeed in each
simplicial degree a symmetric power of a projective is
projective, being a retract of the symmetric power of a
free module. Normalization is a direct summand.
This gives the''')
start=a.index('isomorphism for the wedge. This calculation is over')
end=a.index(r'\section{Composition of the two kinds of inclusions}',start)
a=a[:start]+r'''isomorphism for the wedge
\cite[Theorem~4.32, p.~366]{Hatcher2002}.

'''+c+'\n'+a[end:]
a=change(a,'The qualification on p.~178 concerns\nthe statement','The masculine singular on p.~178 qualifies\nthe statement')
a=change(a,r'''Lemmas~1.3.3 and 1.4.1(1b), pp.~5--10]{RadulescuWk27}
all objects here are cofibrant. Compare the spans''',r'''Lemmas~1.3.3 and 1.4.1(1b), pp.~5--10]{RadulescuWk27}
all objects here are cofibrant. Use his specialization
\cite[Lemmas~1.4.2(1) and 1.4.3(1), p.~10]{RadulescuWk27}.
Compare the spans''')
a=change(a,'diagram becomes '+r'\(F\), and the ambient \(F\) becomes \(G\).',r'''diagram becomes \(F\) during p.~166, after the first
paragraph. The ambient \(F\) becomes \(G\).''')
a=change(a,r'''the strict product suffices. Its completed diagram and the''',r'''the strict product suffices. On p.~250 the ordinary
comparison \(Q'\to Q\) has components \(f_i:X'_i\to X_i\).
To compare the legs of \(Q'\) with the base change of
those of \(Q\), cancel separately against \(f_1\) and
\(f_2\) using the weak projections induced by \(f_0\).
The completed diagram and the''')
p.write_text(a)
a=change(a,r'\emph{Reduction of the coefficients.}',(late/'threefaces.tex').read_text()+r'\emph{Reduction of the coefficients.}')
a=change(a,r'''object. The assertion needed here concerns gluing.''',r'''object. Baues
\cite[I, Lemma~1.4, p.~7, Remark~1a.6 and \S1b, pp.~12--14]{BauesSA42}
identifies the axioms for Brown's cofibrant objects and
proves the implication by mapping cylinders. The assertion
needed here concerns gluing.''')
p.write_text(a)
