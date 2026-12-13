"""Apply once to the 02 sources. Retain Chapter 33 numbering through 33.22."""
from c2_diff_late import *
source=newdoc(3,'cocones').replace('\t','  ')
ch=B/'chapters/33_slices.tex';old=ch.read_text()
assert 'ce:rc48-mathew'not in old
def pull(a,b):
 return source[source.index(a):source.index(b,source.index(a))].strip()
free=pull(r'\begin{proof}[A second proof by free pointed families]',r'\begin{counterexample}[A limit step')
c=pull(r'\begin{counterexample}[A limit step',r'\subsection{When prime fields suffice}')
h=pull(r'\subsection{Conservativity for finite',r'\subsection{Other proofs of the covering comparison}').replace('Levy48','Levy2025')
c=c.replace(r'The first assertion of Mathew',r'For the first assertion of Mathew').replace('requires a qualification for arbitrary connected bases.','one must qualify the conclusion for arbitrary connected bases.')
c=c.replace(r'The long exact sequence argument on p.~499 works for',r'''We use the term \emph{ind-unipotent} for this filtered union
condition. The long exact sequence argument on p.~499 works for''')
c=c.replace(r'The finite CW converse in Mathew',r'''In particular this repair does not affect any use of the
forward implication for a finite group.
The finite CW converse in Mathew''')
assert 'Levy48'not in h
h=h.replace('a different property of',r'a different property of').replace(r'''We next remove all boundedness and orientation assumptions
from the covering test.''',r'''For a spectrum \(Z\) write \(Z/p\) for the cofiber of
multiplication by \(p\), and \(Z[1/p]\) for its telescope
under multiplication by \(p\). The homotopy orbits \(Z_{hG}\)
of a coherent action are its colimit over \(BG\).
We now remove all boundedness and orientation assumptions
from the covering test.''')
h=h.replace(r'''We claim that
\(\Phi(BA)=0\)''',r'''Since a trivially acted-on space is the
colimit of a constant diagram of points, \(\Phi\) vanishes
on all such spaces. We claim that \(\Phi(BA)=0\)''')
h=h.replace('The nerve realizes to '+r'\(BA\).',r'''For a second description, model this pullback by the
groupoid of strings of \(r\) arrows of \(BA\), with one
change of coordinates in \(A'\) at each vertex. Send the
string to the successive classes in \(Q\) and a morphism
to its first change of coordinates. For equal classes the
commuting squares determine each remaining change uniquely
from the preceding one, since the edge differences lie in
\(A'\). For different classes there is no morphism. This
equivariant functor is an equivalence on underlying groupoids,
since each list of classes admits lifts.
The nerve realizes to \(BA\).''')
h=h.replace('the regular module argument of',r'the regular module argument of')
h=h.replace(r'''For the converse use copies of the left regular''',r'''The converse uses the same shift of summands as the second
proof of Proposition~\ref{prop:rc42-transport}.
Use copies of the left regular''')
h=h.replace(r'''right translation displaces the finite nonempty support
from itself.''',r'''right translation displaces the finite nonempty support
\(B\) from itself. It suffices to avoid \(B^{-1}B\).''')
h=h.replace(r'''inverting two
distinct primes, by this elementwise description.''',r'''inverting two
distinct primes, since an element killed by two relatively
prime integers is zero. By Cauchy's theorem every prime in
a finite permutation image is detected by such an element
of prime order.''')
h=h.replace('Sum over\norbits and components.',r'''Sum over
orbits and components. For the latter decomposition a comparison
over the base splits according to the inverse images of
the base components. Its cofiber is the wedge of the
corresponding cofibers, each a retract of the whole.''')
h=h.replace(r'''\begin{corollary}[Generation by the unit]''',r'''In the next statement weak unipotence means that the
smallest stable subcategory closed under colimits and
containing the tensor unit is the whole category. It does
not require the unit to be compact.

\begin{corollary}[Generation by the unit]''')
h=h.replace(r'''Necessity is their Example~7.3 on the same page.''',r'''For necessity use the argument of Mathew, Naumann and Noel
\cite[Example~7.3, p.~39]{MNN48}. For a prime \(q\) dividing
\(|G|\), restrict to a subgroup of order \(q\).
After inverting \(q\), the averaging idempotent splits the
invariants off every homotopy group. The condition that its
complement vanish is closed under sums, shifts and cofibers,
by exactness of that summand of the homotopy sequence.
The unit satisfies it. On the regular object \(G_+\wedge R\)
the subgroup permutes each of its orbits freely, so the
condition forces \((\pi_0 R)[1/q]=0\). In particular
\(q^a1_R=0\) for some \(a\). Two different prime divisors
would force \(1_R=0\), contrary to the assumption.''')
h=h.replace(r'''now puts \(G_+\wedge R/p\) in it.''',r'''applied to the exact colimit-preserving functor
\(U\mapsto G_+\wedge R\wedge U\) gives the suspension of
\(G_+\wedge R/p\), hence also that object by stability.''')
h=h.replace(r'''a retract of the last object.''',r'''a retract of the last object. Indeed multiplication by
\(p^a\) on the free rank-one \(R\)-module is null, and
induction preserves this nullhomotopy.''')
h=h.replace(r'''This proves the assertion.''',r'''This proves the assertion. For the stronger conclusion in
the case of \(H\mathbb F_p\), compare
\cite[Remark~7.34, p.~46]{MNN48}.''')
head=r'''\section{Coverings for unrestricted spectra}
\label{sec:cover-unrestricted}
There are two different issues in passing from bounded
filtrations to arbitrary objects. First, even for ordinary
modules a union of finite filtrations need not be closed
under extensions. Second, a test for connective spectra
need not apply to a spectrum with homotopy groups in all
negative degrees. We deal with the first issue using
hypercentrality. For the second we filter an auxiliary
finite group before taking the homotopy orbits.

The counterexample and the finite module argument below
were developed in the December continuation of the work
on residue fields by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The argument for conservativity uses the classifying space
of a cyclic group, with two ways of concluding, by Bousfield
and by Levy. For the application to generation by the unit
we need the generation assertion itself.

\subsection{The distinction at a limit ordinal}
'''
a=old.replace(r'\subsection{When prime fields suffice}',free+'\n\n'+r'\subsection{When prime fields suffice}')
a=a.replace('The question of replacing this family by a condition\non the orders of permutation groups has a positive answer\nin several cases.',r'''For coverings there is an exact test even for unbounded
spectra. Each orbit must be finite for nonzero coefficients.
The primes dividing its permutation group must annihilate
the coefficient spectrum upon inversion.''')
a=a.replace(r'''\end{enumerate}''',r'''\item Filter a finite module by powers of the augmentation
ideal. The classifying space of the regular module contains,
after stable splitting, a free orbit of copies of the reduced
classifying space of a cyclic group. This detects the Moore
cofiber without a connectivity bound.
\end{enumerate}''',1)
a=a.replace('an exact test. Whether finiteness and the prime condition\nalone suffice in full generality remains open here.',r'''an exact test. For coverings alone, Corollary~\ref{cor:rc48-covers}
below proves that finiteness of each orbit and the prime
condition suffice in full generality.''')
a=a.replace(r'\subsection{A prime-power test using circle bundles}',r'''\subsection{A prime-power test using circle bundles}
We give the geometric proof first. The method is that of
Dwyer, Dror Farjoun and Ravenel
\cite[Theorem~3 and Lemmas~4--6, pp.~1856--1858]{DFR48}.
They credit an argument of Kriz on p.~1856. Their discussion
on p.~1855 separates orientation from multiplicativity.
Here the Thom comparison itself and elementwise primary
torsion suffice.''')
ch.write_text(a.rstrip()+'\n\n'+head+c+'\n\n'+h+'\n')
t=B/'TOME.tex';a=t.read_text()
a=a.replace(r'''For bounded below spectra the finite-orbit and prime conditions suffice (proved, \ref{thm:bis34-prime}, p.~\pageref{thm:bis34-prime}).''',r'''For all spectra the finite-orbit and prime conditions suffice (proved, \ref{cor:rc48-covers}, p.~\pageref{cor:rc48-covers}).''')
a=a.replace(r'''For finite relative homology, permutation groups of prime
power order suffice for the corresponding primary theory
(\ref{thm:rc42-finite}, p.~\pageref{thm:rc42-finite}).''',r'''For a finite \(p\)-group, vanishing of homotopy orbits
forces the cofiber of multiplication by \(p\) to vanish
(\ref{thm:rc48-orbits}, p.~\pageref{thm:rc48-orbits}).
Thus the covering criterion extends to all spectra, with
no common bound on finite orbit sizes
(\ref{cor:rc48-covers}, p.~\pageref{cor:rc48-covers}).
The corresponding unit-generation criterion is
Corollary~\ref{cor:rc48-unit} (p.~\pageref{cor:rc48-unit}).
For arbitrary connected bases the union of finite
filtrations needs the qualification in
Counterexample~\ref{ce:rc48-mathew} (p.~\pageref{ce:rc48-mathew}).''')
t.write_text(a)
with (B/'TOME_references.bib').open('a') as f:f.write('\n'+(B/'records/C2_LATE_LIT/extra.bib').read_text())
print([m[3]for m in numbered(ch.read_text())][-5:])
