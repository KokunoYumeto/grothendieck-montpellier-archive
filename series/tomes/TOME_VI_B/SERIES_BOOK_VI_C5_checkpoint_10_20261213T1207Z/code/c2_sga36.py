from c2_ch36 import *
p=B/'chapters/36_lifting.tex'
f=p.read_text()
def after(mark,t):
 global f
 assert f.count(mark)==1,mark
 f=f.replace(mark,mark+'\n'+t.strip())
after(r'Grothendieck and Verdier \cite[I, 8.1.6, pp.~65--67]{SGA4IAction}.',r'''Compare also the fresh vertex in
\cite[Proposition~5.3.1.18]{Lurie2009HigherTopos}.''')
after('full faithfulness of the colimit functor on these ind-objects.',r'''
\paragraph{The converse for a full subcategory.}
\label{par:size13-ind}
In SGA~4, I, Corollary~9.18(a), p.~156, the converse
for an arbitrary full subcategory \(C\) needs a restriction.
Full faithfulness is equivalent to preservation by
\(\operatorname{Hom}_E(P,-)\), \(P\in C\), of the indicated
colimits of diagrams \emph{in \(C\)} computed in \(E\).
Necessity follows by using the constant source \(P\),
and sufficiency by the displayed calculation.
For \(E=[0,\pi^+]\), let \(C\) consist of the top alone.
The comparison is fully faithful since both the source
and its image are equivalent to the point. But the top
is not \(\pi\)-accessible in \(E\). Its identity does not
factor through any stage of the presentation by the smaller
ordinals. Part (b) uses the sufficient direction and the
given presentations, so is unaffected.''')
f=f.replace('and the later construction on scans~132--138, 150--151,\n166--167 of Montpellier 157-4.',r'''and the later construction in XV, pp.~6--12, 24--25,
40--41 (Montpellier 157-4, scans~132--138, 150--151,
166--167).''')
p.write_text(f)
