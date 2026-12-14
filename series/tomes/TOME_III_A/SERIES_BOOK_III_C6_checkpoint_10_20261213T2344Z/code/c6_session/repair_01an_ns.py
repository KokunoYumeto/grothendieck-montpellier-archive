from pathlib import Path
p=Path('/workspace/scratch/6b8fb456713c/SERIES_BOOK_III_C6/TOME_III_A/chapters/01an_formal_tame_obstructions.tex')
s=p.read_text()
start=s.index(r'\begin{lemma}[The arithmetic exponent in both completed-variable markings]')
end=s.index(r'\subsection{First formal construction:',start)
correct=r'''\begin{lemma}[The arithmetic exponent in the canonical NS and original Ihara markings]
\label{lem:c6obs-arithmetic-exponent}
Let \(\sigma\in H\cap M\). All unqualified words, Alexander
coefficients and beta functions use the Nakamura--Schneps tangential
embedding fixed in Section~\ref{sec:aq-general-kummer}; thus
\(\rho_n(\sigma)=\ell_n(f_\sigma)\). In this canonical marking,
\begin{equation}\label{eq:c6obs-arithmetic-exponent}
             \mathcal E_{n,\sigma}(X)=X^{-n\rho_n(\sigma)}.
\end{equation}
Let \(f_\sigma^{\mathrm{Ih}}\) be the word in the original Ihara
embedding for the same actual Galois element, and let
\(B_\sigma^{\mathrm{Ih}}\) and \(\mathcal E_{n,\sigma}^{\mathrm{Ih}}\)
be its beta function and multiplication ratio. Then
\begin{equation}\label{eq:c6obs-arithmetic-exponent-Ihara}
          \mathcal E_{n,\sigma}^{\mathrm{Ih}}(X)
                         =X^{n\rho_n(\sigma)}.
\end{equation}
Both formulas hold in every coefficient component and at the integral
torsion/formal specializations. The sign difference compares two
specified arithmetic embeddings of the same Galois element.
\end{lemma}

\begin{proof}
\proofanchor{lem:c6obs-arithmetic-exponent:proof}
The canonical convention must be fixed before importing an arithmetic
sign from Furusho. In Section~\ref{sec:aq-general-kummer} the Schreier
basis is \(x^n,Y_j=x^jyx^{-j}\), and \(\ell_n\) is the
coefficient of \(Y_0\). The definition is exactly
\(\rho_n(g)=\ell_n(f_g)\). The NS and original Ihara embeddings
are related by simultaneous generator inversion, as specified by the
normalization underlying that section
\cite[Section 2, immediately after (2.1), author p.~7]{NS2000}.
We calculate this transport below; it does not change the canonical
definition to \(-\ell_n\).

Anderson's arithmetic multiplication theorem, in the beta formulation
of \cite[Section 2.3 and Remark 2.4, p.~101]{C5AFurusho2003}, makes
the arithmetic multiplication ratio a monomial. It remains a monomial
after the explicit embedding transport. This use has arithmetic scope.
Its exponent in the current completed variables is determined directly.

Put
\[
 q_\sigma(X)=D_yf_\sigma(X,1)=(X-1)R_\sigma(X,1),
 \qquad D_X=X\partial_X,
\]
and define \(D\log A=A^{-1}DA\), requiring no analytic logarithm.
Differentiate the beta cocycle
\[
 B(X,Y)B(XY,Z)=B(Y,Z)B(X,YZ)
\]
in \(Z\) at one. Since \(B(X,1)=1\), this gives
\[
 D_Y\log B(X,Y)=q_\sigma(XY)-q_\sigma(Y).
\]
Symmetry supplies the analogous \(D_X\) formula, whence
\[
 D_X\log B(X,X^k)
 =(k+1)q_\sigma(X^{k+1})-q_\sigma(X)-kq_\sigma(X^k).
\]
Summing the numerator derivatives and subtracting the denominator
ones in \eqref{eq:c6obs-En} yields
\begin{equation}\label{eq:c6obs-multiplication-derivative}
 D_X\log\mathcal E_{n,\sigma}(X)
       =nq_\sigma(X^n)-\sum_{\zeta^n=1}q_\sigma(\zeta X).
\end{equation}

Reduce \(q_\sigma\) modulo \(X^n-1\) and write
\[
 q_\sigma(X)=\sum_{j=0}^{n-1}c_jX^j
                     \quad\text{in }\mathbb Z_p[C_n].
\]
The specialized Fox derivative in \(y\) of \(x^n\) is zero,
and that of \(Y_j=x^jyx^{-j}\) is \(X^j\). Hence the coefficients
are exactly the cyclic-cover coefficients of the canonical word.
Equivalently, \([x,y]\) has class \([Y_1]-[Y_0]\), consistent with
\(q_{[x,y]}=X-1\), and conjugation by \(x\) shifts the indices.
In particular the direct canonical coefficient is
\begin{equation}\label{eq:c6obs-direct-zero-coefficient}
                 c_0=c_0^{\mathrm{NS}}
                    =\ell_n(f_\sigma)=\rho_{n,p}(\sigma).
\end{equation}
Finite Fourier summation in a characteristic-zero splitting field
and axis normalization give
\[
 \sum_{\zeta^n=1}q_\sigma(\zeta)=nc_0,
                         \qquad q_\sigma(1)=0.
\]
Thus \eqref{eq:c6obs-multiplication-derivative} at one is
\(-n\rho_{n,p}(\sigma)\). This remains valid when \(p\mid n\),
since no division by \(n\) occurs. The logarithmic derivative of
\(X^a\) is \(a_p\). Varying \(p\) determines the full exponent
\(a=-n\rho_n(\sigma)\), and \(\mathcal E_{n,\sigma}(1)=1\)
removes an independent constant factor. We have therefore proved the
direct canonical formula
\begin{equation}\label{eq:c6obs-arithmetic-exponent-direct}
              \mathcal E_{n,\sigma}^{\mathrm{NS}}(X)
               =\mathcal E_{n,\sigma}(X)=X^{-n\rho_n(\sigma)}.
\end{equation}

To compare with the original Ihara notation, put \(C=(-1,1)\) and
let \(J\) invert both free generators. The group law gives
\[
 C(\lambda,f)C^{-1}=(\lambda,Jf),\qquad
 j_{\mathrm{NS}}=Cj_{\mathrm{Ih}}C^{-1},\qquad
 f_\sigma^{\mathrm{NS}}=Jf_\sigma^{\mathrm{Ih}}.
\]
For any word the Fox chain rule gives
\[
 D_y(Jf)(X,Y)=-Y^{-1}D_yf(X^{-1},Y^{-1}).
\]
Applying it to \(f_\sigma^{\mathrm{Ih}}\) yields
\begin{align}
 R_\sigma^{\mathrm{NS}}(X,Y)
   &=(XY)^{-1}R_\sigma^{\mathrm{Ih}}(X^{-1},Y^{-1}),
                       \label{eq:c6obs-inverted-Alexander}\\
 q_\sigma^{\mathrm{NS}}(X)
   &=-q_\sigma^{\mathrm{Ih}}(X^{-1}),
                       \label{eq:c6obs-inverted-q}\\
 B_\sigma^{\mathrm{NS}}(X,Y)
   &=B_\sigma^{\mathrm{Ih}}(X^{-1},Y^{-1}).
                       \label{eq:c6obs-inverted-beta}
\end{align}
The unitary identity further identifies the last expression with
\((B_\sigma^{\mathrm{Ih}}(X,Y))^{-1}\) at multiplier one; this is a
consequence of the substitution, not an additional inversion inserted
into the definition of the canonical beta function.

On the Schreier abelianization \(J\) sends \([Y_j]\) to
\(-[Y_{-j}]\), as well as \([x^n]\) to \(-[x^n]\).
Therefore \(c_0^{\mathrm{NS}}=-c_0^{\mathrm{Ih}}\).
Furusho's original Ihara convention is
\cite[Section 2.2 and footnote, p.~100]{C5AFurusho2003}
\[
 c_0^{\mathrm{Ih}}=\Psi_n^{(0)}=-\rho_n(\sigma),
 \qquad c_0^{\mathrm{NS}}=-\Psi_n^{(0)}=\rho_n(\sigma).
\]
Merely replacing the index \(j\) by \(-j\) would not negate the
zero coefficient; the negation comes from inversion of \(y\) as well.
Reindexing the roots of unity by inversion in the multiplication ratio
now gives the exact transport
\[
 \mathcal E_{n,\sigma}^{\mathrm{NS}}(X)
                 =\mathcal E_{n,\sigma}^{\mathrm{Ih}}(X^{-1}).
\]
It follows that the original Ihara exponent is \(+n\rho_n(\sigma)\),
proving \eqref{eq:c6obs-arithmetic-exponent-Ihara}. For \(n=2\)
this agrees with Furusho's original completed-variable formula
\(B\{X,X\}=X^{-2\Psi_2^{(0)}}B\{-1,X\}\), printed on p.~102.
Its transport to the NS embedding gives the negative canonical
exponent. No discrepancy in Furusho is asserted.
\end{proof}

'''
s=s[:start]+correct+s[end:]
# Restore the first construction to the canonical NS data.
pstart=s.index(r'\subsection{First formal construction:')
pend=s.index(r'\subsection{Second formal construction:',pstart)
piece=s[pstart:pend]
piece=piece.replace(r'''We use the explicitly inverted beta function of
Lemma~\ref{lem:c6obs-arithmetic-exponent}. Inversion preserves
all the stated beta identities and cube membership in a norm-one
torus. Its role is solely to fix the sign of the monomial below.''',r'''We use the canonical NS beta function and its negative multiplication
exponent from Lemma~\ref{lem:c6obs-arithmetic-exponent}. This is the
same marking as the earlier integral frame comparisons.''')
piece=piece.replace(r'^{\mathrm{inv}}','')
piece=piece.replace(r'''Let \(R_\sigma\) be its inverted Alexander coefficient,
as calculated in \eqref{eq:c6obs-inverted-Alexander}.''',r'''Let \(R_\sigma\) be its canonical NS Alexander coefficient.''')
piece=piece.replace(r'''In the direct positive-coordinate functional the inverted word has
coordinate \(-\rho_n(\sigma)\); in the transported functional
its sign is positive. In either convention the patched coordinates
vanish. Explicitly, in the direct convention,''',r'''The canonical NS coordinate functional is \(\rho_n=\ell_n\).
Its linearity gives the patched coordinates''')
piece=piece.replace(r'\rho_n^*=-e_\ell\rho_n(\sigma)',r'\rho_n^*=e_\ell\rho_n(\sigma)')
piece=piece.replace(r'(f_\sigma)^{e_\ell}',r'f_\sigma^{e_\ell}').replace(r'(B_\sigma)^{-1}',r'B_\sigma^{-1}')
s=s[:pstart]+piece+s[pend:]
s=s.replace('This construction uses the direct beta convention.','This construction uses the same canonical NS beta convention.')
s=s.replace(r'(f_\sigma^{\mathrm{inv}})^{e_\ell}',r'f_\sigma^{e_\ell}')
s=s.replace(r'''In particular all historical \(\Psi_n^{(0)}\) and all
positive \(\rho_n=-\Psi_n^{(0)}\) are zero integrally.''',r'''In particular the canonical positive coordinates
\(\rho_n=\ell_n\) are zero integrally; the transported Ihara coordinates
are zero as well. This vanishing does not depend on either sign convention.''')
s=s.replace(r'''The direct and simultaneously inverted completed-variable conventions
are distinguished in Lemma~\ref{lem:c6obs-arithmetic-exponent} below.''',r'''The canonical NS and original Ihara completed-variable conventions
are distinguished in Lemma~\ref{lem:c6obs-arithmetic-exponent} below.''')
s=s.replace(r'''The comparison and the explicit marking reconciliation below receive
no additional pre-exposure derivation credit.''',r'''The comparison and the explicit marking reconciliation below receive
no additional pre-exposure derivation credit. That reconciliation also
uses the received proof's explicit NS--Ihara embedding transport and the
canonical definition \(\rho_n=\ell_n(f_g)\) in
Section~\ref{sec:aq-general-kummer}. The unqualified convention throughout
this section is NS, not the original Ihara convention.''')
p.write_text(s)
print('lines',len(s.splitlines()),'bytes',len(s.encode()))
