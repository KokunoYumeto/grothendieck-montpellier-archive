# Chapter 2 site findings: fresh statement-only reconstruction

## 0. Status, identity, exposure, and evidence boundary

**Status:** the four mathematical targets U2-NF1 through U2-NF4 have been independently reconstructed from the isolated statement packet. No mathematical counterexample to that packet was found. This is a reconstruction record, not a source-verification or chapter-acceptance record.

**Worker:** /root/site_findings_reproof. The parent designated the inherited model as GPT-6 Astra (OpenAI), with Pro mode as the task designation. No independently measured runtime model identifier or reasoning-effort setting is exposed to this worker.

**Only mathematical task file opened before this reconstruction was frozen:**

- deliverables/records/INVENTORY_CHAPTER02_INLINE_STATEMENTS.md
- SHA-256: b2e3816a121944e1b8b71b3996e9be18118b9a2bc8a6ecc8d61d4c5176c47aa1

The worker also received the parent's task assignment and normal execution instructions. The packet contains the formulas, proposed cohomology groups, source-target metadata, and historical-status summaries, but no proofs. These proposed results were treated as targets requiring reconstruction.

**Excluded exposure:** no original source proofs, current chapter drafts, root derivations, older audit reports, inherited mathematical programs, source-map files, source identity files, bibliography, book files, or master inventory were opened. No external browsing or external source retrieval occurred during reconstruction. Installed Python and SymPy were used as computational infrastructure; their mathematical programs were not inherited from the project.

**Fresh code and output:**

- deliverables/code/check_site_findings_worker.py
- Program SHA-256: 9837ffa2ede826fcdec4ee3d64e380aff2d6cf89c0beefca167c0f3dd91b32af
- deliverables/checks/site_findings_statement_only_reproof.json
- Output SHA-256: fed89fb2aa525965c527cd270ecfafa3837fdb4d1abff77e83a9ed0549dfda50
- Python 3.12.16; SymPy 1.14.0.
- Successful execution returned exit status zero and aggregate status PASS.

The derivations below, rather than finite computation, establish the statements with infinite scope. The computations check exact identities and a finite set of algebraic consequences, with deliberate controls described in Section 5.

Every assertion about what a named source does or does not say remains **unverified source-target metadata inherited from the packet**. In particular, no version-specific criticism of Antieau, the derived differential operators paper, or a manuscript scan is accepted merely because its mathematical test case is correct.

## 1. U2-NF1: completed derived de Rham and the scaled differential

### 1.1 The construction-level input and its exact scope

Let

\[
A=\mathbb Q[[t]],\qquad R=A[x]/(t)=\mathbb Q[x].
\]

I use the following standard characteristic-zero computation rule: a semi-free nonpositive commutative differential graded algebra resolving an algebra over a \(\mathbb Q\)-algebra computes its derived de Rham complex; Hodge completion is obtained by completing the de Rham algebra in form degree. This is the rational dg-model description of derived de Rham, coming from the rational simplicial/dg comparison and the derived de Rham construction.

That general modeling rule is a classical input, not a theorem proved in this record. The argument below proves the needed example once that rule is admitted. It does **not** prove, or silently invoke a proof of, Bhatt's general comparison theorem for finite-type maps of Noetherian \(\mathbb Q\)-algebras. A later source phase must identify an appropriate reference for whichever computation rule the chapter elects to cite.

### 1.2 An explicit semi-free resolution

Put \(P=A[x]\), and use

\[
Q=P[e],\qquad |e|=-1,\qquad e^2=0,\qquad \delta(e)=t,\quad \delta(x)=0.
\]

Since \(t\) is a nonzerodivisor on \(P\), the underlying complex

\[
P e\xrightarrow{t}P
\]

has cohomology \(R\) in degree zero and no other cohomology. Thus \(Q\to R\) is the required semi-free dg resolution.

