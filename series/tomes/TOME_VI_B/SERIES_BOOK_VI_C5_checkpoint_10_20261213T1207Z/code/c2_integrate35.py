from pathlib import Path
b=Path('b')
a=b/'records/C2_FINMON_1'
t=b/'TOME.tex'
s=t.read_text()
assert 'chapters/35_finite' not in s
t.write_text(s.replace(r'\input{chapters/34_reflection}',r'''\input{chapters/34_reflection}
\input{chapters/34_change}
\input{chapters/35_finite}''').replace('% C2 END FINDINGS',r'''Strong saturation alone does not give pointwise detection
in the localization of diagrams. Even for discrete shapes,
inverse words can require unbounded length
(\ref{ce:mc-detection}, p.~\pageref{ce:mc-detection}).

A finite category modelling a wedge of two circles needs
exactly five arrows at a minimum (\ref{prop:fin-rose},
p.~\pageref{prop:fin-rose}). For two objects, collapsing
a trivially acting corner preserves rational cohomology
in degree two in the finite case. Removing finiteness can
produce an extra summand (\ref{lem:fin-trivial},
p.~\pageref{lem:fin-trivial}).

% C2 END FINDINGS'''))
t=b/'chapters/34_choices.tex'
t.write_text(t.read_text().replace(r'\end{enumerate}',r'''\item Separate restriction from reflection. Then test whether
pointwise inverses can be represented by words of bounded length.
\end{enumerate}''',1))
t=b/'chapters/finite_models.tex'
s=t.read_text()
i=s.index('In a flag complex with nonzero reduced homology')
j=s.index('$nv$ edges.',i)+len('$nv$ edges.')
t.write_text(s[:i]+(a/'earlier.tex').read_text().split('\n',1)[1].rstrip()+s[j:])
t=b/'chapters/35_finite.tex'
t.write_text(r'''\chapter{Counting arrows in finite models}
\label{chap:fin-cups}
How much of the topology of a category can one read from
the arrows between distinct objects? For a wedge of circles
the first Betti number already gives a sharp lower bound
for two circles. For the complex projective plane one must
also account for the product in cohomology. Cutting a category
into two parts makes it possible to locate the classes whose
products necessarily vanish.

\begin{enumerate}
\item Count independent cycles before imposing the relations
of the nerve. Apply the same count to the poset of components
and compare it with the number of edges in a flag complex.
\item Separate the strings which stay in one corner from those
which pass between corners. Determine when a cut forces a
product to vanish.
\item Apply the cut to two objects. Compute the exact effect of
a trivial action in degree two, then consider an action on two
arrows.
\end{enumerate}

'''+(a/'section.tex').read_text().replace('The opposite assertion holds for $M$.','The dual assertion holds for $M$.'))
with (b/'TOME_references.bib').open('a')as f:f.write('\n'+(a/'EXTRA.bib').read_text())
t=b/'chapters/34_choices.tex'
a=b/'records/C2_R2527'
ins=r'\paragraph{Which earlier comparison is meant?}'
t.write_text(t.read_text().replace(ins,(a/'R25.tex').read_text()+'\n'+(a/'R27.tex').read_text()+'\n'+ins))
with (b/'TOME_references.bib').open('a')as f:f.write('\n'+(a/'extra.bib').read_text())
