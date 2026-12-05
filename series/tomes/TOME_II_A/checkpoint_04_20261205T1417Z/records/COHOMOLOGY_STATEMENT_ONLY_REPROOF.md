# Chapter 2: statement-only reconstruction of completed formalization and the wedge comparison

Date: 5 December 2026.

Worker: /root/cohomology_reproof, a separate worker inheriting the same
GPT-6 Astra model as the parent. This record makes no independent-model
claim and no claim that a numerical effort setting was exposed.

## 0. Exposure boundary and exact inputs

This derivation was written before reading any original source proof,
current Chapter 2 draft, parent derivation, earlier referee proof, source
TeX body, or outside reference. No outside search was performed.

The only mathematical input packets read were:

1. The contiguous excerpt beginning with “TR-5. Prolongation changes the
   order index” and ending after CI-6, immediately before “Deliverable
   boundary,” in BLIND_STATEMENTS_CHAPTER_01.md. Its definitions,
   TR-5/TR-6 conclusions, and CI-1–CI-6 target statements were read.
   The whole-file SHA-256 at reading was
   9f17f63b74d27e2dd6896aa3bdc310d6716f04203aed2b87fe24c5f696d5edec.
   The SHA-256 of the UTF-8 excerpt, including its trailing blank line,
   was
   64a61128e75d35be808f475392c897be99b2924163f987ee1551a2da5f7d5649.
   A heading-only search was used to locate this excerpt; it exposed no
   proof or other statement body.
2. BLIND_STATEMENTS_CARTESIAN_Q.md in full. Its SHA-256 at reading was
   01895c7a74671d4d3a428a22ef2b9c3c16fb93682fd4439892c4376c6cbb6cd7.
   CQ-1–CQ-4 were allowed as previously established statements. No
   proof of them was read.

The broader Chapter 2 packet had not been released to this worker when
this reconstruction was written. Bibliographical locations printed in
the allowed packets were treated as unverified provenance, not as
sources that had been consulted.

The reconstruction uses elementary homological algebra, the universal
property of Kähler differentials, and the usual local-coordinate and
infinitesimal-lifting properties of smooth morphisms. The latter are
identified where used. The deep site comparison theorems in CI-5 and
CI-6 are explicitly left as named inputs.

## 1. A concrete completion, with no unspecified realization

Let f:X→S be a morphism of schemes. Write P_n^p for the structure sheaf
of the order-n small-diagonal neighbourhood in the (p+1)-fold fibre
product, viewed as a sheaf on X. Its vertices are numbered 0,…,p.
Locally, for R→A,

\[
C_p=A^{\otimes_R(p+1)},\qquad
I_p=\ker(C_p\longrightarrow A),\qquad
P_n^p=C_p/I_p^{n+1}.
\]

In particular P_n^0=A. The sheaf notation below always means sheaf
tensor products and inverse limits in sheaves, not a tacit identification
of arbitrary pro-sheaves with their limits.

For an O_X-module N define exactly

\[
Q_n^p(N)=P_n^{p+1}\otimes_{\mathcal O_X,\;p+1}N,
\qquad
\widehat Q^p(N)=\varprojlim_{n\geq0}Q_n^p(N).
\tag{1.1}
\]

Thus p+1 is the coefficient vertex, and 0,…,p are the ordinary
vertices. Also put \(\widehat P^p=\varprojlim_nP_n^p\). Appending a
final unit gives the action of \(\widehat P^p\) on \(\widehat Q^p(N)\).

Let M^• be bounded below, with differentials
D^q:M^q→M^{q+1} that are S-linear differential operators of finite
order. Suppose first that a bound r_q is chosen globally for each q.
TR-5 gives maps

\[
D^q_{p,n}:Q_{n+r_q}^p(M^q)\longrightarrow Q_n^p(M^{q+1}).
\tag{1.2}
\]

They apply D^q in the coefficient factor. Define the completed
differential by its n-th component:

\[
\widehat D^q_p((m_j)_j)_n
       =D^q_{p,n}(m_{n+r_q}).
\tag{1.3}
\]