Write \(\xi=d_{\mathrm{dR}}e\), of total degree zero, and retain \(dx\), of total degree one. The variable \(e\) has Hodge weight zero; \(\xi\) and \(dx\) have Hodge weight one. Over \(\mathbb Q\), the form variable attached to the odd generator is a symmetric, total-even variable. Choosing compatible totalization signs, the completed total de Rham algebra has coefficient ring

\[
C=P[[\xi]]
\]

and generators \(e,dx\), with total differential determined by

\[
D(e)=t+\xi,\qquad D(x)=dx,\qquad D(\xi)=D(dx)=0.
\]

Equivalently, it is the two-term Koszul complex for \(t+\xi\) on \(C\), together with the \(x\)-de Rham differential. Its total degrees are only \(-1,0,1\). There is no convergence claim about an unbounded totalization hidden here: the infinite Hodge completion is already contained in \(C\), and the remaining filtration by the presence of \(dx\) has only two steps.

### 1.3 Computing the completed coefficient quotient

Let

\[
B=\mathbb Q[x][[t]].
\]

Define

\[
\Phi:P[[\xi]]\longrightarrow B,\qquad
\sum_{j\geq0}c_j(t,x)\xi^j
\longmapsto
\sum_{j\geq0}c_j(t,x)(-t)^j.
\]

This is well-defined: for a fixed coefficient of \(t^N\), only \(j\leq N\) contributes, and the resulting coefficient is a polynomial in \(x\).

It is surjective. A series \(\sum_{j\geq0}p_j(x)t^j\) is the image of
\(\sum_{j\geq0}(-1)^j p_j(x)\xi^j\).

The kernel is exactly \((t+\xi)\). Here is an explicit division argument, including the completion point. Suppose \(\Phi(c)=0\), and put

\[
s_n=\sum_{j=0}^n c_j(-t)^j\in P.
\]

Then \(s_n\in t^{n+1}B\cap P=t^{n+1}P\). The intersection equality holds coefficient by coefficient in the finitely many powers of \(x\) occurring in an element of \(P\). Consequently

\[
b_n=\frac{(-1)^n s_n}{t^{n+1}}\in P.
\]

The identities

\[
t b_0=c_0,\qquad t b_n+b_{n-1}=c_n\quad(n\geq1)
\]

show that \(c=(t+\xi)\sum_{n\geq0}b_n\xi^n\).

Multiplication by \(t+\xi\) on \(C\) is injective. If
\((t+\xi)\sum b_n\xi^n=0\), the constant coefficient gives \(t b_0=0\), hence \(b_0=0\); coefficient induction gives every \(b_n=0\). Therefore

\[
H^*(K_C(t+\xi))=C/(t+\xi)=B
\]

in degree zero only.

Filtering the completed total de Rham complex by \(dx\)-degree and taking this Koszul cohomology now gives the underlying quasi-isomorphism

\[
\widehat{\mathrm{dR}}_{R/A}
\simeq
\left[B\xrightarrow{\partial_x}B\,dx\right].
\]

The augmentation sends \(e\) to zero and \(\xi\) to \(-t\). No filtered identification with a scaled differential has been asserted.

The distinction \(B\ne A[x]\) is substantive. For example,
\(\sum_{n\geq0}x^nt^n\) lies in \(B\) and has unbounded degree in \(x\), so it is not an element of \(A[x]\).

### 1.4 Cohomology and the actual obstruction

For any

\[
f=\sum_{n\geq0}p_n(x)t^n\in B
\]

choose the unique polynomial antiderivative \(q_n(x)\in\mathbb Q[x]\) with \(q_n(0)=0\). Then
\(\sum q_n(x)t^n\in B\) and
\(\partial_x\sum q_nt^n=f\). Thus \(\partial_x:B\to B\) is surjective. Its kernel is precisely the series with constant polynomial coefficients:

\[
\ker(\partial_x)=\mathbb Q[[t]]=A.
\]

It follows that the ordinary completed complex has \(H^0=A\) and \(H^1=0\).

For the scaled differential, \(t\) is a nonzerodivisor on \(B\), so

