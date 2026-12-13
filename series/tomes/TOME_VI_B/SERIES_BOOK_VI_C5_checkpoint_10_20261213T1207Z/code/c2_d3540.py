from c2_31 import *
D=B/'records/C2_D35_40'
p=B/'chapters/34_reflection.tex'
assert 'par:d35-free' not in p.read_text()
p.write_text(p.read_text().rstrip()+'\n'+(D/'D35.tex').read_text())
p=B/'chapters/34_change.tex'
s=p.read_text()
marker=r'\section{A pointwise inverse with no global inverse}'
s=s.replace(marker,(D/'D373839.tex').read_text()+'\n'+marker)
s=s.rstrip()+'\n'+(D/'D40.tex').read_text()
s=s.replace(r'''Return to multiplication by a
presentation in \S\ref{par:mc-products}.''',r'''Recall the endofunctor of
\S\ref{par:mc-products} obtained by fixing one raw factor.''')
p.write_text(s)
p=B/'chapters/34_choices.tex'
s=p.read_text().replace('pointwise inverses can be represented by words of bounded length.','pointwise inverses can be represented by words of bounded length.\nWe end with a sufficient condition for using a strict product.')
p.write_text(s)
p=B/'chapters/33_slices.tex'
p.write_text(p.read_text().replace(r'''The categorical statement follows
because changes of base of coverings realize homotopy
pullbacks.''',r'''The categorical statement follows
because changes of base of coverings realize homotopy
pullbacks. An empty fibre contributes zero. On a trivial
orbit there is no prime condition. For \(E=H\mathbb F_p\)
take the covering of \(\mathbf B\mathbb Z\) given by translation
on the disjoint union of the sets \(\mathbb Z/p^n\mathbb Z\)
for \(n\geq1\). Its orbit sizes are unbounded.'''))
p=B/'TOME.tex'
s=p.read_text().replace(r'Claude Fable 5.2 (Anthropic), with effort',r'Claude Fable 5.2 (Anthropic) at effort')
s=s.replace('% C2 END FINDINGS',r'''For a map satisfying the contractible pullback test,
even the strict product with an arbitrary family represents
the fine product (\ref{prop:d40-raw}, p.~\pageref{prop:d40-raw}).

% C2 END FINDINGS''')
p.write_text(s)
p=B/'TOME_references.bib';s=p.read_text().replace('the James--Hopf Maps','the {James--Hopf} Maps').replace('title={Gabriel--Zisman Localizations','title={{Gabriel--Zisman} Localizations')
p.write_text(s)
