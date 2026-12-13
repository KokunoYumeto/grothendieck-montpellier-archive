from c2_ch36 import *
p=B/'chapters/45_descent.tex';c=p.read_text()
op=r'''Before adding an axiom of descent, what choices does
Grothendieck still have? In XVI the answer depends on the
fibration test. The component condition and the strict
fibre condition at the minimum already leave a single
class. A test only over contractible categories can miss
a failure visible on a base with two components.

\begin{enumerate}
\item Pull back a weak perfect arrow to a point. The fibre
dichotomy leaves two possibilities, and the component test
excludes the total class.
\item Substitution of identities in the two comparison cubes
changes which of the three conclusions is automatic. This
accounts for the different directions of the edge tests.
\item On a split family with circle fibres, the extra component
retains the integral test that sees multiplication by two.
\item Restrict each of the eighteen conditions to the ordinary
reference. Comparing a perfect map with its split replacement
there gives the strict fibre test without a relative axiom
on the larger class.
\item At a fixed bound choose intermediate stages separately
for each point of the base. One cocone per round yields a
sequence whose limit passes every fibre test.
\end{enumerate}'''
c=c[:c.index(r'\label{chap:xvi-descent}')+len(r'\label{chap:xvi-descent}')]+'\n\n'+op+'\n\n'+c[c.index(r'\section{What would descent add?}'):]
fib=src('XVI_FIB','fib.tex').replace(r'\wkP',r'W_{\pi}')
c=c[:c.index('% XVI FIBRATION SECTION')]+ '% XVI FIBRATION SECTION\n'+fib+'\n\n'+src('XVI_LIMITS','limits.tex')+'\n'
p.write_text(c)
print(len(c),[(m[1],m[3])for m in numbered(c)])