\[
\ker(t\partial_x)=\ker(\partial_x)=A,\qquad
\operatorname{im}(t\partial_x)=tB.
\]

Hence

\[
H^1\left([B\xrightarrow{t\partial_x}B\,dx]\right)
=B/tB\,dx
=\mathbb Q[x]\,dx.
\]

The class of \(dx\) is already a nonzero witness. There is no quasi-isomorphism of the two underlying \(A\)-complexes because their degree-one cohomology differs.

**Mathematical verdict:** the packet's example and its cohomology calculations are correct, subject to the explicitly identified standard rational dg-model computation rule. This record supplies a direct computation of this example, not a proof of the general Bhatt comparison. Its bearing on a particular statement of Antieau remains a separate source question.

## 2. U2-NF2: the singular identity base and unbounded Ext

Let \(K\) be any field and

\[
k=R=K[\epsilon]/(\epsilon^2),\qquad M=R/(\epsilon)=K.
\]

The identity \(k\to R\) is flat and smooth: it is an isomorphism, hence a smooth morphism of finite presentation. Both rings are Artinian Noetherian rings, and the identity is certainly essentially of finite type.

The only prime of \(R\) is \((\epsilon)\), because every prime contains the nilpotent element \(\epsilon\), and \(R/(\epsilon)=K\) is a field. The finite module \(M\) is nonzero at that prime; therefore its support is all of \(\operatorname{Spec}R\).

### 2.1 Why relative differential operators reduce to Hom

For the relative identity map, a \(k\)-linear map is already \(R\)-linear. Thus every relative differential operator is of order zero, and its ordinary functor is \(\operatorname{Hom}_R\).

Equivalently, the relative diagonal ideal is zero:

\[
R\otimes_kR=R,\qquad
\ker(R\otimes_kR\longrightarrow R)=0.
\]

Every relative principal-parts algebra is therefore \(R\). In the derived version there is no hidden derived tensor contribution either, because
\(R\otimes_k^{\mathbf L}R=R\) for the identity. Deriving this constant principal-parts/Hom construction gives

\[
\mathsf R D_{R\mid R}(M,M)
\simeq\mathsf R\operatorname{Hom}_R(M,M).
\]

The exact notation and definition used in the targeted paper still require source comparison. The reduction above is the standard relative identity-map computation, not a claim that the paper's actual definition has been opened.

### 2.2 The resolution and every Ext group

There is a free resolution

\[
\cdots\xrightarrow{\epsilon}R
\xrightarrow{\epsilon}R
\xrightarrow{\epsilon}R
\longrightarrow K\longrightarrow0.
\]

Indeed, for \(a+b\epsilon\in R\), multiplication by \(\epsilon\) gives \(a\epsilon\). Its kernel and image are both \((\epsilon)\), and the augmentation \(R\to K\) has the same kernel. The differentials square to zero because \(\epsilon^2=0\).

Applying \(\operatorname{Hom}_R(-,K)\) gives one copy of \(K\) in every nonnegative cohomological degree. Every differential is zero because \(\epsilon\) acts as zero on \(K\). Consequently

\[
\operatorname{Ext}^n_R(K,K)=K
\qquad\text{for every }n\geq0.
\]

This argument works in every characteristic. It establishes unboundedness above without extrapolating from a finite computation.

If \(K\), viewed as an \(R\)-module, were perfect, it would have a bounded resolution by finitely generated projective modules, and its Ext groups against \(K\) would vanish in all sufficiently large degrees. They do not. Thus \(M\) is not perfect over \(S=R\), even though this \(S\) is an allowed smooth ambient algebra over \(k=R\).

**Mathematical verdict:** the singular-base example is correct. It distinguishes a statement for arbitrary finite modules from one restricted to perfect objects. It makes no claim about arbitrary modules over a field base, nor about every possible form of an abstract Morita equivalence. The claimed mismatch with the introduction's exact normalization bullet remains source-unverified.

## 3. U2-NF3: the full cusp complex and its two-term truncation

