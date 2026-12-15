from c2_source48 import *
A=B/'records'
def src(folder,file):
 return (A/('C2_'+folder)/file).read_text().strip()
def body():
 op=src('XIII','opening.tex')
 exact=src('XIII','exact.tex').replace('factorization clause is repeated','change-of-base clause is repeated').replace(r'\begin{counterexample}[The omitted',src('XIII','parity.tex')+'\n\n'+r'\begin{counterexample}[The omitted')
 exact=exact.replace('Definition~3.1, Observation~3.3 and Example~3.6',r'Definition~3.1, Observation~3.3 and Example~3.6, pp.~5--9').replace('For factorization\nadjoin',r'''In condition (b) of that example it would not suffice
merely to test adjacency. The inclusion of the single
distinguished loop into a vertex with one additional
loop passes that test and cannot lift the extra loop.
For factorization adjoin''')
 diagram=src('XIII_DIAGRAM','diagram.tex')
 size=src('XIII_SIZE','size.tex').replace(r'ordinal example (SERIES\_BOOK\_VI\_C2).',r'''ordinal example. The commentary on XIII, p.~88, by
GPT-6 Astra (OpenAI), ChatGPT Pro mode, uses the same
obstruction in a power set at the countable rank. Here
we use the ordinal interval at every infinite rank.''')
 rank=src('XIII','rank.tex').replace(r'\section{Open questions',r'''\paragraph{Why the size condition is sharp.}
\label{par:xiii-sharp}
Suppose the cofinality in the proposition exceeds \(\kappa\).
Write \(D=[\kappa]^{\leq\pi}\), ordered by inclusion.
Take \(E\) to be the power set of \(D\), also by inclusion,
filtered by cardinality, starting at \(\pi\). Unions
give the strict closure. Present each subset by its
subsets of size at most the given rank, as for sets.
These small subsets are accessible at that rank since
one can bound the witnesses for all their elements.

Let \(M\) consist of the subposets of \(D\) large over
\(\pi\). A union of such subposets indexed by a poset
large over \(\pi\) belongs to \(M\), by bounding the
indices first. Conversely, each member is the union
of its nonempty subsets of size at most \(\pi\) having
a greatest element. Their inclusion order is large over
\(\pi\), by taking a union and adjoining a bound.
Thus \(a_\pi\) holds. But \(D\) itself belongs to \(M\).
Its perfectly adapted presentation by subsets of size
at most \(\kappa\) has a stage consisting of all singletons.
Every later stage in \(M\) would be cofinal in \(D\),
by bounding the singletons from any given set of at
most \(\pi\) elements. This contradicts the assumed
cofinality, so \(b_\kappa\) fails. Such cardinals occur
already for \(\pi=\aleph_0,\ \kappa=\aleph_\omega\).
Given a list of \(\kappa\) countable subsets, choose
at step \(n\) an ordinal below \(\kappa\) outside the
union of the first \(\aleph_n\) subsets. The chosen
countable set lies in none of the listed subsets.
This is again the diagonal method of
\cite[\S\S2--3, pp.~145--146]{KoenigSize13}.

\section{Open questions''')
 return '\n\n'.join([op,exact,diagram,size,rank])+'\n'