This is an actual morphism of sheaves, independent of an enlargement of
the order bound, and continuous for the inverse-limit filtrations.
If the order is bounded only locally, this formula is made on each
open set with a bound; independence of enlarging the bound makes the
maps agree on overlaps and hence glue.

The n-th component of two consecutive vertical maps can be computed
at source index n+r_q+r_{q+1}. It is the prolongation of
D^{q+1}D^q, hence is zero. This proves that the completed vertical
differential squares to zero without claiming that there is a
vertical complex at a fixed order n.

Every \(\widehat D_p\) is \(\widehat P^p\)-linear: only the coefficient
factor is differentiated, while all ordinary factors are unchanged.
It is generally not linear for the coefficient-vertex action.

For i=0,…,p+1 let

\[
\delta^i:\widehat Q^p(N)\longrightarrow\widehat Q^{p+1}(N)
\]

insert a unit at ordinary position i, leaving the coefficient vertex
last. Set \(\delta=\sum_i(-1)^i\delta^i\). These maps commute with the
vertical operators, including their order shifts. The bicomplex is

\[
C^{p,q}=\widehat Q^p(M^q),\qquad p\geq0,
\]

with total differential

\[
d_{\rm Tot}=\delta+(-1)^p\widehat D
\quad\hbox{on }C^{p,q}.
\tag{1.4}
\]

The total term in degree m is
\(\bigoplus_{p+q=m,\;p\geq0}C^{p,q}\). This sum is finite because
M^• is bounded below. There is no choice between an infinite-sum and
an infinite-product totalization.

## 2. The augmented-total comparison is unconditional at this scope

The augmentation is

\[
\eta:M^\bullet\longrightarrow C^{0,\bullet},
\qquad m\longmapsto1\otimes m.
\]

It commutes with the vertical differential, and its horizontal
coboundary is zero. It gives

\[
\eta:M^\bullet\longrightarrow\operatorname{Tot}C.
\tag{2.1}
\]

This is a quasi-isomorphism for (1.1), without any additional
limit-exactness hypothesis.

For fixed N augment the horizontal row by putting Q_n^{-1}(N)=N.
On an untruncated elementary tensor the unsigned last-vertex map is

\[
a_0\otimes\cdots\otimes a_p\otimes m
\longmapsto
a_0\otimes\cdots\otimes a_{p-1}\otimes a_pm.
\]

It identifies the last ordinary vertex with the coefficient vertex,
preserves diagonal ideals, and descends at every n. Let h_n^p be
(-1)^p times this map. In degree zero it is the evaluation
Q_n^0(N)→N. The unit-insertion identities give

\[
\delta h+h\delta=1
\tag{2.2}
\]

on the augmented row, including h^0η=1 in degree -1.
These maps commute with transitions in n. Taking inverse limits
therefore preserves the explicit identity.

This is a direct split-exactness argument, not an appeal to exactness
of arbitrary inverse limits. The maps h need not commute with a
differential operator on N; in general they do not.

The augmented total cone is acyclic by the bounded-below bicomplex
argument: its horizontal cohomology vanishes and its filtration in
each total degree is finite. Thus (2.1) is a quasi-isomorphism of
additive sheaf complexes and gives

\[
\mathbb H^m(X,M^\bullet)
\simeq
\mathbb H^m(X,\operatorname{Tot}C).
\tag{2.3}
\]

For this explicit completion, the first part of CI-1 needs no
unspecified “realization” clause. No smoothness, Noetherianity,
quasi-coherence, or cohomology/base-change condition was used for
(2.3). Boundedness below and finite differential order were used.

The augmentation and horizontal differential need not be linear for
one common vertex-zero O_X-action. The comparison is in additive
sheaves, as stipulated.

## 3. An unconditional spectral sequence with cosimplicial coefficients

Define actual vertical-cohomology sheaves

\[
W^{p,q}=\mathcal H^q(C^{p,\bullet}).
\tag{3.1}
\]

They are \(\widehat P^p\)-modules. Cofaces and codegeneracies make
\(W^{\bullet,q}\) a cosimplicial additive sheaf, with the appropriate
semilinearity for the cosimplicial rings.

There is a strongly convergent spectral sequence