Put

\[
A=\mathbb Q[u,v]/(v^2-u^3).
\]

### 3.1 Kähler modules and the two-form quotient

The usual presentation of Kähler differentials gives

\[
\Omega^1_{A/\mathbb Q}
=
\frac{A\,du\oplus A\,dv}
     {A(-3u^2\,du+2v\,dv)}.
\]

Taking the full exterior algebra, wedging the displayed relation with \(du\) and \(dv\) imposes \(v\,du\wedge dv=0\) and \(u^2\,du\wedge dv=0\). Since 2 and 3 are invertible,

\[
\Omega^2_{A/\mathbb Q}
=
\left(A/(u^2,v)\right)du\wedge dv.
\]

The quotient is \(\mathbb Q[u]/(u^2)\), with basis \(1,u\). Hence \(\Omega^2\) has the asserted basis, and \(\Omega^i=0\) for \(i\geq3\), because \(\Omega^1\) is generated by two elements.

### 3.2 A contraction proving the full cohomology statement

Give \(u\) weight 2 and \(v\) weight 3, and give \(du,dv\) the corresponding weights. The relation \(v^2-u^3\) is homogeneous of weight 6. The Euler derivation

\[
E(u)=2u,\qquad E(v)=3v
\]

preserves the defining ideal, since \(E(v^2-u^3)=6(v^2-u^3)\); it therefore descends to \(A\).

Define contraction by

\[
\iota_E(du)=2u,\qquad \iota_E(dv)=3v
\]

and extend it as a degree \(-1\) antiderivation on the full exterior algebra. It respects the Kähler relation:

\[
\iota_E(-3u^2du+2v\,dv)
=-6u^3+6v^2=0.
\]

The Cartan identity

\[
d\iota_E+\iota_E d=L_E
\]

can be checked on \(u,v,du,dv\), after which the derivation rule gives it throughout the algebra. On a homogeneous form of weight \(w\), \(L_E\) is multiplication by \(w\).

For each positive weight \(w\), the operator \(w^{-1}\iota_E\) is therefore a contracting homotopy. The rational coefficient field is essential to this division. Every polynomial form is a finite sum of homogeneous forms, so the componentwise contraction defines a valid operator; no completion or infinite sum is required.

Weight zero consists only of the constants in form degree zero. All positive-degree forms have positive weight. Therefore

\[
H^0(\Omega^\bullet_{A/\mathbb Q})=\mathbb Q,\qquad
H^i(\Omega^\bullet_{A/\mathbb Q})=0\quad(i>0).
\]

This argument includes torsion forms. Passing to the normalization is unnecessary for the cohomology proof.

### 3.3 The torsion forms and the truncation

For

\[
\tau=3v\,du-2u\,dv,
\]

pullback by \(u=s^2,v=s^3\) is

\[
3s^3(2s\,ds)-2s^2(3s^2\,ds)=0.
\]

However, \(\tau\) is not closed in the full complex:

\[
d\tau
=3\,dv\wedge du-2\,du\wedge dv
=-5\,du\wedge dv.
\]

The Leibniz rule gives

\[
d(u\tau)
=du\wedge\tau+u\,d\tau
=-2u\,du\wedge dv-5u\,du\wedge dv
=-7u\,du\wedge dv.
\]

Both images are nonzero and together span \(\Omega^2\). The vanishing of full \(H^1\) proves
\(\ker(d:\Omega^1\to\Omega^2)=dA\), so \(d\) induces an isomorphism

\[
\Omega^1/dA\xrightarrow{\;\sim\;}\Omega^2.
\]

This is an isomorphism of \(\mathbb Q\)-vector spaces. There is no implied quotient \(A\)-module structure on \(\Omega^1/dA\), since \(dA\) need not be an \(A\)-submodule.

In particular, \([\tau]\) and \([u\tau]\) form a vector-space basis of the degree-one cohomology of the two-term complex \([A\to\Omega^1]\). Its dimension is two. With the outgoing differential to \(\Omega^2\) restored, these representatives cease to be cycles, and the degree-one cohomology is zero.