if __name__=='__main__':
 chapter=body()
 bp=src('BP_BLIND','combined.tex')
 print(len(chapter),[m[3] for m in numbered(chapter)])
 print(len(bp),[m[3] for m in numbered(bp)])
 if '--apply' not in sys.argv:sys.exit()
 def change(p,k,v):
  s=p.read_text(); assert s.count(k)==1,k
  p.write_text(s.replace(k,v))
 (B/'chapters/36_lifting.tex').write_text(chapter)
 for f in ['F14_NEXT','XIII','XIII_DIAGRAM','XIII_SIZE','XIII_EXACT']:
  with (B/'TOME_references.bib').open('a')as out:print('\n'+src(f,'extra.bib'if f.endswith('SIZE')else 'additions.bib'),file=out)
 change(B/'TOME_references.bib','5 November 2010, Montpellier and Paris, pp. 63--76.','5 November 2010, Montpellier and Paris.')
 t=B/'TOME.tex';v=r'\input{chapters/35_finite}'
 change(t,v,v+'\n'+r'\input{chapters/36_lifting}')
 v=r'\section{Open question on spectra}'
 change(B/'chapters/stable_detection.tex',v,bp+'\n\n'+v)
 v=r'Every poset with noetherian sober Alexandrov space is finite, in either order (proved, \ref{lem:biloc33-finite}, p.~\pageref{lem:biloc33-finite}).'
 change(t,v,'')
 change(B/'chapters/slices.tex','Use upward opens. Neither',r'''For the known finiteness conclusion see
\cite[Theorems~929--930]{PiBaseXIII}. We give the order test
explaining exactly which of the two hypotheses excludes each
infinite pattern on the manuscript page. Use upward opens. Neither''')
 change(B/'code/build_statement_status.py','lem:biloc33-finite|r|','lem:biloc33-finite|k|')
 v=r'\paragraph{The minimum for factorization.}'
 change(t,v,r'''\paragraph{Brown--Peterson modules.}
A surviving sequence of multiplications excludes membership
in the smash kernel under study (p.~\pageref{lem:f14-bp-multiply}).
For the quotient telescopes the coefficient path condition is
necessary and sufficient for both classes
(p.~\pageref{prop:f14-bp-path}). Common monomial factors can be
reordered (p.~\pageref{cor:f14-bp-reorder}), and variables used
at finitely many stages can be retained as labels until their
last use (p.~\pageref{cor:f14-bp-pending}). These results
leave the equality for all spectra open.

\paragraph{Lifting and weak equivalences.}
The three-element chain shows the need for a change of base
hypothesis (p.~\pageref{ce:xiii-min}). Small tests with solution
sets suffice for recognition (p.~\pageref{prop:xiii-small-tests}).
We separate the two maximal formulas (p.~\pageref{prop:xiii-maximal})
and verify the discrete example by collages and by distance
(p.~\pageref{ce:xiii-discrete}).
Exactness suffices for completion and for representatives
(pp.~\pageref{prop:xiii-complete}, \pageref{prop:xiii-hom}).
The parity and fibre tests disprove two retract assertions
(pp.~\pageref{par:xiii-parity}, \pageref{ce:xiii-fibres}).
The graph example separates the path conventions
(p.~\pageref{ce:xiii-paths}).

\paragraph{Diagrams and cardinal bounds.}
The functorial factorization can miss a lift even on an arrow
(p.~\pageref{ce:xiii-section}). The sieve test, matching
calculation and gluing with one corresponding leg give the
finite comparison (pp.~\pageref{lem:xiii-sieve},
\pageref{thm:xiii-matching}, \pageref{prop:xiii-glue}).
Strict representation detects isomorphisms under saturation
(p.~\pageref{prop:xiii-diagrams}). The right adjoint argument
resolves the admissibility tests on the specified shapes
(pp.~\pageref{cor:xiii-right}, \pageref{cor:xiii-tower}).
We distinguish the two diagram structures for complexes and
their generators (pp.~\pageref{prop:xiii-complex},
\pageref{prop:xiii-projective}). Both literal tests fail
(p.~\pageref{ce:xiii-cofree}), and even a group of order two
can obstruct both bounded adjoints (p.~\pageref{ce:xiii-bounded}).
The rank and presentation estimates (pp.~\pageref{prop:size13-ranks},
\pageref{prop:size13-adapt}) clarify the ambient cofinality
and slice tests (pp.~\pageref{prop:size13-ambient},
\pageref{prop:size13-slices}). We prove the successor
comparison and characterize the ranks that work uniformly
(pp.~\pageref{prop:size13-shift}, \pageref{par:xiii-sharp}).

'''+v)
 write(B/'HIS_PASSAGES.tsv',read(B/'HIS_PASSAGES.tsv')+read(A/'C2_XIII_DIAGRAM/HIS_PASSAGES.tsv'))
