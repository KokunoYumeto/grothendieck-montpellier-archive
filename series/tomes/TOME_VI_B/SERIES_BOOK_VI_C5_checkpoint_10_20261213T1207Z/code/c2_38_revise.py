from c2_ch36 import *
p=B/'chapters/38_cells.tex'
o=p.read_text()
o=o[:o.index(r'\subsection{A point that appears')]+src('XV_SIZE','support.tex').replace('generate by strict epimorphic families','strictly generate in the sense of SGA~4')+'\n\n'+o[o.index(r'\section{Counting the squares}'):]
o=o.replace(r"""\cite[I, Lemma~2.2, pp.~9--10]{TodorXV}. For a basis vector""",r"""\cite[I, Lemma~2.2, pp.~9--10]{TodorXV}.
For completeness, the two properties alone can also be
obtained by recursion. At a successor extend arbitrarily.
At a nonzero countable limit take a strictly increasing
cofinal sequence starting at zero. On its \(n\)-th interval,
closed on the left and open on the right, use the function
at the upper endpoint, changing its finitely many values
less than \(n\) to \(n\). Each value then occurs on finitely
many intervals and only finitely often on each. Every earlier
initial segment meets just finitely many intervals, so the
induction hypothesis gives agreement up to a finite set there.

For a basis vector""")
o=o.replace('One can dispense with torsors altogether.',r'''For another application of the method of differences
\cite[Theorem~2.4, p.~6, and Lemma~2.20, p.~12]{BergfalkXV}
one can dispense with torsors altogether.''')
o=o.replace(r'\(h_{b,n}\) for \(b\in B,n\in\mathbb N\) in place of \(H\).',r'''\(h_{b,n}\) for \(b\in B,n\in\mathbb N\) in place of \(H\).
Keep the same coherent functions
\cite[I, Lemma~2.2, pp.~9--10]{TodorXV}.''')
o+= '\n'+src('XV_ORD','readings.tex')+'\n'
p.write_text(o)
p=B/'code/c2_sync.py';o=p.read_text().replace("B/'records/C2_Q_BLIND'):","B/'records/C2_Q_BLIND',B/'records/C2_XV',B/'records/C2_XV_ORD',B/'records/C2_XV_SIZE',B/'records/C2_XV_MONO'):")
p.write_text(o)