As an additional consistency check, \(u^2\tau=v\tau=0\). The two differential images show that \(\tau,u\tau\) are linearly independent; thus they do supply actual torsion in \(\Omega^1\), but that torsion does not supply positive-degree cohomology of the full complex.

**Mathematical verdict:** all the packet's full-complex and two-term-complex claims are correct. A source comparison must independently determine which complex a manuscript actually uses.

## 4. U2-NF4: the Legendre equation and characteristic-three curvature

### 4.1 The rational differential identity in characteristic zero

Let

\[
F=x(x-1)(x-\lambda),\qquad y^2=F,\qquad\omega=dx/y.
\]

Extend parameter differentiation to the function field by keeping \(x\) fixed. Differentiating \(y^2=F\) gives

\[
\partial_\lambda y=-\frac{x(x-1)}{2y}
=-\frac{y}{2(x-\lambda)}.
\]

Therefore

\[
\partial_\lambda\omega
=\frac{\omega}{2(x-\lambda)},\qquad
\partial_\lambda^2\omega
=\frac{3\omega}{4(x-\lambda)^2}.
\]

The coefficient of \(\omega\) on the proposed left side has denominator
\(4(x-\lambda)^2\) and numerator

\[
3\lambda(1-\lambda)
+2(1-2\lambda)(x-\lambda)
-(x-\lambda)^2
=-x^2+2(1-\lambda)x+\lambda.
\]

The proposed primitive can also be written

\[
g=\frac{x(x-1)}{2(x-\lambda)y}
=\frac{y}{2(x-\lambda)^2}.
\]

Using \(d_xy=F_x\,dx/(2y)\),

\[
\frac{d_xg}{\omega}
=
\frac{F_x}{4(x-\lambda)^2}
-\frac{F}{(x-\lambda)^3}
=
\frac{F_x-4x(x-1)}{4(x-\lambda)^2}.
\]

Since \(F_x=3x^2-2(1+\lambda)x+\lambda\), the numerator is exactly
\(-x^2+2(1-\lambda)x+\lambda\). This proves the claimed rational differential identity directly.

### 4.2 A basis argument valid in characteristic three

One must not obtain the characteristic-three connection merely by interpreting every rational differential modulo exact rational differentials. In characteristic \(p\), that rational quotient need not faithfully represent the proper curve's algebraic de Rham cohomology. The primitive \(g\) above has a pole of order three at \(x=\lambda\), so this caution applies directly when \(p=3\).

Instead, work first with

\[
\omega=dx/y,\qquad \eta=x\,dx/y.
\]

Here is the precise classical input used to identify a basis: for a smooth projective genus-one curve, Riemann--Roch gives no nonconstant function with at most a single simple pole, and Serre duality gives the curve's Hodge exact sequence

\[
0\longrightarrow H^0(\Omega^1)
\longrightarrow H^1_{\mathrm{dR}}
\longrightarrow H^1(\mathcal O)
\longrightarrow0.
\]

Both outside spaces are one-dimensional. The exact sequence also follows from the Hodge spectral sequence and the fact that its possible differential \(H^1(\mathcal O)\to H^1(\Omega^1)\) is dual to \(d:H^0(\mathcal O)\to H^0(\Omega^1)\), which is zero. Only these elementary curve cases of Riemann--Roch and Serre duality are needed; no general theorem about p-curvature is being invoked.

For a direct representative calculation, near infinity put

\[
u=1/x,\qquad z=y/x^2.
\]

Then

\[
z^2=u(1-u)(1-\lambda u),\qquad
u=z^2+O(z^4).
\]

The formal expansion requires no division by 3. It gives

\[
\omega=-du/z=-2\,dz+O(z^2)\,dz,
\]

\[
\eta=-du/(uz)=-2z^{-2}\,dz+\text{regular terms}.
\]

