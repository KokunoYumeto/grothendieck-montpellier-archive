from c2_ch36 import *
D=A/'C2_XV43'
p=B/'chapters/43_tests.tex';main=B/'TOME.tex';bib=B/'TOME_references.bib'
c=p.read_text();assert len(numbered(c))==2
c=c.replace(r'''\end{enumerate}

\section{The pullback''',r'''\item For the local test criterion use a terminal object
to extend functors out of a sieve. For an arbitrary functor
with both adjoints the resulting universal assertion fails
already at the middle vertex of a three-element chain.
\item Add a last vertex or a last coordinate. The two
faces contract the category of sieves over a representable.
This verifies the two simplicial and the two cubical examples
without the square axiom.
\item In a mapping cylinder the target includes by pushout
of the attaching endpoint. The projection is weak exactly
when this inclusion is weak. Pairs of finite sets show
that the abstract fold hypothesis can leave even a single
map without any factorization of the requested kind.
\end{enumerate}

\section{The pullback''')
c+='\n'+src('XV43_TEST','tests.tex')+'\n\n'+src('XV43_CYL','cylinder.tex')+'\n'
c=c.replace('In contrast, requiring', 'Requiring')
c=c.replace('The last assertion concerns the margin of scan~232.',r'''The last assertion concerns the margin of scan~232
and the addition to \emph{Pursuing Stacks}, p.~173
\cite[\S65, Proposition~3, marginal note]{PursuingStacks134Tests}.''')
c=c.replace(r'''\begin{tikzcd}
 X\amalg X''',r'''\begin{tikzcd}[column sep=large,row sep=large]
 X\amalg X''')
c=c.replace('His cylinder can even vary with', 'His cylinder may vary with')
c=c.replace(r'''\begin{tikzcd}
 X\arrow[r,"f"]''',r'''\begin{tikzcd}[column sep=large,row sep=large]
 X\arrow[r,"f"]''')
c=c.replace('Under the reduced hypotheses on', 'Under the reduced hypotheses on')
assert len(numbered(c))==9 and 'Add a last vertex' in c
t=main.read_text().replace('% C2 END FINDINGS',r'''The weak and local tests use only the absolute comma
criterion with the split rule and the terminal-object
axiom (pp.~\pageref{prop:xv-weak-test}
and \pageref{lem:xv-test-cylinder}). In the stronger
marginal test at XV, p.~106, all functors with both
adjoints can be used only if the base is empty or the
localizer is total (p.~\pageref{thm:xv-local-test}).
Contracting the classifier over each representable gives
all four standard examples without gluing
(p.~\pageref{prop:xv-four-tests}).
Grothendieck's retract argument tests precisely the
arrows in the right class (p.~\pageref{lem:xv-weak-retract}).
For the chosen cylinder the exact condition is stability
of the attaching endpoint under every pushout
(p.~\pageref{prop:xv-cylinder-test}).
Even with monomorphisms and strong saturation there need
not be any suitable factorization
(p.~\pageref{ce:xv-cylinder-fail}).

% C2 END FINDINGS''')
s=bib.read_text().replace(r'134-3, typescript pp.~30 and 71,',r'134-3, typescript pp.~30, 47--50 and 71,').replace(r'\S\S28 and 41. Compare arXiv:2111.01000v2',r'\S\S28, 34 and 41. Compare arXiv:2111.01000v2')
s+='\n'+src('XV43_TEST','extra.bib')+'\n'
passages=read(B/'HIS_PASSAGES.tsv')
for part in ('TEST','CYL'):passages+=read(A/('C2_XV43_'+part)/'HIS_PASSAGES.tsv')
assert all(sum(a['id']==key for a in passages)==1 for key in ('xv-test-margin','xv-cylinder','xv-right'))
used=set(re.findall(r'\\(?:page)?ref\{([^}]+)\}',c))
known=set(re.findall(r'\\label\{([^}]+)\}',c))|set(re.findall(r'\\newlabel\{([^}]+)\}',(B/'TOME.aux').read_text()))
print(used-known);assert not used-known
refs=set(y for x in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',c) for y in x.split(','))
print([a for a in refs if '{'+a+','not in s])
assert all('{'+a+',' in s for a in refs)
print([m[3]for m in numbered(c)])
if '--apply'in sys.argv:
 p.write_text(c);(D/'assembled.tex').write_text(c);main.write_text(t);bib.write_text(s)
 write(B/'HIS_PASSAGES.tsv',passages)
