# Chapter 2 inline findings: isolated statements

This packet isolates the four existing finding rows from the supplied unit2 file. It contains statements, hypotheses and scope limits, but no source proofs. The inventory curator read the source bodies to perform this isolation and is therefore source-exposed. No new blind proof, external-source opening, program execution or mathematical acceptance is claimed here.

All four have retained historical checks, including later independent reader-A checks on 4 December 2026. The earlier header's “independent audit pending” is therefore not their latest complete historical record. The exact existing inventory IDs, source line ranges, byte identity and historical event IDs are in `INVENTORY_CHAPTER02_INLINE_MAP.tsv` and `INVENTORY_CHAPTER02_INLINE_IDENTITIES.json`. Their current Chapter 2 acceptance and placement remain pending.

## U2-NF1. Ordinary Hodge-completed derived de Rham versus the t-scaled complex

Let

\[
k=\mathbb Q,\qquad A=\mathbb Q[[t]],\qquad R=\mathbb Q[x],
\]

where the map \(A\to R\) sends \(t\) to zero. Write

\[
B=\mathbb Q[x][[t]].
\]

Thus \(B\) consists of formal power series in \(t\) whose individual coefficients are polynomials in \(x\); it must not be silently replaced by \(\mathbb Q[[t]][x]\).

The underlying, unfiltered Hodge-completed derived de Rham complex of \(R/A\) is quasi-isomorphic to the two-term complex, in degrees zero and one,

\[
C=[B\xrightarrow{\partial/\partial x} B\,dx].
\]

Its cohomology is

\[
H^0(C)=\mathbb Q[[t]],\qquad H^1(C)=0,
\qquad H^i(C)=0\quad(i\notin\{0,1\}).
\]

The two-term \(t\)-scaled de Rham complex

\[
C_t=[B\xrightarrow{t\partial/\partial x} B\,dx]
\]

instead has

\[
H^0(C_t)=\mathbb Q[[t]],\qquad
H^1(C_t)=\mathbb Q[x]\,dx\ne0.
\]

Consequently these two complexes are not quasi-isomorphic even as unfiltered \(A\)-complexes.

**Exact source claim targeted.** The inherited diagnostic identifies Antieau, *Filtrations and cohomology II: the Gauss–Manin connection*, arXiv:2511.14731v1, Theorem 10.3 and its proof, printed pages 25–26: the identification of the ordinary Hodge-completed derived de Rham complex with the stated \(t\)-de Rham model. Its reported source context has \(A=k[[t]]\) and \(R\) smooth over \(k=A/t\). This example does not refute the earlier Gauss–Manin construction in Theorem 4.12 or independently settle the prismatic-site comparison in Theorem 10.2. No replacement involving a Rees construction or décalage is asserted.

The inherited comparison input is Bhatt, *Completions and derived de Rham cohomology*, Theorem 4.10, for finite-type maps of Noetherian \(\mathbb Q\)-algebras. Its exact source version and current reliance must be checked separately before citation in the new chapter.

## U2-NF2. Unbounded derived relative differential operators over a singular base

Let \(K\) be any field, and set

\[
k=R=K[\epsilon]/(\epsilon^2),\qquad M=K=R/(\epsilon),
\]

with the identity map \(k\to R\). This is a flat, essentially smooth, essentially finite-type map of Noetherian rings. The module \(M\) is finite and has support all of \(\operatorname{Spec}R\).

For this relative identity map, the derived differential-operator complex satisfies

\[
\mathsf R D_{R\mid k}(M,M)\simeq
\mathsf R\operatorname{Hom}_R(M,M),\qquad
\operatorname{Ext}^n_R(M,M)\cong K\quad(n\ge0).
\]

Its cohomology is therefore unbounded above. The module \(M\) is not perfect over the allowed smooth ambient ring \(S=R\).

**Exact source claim targeted.** The supplied arXiv:2610.23778v2 source of Jeffries, Mallory, Miller, Pollitz and Quinlan-Gallego, *Dg models for derived differential operators*, introduction Theorem A, “Normalization” bullet, asserts boundedness for an \(R\)-module under the standing hypotheses that \(R\) is essentially of finite type over a commutative Noetherian base \(k\). The exact supplied TeX statement is at `library/arXiv_2610.23778/DDO_arxiv.tex:85–93`.