Thus \(\omega\) is a nonzero holomorphic differential, and \(\eta\) defines a de Rham class by subtracting \(d(2/z)\) on a neighborhood of infinity and using \(2/z\) as the Čech transition function. Its image in \(H^1(\mathcal O)\) is nonzero: otherwise the principal part \(2/z\) would come from a global function with only a simple pole at infinity, contrary to Riemann--Roch. Because 2 is invertible, this proves that \((\omega,\eta)\) is a basis in every characteristic different from 2, including 3.

All meromorphic representatives used in the following first-order reduction have at most double poles and residue zero; their primitives have at most simple poles. They may be used in de Rham hypercohomology in any characteristic: locally, the extra principal-part complex is

\[
k z^{-1}\xrightarrow{d} k z^{-2}\,dz,\qquad
c z^{-1}\longmapsto -c z^{-2}\,dz,
\]

which is an isomorphism. Consequently allowing these simple-pole functions and residue-free double-pole forms does not change the de Rham complex's hypercohomology. This supplies the needed exactness justification without a division by \(p\).

### 4.3 First derivatives, a simple-pole primitive, and the matrix

Put

\[
\nu=\frac{\omega}{2(x-\lambda)},\qquad
r=\frac{y}{x-\lambda}.
\]

The form \(\nu\) represents \(\nabla_{\partial_\lambda}\omega\). This follows from the usual local-lift definition of Gauss--Manin. For completeness, the \(x\)-fixed lift has
\(D_0y=-x(x-1)/(2y)\). Near the branch point \(x=\lambda\), take a regular lift \(D_1\) keeping \(y\) fixed, so

\[
D_1x=\frac{x(x-1)}{F_x}.
\]

The contraction of their vertical difference with \(\omega\) is

\[
\iota_{D_0-D_1}\omega
=-\frac{x(x-1)}{F_x y},
\]

a simple-pole function. Subtracting its differential makes the local derivative regular; these are precisely the Čech corrections in the Gauss--Manin construction. Near that branch point \(y\) is a parameter and \(\nu\) has leading term \(dy/y^2\), with primitive \(-1/y\). Thus no characteristic-three obstruction occurs in this first-order construction.

Direct differentiation gives

\[
d_xr
=
\left(\frac{x-\lambda}{2}
+\frac{\lambda(1-\lambda)}{2(x-\lambda)}\right)\omega
=\frac12\eta-\frac{\lambda}{2}\omega
+\lambda(1-\lambda)\nu.
\]

The function \(r\) has only simple poles at the branch point and at infinity, so its differential is exact in the enlarged complex just described. Therefore

\[
\nabla_{\partial_\lambda}\omega
=a\omega+b\eta,\qquad
a=\frac1{2(1-\lambda)},\quad
b=-\frac1{2\lambda(1-\lambda)}.
\]

Keeping \(x\) fixed also gives

\[
\partial_\lambda\eta
=x\nu
=\frac12\omega+\lambda\nu.
\]

At infinity the derivative of the primitive \(2/z\) is regular: since
\(D_0z=-z/[2(x-\lambda)]\),
\(D_0(2/z)=1/[z(x-\lambda)]\), which is regular there. Thus the same meromorphic computation gives the actual derivative of the de Rham class \(\eta\). It follows that

\[
\nabla_{\partial_\lambda}\eta=a\omega-a\eta.
\]

The matrix in the basis \((\omega,\eta)\), with columns giving basis derivatives, is consequently

\[
G=
\begin{pmatrix}a&a\\b&-a\end{pmatrix}.
\]

Every denominator used here involves only 2, \(\lambda\), and \(1-\lambda\). These formulas are therefore justified directly in characteristic three as well as characteristic zero.

Now change to \((\omega,\nabla_{\partial_\lambda}\omega)\). With the old basis regarded as a row of basis vectors, the change matrix is

\[
P=\begin{pmatrix}1&a\\0&b\end{pmatrix}.
\]

It is invertible because \(b\ne0\). The new matrix is

