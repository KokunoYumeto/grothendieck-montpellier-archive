from pathlib import Path
import re
root=Path('/workspace/scratch/6b8fb456713c/SERIES_BOOK_III_C6/TOME_III_A')
a=(root/'records/work_in_progress/C6_formal_tame_obstructions.tex').read_text()
b=(root/'records/work_in_progress/C6_formal_tame_fresh.tex').read_text()
intro=r'''\section{The harmonic word gate and two exact nonimplication results}
\label{sec:c6obs-main}
\label{sec:aq-formal-tame-obstructions}

The actual harmonic frame gives an exact finite-word formulation of
rational-quartic compatibility. Two separate formal constructions then
show why beta identities and their differential consequences alone do
not settle the cubic tame tests. The first retains one coefficient of
an arithmetic beta function and works at every prime at least five.
The second takes a Fourier--Teichm\"uller projection at coefficient five.
Both constructions are integral Alexander data; neither is asserted to
be an element of profinite GT. A finite diagonal semidirect product,
and its full profinite cyclotomic version, also show that separate
arithmetic quotient identifications and an ordinary relative abelian
quotient do not determine a crossed discrepancy.

The first formal construction and the finite model are source-aware
reconstructions of the received arguments
\cite{C5AArithmeticQuotient2026,C5AArithmeticQuotientNov2026}.
A separate GPT-6 Astra (OpenAI), ChatGPT Pro mode, worker derived and
froze the Fourier--Teichm\"uller construction, the profinite model, and
the harmonic gate from the statements and previously established
interfaces before reading those target reconstructions or the received
target proofs. The earlier CM, Kummer, and integral-frame theorems are
shared inputs. The finite and profinite group models have the same
diagonal semidirect-product mechanism; they are both printed, without
claiming two different mechanisms. The common harmonic argument is
combined in one complete proof. The separate derivation used the
Gaussian elementary-two field as an expressly supplied statement;
its two complete proofs now precede this section in
Lemma~\ref{lem:c6tame-quartic-field} and
Theorem~\ref{thm:c6-low-fresh-quartic-field}.
The comparison and the explicit marking reconciliation below receive
no additional pre-exposure derivation credit.

The bounded human input is Furusho's primary paper, Section 2.2,
p.~100, and Section 2.3 and Remark 2.4, p.~101, together with the
completed-variable dyadic formula on pp.~102--103
\cite{C5AFurusho2003}. These passages give the integral Schreier
coordinate, the Alexander module, the beta--gamma interface, and the
arithmetic Anderson multiplication formula. The original Anderson
proof, cited there as Corollary 8.6.3, is not claimed to have been
checked. The formula is used only on actual arithmetic seeds. Its
completed-variable exponent is derived with the Fox marking, including
the effect of simultaneous inversion, below.

'''
common=b[b.index(r'\subsection*{1. Notation and accepted interfaces}'):b.index(r'\subsection*{2. A formal integral beta object failing the cubic tame test}')]
common=common.replace(r'\subsection*{1. Notation and accepted interfaces}',r'\subsection{Groups, actual quotients, and formal beta data}')
common=common.replace(r'\widehat{\mathbb Z}^{\,r}',r'\widehat{\mathbb Z}^{r}').replace(r'\widehat{\mathbb Z}^{,r}',r'\widehat{\mathbb Z}^{r}')
common=common.replace('The canonical beta cocycle\ninterface is',r'The beta cocycle interface is'+'\n')
# Correct a possible doubled verb from the targeted prose replacement.
common=common.replace('interface is\n \eqref','interface is\n\eqref')
common=common.replace('the completed integral algebra.', 'the completed integral algebra.')
# The exact marking proof below supersedes the earlier caution-only paragraph.
start=common.index("Furusho's completed group-ring formula")
common=common[:start]+r'''The direct and simultaneously inverted completed-variable conventions
are distinguished in Lemma~\ref{lem:c6obs-arithmetic-exponent} below.
For zero Kummer coordinate both give exactly
\eqref{eq:c6fresh-An-zero}; no numerical-function sign is transferred
without the corresponding Fox calculation.

'''
# Formal statement, with one combined full harmonic proof.
harmprop=a[a.index(r'\begin{proposition}[The harmonic word criterion]'):a.index(r'\begin{proof}',a.index(r'\begin{proposition}[The harmonic word criterion]'))]
harmprop=harmprop.replace(r'\begin{proposition}[The harmonic word criterion]',r'\begin{proposition}[The harmonic word criterion; \href{https://kokunoyumeto.github.io/results-library/c/0152/2/index.html\#e-gt-after-h17-prop-tame-harmonic-word-gate}{results library 152.67}]')
harmprop=harmprop.replace(r'\label{prop:c6obs-harmonic-word}',r'\label{prop:c6obs-harmonic-word}\label{prop:tame-harmonic-word-gate}')
harm=b[b.index(r'\subsection*{4. The harmonic word and the simultaneous rational-quartic gate}'):b.index(r'\subsection*{5. Exact controls and bounded primary reading}')]
harm=harm[harm.index(r'\subsubsection*{4.1.'):]
harm=re.sub(r'\\subsubsection\*\{4\.[123]\. ([^}]+)\}',r'\\subsubsection{\1}',harm)
harm=harm.replace('The integral harmonic comparison identifies',r'The integral harmonic comparison identifies')
harm=harm.replace(r'''\end{equation}

\subsubsection{Squares in the full adelic Gaussian norm-one group}''',r'''\end{equation}
At coefficient two the displayed norm-one matrices are \(I,S_2\),
a cyclic group of order two, consistent with the same order formula
when \(\chi_{-4}(2)=0\). The dyadic integral square subgroup is treated
separately below. The determinant of \(aI+bS\) is \(a^2+b^2\),
so the scalar and matrix descriptions use exactly the same norm.

\subsubsection{Squares in the full adelic Gaussian norm-one group}''')
harm=harm.replace('Input (E2) and the actual Gaussian quotient identify',r'Lemma~\ref{lem:c6tame-quartic-field} and the actual Gaussian quotient identify')
harm=harm.replace(r'''Its field-theoretic interpretation uses exactly the supplied input
(E2); the word identity, torus order and local square criteria were
proved independently of that input.''',r'''The field interpretation uses the established maximal elementary-two
Gaussian field theorem. The word identity and local square calculations
are separate ingredients of the equivalence.''')
harm=r'''\subsection{The exact harmonic finite-word gate}

'''+harmprop+r'''\proofanchor{prop:tame-harmonic-word-gate:proof}
'''+harm
# The finite and full profinite abstract models are both retained.
finite=a[a.index(r'\subsection{An explicit crossed defect invisible to the ordinary relative quotient}'):a.index(r'\subsection{Arithmetic multiplication in the fixed completed variables}')]
finite=finite.replace(r'\subsection{An explicit crossed defect invisible to the ordinary relative quotient}',r'\subsection{Crossed defects invisible to ordinary relative abelianization}\subsubsection{The finite diagonal model}')
finite=finite.replace(r'\begin{proposition}[A finite abstract countermodel]',r'\begin{proposition}[A finite abstract countermodel; \href{https://kokunoyumeto.github.io/results-library/c/0152/2/index.html\#e-gt-after-h17-prop-lr-abstract-countermodel}{results library 152.65}]')
finite=finite.replace(r'\label{prop:c6obs-abstract}',r'\label{prop:c6obs-abstract}\label{prop:lr-abstract-countermodel}')
finite=finite.replace(r'\begin{proof}',r'\begin{proof}\proofanchor{prop:lr-abstract-countermodel:proof-finite}',1)
prof=b[b.index(r'\subsection*{3. Separate quotient identifications do not kill a crossed defect}'):b.index(r'\subsection*{4. The harmonic word and the simultaneous rational-quartic gate}')]
prof=prof.replace(r'\subsection*{3. Separate quotient identifications do not kill a crossed defect}',r'\subsubsection{The full profinite cyclotomic model}\proofanchor{prop:lr-abstract-countermodel:proof-profinite}')
# Arithmetic beta properties, including the finite-cover pairing argument.
arith=a[a.index(r'\subsection{Arithmetic multiplication in the fixed completed variables}'):a.index(r'\begin{lemma}[The arithmetic multiplication exponent needed here]')]
arith=arith.replace(r'\widehat{\mathbb Z}^{\,r}',r'\widehat{\mathbb Z}^{r}')
newlemma=r'''\begin{lemma}[The arithmetic exponent in both completed-variable markings]
\label{lem:c6obs-arithmetic-exponent}
Let \(\sigma\in H\cap M\), and let \(B_\sigma\) use the direct
Fox convention
\[
 q_\sigma(X)=D_yf_\sigma(X,1)=(X-1)R_\sigma(X,1).
\]
With the positive arithmetic Kummer coordinate and the Schreier
convention of Furusho, one has
\begin{equation}\label{eq:c6obs-arithmetic-exponent-direct}
 \mathcal E_{n,\sigma}(X)=X^{n\rho_n(\sigma)}.
\end{equation}
Let \(\iota\) be simultaneous inversion of the free generators,
\(\iota(x)=x^{-1}\), \(\iota(y)=y^{-1}\), and define
\(f_\sigma^{\iota}=\iota(f_\sigma)\), with beta function
\(B_\sigma^{\iota}\). If \(\mathcal E_{n,\sigma}^{\iota}\) denotes
\eqref{eq:c6obs-En} with that beta function, then
\begin{equation}\label{eq:c6obs-arithmetic-exponent}
 \mathcal E_{n,\sigma}^{\iota}(X)=X^{-n\rho_n(\sigma)}.
\end{equation}
Both formulas hold in every coefficient component and at the integral
torsion/formal specializations. The inversion is a stated transport
of formal data; it is not an assertion that the inverted word supplies
a new GT element with unchanged coordinates.
\end{lemma}

\begin{proof}
\proofanchor{lem:c6obs-arithmetic-exponent:proof}
Anderson's arithmetic multiplication theorem, in the beta formulation
of \cite[Section 2.3 and Remark 2.4, p.~101]{C5AFurusho2003}, makes
\(\mathcal E_{n,\sigma}\) a monomial. This use has arithmetic scope.
The exponent is determined below without identifying a numerical
argument with a completed group-ring variable by an implicit sign.

Put \(D_X=X\partial_X\), and define
\(D\log A=A^{-1}DA\). No analytic logarithm is needed. Differentiating
\[
 B(X,Y)B(XY,Z)=B(Y,Z)B(X,YZ)
\]
in \(Z\) at one, using \(B(X,1)=1\), gives
\[
 D_Y\log B(X,Y)=q_\sigma(XY)-q_\sigma(Y).
\]
Symmetry supplies the analogous \(D_X\) formula. Consequently
\[
 D_X\log B(X,X^k)
 =(k+1)q_\sigma(X^{k+1})-q_\sigma(X)-kq_\sigma(X^k).
\]
Summing over the numerator and subtracting the denominator derivatives
in \eqref{eq:c6obs-En} yields
\begin{equation}\label{eq:c6obs-multiplication-derivative}
 D_X\log\mathcal E_{n,\sigma}(X)
       =nq_\sigma(X^n)-\sum_{\zeta^n=1}q_\sigma(\zeta X).
\end{equation}

In the cyclic specialization write
\[
 q_\sigma(X)=\sum_{j=0}^{n-1}c_jX^j
                     \quad\text{in }\mathbb Z_p[C_n].
\]
For Furusho's basis \(x^n,x^{-j}yx^j\), the specialized Fox derivative
of \(x^n\) in \(y\) is zero, and that of \(x^{-j}yx^j\) is
\(X^{-j}\). Thus the constant coefficient is precisely the zero
Schreier coefficient. His arithmetic convention is
\cite[Section 2.2 and footnote, p.~100]{C5AFurusho2003}
\begin{equation}\label{eq:c6obs-direct-zero-coefficient}
                 c_0=\Psi_n^{(0)}(\sigma)=-\rho_{n,p}(\sigma).
\end{equation}
Changing only the indexing to \(Y_j=x^jyx^{-j}\) replaces \(j\)
by \(-j\); it does not negate \(c_0\). In that basis
\([x,y]\) has class \([Y_1]-[Y_0]\), consistent with
\(q_{[x,y]}=X-1\).

Finite Fourier summation in a characteristic-zero splitting field
and axis normalization give
\[
 \sum_{\zeta^n=1}q_\sigma(\zeta)=nc_0,
                         \qquad q_\sigma(1)=0.
\]
Equation \eqref{eq:c6obs-multiplication-derivative} at one is therefore
\(n\rho_{n,p}(\sigma)\). This remains valid when \(p\mid n\),
since no division by \(n\) occurs. The logarithmic derivative of
\(X^a\) is \(a_p\). Varying \(p\) determines the entire exponent
\(a=n\rho_n(\sigma)\); and \(\mathcal E_{n,\sigma}(1)=1\)
removes an independent constant factor. This proves
\eqref{eq:c6obs-arithmetic-exponent-direct}. In particular its
\(n=2\) sign agrees with Furusho's completed-variable formula
\(B\{X,X\}=X^{-2\Psi_2^{(0)}}B\{-1,X\}\), printed on p.~102.

For completeness the claimed inversion transport is now calculated,
not inferred from a relabelling of characters. The Fox chain rule gives
\[
 D_yf_\sigma^{\iota}(X,Y)
     =-Y^{-1}D_yf_\sigma(X^{-1},Y^{-1}).
\]
Consequently
\begin{align}
 R_\sigma^{\iota}(X,Y)
   &=(XY)^{-1}R_\sigma(X^{-1},Y^{-1}),
                       \label{eq:c6obs-inverted-Alexander}\\
 q_\sigma^{\iota}(X)&=-q_\sigma(X^{-1}),
                       \label{eq:c6obs-inverted-q}\\
 B_\sigma^{\iota}(X,Y)
   &=B_\sigma(X^{-1},Y^{-1})=B_\sigma(X,Y)^{-1}.
                       \label{eq:c6obs-inverted-beta}
\end{align}
The last equality uses the unitary identity
\eqref{eq:c6obs-beta-normalizations}. On the cyclic Schreier module,
this is exactly \([Y_j]\mapsto-[Y_{-j}]\), because both generators
have been inverted. Thus \(c_0^{\iota}=-c_0=\rho_{n,p}(\sigma)\).
Repeating the derivative calculation gives the negative exponent in
\eqref{eq:c6obs-arithmetic-exponent}. Equivalently, every factor in
\eqref{eq:c6obs-En} is inverted by
\eqref{eq:c6obs-inverted-beta}, so
\(\mathcal E_{n,\sigma}^{\iota}=\mathcal E_{n,\sigma}^{-1}\).
This proves the stated formula in the explicitly inverted marking.
\end{proof}

'''
# First formal construction, with the formerly implicit inversion made explicit.
patch=a[a.index(r'\subsection{Formal integral Alexander data with a surviving tame cubic defect}'):a.index(r'\paragraph{The exact scope of the counterexample.}')]
patch=patch.replace(r'\subsection{Formal integral Alexander data with a surviving tame cubic defect}',r'\subsection{First formal construction: a coefficient idempotent at every tame prime}')
patch=patch.replace(r'\begin{proposition}[The formal beta obstruction]',r'\begin{proposition}[The formal beta obstruction; \href{https://kokunoyumeto.github.io/results-library/c/0152/4/index.html\#e-gt-after-h17-prop-lr-formal-beta-obstruction}{results library 152.220}]')
patch=patch.replace(r'\label{prop:c6obs-formal}',r'\label{prop:c6obs-formal}\label{prop:lr-formal-beta-obstruction}')
patch=patch.replace(r'\begin{proof}',r'''\begin{proof}
\proofanchor{prop:lr-formal-beta-obstruction:proof-idempotent}
We use the explicitly inverted beta function of
Lemma~\ref{lem:c6obs-arithmetic-exponent}. Inversion preserves
all the stated beta identities and cube membership in a norm-one
torus. Its role is solely to fix the sign of the monomial below.
''',1)
patch=patch.replace(r'B_{\sigma,\ell}',r'B_{\sigma,\ell}^{\iota}')
patch=patch.replace(r'B_\sigma',r'B_\sigma^{\iota}')
patch=patch.replace(r'R_\sigma',r'R_\sigma^{\iota}')
patch=patch.replace(r'\mathcal E_{n,\sigma}',r'\mathcal E_{n,\sigma}^{\iota}')
patch=patch.replace(r'\mathcal E_{\ell,\sigma}',r'\mathcal E_{\ell,\sigma}^{\iota}')
patch=patch.replace(r'f_\sigma^{e_\ell}',r'(f_\sigma^{\iota})^{e_\ell}')
# Superscript powers require grouped inversion, not two consecutive superscripts.
patch=patch.replace(r'B_\sigma^{\iota}^{-1}',r'(B_\sigma^{\iota})^{-1}')
patch=patch.replace(r'''Hence the patched coordinates are
\[
                  \rho_n^*=e_\ell\rho_n(\sigma)=0
                                      \qquad(n\ge1),
\]
because \(e_\ell e_3=0\).''',r'''In the direct positive-coordinate functional the inverted word has
coordinate \(-\rho_n(\sigma)\); in the transported functional
its sign is positive. In either convention the patched coordinates
vanish. Explicitly, in the direct convention,
\[
                  \rho_n^*=-e_\ell\rho_n(\sigma)=0
                                      \qquad(n\ge1),
\]
because \(e_\ell e_3=0\).''')
patch=patch.replace('Let \\(R_\\sigma^{\\iota}\\) be its actual Alexander coefficient.',r'Let \(R_\sigma^{\iota}\) be its inverted Alexander coefficient, as explicitly calculated in \eqref{eq:c6obs-inverted-Alexander}.')
# The second, frozen statement-led formal construction is retained in full.
fourier=b[b.index(r'\subsection*{2. A formal integral beta object failing the cubic tame test}'):b.index(r'\subsection*{3. Separate quotient identifications do not kill a crossed defect}')]
fourier=fourier.replace(r'\subsection*{2. A formal integral beta object failing the cubic tame test}',r'''\subsection{Second formal construction: the Fourier--Teichm\"uller projection at five}
\proofanchor{prop:lr-formal-beta-obstruction:proof-Fourier}

This construction uses the direct beta convention. It gives a second
proof of the stated nonimplication by failing the test at five; the
first construction additionally supplies a failure at each prescribed
prime at least five.
''')
fourier=re.sub(r'\\subsubsection\*\{2\.[1-5]\. ([^}]+)\}',r'\\subsubsection{\1}',fourier)
fourier=fourier.replace(r'''The arithmetic Anderson multiplication theorem consequently gives
\eqref{eq:c6fresh-An-zero} for all \(n=2^r\). Its precise
beta-only form is Furusho (2003), Remark 2.4, p.~101; this is used
at arithmetic scope, not asserted as a theorem on a larger group.''',r'''The arithmetic Anderson multiplication theorem consequently gives
\eqref{eq:c6fresh-An-zero} for all \(n=2^r\), as in
\cite[Remark 2.4, p.~101]{C5AFurusho2003} and
Lemma~\ref{lem:c6obs-arithmetic-exponent}. This is arithmetic scope.''')
scope=a[a.index(r'\paragraph{The exact scope of the counterexample.}'):]
scope=scope.replace(r'\paragraph{The exact scope of the counterexample.}',r'\subsection{The precise nonimplication and its boundary}')
scope=scope.replace('in native 152.220.', 'of Proposition~\\ref{prop:c6obs-formal}.')
scope=scope.replace(r'f_\sigma^{e_\ell}',r'(f_\sigma^{\iota})^{e_\ell}')
end=r'''
The finite controls supporting these arguments check the complete
crossed law in the eighteen-element group, its derived subgroup and
separate quotient images, the order-three obstruction in
\(\mathbb F_{25}\), and all cocycle identities and Frobenius
compatibility of the \(C_3^2\) beta shadow. The local harmonic square
criteria have also been checked in the residue tori for the thirteen
primes from three to forty-three and in the liftable dyadic Cayley
residues modulo thirty-two. These finite checks support the displayed
algebra. The integral completed-ring constructions, the universal
quantifiers over dyadic orders and coefficient primes, and the actual
field interpretation are supplied by the proofs above.
'''
out=intro+common+harm+finite+prof+arith+newlemma+patch+fourier+scope+end
out=out.replace(r'\widehat{\mathbb Z}^{,r}',r'\widehat{\mathbb Z}^{r}').replace(r'\widehat{\mathbb Z}^{\,r}',r'\widehat{\mathbb Z}^{r}')
expected=set(re.findall(r'\\label\{([^}]+)\}',a+b))
actual=re.findall(r'\\label\{([^}]+)\}',out)
assert not expected-set(actual),expected-set(actual)
assert len(actual)==len(set(actual)),[x for x in actual if actual.count(x)>1]
p=root/'chapters/01an_formal_tame_obstructions.tex';p.write_text(out)
print(p);print('lines',len(out.splitlines()),'bytes',len(out.encode()),'preserved labels',len(expected),'all labels',len(actual))
