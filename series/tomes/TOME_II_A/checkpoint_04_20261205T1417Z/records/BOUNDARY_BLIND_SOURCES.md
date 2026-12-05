# TOME_II_A: statement-only reconstruction of the boundary trace pairing

Worker: TOME_II_A / sources, GPT-6 Astra (OpenAI), ChatGPT Pro mode; inherited effort setting, value not exposed. Date: 5 December 2026.

## Exposure record

The architecture worker supplied only the statement below. Before writing this reconstruction we did not open `c_cartier_trace_pairing.tex`, its audits, `NEW_FINDINGS_C_CARTIER_TRACE.md`, or any of the root worker's Cartier files. This is a separate-worker reconstruction by the same model, not an independent model check or a human check. It uses no proof from the attached mathematical material.

## Statement received

Let p be prime, let Lambda be any commutative F_p-algebra, and put

\[
B=\Lambda[x_1,\ldots,x_n]/(x_1^p-a_1,\ldots,x_n^p-a_n),\qquad n\geq1.
\]

Take the relative Kahler de Rham complex and its boundary modules
\(B_{\rm ex}^i=\operatorname{im}(d:\Omega^{i-1}_{B/\Lambda}\to\Omega^i_{B/\Lambda})\).
Let \(L=\Lambda\ell\). The functional \(C:\Omega^n\to L\) extracts the coefficient of
\(x_1^{p-1}\cdots x_n^{p-1}dx_1\wedge\cdots\wedge dx_n\).
The proposed pairing is

\[
b_i(d\alpha,d\beta)=C(\alpha\wedge d\beta),\qquad
B_{\rm ex}^i\times B_{\rm ex}^{n+1-i}\longrightarrow L.
\]

Claim: it is well-defined and perfect, its swap sign is
\((-1)^{i(n+1-i)}\), and
\(\operatorname{rank}_\Lambda B_{\rm ex}^i=(p^n-1)\binom{n-1}{i-1}\).

## Verdict

The statement holds as written, including over nonreduced and non-Noetherian Lambda. No invertibility of any a_i is needed. The important ring-theoretic point is that the boundary modules are split finite free summands. One must not infer perfection merely from injectivity and equal ranks over an arbitrary coefficient ring.

## Reconstruction

### 1. Bases and the relative differential

The defining polynomials are monic in separate variables. Successive division gives the Lambda-basis \(x^r\), where \(0\leq r_j<p\). The conormal relations impose no relation on the differentials: \(d(x_j^p-a_j)=0\) relative to Lambda in characteristic p. Thus \(\Omega^q\) is the free B-module with basis \(dx_I\), for increasing q-element subsets I of \(\{1,\ldots,n\}\).

In this basis the differential is

\[
d(x^r dx_I)=\sum_{j\notin I}r_jx^{r-e_j}dx_j\wedge dx_I.
\]

Terms with r_j=0 vanish. In particular every differential matrix has entries in F_p and is independent of the constants a_j. The underlying complex is the scalar extension to Lambda of the corresponding complex over F_p with all a_j=0. This statement concerns the complex and its specified bases; it does not identify their algebra multiplications.

### 2. Split boundaries and their ranks

The one-variable complex has the following direct decomposition. Its cohomology representatives are 1 in degree zero and \(x^{p-1}dx\) in degree one, both with zero differential. For each \(1\leq r<p\), it has the two-term summand

\[
\Lambda x^r\ \xrightarrow{\ d\ }\ \Lambda r x^{r-1}dx,
\]

whose displayed map is an isomorphism. The factors r are units because they lie in \(\mathbb F_p^\times\). The n-variable complex is the tensor product of these one-variable complexes. The tensor product of all zero-differential summands contributes a free cohomology module of rank \(\binom nq\) in degree q. Every other summand is contractible.

Freeness of the boundaries can be seen without a projective-versus-free inference. Over F_p, choose complements to the kernels and boundaries in every degree. Tensor these finite-dimensional vector-space decompositions with Lambda. Since Lambda is an F_p-vector space, this scalar extension is exact and preserves the decompositions. The differential matrices above show that the resulting complex is exactly the required relative de Rham complex. Therefore every boundary and every cycle module is a split finite free Lambda-submodule of the appropriate differential module. The rank statements are valid after every scalar extension, including to a ring with nilpotents.

Let \(b_q\) denote the boundary rank, with \(b_0=b_{n+1}=0\). The split decompositions give

\[
p^n\binom nq=b_q+\binom nq+b_{q+1}.
\]

At q=0 this gives \(b_1=p^n-1\). Induction using
\(\binom nq-\binom{n-1}{q-1}=\binom{n-1}q\)
gives

\[
b_i=(p^n-1)\binom{n-1}{i-1}\quad(1\leq i\leq n).
\]