\[
P^{-1}(GP+\partial_\lambda P)
=
\begin{pmatrix}
0&\dfrac1{4\lambda(1-\lambda)}\\
1&-\dfrac{1-2\lambda}{\lambda(1-\lambda)}
\end{pmatrix}.
\]

This also recovers the first-order system implied by the characteristic-zero Picard--Fuchs identity, while providing a separate justification of its reduction in characteristic three.

### 4.4 Computing the characteristic-three p-curvature

Work in \(\mathbb F_3(\lambda)\), and put

\[
q=\lambda(\lambda-1),\qquad h=\lambda+1.
\]

Then

\[
q'=-h,\qquad h'=1,\qquad h^2=q+1,
\]

and the connection matrix becomes

\[
A=\begin{pmatrix}0&-1/q\\1&h/q\end{pmatrix}.
\]

For column coordinates the connection operator is \(D=\partial_\lambda+A\). Define matrices \(M_n\) by applying \(D^n\) to the constant coordinate basis columns. They satisfy

\[
M_1=A,\qquad M_{n+1}=M_n'+A M_n.
\]

Using the three identities for \(q,h\) above,

\[
M_2=A'+A^2
=
\begin{pmatrix}
-1/q&h/q^2\\
h/q&-h^2/q^2
\end{pmatrix}.
\]