\[
E_2^{a,q}
=\mathbb H^a(X,W^{\bullet,q})
\quad\Longrightarrow\quad
\mathbb H^{a+q}(X,M^\bullet).
\tag{3.2}
\]

This alone does not identify W^{•,q} with the stratified complex of
W^{0,q}.

For an explicit construction use the functorial Godement flasque
resolution G^t. Both G^t and Γ(X,G^t(-)) are exact. The
discontinuous-section functor is a product of stalk functors;
products of abelian groups are exact. Its successive cokernel
functors remain exact by the short exact sequences defining them.
Form

\[
\Gamma(X,G^t(C^{p,q})),\qquad p,t\geq0,\quad q\geq q_0.
\]

Group p+t=a, with the usual sign adjustment for interchanging
vertical and Godement degrees. Taking q-cohomology first gives

\[
E_1^{a,q}
=\bigoplus_{p+t=a}\Gamma(X,G^t(W^{p,q})).
\]

The next differential combines the cosimplicial and Godement
differentials; its cohomology is E_2 in (3.2). Every total degree
contains finitely many triples, giving strong convergence. The
abutment is identified by (2.3).

If W^{p,q}=0 for every p and every q≠q_0, this already gives

\[
\mathbb H^m(X,M^\bullet)
\simeq
\mathbb H^{m-q_0}(X,W^{\bullet,q_0}).
\tag{3.3}
\]

The weaker condition W^{0,q}=0 for q≠q_0 is insufficient until a
valid base-change identification of all W^{p,q} is supplied.

## 4. Explicit sufficient hypotheses for the stratified form

The following package avoids an undefined phrase such as
“completed pullbacks for which the comparisons are justified.”
It is sufficient, deliberately explicit, and not claimed necessary.

Put

\[
V^q=W^{0,q},\qquad
\mathfrak a_n^p=\ker(\widehat P^p\longrightarrow P_n^p).
\]

For each vertex k∈{0,…,p}, the map [0]→[p], 0↦k, induces a
semilinear cohomology map \(u_{p,k}:V^q\to W^{p,q}\).
Consequently there is a canonical map

\[
\rho_{p,k,n}^q:
P_n^p\otimes_{\mathcal O_X,k}V^q
\longrightarrow
W^{p,q}/\mathfrak a_n^pW^{p,q}.
\tag{4.1}
\]

The ring map \(\widehat P^p\to P_n^p\) is surjective as a sheaf:
a local section of the finite quotient locally lifts to the
ambient ring sheaf, which supplies compatible lifts to all orders.
The target of (4.1) therefore has its indicated P_n^p-action.

For every p,q assume:

**BC-completeness.** The natural map is an isomorphism:

\[
W^{p,q}\longrightarrow
\varprojlim_n W^{p,q}/\mathfrak a_n^pW^{p,q}.
\tag{4.2}
\]

**BC-finite-level.** For every vertex k and every n the specific map
\(\rho_{p,k,n}^q\) in (4.1) is an isomorphism.

These are assertions about cohomology of the completed vertical
complex. They do not refer to cohomology of a nonexistent
same-order finite vertical complex. In particular,
\(W^{p,q}/\mathfrak a_n^pW^{p,q}\) has not been silently replaced by
cohomology after an underived tensor product.

For p=1 the two maps in (4.1) define

\[
\epsilon_n:
P_n^1\otimes_{\mathcal O_X,1}V^q
\xrightarrow{\ \rho_{1,1,n}^q\ }
W^{1,q}/\mathfrak a_n^1W^{1,q}
\xrightarrow{\ (\rho_{1,0,n}^q)^{-1}\ }
P_n^1\otimes_{\mathcal O_X,0}V^q.
\tag{4.3}
\]

Transitions in n are compatible. The degeneracy [1]→[0] gives the
identity on the diagonal. For p=2 the three vertex pullbacks all
identify with \(W^{2,q}/\mathfrak a_n^2W^{2,q}\). The pullback of
(4.3) along each edge is the comparison between the corresponding
identifications. Hence

\[
\epsilon_{01}\epsilon_{12}=\epsilon_{02}
\quad\hbox{on }P_n^2.
\tag{4.4}
\]

