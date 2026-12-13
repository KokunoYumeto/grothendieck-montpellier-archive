from c2_ch36 import *
p=B/'chapters/36_lifting.tex'
f=p.read_text().replace('Necessity follows by using the constant source',r'''This is the argument of Grothendieck and Verdier in
\cite[I, Proposition~8.7.5(a), pp.~93--94]{SGA4IAction},
where the systems already take values in \(C\).
Necessity follows by using the constant source''').replace('For the successor take the proper initial',r'''The reindexing step is that of Lieberman, Rosick\'y
and Vasey \cite[Definition~2.1(5), p.~5 and Fact~2.11,
p.~7]{LRVSup}, who cite Makkai and Par\'e, 2.3.10.

For the successor take the proper initial''')
p.write_text(f)