### 3. The trace-wedge pairing is perfect on differential modules

Let tau be the coefficient of \(x_1^{p-1}\cdots x_n^{p-1}\) in B. For two basis monomials \(x^r,x^s\), the value \(\tau(x^rx^s)\) is one exactly when \(r_j+s_j=p-1\) for every j, and is zero otherwise. Indeed an exponent at least p reduces to \(r_j+s_j-p\leq p-2\), so reductions involving a_j cannot contribute to the top coefficient. Thus the monomial pairing has the complement permutation matrix, which is invertible over every Lambda.

Wedge with the complementary differential index adds only the usual sign. Consequently

\[
\Omega^q\times\Omega^{n-q}\longrightarrow L,
\qquad (\omega,\eta)\longmapsto C(\omega\wedge\eta)
\]

is perfect for every q. No field or reducedness hypothesis entered this argument.

### 4. Stokes identity and independence of primitive

We have \(C\circ d=0\) on \(\Omega^{n-1}\). Each term of an exact top form comes from differentiating in one variable; that variable then has exponent at most p-2, so the top coefficient is zero.

If \(z\in\Omega^{i-1}\) is closed and \(\beta\in\Omega^{n-i}\), then

\[
0=C(d(z\wedge\beta))=(-1)^{i-1}C(z\wedge d\beta).
\]

Replacing alpha by another primitive of d alpha therefore does not change b_i. The second argument is already d beta, so changing its primitive beta has no effect. Bilinearity follows from the construction. This proves well-definedness.

### 5. Perfection over the coefficient ring

Consider

\[
\Phi:\Omega^{i-1}\longrightarrow
\operatorname{Hom}_\Lambda(B_{\rm ex}^{n+1-i},L),\qquad
\Phi(\alpha)(d\beta)=C(\alpha\wedge d\beta).
\]

The preceding step puts the cycle module \(Z^{i-1}\) in its kernel. Conversely, if \(\Phi(\alpha)=0\), the Stokes identity gives

\[
C(d\alpha\wedge\beta)=(-1)^i C(\alpha\wedge d\beta)=0
\]

for every \(\beta\in\Omega^{n-i}\). Perfection of the trace-wedge pairing on differential modules then implies \(d\alpha=0\). Hence \(\ker\Phi=Z^{i-1}\).

For surjectivity, take any Lambda-linear functional on \(B_{\rm ex}^{n+1-i}\). That boundary module is a direct summand of \(\Omega^{n+1-i}\), so the functional extends to all of \(\Omega^{n+1-i}\). By Step 3 its extension has the form \(\eta\mapsto C(\alpha\wedge\eta)\) for some \(\alpha\in\Omega^{i-1}\). Thus Phi is surjective. It follows that

\[
B_{\rm ex}^{i}\simeq\Omega^{i-1}/Z^{i-1}
\xrightarrow{\ \sim\ }
\operatorname{Hom}_\Lambda(B_{\rm ex}^{n+1-i},L),
\]

and the displayed isomorphism is precisely b_i. This proves perfection without a rank argument or a field hypothesis.

### 6. Swap sign

Put \(j=n+1-i\). Here \(\deg\alpha=i-1\) and \(\deg\beta=j-1\). Stokes and graded commutativity give

\[
\begin{aligned}
C(\alpha\wedge d\beta)
&=(-1)^i C(d\alpha\wedge\beta)\\
&=(-1)^{i+i(j-1)}C(\beta\wedge d\alpha)\\
&=(-1)^{ij}C(\beta\wedge d\alpha).
\end{aligned}
\]

Thus \(b_i(u,v)=(-1)^{i(n+1-i)}b_{n+1-i}(v,u)\), with the claimed sign.

## Decisive points and controls

The proof depends on two facts that are easy to weaken incorrectly: the top-coefficient functional is a perfect Frobenius trace, and the differential matrices split over the prime field. A nondegenerate pairing over a field alone would not establish perfection over an arbitrary Lambda.

For a concrete nonreduced test, take p=2, n=1, Lambda=F_2[epsilon]/(epsilon^2), and \(B=\Lambda[x]/(x^2-\epsilon)\). The boundary module is \(\Lambda dx\); the primitive x gives \(b_1(dx,dx)=C(xdx)=\ell\). Its matrix is (1), so the nonreduced coefficient ring causes no failure. The same computation works with any a_1 in Lambda. This also shows that the sign rule must not be rephrased as an alternating-form assertion in characteristic two.

As a control that must fail, replace C in this example by the constant-coefficient functional on top forms. Then \(b_1(dx,dx)=0\), so the resulting pairing is not perfect. The coefficient at the top monomial is essential.

No source-proof comparison has yet been performed in this record. The architecture worker can now compare this pre-exposure reconstruction with the existing draft.