This edge assertion uses only ordinary tensor associativity:
extending the quotient of W^{1,q} along the edge gives
\(P_n^2\otimes_{\mathcal O_X,i}V^q\), which (4.1) identifies with
the quotient of W^{2,q}. No inverse-limit/tensor interchange is
needed. We have constructed an ordinary finite-order
stratification on V^q with all its order and cocycle
compatibilities.

Define its completed stratified complex by the explicit terms

\[
C_{\rm str}^p(V^q)
=\varprojlim_n
\bigl(P_n^p\otimes_{\mathcal O_X,0}V^q\bigr).
\tag{4.5}
\]

The cofaces are the nerve cofaces, transporting a coefficient
back to vertex zero whenever its image vertex is different from
zero. The first coface uses \(\epsilon_{01}\); the remaining
cofaces insert a unit without coefficient transport.

Taking inverse limits in (4.1) and using (4.2) yields

\[
C_{\rm str}^p(V^q)\xrightarrow{\sim}W^{p,q}.
\tag{4.6}
\]

The construction of (4.3) makes (4.6) compatible with every
cosimplicial map. Thus (3.2) becomes

\[
E_2^{a,q}=H_{\rm str}^a(X/S,V^q)
\quad\Longrightarrow\quad
\mathbb H^{a+q}(X,M^\bullet),
\qquad
H_{\rm str}^a=\mathbb H^a(X,C_{\rm str}^{\bullet}).
\tag{4.7}
\]

If V^q=0 for q≠q_0, these hypotheses imply W^{p,q}=0 in those
rows, and give the single-row conclusion of CI-1.

### What the cartesian assertion does and does not give

CQ-1/CQ-2 give ordinary-pro cartesianness of finite Q-systems.
They do not alone identify

\[
\varprojlim_n\bigl(P_n^p\otimes Q_n^0(N)\bigr)
\quad\hbox{with}\quad
\varprojlim_n\bigl(P_n^p\otimes\widehat Q^0(N)\bigr),
\]

or move cohomology through a tensor product or inverse limit.
Hence they do not prove (4.1)–(4.2) for arbitrary M^•.

CQ-3 also prevents replacing the ordinary-pro cartesian comparison
by an isomorphism in the category permitting only one bounded
additive order shift. The fixed shifts in (1.2) remain legitimate;
they do not change the category in which CQ-1 is asserted.

## 5. The factorial-free map from the completed stratification nerve

Let E be finite locally free and stratified. Fix the transport
orientation

\[
\epsilon_{ij}:E_{\text{at }j}\longrightarrow E_{\text{at }i}.
\]

At first order identify \(1\otimes a-a\otimes1\) with da.
The induced connection is

\[
\nabla e=
\bigl[\epsilon_{01}(e_{\text{at }1})-e_{\text{at }0}\bigr]
\in E\otimes\Omega^1_{X/S}.
\tag{5.1}
\]

It obeys the Leibniz rule because transport is linear over the
diagonal ring. Define the graded covariant differential by

\[
d_\nabla(e\otimes\omega)
=\nabla e\wedge\omega+e\otimes d\omega.
\tag{5.2}
\]

Its integrability will also follow from the cochain calculation.

On an affine chart put

\[
\phi_p:
C_p\otimes_{A,0}E\longrightarrow E\otimes_A\Omega^p_{A/R},
\qquad
(a_0\otimes\cdots\otimes a_p)\otimes e
\longmapsto
a_0e\otimes da_1\wedge\cdots\wedge da_p.
\tag{5.3}
\]

There is no factorial factor.

### 5.1. Well-definedness and continuity

The formula is R-multilinear and respects vertex-zero A-balancing.
It annihilates \(I_p^{p+1}(C_p\otimes_{A,0}E)\).

To check the last assertion without smooth coordinates, apply one
universal derivation in each of slots 1,…,p, then restrict all
vertices to the diagonal and wedge the outputs. The product rule
expresses the value on p+1 diagonal-ideal factors as a sum. For a
summand to survive diagonal restriction, every such ideal factor
must be differentiated at least once. Only p differentiations
are available, so each summand vanishes. Equivalently, expand
ideal factors into sums of a(at vertex j)−a(at vertex 0) and
make the same product-rule count.