The example addresses that boundedness assertion. It does not refute the body theorem at its perfect-object scope, and it does not by itself refute every possible abstract Morita equivalence in the introduction. No claim for arbitrary modules over a field is substituted for the stated singular-base example.

## U2-NF3. Full and truncated Kähler de Rham complexes of the rational cusp

Let

\[
A=\mathbb Q[u,v]/(v^2-u^3),
\]

and let \(\Omega^\bullet_{A/\mathbb Q}\) be the **full exterior algebra** of Kähler differentials with its usual de Rham differential. Then

\[
H^0(\Omega^\bullet_{A/\mathbb Q})=\mathbb Q,
\qquad H^i(\Omega^\bullet_{A/\mathbb Q})=0\quad(i>0).
\]

The two-form module is

\[
\Omega^2_{A/\mathbb Q}
\cong \bigl(A/(u^2,v)\bigr)\,du\wedge dv,
\]

with \(\mathbb Q\)-basis \(du\wedge dv,\ u\,du\wedge dv\); all forms of degree at least three vanish.

For

\[
\tau=3v\,du-2u\,dv,
\]

its pullback under \(A\to\mathbb Q[s]\), \(u\mapsto s^2, v\mapsto s^3\), is zero. The explicit differential identities are

\[
d\tau=-5\,du\wedge dv,\qquad
d(u\tau)=-7u\,du\wedge dv.
\]

For the different, two-term truncation \([A\xrightarrow d\Omega^1_{A/\mathbb Q}]\), the degree-one cohomology is

\[
\Omega^1_{A/\mathbb Q}/dA\cong\Omega^2_{A/\mathbb Q},
\]

a two-dimensional \(\mathbb Q\)-vector space. Thus this cusp does not supply extra positive-degree cohomology for the **full** Kähler complex, although the specified truncation has a different answer.

**Historical convention.** The inherited finding concerns cote 7, scan 036, whose supplied transcription uses the full exterior algebra. It is an editorial mathematical correction with no priority claim. The exact convention and any differently posed manuscript comparison must remain separate from this example.

## U2-NF4. The Legendre connection and characteristic-three p-curvature

Over \(\mathbb Q(\lambda)\), let \(E\) be the smooth projective elliptic curve with affine equation

\[
y^2=x(x-1)(x-\lambda),\qquad \omega=dx/y,
\]

where \(\lambda\ne0,1\). Write \(\partial_\lambda\) for differentiation with respect to the parameter. The following identity of relative rational differentials holds:

\[
\left[\lambda(1-\lambda)\partial_\lambda^2+
(1-2\lambda)\partial_\lambda-\frac14\right]\omega
=d_x\left(\frac{x(x-1)}{2(x-\lambda)y}\right).
\]

In the cohomology basis \((\omega,\partial_\lambda\omega)\), with columns specifying the derivatives of the basis vectors, the Gauss–Manin connection matrix is

\[
A=\begin{pmatrix}
0&\dfrac{1}{4\lambda(1-\lambda)}\\
1&-\dfrac{1-2\lambda}{\lambda(1-\lambda)}
\end{pmatrix}.
\]

For the corresponding smooth Legendre family in characteristic three over \(\mathbb F_3[\lambda,1/(\lambda(\lambda-1))]\), its generic-field p-curvature at \(\partial_\lambda\) is

\[
\psi(\partial_\lambda)
=\frac{1}{\lambda^2(\lambda-1)^2}
\begin{pmatrix}
\lambda+1&1\\
-(\lambda+1)^2&-(\lambda+1)
\end{pmatrix}.
\]

Here \(\partial_\lambda^3=0\) as a derivation on \(\mathbb F_3(\lambda)\). The displayed matrix is nonzero and its square is zero. This supplies a smooth proper elliptic Gauss–Manin connection with nonzero nilpotent p-curvature, so it cannot underlie an ordinary stratification. The claim is a classical worked calculation; no priority claim or new execution of the inherited symbolic program is made.

## Current exposure and status boundary

The source-exposed curator isolated these claims from exact finding blocks and checked their source locations and historical event identities. The packet supplies no free resolution, Euler contraction, integration argument, or iterated-connection computation. Those source proofs were not sent to root or a blind reproof worker. The formulas and cohomology values above are the mathematical targets to be derived or matched to verified classical sources.

The statements have historical writer and independent-auditor evidence. Their new chapter treatment, current source verification, any fresh independent derivation, exact printed placement and acceptance are separate tasks.
