from c2_ch36 import *
p=B/'chapters/45_descent.tex'
a=r'''Sequential closure alone does not justify the unit claim,
even with \(V=W\). Counterexample~\ref{ce:xvi-base-change}
precludes just such a comparison to the path projection.'''
b=r'''Even when \(V=W\), sequential closure does not suffice.
Counterexample~\ref{ce:xvi-base-change} excludes such a
comparison to the path projection.'''
c=p.read_text();assert a in c
p.write_text(c.replace(a,b))