Thus the completed map is defined by the actual finite projection

\[
C_{\rm str}^p(E)\longrightarrow P_p^p\otimes_{A,0}E
\longrightarrow E\otimes_A\Omega^p_{A/R}.
\tag{5.4}
\]

It is continuous for the discrete target. Universal differentials
make these local maps agree on overlaps. No smooth coordinates
are needed for construction or continuity.

### 5.2. The cochain identity

The first coface transports E from the new vertex one to vertex
zero. Every other coface inserts a unit into a differentiated
slot, so its image under \(\phi_{p+1}\) is zero.

In the first coface only the first-order part of transport for
(0,1) contributes. The formula differentiates in slot one only
once; the other differentiations are in slots 2,…,p+1, on which
the transport coefficient does not depend. Quadratic and higher
terms in the (0,1) difference vanish after diagonal restriction.

Using (5.1), its surviving value is

\[
\nabla(a_0e)\wedge da_1\wedge\cdots\wedge da_p
=d_\nabla\bigl(a_0e\otimes
                 da_1\wedge\cdots\wedge da_p\bigr).
\tag{5.5}
\]

Therefore

\[
\phi_{p+1}\delta=d_\nabla\phi_p.
\tag{5.6}
\]

Both sides factor through finite diagonal order, so the calculation
on algebraic tensors proves equality on their completion. Locally,
finite-order sections are generated by such tensors and sections
of the finite locally free E.

Because \(\phi_0=1_E\) and \(\delta^2=0\), (5.6) in degrees zero
and one gives \(d_\nabla^2e=0\). The graded Leibniz rule gives
integrability on the full complex. Thus integrability has not
been inserted as an unexplained extra condition.

We obtain a canonical natural cochain map

\[
\phi:C_{\rm str}^{\bullet}(E)
\longrightarrow\operatorname{DR}_{X/S}(E),
\tag{5.7}
\]

and the general hypercohomology comparison of CI-3. No general
injectivity or surjectivity conclusion has been used.

## 6. An explicit total map identifies the smooth rational comparison

The following proves that the specific map (5.7), rather than
some unspecified isomorphism, is a quasi-isomorphism in the
smooth rational setting.

Form

\[
B^{p,q}=\widehat Q^p(E\otimes\Omega^q_{X/S}),
\qquad
d_B=\delta+(-1)^p\widehat d_\nabla.
\tag{6.1}
\]

The de Rham differential has differential order at most one.
Section 2 gives the quasi-isomorphism

\[
\eta:\operatorname{DR}(E)\longrightarrow\operatorname{Tot}B.
\tag{6.2}
\]

Define a map of degree p+q by

\[
\Phi_{p,q}\bigl(
a_0\otimes\cdots\otimes a_p\otimes(e\otimes\omega)
\bigr)
=
a_0e\otimes da_1\wedge\cdots\wedge da_p\wedge\omega.
\tag{6.3}
\]

E and ω are at the final coefficient vertex before evaluation.
There is no coefficient-transport choice in this definition.

The same p-derivation argument shows that (6.3) kills the (p+1)st
power of the small-diagonal ideal of the p+2 vertices. It factors
through Q_p^p(E⊗Ω^q), so defines a continuous map on the completion.

Let \(\alpha=da_1\wedge\cdots\wedge da_p\).
The horizontal differential contributes only its first coface:

\[
\Phi_{p+1,q}\delta(\cdots)
=e\otimes da_0\wedge\alpha\wedge\omega.
\]

The vertical contribution is

\[
(-1)^p\Phi_{p,q+1}\widehat d_\nabla(\cdots)
=(-1)^p a_0\alpha\wedge d_\nabla(e\otimes\omega).
\]

Moving the one-form part of \(\nabla e\) past the p factors of
α changes sign by (-1)^p. The sum is precisely

\[
d_\nabla(a_0e\otimes\alpha\wedge\omega).
\]

Hence

\[
\Phi:\operatorname{Tot}B\longrightarrow\operatorname{DR}(E)
\tag{6.4}
\]

