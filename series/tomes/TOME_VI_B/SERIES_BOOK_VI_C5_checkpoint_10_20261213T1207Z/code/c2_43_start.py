from c2_ch36 import *
D=A/'C2_XV43'
p=B/'chapters/43_tests.tex';main=B/'TOME.tex';q=B/'chapters/42_presheaves.tex'
c=r'''\chapter{Test categories and change of base}
\label{chap:xv-tests}

Grothendieck asks in \emph{Les D\'erivateurs} XV,
(8.3.3), whether the model for presheaves just constructed
is proper. On every nonempty base allowed there, the answer
is negative. A single covering of the circle detects the
obstruction. The hypothesis responsible for it is the reverse
implication in the square axiom.

\begin{enumerate}
\item For a weak inclusion the cofiber has no integral
character. A nonzero one would split off the circle.
Consequently a vertex function lifting a map to the circle
can be extended by correcting a relative cocycle.
\item Take a self-equivalence of a bouquet of two circles.
Its difference from the identity is invertible on first
homology. The mapping torus therefore has the homology of
the circle. Its cyclic cover retains the bouquet.
\item The right adjoint to the nerve of the category of
elements preserves pullbacks. On a nonempty local test
category it detects weakness. It carries the same square
to the prescribed presheaf model.
\end{enumerate}

'''+src('XV43_RIGHT','right.tex')+'\n'
c=c.replace("See also the earlier\n\\cite[Theorems~5.2.18, 5.2.21 and 5.3.29","See also Cisinski's thesis\n\\cite[Theorems~5.2.18, 5.2.21 and 5.3.29")
k=c.index('This again prevents the map to')
j=c.index(r'\end{proof}',k)
c=c[:j]+r'''
Indeed, with \(z\) denoting deck translation, contracting
the line in the cellular calculation leaves first homology
\[
  \mathbb Z[z,z^{-1}]/(1+z-z^2).
\]
In this quotient \(z(z-1)=1\). Thus adjoining the inverse
does not change the ordinary polynomial quotient, which is
free on \(1,z\) as an abelian group by monic division.
'''+c[j:]
assert len(numbered(c))==2
t=main.read_text().replace(r'\input{chapters/42_presheaves}',r'''\input{chapters/42_presheaves}
\input{chapters/43_tests}''')
t=t.replace('% C2 END FINDINGS',r'''\paragraph{Test categories and change of base.}
For an accessible fundamental localizer, Cisinski gives
the properness criterion (p.~\pageref{cor:xv-presheaf-properness}).
In the presence of reverse sieve excision a single pullback
proves failure of right properness for every nontotal
localizer on every nonempty local test base carrying the model
(p.~\pageref{thm:xv-reverse-right}). The covering lifts by
vanishing of relative characters. Above the weak map to the
circle the new total space has a circle as homotopy retract.

% C2 END FINDINGS''')
s=q.read_text().replace(r'\hispassage{xv-proper}',r'''\ifhislayer\newpage\fi
\hispassage{xv-proper}''')
assert not p.exists() and t.count('chapters/43_tests')==1
if '--apply'in sys.argv:
 main.write_text(t);p.write_text(c);q.write_text(s)
 write(B/'HIS_PASSAGES.tsv',read(B/'HIS_PASSAGES.tsv')+read(A/'C2_XV43_RIGHT/HIS_PASSAGES.tsv'))