For clarity, the four entries of \(M_3=M_2'+AM_2\) simplify as follows:

\[
(M_3)_{11}=-h/q^2-h/q^2=h/q^2,
\]

\[
(M_3)_{12}
=-1/q^3+h^2/q^3=1/q^2,
\]

\[
(M_3)_{21}
=(1-q)/q^2+1/q^2=-h^2/q^2,
\]

\[
(M_3)_{22}
=(h/q^2+h^3/q^3)+(h/q^2-h^3/q^3)
=-h/q^2.
\]

The operator \(\partial_\lambda^3\) is zero on \(\mathbb F_3(\lambda)\). Indeed, its third iterate is a derivation by the characteristic-three binomial identity, and it kills both the constants and \(\lambda\), hence the rational function field.

Alternatively, expanding the full operator gives

\[
(\partial_\lambda+A)^3
=\partial_\lambda^3
+3A\partial_\lambda^2
+3(A'+A^2)\partial_\lambda
+A''+A'A+2AA'+A^3.
\]

The intermediate differential-operator terms vanish in characteristic three. Thus the generic p-curvature is

\[
\psi(\partial_\lambda)=M_3
=
\frac1{q^2}
\begin{pmatrix}
h&1\\
-h^2&-h
\end{pmatrix},
\]

which is exactly the packet's matrix.

Its upper-right entry is nonzero. Its numerator factors as

\[
\begin{pmatrix}1\\-h\end{pmatrix}
\begin{pmatrix}h&1\end{pmatrix},
\]

and the inner product in the reverse order is \(h-h=0\). Therefore the square of the matrix is zero, while its generic rank is one.

### 4.5 Smooth properness and the stratification obstruction

Over \(\mathbb F_3[\lambda,1/(\lambda(\lambda-1))]\), the three roots \(0,1,\lambda\) of the cubic are distinct and 2 is invertible. The projective plane cubic is smooth, including its unique point at infinity. It is projective, hence proper, and its smooth fibers have genus one. Thus this is a smooth proper elliptic family, not merely a formal matrix example.

An ordinary stratification supplies local Taylor operators \(T_n\) satisfying

\[
T_iT_j=\binom{i+j}{i}T_{i+j},
\qquad T_1=\nabla_{\partial_\lambda}
\]

up to the harmless common sign convention for the first Taylor operator. In particular,

\[
T_1^3=3!\,T_3=0.
\]

Since the third iterate \(\partial_\lambda^3\) is the zero derivation, a connection induced by an ordinary stratification must have zero p-curvature at \(\partial_\lambda\). The computed nonzero matrix rules this out. This elementary implication from the iteration law is all that is needed; no converse, Cartier-descent theorem, or general theorem asserting nilpotence for Gauss--Manin is used.

**Mathematical verdict:** the rational differential identity, both stated connection conventions, and the nonzero square-zero characteristic-three curvature are correct. The argument distinguishes the characteristic-zero rational identity from the separate first-order computation needed to justify the characteristic-three connection. No priority claim or source-verification claim follows from this reconstruction.

## 5. Fresh executable checks and controls

The fresh program uses only the allowed statement packet, its own definitions, Python, and SymPy. It verifies the packet hash before calculating.

| Target | Actual computation | Control and limit |
|---|---|---|
| U2-NF1 | Exact polynomial primitives for three samples, including coefficients with growing \(x\)-degree across powers of \(t\); residue at \(t=0\). | The scaled image has zero constant coefficient in \(t\), while \(dx\) does not. These are coefficient checks; the formal-series proof is Section 1. |
| U2-NF2 | The \(2\times2\) multiplication matrix for \(\epsilon\), equality of its kernel and image, augmentation annihilation, and zero Hom differentials through the displayed degrees. | The identity matrix is rejected as a differential because its square is nonzero. The infinite resolution is proved in Section 2; no finite computation is claimed to establish unboundedness. |
| U2-NF3 | Exact rational ranks in every weight 0 through 40, using \(u^av^b\) with \(b=0,1\), the actual Kähler relation, and the full two-form quotient; both differential coefficients and normalization pullback. | Dropping the outgoing differential gives one truncation class in each of weights 5 and 7. A wrong sign for \(d\tau\) is rejected. All-weight acyclicity comes from the Euler contraction. |
| U2-NF4 | Exact rational identity after clearing denominators; the change of connection basis; characteristic-three reduction; both recursive and expanded formulas for the third connection iterate; nonzero rank one and square zero. | Reversing the Picard--Fuchs constant-term sign fails. Transposing the connection matrix while retaining the column convention fails. These are rational-function identities, not point sampling. |

One preliminary run failed at an auxiliary display assertion for the common numerator in U2-NF4. The code used expansion alone on a rational expression, which did not cancel its denominator before structural comparison. Replacing that normalization with exact rational cancellation made the assertion pass. The primary rational differential-identity check had already passed. This was a computation-harness normalization error, not a failed mathematical target. The successful final program and output are the hashed files recorded in Section 0.

The algebraic checks found:

- full cusp cohomology zero in every positive degree and every checked weight;
- two-term cusp degree-one dimensions one in weights 5 and 7, zero in the other checked weights;
- exact agreement of the Legendre connection basis change;
- exact agreement of the two p-curvature computations over \(\mathbb F_3(\lambda)\);
- nonzero p-curvature, square zero, and generic rank one.

## 6. Source-comparison boundary and frozen conclusion

The mathematical reconstruction supports all four packet targets. The following remain separate tasks:

1. Open and identify the exact supplied version of Antieau's Theorem 10.3 and proof; determine whether the ordinary Hodge-completed object and scaled model are asserted in precisely the scope described by the packet. Independently identify the exact comparison input the chapter will cite, including any use of Bhatt's Theorem 4.10.
2. Open the exact supplied version of the derived differential operators paper. Verify the definition at the identity base, the standing hypotheses, the introduction's boundedness wording, and the distinction from the body's perfect-object theorem.
3. Open the exact manuscript transcription or scan relevant to the cusp finding and establish its full-versus-truncated convention.
4. If the Legendre example is compared with a particular source or assertion about stratifications, open that exact source and preserve its convention separately from the verified calculation.

The packet's historical audit summaries and priority disclaimers have not been independently checked. No source was opened during this phase, and no chapter, book, bibliography, or master inventory was edited.

**Freeze declaration:** the derivations in Sections 1–5 were completed and saved before any source comparison. The freeze timestamp and SHA-256 of this complete file are to be sent to the parent in the worker's completion message. Later source work must preserve this artifact as the pre-comparison reconstruction and record source exposure separately.
