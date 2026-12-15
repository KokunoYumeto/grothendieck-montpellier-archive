"""Apply the source and proof corrections to the three proposed excerpts."""
from pathlib import Path
from hashlib import sha256
root=Path(__file__).resolve().parent
original=root.parent/'C2_F14_NEXT'
s='\n'.join((original/name).read_text() for name in ('bp.tex','bp2.tex','bp3.tex'))
def replace(old,new):
    global s
    assert s.count(old)==1,old
    s=s.replace(old,new)
def interval(start,end,new):
    a=s.index(start)
    b=s.index(end,a)
    replace(s[a:b],new)
interval('A family of spectra',r'Write'+'\n'+r'\[',r'''In P\"utzst\"uck's construction one truncates a Brown--Peterson
generator at each step and multiplies by a monomial
\cite[Notation~2.2, Construction~2.3 and Proposition~2.4,
pp.~3--4]{Pupof}. For matrices of polynomials the individual
entries can give a misleading test, since their contributions
may cancel. We keep the coefficient vectors. They give a
criterion for membership in \(\mathcal C\) and in \(\pfK\)
that is the same for both classes.

We work at the prime \(p\). Basterra and Mandell
\cite[Theorem~1.1 and Corollary~1.2, pp.~1--2]{BMf14matrix}
give the \(E_4\)-structure on \(BP\) and the symmetric monoidal
product on the derived category of modules. For tensoring
diagrams we use the \(E_3\)-monoidal category of left
\(BP\)-modules as in P\"utzst\"uck
\cite[Recollection~2.1(1), p.~3]{Pupof}. The product preserves
colimits separately in each variable, by Lurie
\cite[Notation~7.1.2.5 and Proposition~7.1.2.6, p.~1208]{LurieHA2017}
applied to right modules over the opposite algebra.
''')
interval('The coefficient calculation',r'\begin{lemma}',r'''For the Quillen--Adams identification of the coefficient
Hopf algebroid and the Morava--Landweber invariance of
\((p,v_1,\ldots,v_i)\), see Ravenel
\cite[Theorems~4.1.18--4.1.19 and 4.3.2(i),
pp.~113, 120--121]{Ravstem38}. This ideal has index
\(i+1\) in his notation.

''')
replace(r'''Form a telescope \(U\) of copies of \(BP\), with the \(r\)-th''',r'''The algebraic precedent for testing a class by successive
multiplications is Bass's calculation of annihilators in a
direct limit \cite[\S1, Lemmas~1.1--1.2, pp.~468--469]{Bass44}.
Form a telescope \(U\) of copies of \(BP\), with the \(r\)-th''')
interval(r'Then \(H\wedge U=0\)',r'\end{proof}',r'''Then \(H\wedge U=0\).
In the ordinary smash with \(M\), start with \(1\wedge x\).
At each stage its image, followed by the shifted action
\(BP\wedge M\to M\), gives precisely the prescribed nonzero
product. Since homotopy groups commute with filtered colimits,
\(U\wedge M\ne0\).

One can also use P\"utzst\"uck's bar argument
\cite[proof of Proposition~2.4, p.~4]{Pupof}. The class \(x\)
survives in \(U\wedge_{BP}M\). Vanishing of \(U\wedge M\)
would make every term \(U\wedge BP^{\wedge j}\wedge M\)
of the relative bar construction zero, contradicting that
survival.
''')
replace(r'''\(I_0,I_1,\ldots\), with \(I_0\) possibly empty. Choose''',r'''\(I_0,I_1,\ldots\), allowing empty blocks. The empty
monomial is \(1\), with the unique empty exponent. Choose''')
replace(r'''Reduce the entries by setting the variables of \(I_0\) to zero,
and write the resulting matrix as''',r'''Reduce the entries modulo the stated powers and set the
variables of \(I_0\) to zero. Write the resulting matrix as''')
replace(r'''at infinitely many stages, multiply once in a missing direction
at each such stage.''',r'''at infinitely many stages, multiply once in a missing direction
at each such stage. This extends the surviving-monomial test of
P\"utzst\"uck \cite[proof of Proposition~2.4, p.~4]{Pupof}.''')
replace(r'''write \(a=v_i\) for an index there. The module triangle''',r'''write \(a=v_i\) for an index there. The algebraic precedent
for the filtration by powers is Dwyer and Palmieri
\cite[Lemma~4.1, author p.~7, journal p.~420]{DPf14matrix}.%
\footnote{In the display defining \(M_j\) in their proof,
the left factor over \(\Lambda(i)\) should be
\(\Lambda(S\cup\{i\})\), as in the next sentence.
With the printed factor \(\Lambda(S)\), taking \(j=n_i\)
would give \(\Lambda(S)\) again. The corrected factor is
free over \(\Lambda(i)\), so tensoring preserves the required
short exact sequences and gives both stated endpoints.}
The module triangle''')
replace(r'''We now have only the new block variables. For each \(n\)
put \(V_n^0=0\).''',r'''We now have only the new block variables. Compare the
ordinal descent in Bass's proof of Theorem~P
\cite[implication \((7)\Rightarrow(1)\), p.~470]{Bass44}.
There multiplication by the radical lowers the socle
filtration. Here the operators that lower the filtration
are words ending at the first exponent below the top.
For each \(n\) put \(V_n^0=0\).''')
replace(r'''at limits. These are increasing graded subspaces, since all
the operators are homogeneous.''',r'''at limits. The construction is increasing by transfinite
induction, since enlarging the spaces on the right only
weakens the condition. The subspaces are graded because
all the operators are homogeneous.''')
replace(r'''so the Postnikov argument for bounded-above spectra puts
it in \(\mathcal C\).''',r'''so each connective cover has a finite Postnikov filtration
with layers wedges of shifts of \(H\). Taking the colimit
as the lower bound tends to minus infinity puts the summand
in \(\mathcal C\). This is the bounded-above argument used
for dual modules by Dwyer and Palmieri
\cite[Lemma~4.9, author pp.~11--12, journal pp.~424--425]{DPf14matrix}.''')
replace(r'''For P\"utzst\"uck's modules \(P_S\) the blocks are singletons,''',r'''For P\"utzst\"uck's modules \(P_S\), indexed by infinite sets
\(S\) in \cite[Notation~2.2 and Construction~2.3, p.~3]{Pupof},
the blocks are singletons,''')
replace(r'''Otherwise the following procedure decides the
same three conditions.''',r'''Otherwise the same equivalence holds
with the following path criterion.''')
replace(r'''The altered telescope is \(U\wedge_{BP}M\) by cofinality of
the diagonal.''',r'''The altered telescope is \(U\wedge_{BP}M\) by cofinality of
the diagonal, as in P\"utzst\"uck's proof of Proposition~2.4
\cite[p.~4]{Pupof}. The point is that the order of the extra
multiplications can be changed in \(U\) alone.''')
interval('For the last assertion take all',r'\end{proof}',r'''For the last assertion keep the original blocks and take
all multipliers as extra factors. After reordering, a block
containing \(i\) with \(a_i\ge m_i\) gives a zero transition,
using stage one for \(I_0\). Infinitely many such indices
give infinitely many such transitions since each block is
finite. Otherwise discard an initial segment containing stage
one and all these blocks. The unit at the start of the
remaining tail survives every finite product by disjointness
of the blocks. There is just one path of exponents, and it
is eventually top precisely when \(a_i=m_i-1\) except at
finitely many indices.
''')
replace('many stages, with no common bound on the last occurrences.','many stages. No uniform bound on the delays is required.')
replace(r'''\begin{proof}
For \(i\notin I_0\) let \(h(i)\)''',r'''We vary the order of truncation in the quotient diagram
of P\"utzst\"uck \cite[Construction~2.3, p.~3]{Pupof}.
A variable still needed later can be carried in a basis
label. When it is used for the last time we move its
exponent back into the coefficient. Two lifts may differ
up to that stage, which is why we compare the telescopes.

\begin{proof}
For \(i\notin I_0\) let \(h(i)\)''')
replace(r'''therefore dies at a finite stage. The two telescopes are
equivalent, proving the assertion.''',r'''therefore dies at a finite stage. If a class maps to zero
only in the colimit, first pass to a stage where its image
is zero and apply the same argument there. Thus the map of
telescopes is an equivalence, and we apply
Proposition~\ref{prop:f14-bp-path} to the new matrices.''')
replace(r'''that is the same for both classes.''',r'''that is the same for both classes. The proposal to test
successive products and to filter by the first exponent
below the top comes from the analysis of 11~December 2026
by GPT-6 Astra (OpenAI), ChatGPT Pro mode.''')
replace('This ideal has index\n'+r'\(i+1\) in his notation.',r'He denotes this ideal by'+'\n'+r'\(I_{i+1}\).')
replace(r'''for \(I_0\). Multiply it into the matrix there, reduce by
the truncations, and test the resulting coefficient paths.''',r'''for \(I_0\). Recompute the cumulative shifts in this order,
multiply the factors into their assigned matrices, reduce
by the truncations and test the resulting coefficient paths.''')
replace(r'''to \(zw\), discarding terms over the truncation bounds.''',r'''to \(zw\), discarding each term with some exponent at least
the corresponding \(m_i\).''')
replace('P\\"utzst\\"uck \\cite[proof of Proposition~2.4, p.~4]{Pupof}. In the opposite case the next occurrence','P\\"utzst\\"uck \\cite[proof of Proposition~2.4, p.~4]{Pupof}.\nWhen every path is eventually at the top, the next occurrence')
replace('pp.~424--425]{DPf14matrix}. Coproducts, extensions and the ordinal','pp.~424--425]{DPf14matrix}.\nCoproducts, extensions and the ordinal')
replace('alone. If a variable occurs infinitely often, each','alone.\nIf a variable occurs infinitely often, each')
(root/'combined.tex').write_text(s)
print(sha256(s.encode()).hexdigest())
