from c2_31 import *
u=B/'records/C2_33';h=u/'components'
def part(k):return (h/(k+'.tex')).read_text()
def frag(a,b):return '\n'.join(t.replace('\xa0',' ') for t in next(Path('d').glob('19_*')).read_text().splitlines()[a-1:b] if t.strip())+'\n'
bridge=frag(41,83).replace('Here is a second obstruction to closure under products.','A fixed functor also suffices.')
rigid=doc(19).split('C.8 · Equality in the arrow bound')[1].split('C.8 · Independent finite control')[0]
rigid=r'''\begin{proof}[Another proof of uniqueness]
'''+rigid.split(r'\begin{proof}')[1].strip().replace('In the notation of the preceding proof','In the notation of the arrow count')+'\n'
second=doc(19).split(r'\paragraph{A second proof using finite spectra.}')[1].split('Fence products · Verification program')[0]
second=r'''\begin{proof}[Another proof by thick subcategories]
'''+second.strip()+'\n'+r'\end{proof}'+'\n'
opening=r'''\chapter[Factorization in slices and detection by coverings]{Factorization in slices and detection by coverings}
\label{chap:rc42}
Grothendieck's localization condition in a slice can hold
without the factorization that would imply it. Among finite
categories with pullbacks the smallest failure has five
objects and sixteen arrows. At equality the marked category
is determined up to isomorphism. The obstruction lies in
the incidence of two different factorizations of a map to
the base.

For locally constant derived coefficients the endpoint
comparisons reduce the remaining obstruction to a kernel
on fundamental groups. Over the rationals the kernel must
vanish. Over a prime field it must have bounded primary
exponent at each point. For a spectrum we give a family
of tests depending only on the spectrum and the base.
The question of replacing this family by a condition
on the orders of permutation groups has a positive answer
in several cases.
\begin{enumerate}
\item Pull an intrinsic fibration back over a weak arrow
and compare the two composites to the base. Cancellation
gives the universal weak maps and hence the comparison
on the full category of fibrant objects.
\item In the finite problem, iterated fibre powers force
all arrows to be monic. A skeletal slice then has meets.
Its weak incidences force two distinct coatoms when
factorization fails at the minimum.
\item Compare the endpoint fibres over each simplex.
On universal covers the degree-two boundary records the
kernel missed by the homology test. Characters of this
kernel supply the necessary torsion and exponent tests.
\item Pair the fibre system with the pointed cofibres
of comparisons over the base. Commutation with colimits
reduces the test to a small family.
\item For a cyclic orbit the unit sphere of the rotation
character gives a circle bundle. Its Thom comparison
propagates a homology equivalence to the cover.
For finite relative homology nilpotence supplies a
second way to pass to arbitrary primary spectra.
\end{enumerate}
'''
s=opening+'\n'+'\n'.join(part(k) for k in 'fibre minimum arrows equality'.split())+rigid+'\n'+part('tests').replace('%@@BRIDGE@@',bridge)+'\n'+'\n'.join(part(k) for k in 'coefficient baire countable homology power finite'.split())+'\n'+second+'\n'+part('dimension')+'\n'+part('table')
s=s.replace('HSFB42','HopkinsSmith1998').replace('obstruction in the second proof of the ring theorem, using',r'obstruction in the third proof of Theorem~\ref{thm:fib30-ring}, using').replace('A single relative cell for the integral test','An integral test over a circle')
s=s.replace('scan~290) raises',r'scan~290, \cite[XII, VI, no.~7, pp.~155--156, notes~128--130]{GrothendieckDerivateursXIIc33}) raises')
s=s.replace('Use the clauses of XVI, pp.~36, 38--39 and 60, as in',r'''Use the clauses of XVI, pp.~36, 38--39 and 60 (157-4, scans~312,
314--315 and 336, \cite[pp.~22--24 and 34]{GrothendieckDerivateursXVI}), as in''')
s=s.replace('\xa0',' ')
a=numbered(s);labs=set(re.findall(r'\\label\{([^}]+)\}',s))
old=set(re.findall(r'^\\newlabel\{([^}]+)',(B/'build/C2/TOME.9.aux').read_text(),re.M))
assert len(a)==22 and {m[3]for m in a}=={t.split('|')[0]for t in (h/'scope.txt').read_text().splitlines()}
assert not labs&old and '@@'not in s
print('Unresolved labels',set(re.findall(r'\\(?:eq)?ref\{([^}]+)\}',s))-old-labs)
print('Environments',collections.Counter(re.findall(r'\\begin\{(.*?)\}',s))-collections.Counter(re.findall(r'\\end\{(.*?)\}',s)))
(u/'draft33.tex').write_text(s)
(u/'FINDINGS.tex').write_text(r'''
\paragraph{The minimum for factorization.}
In a finite category with pullbacks, full faithfulness
in the slice comparison forces factorization with at most
four isomorphism types. Failure requires at least sixteen
arrows and the unique marked example at equality has
five objects (\ref{thm:rc42-minimum}, p.~\pageref{thm:rc42-minimum},
\ref{cor:rc42-unique}, p.~\pageref{cor:rc42-unique}).
For a nonzero commutative coefficient ring the kernel
of the map on fundamental groups of a strict fibre
gives the obstruction left after the simplex tests
(\ref{thm:rc42-boundary}, p.~\pageref{thm:rc42-boundary}).
For spectra a single pointed family detects all
comparisons over a fixed base
(\ref{thm:rc42-family}, p.~\pageref{thm:rc42-family}).
For finite relative homology, permutation groups of prime
power order suffice for the corresponding primary theory
(\ref{thm:rc42-finite}, p.~\pageref{thm:rc42-finite}).
''')
