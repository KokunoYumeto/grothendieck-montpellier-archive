from pathlib import Path
import re
root=Path('/workspace/scratch/6b8fb456713c/SERIES_BOOK_III_C6/TOME_III_A')
a=(root/'records/work_in_progress/C6_complete_two_coordinate.tex').read_text()
b=(root/'records/work_in_progress/C6_complete_two_coordinate_fresh.tex').read_text()
intro=r'''\section{The complete rational-two coordinate of the radical--CM discrepancy}
\label{sec:c6two-complete}

The Gaussian conductors and division fields below identify the entire
rational-two coordinate of the actual radical--CM discrepancy. Two
complete arguments are printed. The first is a source-aware reconstruction
of the received proof: it uses a quadratic discriminant calculation, the
class-two GT three-cycle on the full subgroup \(N\), and the abelianization
of \(\mathrm{SL}_2(\mathbb F_3)\). The second was derived by a separate
GPT-6 Astra (OpenAI), ChatGPT Pro mode, worker from the target statements
and the already established interfaces before reading that reconstruction
or the received target proof. It uses explicit Gaussian integral
generators, the integral norm-one centralizer on the radical kernel, and
the positively marked cubic arithmetic action. The prior CM, Kummer,
raw-beta, and integral-frame theorems are shared inputs; the separate
derivation does not claim independence from those inputs. The received
formulations are recorded in
\cite{C5AArithmeticQuotient2026,C5AArithmeticQuotientNov2026}.

The arithmetic inputs are used at precise scopes. The conductor--discriminant
formula and its interpretation through the kernel of a character are
\cite[Chapter V, Theorem 3.27 and Remark 3.28, p.~165]{MilneCFT}; Milne
states the formula without its full proof. The ray-class inclusion is
\cite[Chapter V, Theorems 3.5--3.6 and Remark 3.8, p.~158]{MilneCFT}.
Finite complex multiplication reciprocity is used in the form
\cite[Theorem 12.27, p.~124]{C6AMilneMF1997}, and the full Weber-field
argument in the second proof uses
\cite[Lemma 7.2, p.~14; Proposition 8.1, p.~15; Theorem 8.3, p.~16,
with proof on pp.~18--20]{C6AGhateCM2000}.
The different calculation and the positive cubic marking are given their
bounded primary locators where used. No complete reading of either
class-field theory or complex multiplication is asserted.

'''
common=a[a.index(r'\subsection{Groups, marked frames, and the precise assertion}'):a.index(r'\subsection{The three Gaussian conductors}')]
common=common.replace('All Kummer coordinates are full positive\n',r'''The compatible positive roots are normalized by
\[
 \sigma(q^{1/m})=\zeta_m^{\rho_q(\iota(\sigma))}q^{1/m}.
\]
All Kummer coordinates are full positive
''')
common=common.replace(r'''For \(j=3,4\), \(N_j(4)\) is the adelic norm-one group whose
coefficient-two component is congruent to one modulo four.
No other coefficient is constrained by this notation.''',r'''For \(j=3,4\), write
\[
 N_j=\{z\in\widehat O_j^{\times}:z\bar z=1\},\qquad
 N_j(4)=\{z\in N_j:z_2\equiv1\pmod4\}.
\]
Thus only the coefficient-two component is constrained by the
congruence in this notation.''')
common=common.replace(r'''The paired CM image of \(M\) equals that of
\(H^{\mathrm{cyc}}\), and its kernel is the kernel of the
actual CM quotient restricted to \(M\).''',r'''The paired CM image of \(M\) equals that of
\(H^{\mathrm{cyc}}\), and its kernel is the kernel of the
actual CM quotient restricted to \(M\), by
Theorem~\ref{thm:c6cm-complete}. The common field and its actual
restriction maps are those of Theorem~\ref{thm:c6rc-field} and
Proposition~\ref{prop:c6gate-actual-defect}.''')
common=common.replace(r'\begin{theorem}[The complete coordinate of two]',r'\begin{theorem}[The complete coordinate of two; \href{https://kokunoyumeto.github.io/results-library/c/0101/2/index.html\#e-vol-i-a-tower-papers-thm-aq-complete-two-coordinate}{results library 101.96}]')
common=common.replace(r'\label{thm:c6two-complete}',r'''\label{thm:c6two-complete}
\label{thm:aq-complete-two-coordinate}
\label{thm-aq-complete-two-coordinate}''')
common=common.replace(r'''\[
 \nu_{2,\mathrm{CM}}:N_3(4)\times N_4(4)\longrightarrow
                                  \mathbb Z/12
\]''',r'''\begin{equation}\label{eq:c6-two-character-domain}
 \nu_{2,\mathrm{CM}}:N_3(4)\times N_4(4)\longrightarrow
                                  \mathbb Z/12.
\end{equation}''')
common=common.replace(r'\begin{equation}\label{eq:c6two-full-formula}',r'\begin{equation}\label{eq:c6two-full-formula}\label{eq:c6-two-full-M}')
common=common.replace(r'''\[
                         d_2=0\qquad\text{on all }G.
\]''',r'''\begin{equation}\label{eq:c6-two-global-d2}
                         d_2=0\qquad\text{on all }G.
\end{equation}''')
first=a[a.index(r'\subsection{The three Gaussian conductors}'):a.index(r'\paragraph{Exact remaining scope.}')]
first=first.replace(r'\subsection{',r'\subsubsection{')
first=r'''\subsection{First proof: quadratic discriminants and the class-two GT quotient}

'''+first
first=first.replace(r'\begin{lemma}[Gaussian radical conductors and division fields]',r'\begin{lemma}[Gaussian radical conductors and division fields; \href{https://kokunoyumeto.github.io/results-library/c/0101/2/index.html\#e-vol-i-a-tower-papers-lem-aq-gaussian-two-division}{results library 101.84}]')
first=first.replace(r'\label{lem:c6two-gaussian-division}',r'''\label{lem:c6two-gaussian-division}
\label{lem:aq-gaussian-two-division}
\label{lem-aq-gaussian-two-division}''')
first=first.replace(r'''Its conductor is respectively
\(\pi_4^4,\pi_4^6,\pi_4^8\). Moreover,''',r'''Its conductor is respectively
\begin{equation}\label{eq:c6-two-conductors}
 \mathfrak f(L_2/K_4)=\pi_4^4,\qquad
 \mathfrak f(L_4/K_4)=\pi_4^6,\qquad
 \mathfrak f(L_8/K_4)=\pi_4^8.
\end{equation}
Moreover,''')
first=first.replace(r'\begin{equation}\label{eq:c6two-fields}',r'\begin{equation}\label{eq:c6two-fields}\label{eq:c6-two-division-fields}')
first=first.replace(r'''\begin{proof}
Put \(n=2^r\)''',r'''\begin{proof}
\proofanchor{lem:aq-gaussian-two-division:proof-quadratic}
Put \(n=2^r\)''')
first=first.replace(r'''Consequently
\begin{equation}\label{eq:c6two-harmonic-mod16}
                        W_{g,2}\equiv I\pmod{16}\qquad(g\in N).
\end{equation}''',r'''The word representation satisfies \(q_{16}(\gamma_3F)=1\).
Consequently
\begin{equation}\label{eq:c6two-harmonic-mod16}
 q_{16}(\beta_g)=I,\qquad W_{g,2}\equiv I\pmod{16}
                                      \qquad(g\in N).
\end{equation}''')
first=first.replace(r'''\begin{proof}
The class-two quotient''',r'''\begin{proof}
\proofanchor{lem:c6two-beta-degree:proof}
The class-two quotient''')
first=first.replace(r'''\begin{proof}
Here is the finite group calculation''',r'''\begin{proof}
\proofanchor{lem:c6two-cubic-mod3:proof}
Here is the finite group calculation''')
first=first.replace(r'''\begin{proof}[Proof of Theorem~\ref{thm:c6two-complete}]
''',r'''\begin{proof}[First proof of Theorem~\ref{thm:c6two-complete}]
\proofanchor{thm:aq-complete-two-coordinate:proof-class-two}
''')
alt_intro=r'''\subsection{Second proof: integral Gaussian generators and the norm-one centralizer}

This proof derives the conductors from integral generators over the
Gaussian dyadic field and proves the full-GT comparison by vanishing
on \(D\), followed by the exact factorization
\(M=D(H\cap M)\). It does not use
Lemma~\ref{lem:c6two-beta-degree} or the abelianization argument in
Lemma~\ref{lem:c6two-cubic-mod3}.
For this proof put
\[
 K=K_4=\mathbb Q(i),\qquad O=O_4=\mathbb Z[i],\qquad
 \pi=1+i,\qquad \alpha_n=2^{1/n}>0,\qquad L_n=K(\alpha_n).
\]
The integral coefficient embeddings are
\[
 R=-UL=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}
       \longleftrightarrow\omega,\qquad
 S=ULU=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
       \longleftrightarrow i.
\]
The positive order-six NTY matrix is \(R_+=UL=-R\).
Its square \(R^2\) is the positive algebraic order-three
automorphism of the marked Mordell curve and of \(E_3\) under
the fixed rational isomorphism. The direction of this embedding is
verified below before using a Kummer coordinate.

'''
second=b[b.index(r'\subsection*{2. Explicit integral generators at the dyadic prime}'):b.index(r'\subsection*{8. Actual computations and bounded human inputs}')]
second=re.sub(r'\\subsection\*\{[2-7]\. ([^}]+)\}',r'\\subsubsection{\1}',second)
second=second.replace('F_n','L_n').replace('F_2','L_2').replace('F_4','L_4').replace('F_8','L_8')
second=second.replace(r'''\subsubsection{Explicit integral generators at the dyadic prime}
''',r'''\subsubsection{Explicit integral generators at the dyadic prime}
\proofanchor{lem:aq-gaussian-two-division:proof-uniformizer}
''')
second=second.replace(r'''The monogenic different formula gives the local different ideal
\((f_n'(\theta_n))\). The exact human input is Conrad,
Theorems 3.7 and 4.3, with the relative interpretation in
Remark 4.26.''',r'''The monogenic different formula gives the local different ideal
\((f_n'(\theta_n))\). The exact human input is
\cite[Theorem 3.7, pp.~6--7; Theorem 4.3, p.~9; Theorem 4.8,
p.~11; Remark 4.26, p.~18]{C6AConradDifferent}.''')
second=second.replace(r'''Milne (2020), Chapter V,
Theorem 3.27 and Remark 3.28, p.~165, give the
conductor--discriminant identity.''',r'''The conductor--discriminant identity is
\cite[Chapter V, Theorem 3.27 and Remark 3.28,
p.~165]{MilneCFT}.''')
second=second.replace(r'''The preceding frozen CM derivation established, from the Weber
ray-class theorem and the rational point''',r'''The arithmetic CM-image theorem established, from the Weber
ray-class theorem and the rational point''')
second=second.replace(r'''Both assertions include the actual integral Tate lattice, with its
fixed coefficient embedding. These are allowed prior inputs, not
new CM-image claims inferred from the current target.''',r'''Both assertions include the actual integral Tate lattice, with its
fixed coefficient embedding; see Theorem~\ref{thm:c6cm-complete}
and equations \eqref{eq:c6cm-C4} and
\eqref{eq:c6cm-N4-image}.''')
second=second.replace(r'''The human CM input is Ghate (2000), Lemma 7.2, Proposition 8.1,
and Theorem 8.3, used at the bounded scope already recorded in the
frozen CM proof.''',r'''The human CM input is
\cite[Lemma 7.2, p.~14; Proposition 8.1, p.~15; Theorem 8.3,
p.~16, with proof on pp.~18--20]{C6AGhateCM2000}, at the same
bounded scope as the earlier CM-image theorem.''')
second=second.replace(r'''lies in the \(\mathfrak m\)-ray field; this is the defining
conductor property in Milne, Chapter V, Theorems 3.5--3.6 and
Remark 3.8, p.~158.''',r'''lies in the \(\mathfrak m\)-ray field; this is the defining
conductor property in
\cite[Chapter V, Theorems 3.5--3.6 and Remark 3.8,
p.~158]{MilneCFT}.''')
second=second.replace(r'}^{\mathrm{ray}}qquad',r'}^{\mathrm{ray}}\qquad')
second=second.replace(r'''\subsubsection{The two components of the character and their positive normalization}
''',r'''\subsubsection{The two components of the character and their positive normalization}
\proofanchor{thm:aq-complete-two-coordinate:proof-norm-centralizer}
''')
second=second.replace(r'''The direction of this marking can be verified directly from the
human cover. In NTY, Sections 4.1 and 4.3, pp.~441--442,''',r'''The direction of this marking can be verified directly from the
human cover in \cite[Sections 4.1 and 4.3,
pp.~441--442]{C5ANakamuraTsunogaiYasuda2010}. The positive-root
convention is fixed after equation (1.2), p.~432, and the arithmetic
comparison is Section 4.14 and Theorem 4.16, pp.~445--446.
The cover is''')
second=second.replace(r'''The inverse of two modulo three is minus one. This calculation
retains''',r'''The inverse of two modulo three is minus one. In the notation
of the first proof, \(e(t)=j_3(t)\), and therefore
\[
 \nu_{2,3}(t)=-e(t)=2j_3(t),\qquad \nu_{2,4}(w)=\nu_2(w).
\]
Both proofs consequently define the same half-coordinate, with the
same positive arithmetic normalization. This calculation retains''')
second=second.replace(r'''as proved in the canonical raw-beta comparison and retained in
the frozen CM proof.''',r'''as proved in the integral raw-beta comparison and used in
\eqref{eq:c6cm-raw-beta}.''')
second=second.replace('by Section 6 and the definition of that radical kernel.',r'''by \eqref{eq:c6-two-cubic-D}, \eqref{eq:c6-two-Gaussian-D},
and the definition of that radical kernel.''')
second=second.replace(r'''previous restriction-gate proof. Recall its field''',r'''actual restriction construction of
Proposition~\ref{prop:c6gate-actual-defect}. Recall its field''')
second=second.replace(r'''proved in Section 5 therefore identifies''',r'''proved in \eqref{eq:c6-two-nu4-arithmetic} and
\eqref{eq:c6-two-nu3-arithmetic} therefore identifies''')
second=second.replace(r'''The accepted
joint rational Kummer theorem gives the exact factorization''',r'''The joint rational Kummer theorem
(Lemma~\ref{lem:aq-joint-rational-kummer}) gives the exact factorization''')
second=second.replace(r'''the previous restriction-gate proof.''',r'''Proposition~\ref{prop:c6gate-actual-defect}.''')
remaining=a[a.index(r'\paragraph{Exact remaining scope.}'):a.index(r'\paragraph{Finite controls and proof boundary.}')]
remaining=remaining.replace(r'\paragraph{Exact remaining scope.}',r'\subsection{The remaining discrepancy}')
end=r'''
The exact algebraic controls used for these arguments consist of
polynomial reduction by \(X^n-2\), Gaussian coefficient valuations,
and finite matrix multiplication. The first calculation uses the
factorizations \(a_n^2+1=\alpha^{2n-1}u_n\); the second uses the
three displayed integral-generator polynomials and their derivatives.
The finite quotient calculations give the four Gaussian residues, the
central commutator modulo sixteen, the quaternion subgroup of
\(\mathrm{SL}_2(\mathbb F_3)\), its 24-element ambient group, and
the six-element centralizer of \(R\). All quotient homomorphism
identities are finite exact identities. They support the displayed
calculations; the local integral bases, field equalities, arithmetic
normalizations, and full profinite conclusions follow from the proofs.

Three tempting simplifications fail for reasons already visible in
those calculations: the order-eight automorphism does not fix
\(\zeta_8\); the residue \(9I\) is not an integral norm-one Gaussian
scalar; and the cubic \(R\)-exponent is the full Kummer coordinate,
so its negative is required for the half-coordinate modulo three.
'''
out=intro+common+first+alt_intro+second+remaining+end
# Catch the two frozen-source typesetting omissions without altering either source.
out=out.replace(r'\pmod{12}qquad',r'\pmod{12}\qquad').replace(r'}^{\mathrm{ray}}qquad',r'}^{\mathrm{ray}}\qquad')
expected=set(re.findall(r'\\label\{([^}]+)\}',a+b))
actual=re.findall(r'\\label\{([^}]+)\}',out)
missing=expected-set(actual)
assert not missing,missing
assert len(actual)==len(set(actual)),[x for x in actual if actual.count(x)>1]
p=root/'chapters/01al_complete_two_coordinate.tex'
p.write_text(out)
print(p)
print('lines',len(out.splitlines()),'bytes',len(out.encode()),'labels',len(actual),'preserved',len(expected))
