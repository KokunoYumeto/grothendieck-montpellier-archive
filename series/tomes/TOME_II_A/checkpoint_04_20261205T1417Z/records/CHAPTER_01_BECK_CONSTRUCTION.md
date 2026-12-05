# Full writer-side diagonal construction of the Beck differential module

Author: /root/architecture, GPT-6 Astra Pro; numerical effort not exposed. This is a source-exposed construction, not a statement-only re-proof. It was preserved before shortening the known theorem in the printed chapter. The separately preserved statement-only worker gives a different construction in PD_STATEMENT_ONLY_REPROOF.md.

```tex
The theorem is
\citep[Theorem 5.4, Lemma 6.1 and Corollary 6.2,
pp.~7--9]{TomeAPDKmail2025}. We give a construction that checks
the divided-power identity on the ordinary universal derivation.

\proofidea
Put PD structures on the two augmentation ideals in
\(A_+\otimes_R A_+\) and glue them on their intersection.
The kernel of multiplication is a PD ideal. Modulo its square,
the difference of the two embeddings is the ordinary universal
derivation; expansion of its divided powers gives the full
section identity.

\begin{proof}
First, scalar extension of a nonunital PD algebra is available
over every \(R\)-algebra \(S\). To see this without a flatness
assumption, choose a free PD presentation \(F\twoheadrightarrow A\)
with PD kernel \(K\). Base change of the free algebra is free by
Proposition~\ref{prop:pd-free}. The image of \(S\otimes_RK\) is
PD-stable: on a simple generator its \(n\)-th operation is
\(s^n\otimes\gamma_n(k)\), and sums follow by the addition identity.
Right exactness identifies the quotient with \(S\otimes_RA\).

Now put \(C=A_+\otimes_R A_+\). The ideals
\[
L=A\otimes_R A_+,\qquad L'=A_+\otimes_R A
\]
have the two extended PD structures. Since \(A_+=R\oplus A\),
their intersection is \(A\otimes_R A\), without a flatness
assumption. For a pure tensor there, the two operations agree:
\[
\gamma_n(a)\otimes b^n
=n!\gamma_n(a)\otimes\gamma_n(b)
=a^n\otimes\gamma_n(b).
\]
Their agreement on sums follows from the addition identity.
Proposition~\ref{prop:pd-quotients} glues them to a PD structure
on \(L+L'\).

Multiplication \(\mu:C\to A_+\) is a PD map on this augmentation
ideal. Its kernel \(K_\Delta\) is contained in \(L+L'\) and is
PD-stable. The ordinary square \(K_\Delta^2\) is also PD-stable:
for \(x,y\in K_\Delta\),
\(\gamma_n(xy)=x^n\gamma_n(y)\in K_\Delta^2\), and the sum identity
handles arbitrary sums of products.
Thus \(K_\Delta/K_\Delta^2\) is a zero-product PD algebra.
The usual diagonal construction identifies it with
\(\Omega_{A_+/R}\), taking
\[
\dd a=1\otimes a-a\otimes1\pmod{K_\Delta^2}.
\]
The left and right \(A_+\)-actions coincide on this quotient.
The scalar axiom and \(a^p=p!\gamma_p(a)\) show that its prime
operations kill \(a\omega\) for \(a\in A\), so it is a
\(U(A)\)-module.

Expand
\(\gamma_n(1\otimes a)=\gamma_n(a\otimes1+\dd a)\)
and reduce modulo \(K_\Delta^2\).
The resulting identity is exactly
\[
\dd\gamma_n(a)
=\sum_{j=1}^n\gamma_{n-j}(a)\phi_j(\dd a).
\]
In particular the ordinary universal derivation is PD.

If \(s:A\to M\) is a PD derivation, the two sections
\(a\mapsto(a,0)\), \(a\mapsto(a,s(a))\) induce a PD map from \(C\)
to \((A\ltimes M)_+\). Its restriction sends \(K_\Delta\) to \(M\)
and kills \(K_\Delta^2\). The induced ordinary differential map
therefore commutes with the prime operations, and is
\(U(A)\)-linear. Conversely a \(U(A)\)-linear map carries the
identity for \(\dd\) to the identity for its composite.
This proves the representing property.

The operations are uniquely determined. Inverting the series
\(\sum_{i\geq0}\gamma_i(a)T^i\), whose inverse is obtained by
replacing \(a\) by \(-a\), gives
\begin{equation}
\phi_n(\dd a)
=\sum_{i=0}^{n-1}(-1)^i\gamma_i(a)\dd\gamma_{n-i}(a).
\label{eq:pd-inverse-differential}
\end{equation}
This determines every \(\phi_p\) on the generators \(\dd a\);
the scalar rule determines it everywhere.

Finally a PD section over \(\Gamma_R^+(V)\) is specified by the
arbitrary \(R\)-linear \(M\)-component of its values on \(V\).
Such maps are represented by \(U(A)\otimes_RV\). The representing
property just proved yields the asserted isomorphism.
\end{proof}

```