is a cochain map, and \(\Phi\eta=1\) exactly. Since η is a
quasi-isomorphism, Φ is a quasi-isomorphism.

This argument uses the integrable connection and concrete
completion. Smoothness and characteristic zero have not yet
been used.

### 6.1. The horizontal inclusion from the stratified nerve

There is a natural map

\[
j_p:C_{\rm str}^p(E)\longrightarrow B^{p,0}.
\tag{6.5}
\]

Extend functions in the ordinary p+1 vertices to all p+2 vertices
and transport the coefficient from vertex zero to the final
vertex by \(\epsilon_{0,p+1}^{-1}\). The resulting coefficient is
horizontal for the connection in the final variable.

For a direct check, use two final vertices z,z′. The cocycle
identity gives
\(\epsilon_{0z'}=\epsilon_{0z}\epsilon_{zz'}\).
Thus the transported section at z′ becomes the transported
section at z after applying \(\epsilon_{zz'}\). Their
first-order difference is exactly the relative final-variable
covariant derivative, hence is zero.

The same identity proves compatibility with the first coface.
All other cofaces leave the coefficient position unchanged.
Consequently (6.5) gives

\[
j:C_{\rm str}^{\bullet}(E)\longrightarrow\operatorname{Tot}B
\tag{6.6}
\]

in vertical degree zero. Moreover,

\[
\Phi j=\phi.
\tag{6.7}
\]

The transport in (6.5) depends only on vertex zero and the final
vertex. No differentiation in ordinary slots 1,…,p in (6.3)
hits it. Its diagonal value is the identity. Substitution gives
exactly (5.3).

## 7. Continuous formal Poincaré lemma and the rational isomorphism

Let A be a Q-algebra and E a finite projective A-module.
In continuous relative differential forms of
A[[u_1,…,u_d]] over A, the Euler weight of

\[
e\,u^\alpha\,du_{i_1}\wedge\cdots\wedge du_{i_q}
\]

is \(|\alpha|+q\). Put
\(\mathcal E=\sum_i u_i\partial/\partial u_i\).
On positive weight w set

\[
h=w^{-1}\iota_{\mathcal E};
\]

on weight zero set h=0. The product rule gives
\(d\iota_{\mathcal E}+\iota_{\mathcal E}d=w\).
Therefore

\[
dh+hd=1-\pi,
\tag{7.1}
\]

where π retains the constant E-coefficient in degree zero.

The operation is defined termwise on formal series. Contraction
raises coefficient degree by one and lowers form degree by one.
Division by every positive integer is allowed in A. Thus h is
continuous. Differentiation lowers coefficient-adic order by at
most one, as already represented by the order shift in Section 1.
Finite projectivity identifies the displayed E-tensored forms
with their intended completed modules. This proves CI-2's
formal-power-series assertion.

For the requested geometric comparison impose exactly:

- S is a locally Noetherian Q-scheme;
- X→S is smooth;
- E is finite locally free with its full finite-order stratification;
- the complexes are (1.1), (4.5), and (6.1).

Choose local étale coordinates of relative dimension d.
The infinitesimal lifting property of an étale map identifies
the completed p+2-vertex diagonal, over the vertex-zero ring A,
with

\[
A[[u_{1,1},\ldots,u_{p,d},v_1,\ldots,v_d]].
\tag{7.2}
\]

Here u records the p other ordinary vertices and v the final
coefficient vertex. Concretely, the substitutions
\(t_i\mapsto t_i+u_{j,i}\) and \(t_i\mapsto t_i+v_i\) lift
uniquely through every nilpotent order of the étale map,
producing this formal identification.

Transport E from the final vertex to vertex zero. The
transported frame is horizontal by Section 6.1. The vertical
complex becomes the continuous de Rham complex in v, with
coefficients

\[
E\otimes_A A[[u_{1,1},\ldots,u_{p,d}]].
\]

The Euler homotopy acts only in v. It is continuous also for
the total (u,v)-adic topology, since it increases v coefficient
order. It proves

\[
\mathcal H^q(B^{p,\bullet})=
\begin{cases}
C_{\rm str}^p(E),&q=0,\\
0,&q>0,
\end{cases}
\tag{7.3}
\]

with the degree-zero identification precisely j_p.

These identifications commute with cosimplicial maps because j
was constructed intrinsically from transport. They recover the
original stratification. They also verify Section 4's explicit
hypotheses in this case: locally the completed ring is a formal
power-series ring in u, E is finite free after further
localization, and the order-n quotients are exactly P_n^p⊗E.

The bounded-below bicomplex argument makes j in (6.6) a
quasi-isomorphism. Equation (6.7) and the quasi-isomorphism Φ
now prove

\[
C_{\rm str}^{\bullet}(E)
\xrightarrow[\sim]{\ \phi\ }
\operatorname{DR}_{X/S}(E).
\tag{7.4}
\]

This is the particular factorial-free map of CI-3. Taking
hypercohomology gives the stated smooth rational isomorphism.
No properness or separatedness was used in this local
sheaf-complex proof. The broader infinitesimal-site comparison
is a separate statement.

## 8. Explicit failures and limits

### 8.1. A fixed-order vertical complex is unavailable

For A=Q[x] and coefficient difference u, differentiation sends
u^{n+1} to (n+1)u^n. It does not descend to an endomorphism of
A[u]/(u^{n+1}); it does descend from order n+1 to order n.
A proof using a same-order de Rham vertical complex in this
example is invalid.

### 8.2. Pro-cartesianness is not a cohomology/base-change theorem

Tensor product does not generally commute with cohomology.
For A=k[t] and B=A/(t), the complex A→A given by multiplication
by t has zero degree-zero cohomology. After tensoring the
complex with B, that cohomology is B.

This illustrates the missing general homological implication.
It is not claimed to be a counterexample to an additional
unproved special property of every Q-complex. No Q-specific
counterexample to automatic (4.1)–(4.2) is asserted here.
Their arbitrary-scope validity remains unsupported until
separately established.

### 8.3. Positive characteristic defeats the rational isomorphism

Let k have characteristic p, X=Spec k[x], and E=O_X with its
trivial stratification. The de Rham cocycle x^p satisfies
d(x^p)=0, but its stratified coboundary is

\[
(x+u)^p-x^p=u^p\ne0
\quad\hbox{in }k[x][[u]].
\]

A polynomial invariant under all formal translations must
be constant. Thus

\[
H_{\rm str}^0(X/k,O_X)=k,\qquad
H_{\rm dR}^0(X/k,O_X)=k[x^p].
\]

The general comparison is not surjective even in degree zero
in this smooth positive-characteristic example.

On k[[u]], u^p is likewise a nonconstant horizontal function,
and u^{p-1}du is not exact. Over Z[[u]], comparison of its
u^{p-1} coefficient shows that it cannot be the derivative of
an integral series. Its cohomology class is killed by p
because d(u^p)=p u^{p-1}du. These are CI-2's stated failures.

### 8.4. No unproved extensions

This reconstruction does not assert:

- exactness of arbitrary inverse limits of sheaves;
- automatic exchange of completed pullback and vertical cohomology;
- equality of ordinary-pro and bounded-shift categories;
- a quasi-isomorphism (5.7) for arbitrary singular or nonrational
  morphisms;
- identification of the completed nerve with all infinitesimal-site
  cohomology outside a separately supplied comparison theorem.

The general map (5.7), augmented-total comparison (2.3), and
unconditional spectral sequence (3.2) are separate statements
at their explicitly specified scopes.

## 9. CI-4: the crystal/stratification mechanism

Assume X→S smooth. Let E be finite locally free and stratified,
and let U↪T be an object of the ordinary infinitesimal site
with nilpotent ideal J.

Formal smoothness supplies, locally on T, lifts r:T→X of the
given U→X. Associate r^*E. If r,r′ are two lifts, their pair
maps T to a finite diagonal neighbourhood: the diagonal ideal
pulls back into J, some power of which is zero. The
stratification gives r′^*E→r^*E. Order compatibility removes
the choice of nilpotence bound; the three-lift identity gives
the descent cocycle. These modules glue to a finite locally
free E_T.

Pullback along a site morphism gives the corresponding
construction on its source. Choosing the pulled-back lifts
gives the crystal isomorphism; the same cocycle proves
independence and composition.

Conversely, evaluate a finite locally free crystal on X.
On each finite diagonal neighbourhood the two projections to X
and the crystal pullback maps give the transport. The triple
diagonal gives the cocycle, the diagonal gives the identity,
and transitions give compatibility of orders.

Locally on any site object choose a lift to X. The crystal
property identifies its value with the lift of E_X; hence the
constructions are inverse. The same argument identifies
morphisms with morphisms compatible with transport.

This proves CI-4's coefficient-category mechanism from formal
smoothness and ordinary sheaf descent. It does not prove a
cohomological comparison of topoi.

## 10. CI-5 and CI-6: named deep inputs

### 10.1. CI-5

The bridge from site cohomology to the explicit completed
nerve is the classical infinitesimal-cohomology comparison
attributed in the packet to Grothendieck's 1968 theory of
crystals. In the packet's scope—S locally Noetherian over Q,
X/S smooth separated of finite type, and finite locally free
crystal coefficients—this remains a named external input.

The packet cites Theorem 4.1 and later sections. Their exact
printed statements and numbering have not been checked by
this worker. Site cohomology has not been identified with the
completed stratified complex merely by invoking CI-4.

Once that input is supplied at the stated scope, (7.4) proves
the second comparison with de Rham cohomology for the specified
factorial-free map. Properness is not needed in this argument
or in the stated input hypotheses.

### 10.2. CI-6

For the packet's proper embeddable Y, the comparison

\[
H^i((Y/k)_{\rm inf},O)
\simeq H^i_{\rm et}(Y,\mathbf F_p)\otimes_{\mathbf F_p}k
\]

is treated as the named Witt-length-one case of Ogus's
comparison. Its theory and its exact Corollary 4.7
specialization have not been reconstructed or source-verified.

For an elliptic curve over algebraically closed k, the stated
dimension consequence reduces to these additional familiar
facts:

- the Artin–Schreier exact sequence
  0→F_p→O→(F−1)O→0 on the étale site;
- equality of étale and Zariski cohomology for the
  quasi-coherent structure sheaf, giving H^0(O)=k, H^1(O)=k,
  and vanishing above degree one;
- nonzero semilinear Frobenius on H^1(O) for an ordinary
  elliptic curve, and zero Frobenius for a supersingular one;
- the standard de Rham dimension theorem for a smooth proper
  genus-one curve, giving 1,2,1.

For the Artin–Schreier step, F−1:k→k is surjective. On
one-dimensional H^1(O), in the ordinary case it is
z↦a z^p−z with a≠0, which is surjective over algebraically
closed k and has an F_p-kernel of dimension one. In the
supersingular case it is −1 and is bijective. The long
exact sequence therefore gives étale F_p dimensions 1 in
degree zero, respectively 1 or 0 in degree one, and zero
in degrees at least two. Tensoring with k and invoking
the specified Ogus input gives CI-6's infinitesimal
cohomology dimensions.

The Frobenius characterization and smooth proper curve
de Rham theorem have been named as classical inputs;
their surrounding theories are not being presented as
fresh proofs.

## 11. Frozen reconstruction conclusions

Before source-proof exposure this derivation establishes:

1. An actual inverse-limit sheaf bicomplex with explicit
   order shifts and an unconditional bounded-below
   augmented-total quasi-isomorphism.
2. An unconditional spectral sequence with vertical-cohomology
   cosimplicial coefficients W^{•,q}.
3. Explicit finite-level base-change and completeness hypotheses
   producing its stratified-coefficient form and single-row
   consequence.
4. The factorial-free wedge cochain map, its finite-order
   factorization, continuity, and integrability check.
5. A direct proof that this particular map is a
   quasi-isomorphism for smooth X over a locally Noetherian
   rational base with finite locally free stratified coefficients.
6. The crystal/stratification coefficient-category mechanism,
   with the separate boundary before the named deep site
   comparison theorems.

The file is to be hashed immediately after writing and sent
to the parent as the frozen statement-only reconstruction.
Subsequent source verification must be recorded separately
and must not be retroactively described as part of this
unexposed derivation.

