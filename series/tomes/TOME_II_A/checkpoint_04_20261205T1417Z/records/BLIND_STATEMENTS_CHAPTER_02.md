# Chapter 2: statement-only reconstruction packet

**FROZEN STATEMENT EXTRACTION — 5 December 2026.**

Independent reconstruction may use this file. No original source proof or approach is included. This freeze covers statements and explicit source questions, not mathematical acceptance.

This file contains definitions, mathematical statements and explicit scope questions, without proofs, proof outlines or proposed methods. The extractor has read source proofs and cannot count as a blind re-prover. Source identities, version relationships, earlier checks, attribution candidates and row-specific destinations are recorded separately. Presence here does not certify an assertion.

The intake contains all 189 physical rows of INVENTORY_CHAPTER02_RAW_SCOPE.tsv: all 144 current Chapter 2 routes, all 34 mandatory Chapter 1 carryovers, all 24 unit2 ledger outputs, the five canonical theorem environments, all unit2 idea/finding rows and matching top-level versions. Additional inline assertions are individually named. Repeated mathematical targets retain every physical source identity in the separate map.

## 0. Conventions

Rings are commutative with identity. Schemes and tests are classical unless derived objects are explicitly specified. A quasi-coherent module has no finiteness or flatness condition unless stated.

**Ordinary sites.** A small test for $X/S$ is a nilpotent closed immersion $U\hookrightarrow T$ of $S$-schemes with $U\subseteq X$ open. A big test permits an arbitrary $X$-scheme $U$. Coverings are induced by open coverings of $T$. A quasi-coherent ordinary crystal assigns a quasi-coherent module $E_T$ to every test, with ordinary tensor pullback isomorphisms $h^*E_T\simeq E_{T'}$ for maps $h:T'\to T$, satisfying composition. No divided powers occur in this definition. “Coherent on $X$” refers to $E_X$, “flat on $X$” to flatness over $\mathcal O_X$, and “flat-valued” to flatness on every test.

**Stratifications.** On an affine chart $R\to A$, put
\[
 P^a_n=A^{\otimes_R(a+1)}/J_a^{n+1},\qquad
 J_a=\ker(A^{\otimes_R(a+1)}\longrightarrow A).
\]
An ordinary stratification on $M$ is a compatible family $\epsilon_n:p_1^*M\to p_0^*M$ on all finite first diagonal neighborhoods, equal to the identity on the diagonal and satisfying $\epsilon_{01}\epsilon_{12}=\epsilon_{02}$ on finite triple diagonal neighborhoods. Use affine charts and their compatible restrictions when the morphism is nonseparated. A horizontal morphism commutes with every $\epsilon_n$.

**Actual completions for CI.** All CI limits are inverse limits in sheaves of modules on the indicated Zariski space, not limits in quasi-coherent modules or pro-categories. All totalizations are direct-sum totalizations; bounded-below vertical degree gives finitely many summands per total degree. Hypercohomology is for complexes of additive sheaves with the indicated base action.

For a stratified module $V$, its completed stratification complex is locally
\[
 C^a_{\rm str}(V)=\varprojlim_n(P^a_n\otimes_{A,0}V).
\]
Cofaces pull back along deletion of a vertex and use $\epsilon$ to return coefficients to vertex zero; the differential is their alternating sum. Define
\[
 H^i_{\rm str}(X/S,V)=\mathbb H^i(X,C^\bullet_{\rm str}(V)).
\]
This notation alone does not identify these groups with infinitesimal-site cohomology.

**Frobenius division.** For a characteristic-$p$ base, put $X^{(n)}=X\times_{S,F_S^n}S$ and $F_n:X^{(n)}\to X^{(n+1)}$ for relative Frobenius. An $F$-divided module is a sequence of quasi-coherent modules $M_n$ with isomorphisms $F_n^*M_{n+1}\simeq M_n$; morphisms commute with these. A ring map $A\to B$ is pure when $N\to B\otimes_A N$ is injective for every $A$-module $N$.

## I. Cohomology carryovers with explicit realizations

### CI-1a. Actual completed formalization and total comparison

Let $X/S$ be a scheme morphism and $M^\bullet$ a bounded-below complex of $\mathcal O_X$-modules whose differentials are $S$-linear differential operators of finite order. Locally put
\[
 Q^a_n(M)=P^{a+1}_n\otimes_{A,a+1}M,\qquad
 \widehat Q^a(M)=\varprojlim_nQ^a_n(M).
\]
There are $a+2$ vertices; the last carries the coefficient. Horizontal cofaces insert $1$ among the first $a+1$ algebra vertices, leaving the coefficient vertex fixed. For an order-$r$ operator $D:M\to N$, use the inverse-limit map induced by
\[
 Q^a_{n+r}(M)\longrightarrow Q^a_n(N),\qquad
 (a_0\otimes\cdots\otimes a_a)\otimes m
 \longmapsto(a_0\otimes\cdots\otimes a_a)\otimes D(m).
\]
With horizontal alternating differential and total differential $d_h+(-1)^a d_v$, the augmentation $m\mapsto1\otimes m$ defines a natural quasi-isomorphism
\[
 M^\bullet\longrightarrow\operatorname{Tot}\widehat Q^\bullet(M^\bullet)
\]
of additive-sheaf complexes and hence an isomorphism on hypercohomology.

Source IDs: old CI-1; CL-SA15-185; SA15-210. This fixes an actual realization; no tensor/limit/cohomology interchange is included.

### CI-1b. Vertical-cohomology spectral sequence and its specified coefficient form

In CI-1a set $W^{a,q}=\mathcal H^q(\widehat Q^a(M^\bullet))$, with induced cosimplicial maps. There is a convergent spectral sequence
\[
 E_2^{i,q}=\mathbb H^i(X,W^{\bullet,q})
 \Longrightarrow\mathbb H^{i+q}(X,M^\bullet).
\]
Suppose, in addition, that each $V^q=W^{0,q}$ is equipped with an ordinary stratification and isomorphisms
\[
 \alpha^{a,q}:C^a_{\rm str}(V^q)\xrightarrow{\sim}W^{a,q}
\]
compatible with every coface and codegeneracy and with $\alpha^{0,q}$ the identity. Then
\[
 E_2^{i,q}=H^i_{\rm str}(X/S,V^q).
\]
If $V^q=0$ except for $q=q_0$, the conclusion is
\[
 \mathbb H^n(X,M^\bullet)\simeq
 H^{n-q_0}_{\rm str}(X/S,V^{q_0}).
\]
The stratifications and $\alpha$ are explicit additional data here.

Source IDs: CL-SA15-185; CL-SA15-186; SA15-211; SA15-212; old CI-1.

### CI-1Q. The separate historical cohomology/base-change question

Identify hypotheses under which formal-diagonal transports induce ordinary stratifications on the $V^q$ above and under which actual completed tensor pullbacks of $V^q$ identify with $W^{a,q}$. Assess the recorded suggestion that flatness of $X/S$ suffices at an explicitly stated coefficient, finiteness and completion scope. CI-1a and CI-1b do not assert this sufficiency or postulate a comparison map by interchanging tensor product and inverse limit.

Source IDs: CL-SA15-186; SA15-211; cote7/012. This is a question, not an accepted theorem.

### CI-2. Continuous formal Poincare comparison and denominator failures

Let $A$ be a $\mathbb Q$-algebra, $E$ a finite projective $A$-module and $d\geq0$. The continuous relative de Rham complex of $A[[u_1,\ldots,u_d]]$ with coefficients $E$, differentiating only in the $u$ variables, has cohomology $E$ in degree zero and zero above it. Constants induce a quasi-isomorphism.

If $S$ is locally Noetherian over $\mathbb Q$, $X/S$ is smooth and $E$ is finite locally free and stratified, then $\widehat Q^0(E\otimes\Omega^\bullet_{X/S})$, with the prolonged connection differential, has sole cohomology $E$ in degree zero with its original stratification. The corresponding higher-$a$ identifications agree with the completed stratification complexes in CI-1b.

Over $\mathbb F_p[[u]]$, $u^p$ is nonconstant horizontal and $u^{p-1}du$ is not exact. Over $\mathbb Z[[u]]$, the latter cohomology class is nonzero and killed by $p$. On the polynomial line,
\[
 H^0_{\rm dR}(\mathbb F_p[t]/\mathbb F_p)=\mathbb F_p[t^p],
 \qquad
 H^1_{\rm dR}(\mathbb F_p[t]/\mathbb F_p)=
 \mathbb F_p[t^p]t^{p-1}dt.
\]
Sources: old CI-2; CL-SA15-187; SA15-214; SA15-215.

### CI-3. Chain map on the actual completed stratification complex

For $X/S$ arbitrary and $E$ finite locally free and stratified, let $\nabla$ denote the induced integrable connection. After transporting coefficients to vertex zero, the affine degree-$a$ formula is
\[
 (a_0\otimes\cdots\otimes a_a)\otimes e
 \longmapsto a_0e\otimes da_1\wedge\cdots\wedge da_a.
\]
It kills $J_a^{a+1}$ and extends continuously from $C^a_{\rm str}(E)$ to the discrete module $E\otimes\Omega^a_{X/S}$. The maps glue and form a natural cochain map to $(E\otimes\Omega^\bullet_{X/S},\nabla)$, with no factorial factor. They induce
\[
 H^i_{\rm str}(X/S,E)\longrightarrow H^i_{\rm dR}(X/S,E).
\]
No general injectivity or surjectivity is asserted. In the smooth locally Noetherian rational-base setting of CI-2 the map is a quasi-isomorphism.

Source: old CI-3; canonical transport lines501–532.

### CI-4. Smooth ordinary coefficient comparison

For $X/S$ smooth, restriction from finite locally free ordinary infinitesimal crystals to finite locally free ordinary stratified $\mathcal O_X$-modules is an equivalence, including morphisms. This alone is not a cohomology comparison.

Sources: old CI-4; CL-SA15-076; CL-SA15-223.

### CI-5. Smooth rational cohomology comparison

If $S$ is locally Noetherian over $\mathbb Q$, $X/S$ is smooth separated of finite type and $E$ is a finite locally free ordinary crystal, then
\[
 H^i((X/S)_{\rm inf},E)\simeq
 H^i_{\rm str}(X/S,E_X)\simeq
 \mathbb H^i(X,E_X\otimes\Omega^\bullet_{X/S}).
\]
Properness is not assumed.

Sources: CLASSICAL:GROTH_CRYSTALS:4.1; thm:infinitesimal-de-rham-Q; old CI-5.

### CI-6. Ordinary cohomology at Witt length one

Let $k$ be algebraically closed of characteristic $p>0$, and $Y/k$ proper and embeddable as a closed subscheme of a smooth $k$-scheme. Then
\[
 H^i((Y/k)_{\rm inf},\mathcal O)
 \simeq H^i_{\rm et}(Y,\mathbb F_p)\otimes_{\mathbb F_p}k.
\]
For an elliptic curve the dimensions are $1$ in degree zero, $1$ or $0$ in degree one according as it is ordinary or supersingular, and zero in degrees at least two. The de Rham dimensions are $1,2,1$ in degrees $0,1,2$ for either type. For an ordinary abelian variety of dimension $g$, the ordinary infinitesimal dimensions are $\binom gi$ for $0\leq i\leq g$ and zero above $g$.

Sources: CLASSICAL:OGUS1975:4.7:n1; old CI-6; field component of CL-SA15-188. Finite-Witt and completed-Witt claims are separate.

## II. Ordinary coefficient categories

### OC-1. Coherent comparison on all tests

Let $S$ be locally Noetherian and $X/S$ flat and locally of finite presentation. Restriction is an equivalence between quasi-coherent ordinary crystals whose value on $X$ is coherent and coherent ordinary stratified modules. This holds on small and big sites with arbitrary, possibly non-Noetherian tests. Coefficients need not be flat; characteristic is unrestricted; separatedness is unnecessary. Every test value is locally finitely presented and is coherent on Noetherian tests.

Sources: expanded thm-oc-coherent; ORDINARY:POSTED:A; WB-0067.000; thm:ordinary-comparison. All version rows remain distinct.

### OC-2. Flat comparison and automatic flatness

Under OC-1's geometric hypotheses, restriction is an equivalence between quasi-coherent ordinary crystals flat on $X$ and flat ordinary stratified modules, with no generation or rank bound. Flatness on $X$ implies flatness on every test. The equivalence holds on both sites with arbitrary tests and restricts to finite locally free coefficients.

Sources: thm-oc-flat; ORDINARY:POSTED:B; ORDINARY:EXPANDED:B; thm:ordinary-comparison.

### OC-3. Faithfulness and arbitrary-source horizontal Hom

Under OC-1's geometric hypotheses, for quasi-coherent ordinary crystals $E,F$ with $F_X$ coherent, evaluation gives an injection
\[
 \operatorname{Hom}_{\rm Crys}(E,F)\longrightarrow
 \operatorname{Hom}_{\mathcal O_X}(E_X,F_X).
\]
If $F_X$ is coherent or flat, restriction gives a bijection
\[
 \operatorname{Hom}_{\rm Crys}(E,F)\xrightarrow{\sim}
 \operatorname{Hom}_{\rm Strat}(E_X,F_X).
\]
The source $E$ is unrestricted. Both sites and all tests are included.

Sources: prop-oc-faithfulness; cor-oc-horizontal-hom; ORDINARY:EXPANDED:HOM.

### OC-4. Coherent local freeness and comparison over every field

For every field $k$ and every $k$-scheme $X$ locally of finite type, coherent ordinary stratified modules are locally free of finite rank; quasi-coherent ordinary crystals coherent on $X$ are finite locally free on all tests; and restriction is an equivalence of these coherent categories. Smoothness, reducedness, perfection and $F$-purity are not hypotheses.

Sources: cor-oc-field; CLASSICAL:TZ:6.8; DE-E2-coherent-any-field. Earlier characteristic-zero-only statements are weaker versions.

### OC-5. Completed augmented Cech exactness

Let $R$ be Noetherian, $A$ a flat finitely presented $R$-algebra, $B$ a Noetherian $R$-algebra, $I\subset B$ nilpotent, $C=B/I$, and $a:A\to C$. Put
\[
 D^q=B\otimes_R A^{\otimes_R(q+1)},\quad
 J_q=\ker(D^q\to C),\quad
 P^q=\varprojlim_nD^q/J_q^n.
\]
The map to $C$ uses $a$ on all $A$ factors. Cofaces insert $1$. For every $B$-module $N$ the alternating augmented complex
\[
 0\longrightarrow N\longrightarrow P^0\otimes_BN
 \longrightarrow P^1\otimes_BN\longrightarrow\cdots
\]
is exact; its first arrows give an equalizer. Source: lem-oc-cech.

### OC-6. Completed graph Tor statement

Let $R$ be Noetherian, $P=R[t_1,\ldots,t_d]$, $A=P/I$ flat over $R$, and $Q=\widehat P_I$. Let $C$ be the completion of $P\otimes_RP$ along the diagonal copy of $\operatorname{Spec}A$, with maps $p_1,p_2:Q\to C$. If a finite $Q$-module $N$ has an isomorphism
\[
 C\otimes_{Q,p_1}N\simeq C\otimes_{Q,p_2}N,
\]
then $A\otimes_Q^{\mathbf L}N$ is concentrated in degree zero and equals $N/IN$. No cocycle hypothesis is imposed. Source: lem-oc-graph-tor.

### OC-7. Derived completion of stratified data

Let $R$ be Noetherian, $A$ flat finitely presented over $R$, and $M$ a finite $A$-module or an arbitrary flat $A$-module with an ordinary stratification. Write $Q_q=\widehat{A^{\otimes_R(q+1)}}_{J_q}$. For a Noetherian ring $B$, use
\[
 L\Lambda_J(K)=R\varprojlim_n(K\otimes_B^{\mathbf L}B/J^n).
\]
The stratification extends to compatible derived complete descent data on the intrinsic completed diagonal nerve, with degree-zero value $M[0]$, preserving morphisms and recovering the ordinary finite-order data by ordinary reduction. For finite $M$, the value on $Q_q$ is the discrete module $Q_q\otimes_AM$. For arbitrary flat $M$, use the derived complete object associated to the finite-level system $P^q_n\otimes_AM$, without identifying it with an uncompleted infinite tensor product.

Source: STACKS_EXT_01_LIBRARY:lemma-lift-stratification. The category equivalence supplying the derived context is separately stated below.

### OC-8. Frobenius description and purity

Let $S$ have characteristic $p$ and $X/S$ be locally of finite presentation. Quasi-coherent ordinary crystals on either site, with arbitrary tests and coefficients, are equivalent to relative $F$-divided modules, with evaluation $M_0$. Neither $S$ nor $X$ is required to be reduced, Noetherian or flat over the base. If $F_{X/S}$ is pure, restriction also identifies these categories with ordinary stratified quasi-coherent modules. Purity of this first relative Frobenius implies purity of all its base-changed successors.

Sources: thm-oc-frobenius; thm:ordinary-frobenius; ORDINARY:POSTED:FROB.

### OC-9. Pure universal homeomorphisms and stratifications

For any base $S$, let $h:V\to W$ be a finite universal homeomorphism, pure on affine rings, with $V,W$ locally of finite type over $S$. Ordinary pullback is an equivalence of relative ordinary stratified quasi-coherent-module categories, with arbitrary coefficients.

Source: expanded lem-oc-flat-homeomorphism. The earlier finite faithfully flat field version is retained as a specialization.

### OC-10. Universal homeomorphisms and F-division

Over any characteristic-$p$ base $S$, pullback along a finite universal homeomorphism between locally finitely presented $S$-schemes is an equivalence on relative $F$-divided quasi-coherent modules, with arbitrary coefficients.

Source: expanded lem-oc-homeomorphism.

### OC-11. Relative cuspidal comparison and explicit examples

Let $S$ have characteristic $p$, and $f:Y\to X$ be a finite universal homeomorphism between locally finitely presented $S$-schemes. If $F_{Y/S}$ is pure, the ordinary crystal–stratification comparison on $X/S$ is an equivalence for arbitrary quasi-coherent coefficients on either site. Smoothness of $Y/S$ is a sufficient special case.

For every characteristic-$p$ field $k$, this applies to $\operatorname{Spec}k[t^2,t^3]$, although its Frobenius is not pure. Over $k=\mathbb F_p(u)$ it also applies to:

1. $A=k[t^2,t^3,\epsilon]/(\epsilon^2)$. The map $k[z]\to A$, $z\mapsto t^p$, is finite free of rank $2p$, with basis $1,t^{p+1},t^2,\ldots,t^{p-1}$ and their products with $\epsilon$; the middle interval is empty for $p=2$.
2. $A=k[t,\epsilon]/(\epsilon^2,t\epsilon)$. The same map $k[z]\to A$ is pure but not flat. At the origin the ring has dimension one and depth zero.

Sources: expanded prop-oc-cusps; ORDINARY:EXPANDED:CUSP; canonical lines476–556. The earlier perfect-field integral Cohen–Macaulay formulation remains a weaker version.

### OC-12. Nodal families

For every $\mathbb F_p$-algebra $R$, the morphism $\operatorname{Spec}R[x,y]/(xy)\to\operatorname{Spec}R$ is flat and finitely presented, relative Frobenius splits as a module map, and ordinary crystals and stratified modules are equivalent for arbitrary quasi-coherent coefficients on either site.

Sources: cor-oc-node; ORDINARY:NODE.

### OC-13. One Frobenius division is insufficient

For a perfect field $k$ of characteristic $p$, $\mathcal O_{\mathbb P^1_k}(p)$ admits an integrable connection with zero $p$-curvature, but no ordinary stratification.

Sources: ex-oc-one-division; ORDINARY:ONE_DIVISION.

### OC-14. Nonfaithfulness over a non-Noetherian base

Fix $p$, put $R_0=\mathbb F_p[t]$, $V=R_0[t^{-1}]/R_0$, and $R=R_0\ltimes V$ with multiplication $(a,v)(a',v')=(aa',av'+a'v)$. Set $f=x^p-tx$, $A=R[x]/(f)$ and $X=\operatorname{Spec}A$. The ring $R$ is non-Noetherian; $X/R$ is finite free of rank $p$ with complete-intersection fibers. There exists an endomorphism $\delta$ of the structure crystal on either ordinary site such that $\delta^2=0$, $\delta_X=0$ and $\delta\ne0$. On $B=R[x]/(f^2)$ it can be chosen as multiplication by $(0,[t^{-1}])f\ne0$. Thus $1+\delta$ is a nonidentity rank-one crystal automorphism restricting to the identity on $X$. The morphism is defined on all tests.

Sources: thm-oc-counterexample; ORDINARY:POSTED:C.

### OC-15. Nonfaithfulness over a regular base with noncoherent target

Fix $p$, $R=\mathbb F_p[t]$, $V=R[t^{-1}]/R$, $f=x^p-tx$ and $A=R[x]/(f)$. The constant-base crystal $\mathcal N_T=\mathcal O_T\otimes_RV$ receives a nonzero morphism $\delta:\mathcal O\to\mathcal N$ vanishing on $X=\operatorname{Spec}A$. On $B=R[x]/(f^2)$ its value on $1$ can be chosen as $x^p\otimes[t^{-1}]\ne0$. The target $A\otimes_RV$ is neither finite nor flat over $A$. The family is finite free of rank $p$ with complete-intersection fibers. Both sites and all tests are included.

Sources: thm-oc-noetherian-counterexample; ORDINARY:POSTED:D.

### OC-16. Smooth lifted Frobenius over a nilpotent base

Let $S$ have a nilpotent quasi-coherent ideal $\mathfrak a$ containing a prime $p$, let $S_0=V(\mathfrak a)$, and let $\sigma:S\to S$ lift Frobenius of $S_0$. Let $X/S$ be smooth, put $X^{(i)}=X\times_{S,\sigma^i}S$, and let $\Phi:X\to X^{(1)}$ lift relative Frobenius of $X_0/S_0$. Write $\Phi_i$ for its successive base changes. Ordinary quasi-coherent crystals on $X/S$ are equivalent to systems $M_i\in\operatorname{QCoh}(X^{(i)})$, $\Phi_i^*M_{i+1}\simeq M_i$, with evaluation $M_0$. Both sites, arbitrary classical nilpotent tests and arbitrary coefficients are included.

Source: STACKS_EXT_01_LIBRARY:theorem-smooth-lifted-frobenius. This is an ordinary coefficient theorem, not an assertion that the same categories are PD-crystalline.

## III. Site structure, algebraization and cohomological comparisons

### BS-1. Closed immersions and compatible quotient modules

Let $R$ be a ring, $I\subseteq R$ an ideal and $X=\operatorname{Spec}(R/I)$ over $S=\operatorname{Spec}R$. Quasi-coherent ordinary crystals on either site are equivalent to systems of $R/I^n$-modules $M_n$, $n\geq1$, with compatible isomorphisms
\[
 M_{n+1}\otimes_{R/I^{n+1}}R/I^n\simeq M_n.
\]
If $R$ is Noetherian and every $M_n$ is finite, these systems are equivalent to finite modules over $\widehat R_I$. If $k$ is perfect of characteristic $p$, the case $R=W(k)$, $I=(p)$ gives compatible finite $W_n(k)$-modules and finite $W(k)$-modules. The crystals defined by $W(k)$ and $W(k)/p$ have the same value $k$ on $X$ and different values on $W_2(k)$. Multiplication by $p$ on the structure crystal is nonzero but evaluates to zero on $X$.

Sources: canonical lines57–81; CL-SA15-069, whose historical “absolute” notation requires a separately recorded base interpretation.

### BS-2. Unramified stratifications and constant coefficients

If $X/S$ is formally unramified, each finite diagonal neighborhood is the diagonal itself, and every $\mathcal O_X$-module has a unique ordinary stratification. This does not by itself identify all-test crystal values. For any quasi-coherent module $N$ on $S$, ordinary pullback to every test defines a quasi-coherent crystal, without a flatness assumption. For $X=S=\operatorname{Spec}\mathbb Z$, $N=\mathbb Z/p$ is a coherent, nonflat example.

Sources: CL-SA15-075; SA15-105; STACKS_EXT_01_LIBRARY:remark-restriction; canonical lines48–55.

### BS-3. Enlargement of tests and the smooth lifting comparison

If $X/S$ is locally of finite presentation, restriction from big to small quasi-coherent ordinary crystals is an equivalence. Such a crystal is determined locally by its values on tests finitely presented over $S$. When $S$ is locally Noetherian, finite values on these tests imply locally finitely presented values on arbitrary tests.

If $X/S$ is formally smooth, restriction from quasi-coherent ordinary crystals to ordinary stratified quasi-coherent modules is an equivalence. This statement concerns the module category and ordinary pullback; it is not asserted here for an unspecified category fibered over schemes.

Sources: STACKS_EXT_01_LIBRARY:lemma-test-enlargement, remark-formally-smooth-comparison; CL-SA15-076; CL-SA15-223; SA15-106.

### BS-4. Fixed-base nilpotent invariance of coefficients

Let $i:X_0\hookrightarrow X$ be a nilpotent closed immersion of $S$-schemes. Pullback gives an equivalence between their quasi-coherent ordinary infinitesimal crystal categories, for either site. Its finite locally free restriction is an equivalence. The base $S$ stays fixed.

Sources: CL-SA15-100; SA15-121. Cohomological nilpotent invariance is separately BC-4 and the scope question HQ-4.

### BS-5. Algebraization on an existing proper scheme

Let $(R,I)$ be a Noetherian adic ring complete for the $I$-adic topology, let $X$ be proper over $\operatorname{Spec}R$, and put $X_n=X\times_RR/I^{n+1}$. Coherent $\mathcal O_X$-modules with ordinary stratification relative to $R$ are equivalent to compatible systems of coherent $\mathcal O_{X_n}$-modules with ordinary stratification relative to $R/I^{n+1}$. Morphisms and every finite-order transport isomorphism are included. An actual proper $X$ is a hypothesis; this does not assert existence of an algebraization of an arbitrary formal lift.

Sources: CL-SA15-101; SA15-122; LINK058.

### BS-6. Conservative ordinary-topos points

For every test $(U,T)$ of the small ordinary infinitesimal site and every point $t\in T$, the functor
\[
 E\longmapsto(E_T)_t
\]
on sheaves of sets is the inverse-image functor of a point of the infinitesimal topos. The family of all these points is conservative. This does not classify all points of that topos or all the other topoi in the historical diagram.

Sources: CL-SA15-088; SA15-1; Liu Remark2.2.

### BC-1. A cover of the terminal sheaf and its completed nerve

Let $i:X\hookrightarrow Y$ be a closed immersion over $S$, with $Y/S$ smooth, and let $Y_n$ be the finite neighborhoods defined by $\mathcal I^{n+1}$. In the ordinary infinitesimal topos, the sheaf of maps from a test to some $Y_n$, compatible with the map of its closed part to $X$, maps epimorphically to the terminal sheaf. Its $(q+1)$-fold fiber product is represented by the filtered system of finite neighborhoods of the simultaneous copy of $X$ in $Y^{q+1}_S$. This describes a cover of the terminal sheaf; it does not assert a final object of the test category.

For a coefficient sheaf $F$ for which the finite-neighborhood evaluations are acyclic on affine charts and their inverse systems have vanishing higher derived inverse limits on those charts, the associated completed Cech–Alexander complex computes $R\Gamma_{\rm inf}(X/S,F)$. These are explicit cohomological hypotheses, not a consequence of a formal expression for a nerve alone.

Sources: CL-SA15-225; CL-SA15-226; SA15-252; canonical lines558–584.

### BC-2. Smooth ambient de Rham computation with crystal coefficients

Let $Y/S$ be smooth, $i:X\hookrightarrow Y$ a closed immersion, and $X$ a scheme of characteristic zero. Let $F$ be a quasi-coherent ordinary infinitesimal crystal on $X/S$. Put
\[
 \widehat F=\varprojlim_n F_{Y_n}.
\]
The crystal transports induce the compatible connection differential on
$\widehat F\otimes_{\mathcal O_Y}\Omega^\bullet_{Y/S}$, and there is a canonical isomorphism
\[
 R\Gamma_{\rm inf}(X/S,F)\simeq
 R\Gamma(Y,\widehat F\otimes_{\mathcal O_Y}\Omega^\bullet_{Y/S}).
\]
Limits are sheaf limits. This is the general-crystal statement of Liu Corollary11.13; “quasi-coherent module on the site” in its convention means a locally quasi-coherent crystal. The induced-from-an-ambient-stratified-module theorem is the separate Theorem11.2(b).

At the narrower locally Noetherian characteristic-zero scope with $F=\mathcal O$, the complex is the ordinary formal completion of $\Omega^\bullet_{Y/S}$ along $X$ and is independent of the chosen smooth embedding.

Sources: LIT:LIU:11.2; CR25; canonical lines586–630; CL-SA15-237.

### BC-3. Complex singular cohomology

For a scheme $X$ locally of finite type over $\mathbb C$, ordinary infinitesimal structure-sheaf cohomology is canonically isomorphic to singular cohomology of $X^{\rm an}$ with coefficients $\mathbb C$. Smoothness and properness are not hypotheses in the cited theorem.

Sources: LIT:LIU:14.1; ASSESSMENT:MP-SA15-81; Liu Theorem14.1.

### BC-4. Fixed-base nilpotent invariance of rational cohomology

Let $S$ be Noetherian of characteristic zero, let $X_0\hookrightarrow X$ be a nilpotent closed immersion of finite-type $S$-schemes, and assume locally the smooth-ambient embeddings used in BC-2. The natural map on ordinary infinitesimal structure-sheaf cohomology is an isomorphism. The same coefficient statement holds for a quasi-coherent crystal and its pullback within the scope of BC-2.

For $S=\operatorname{Spec}\mathbb Q$, both $\operatorname{Spec}\mathbb Q$ and $\operatorname{Spec}\mathbb Q[\epsilon]/(\epsilon^2)$ have infinitesimal cohomology $\mathbb Q$ in degree zero and zero above it. For the latter, the ambient complex is
\[
 \mathbb Q[[z]]\xrightarrow d\mathbb Q[[z]]\,dz.
\]
Changing $S$ to a nilpotent subscheme is a different operation and is not included.

Sources: CL-SA15-235; canonical lines632–650; Liu Corollary11.9. The broader indexed formulation is retained separately in HQ-4.

### BC-5. Hodge-completed derived de Rham and ambient completion

Let $R\to A$ be a finite-type map of Noetherian $\mathbb Q$-algebras. Let $\widehat{\mathrm{dR}}_{A/R}$ be derived de Rham cohomology, formed using a simplicial polynomial resolution and completed in the Hodge filtration. Choose a polynomial $R$-algebra $P$ of finite type surjecting to $A$, with kernel $I$. There is an equivalence of underlying derived $R$-algebras
\[
 \widehat{\mathrm{dR}}_{A/R}\simeq\widehat{\Omega^\bullet_{P/R}}_I.
\]
Its Hodge graded terms are $\bigwedge^jL_{A/R}[-j]$. Agreement of the underlying algebras does not identify their two filtrations.

Source: LIT:BHATT:4.10; Bhatt Theorem4.10; canonical lines684–712.

### BC-6. Flat ordinary completed tensor nerve

Let $R\to A$ be flat and finitely presented between Noetherian $\mathbb Q$-algebras. Completion in each cosimplicial degree is along the kernel of multiplication to $A$. Then
\[
 R\Gamma_{\rm inf}(\operatorname{Spec}A/\operatorname{Spec}R,\mathcal O)
 \simeq\operatorname{Tot}
 \left(A\longrightarrow\widehat{A\otimes_RA}
 \longrightarrow\widehat{A\otimes_RA\otimes_RA}\longrightarrow\cdots\right),
\]
with differential the alternating sum of insertions of $1$. The tensor powers are ordinary; the completion is required.

Source: LIT:BHATT:4.19; canonical lines725–745.

### BC-7. Two completed-nerve computations

If $A/R$ is finite étale faithfully flat, the uncompleted tensor conerve totalizes to $R$, whereas its completion along multiplication is the constant cosimplicial algebra $A$ and totalizes to $A$.

For $A=\mathbb C[t,t^{-1}]$, the element
\[
 \log(t_1/t_0)=\sum_{n\geq1}\frac{(-1)^{n+1}}n
 \left(\frac{t_1-t_0}{t_0}\right)^n
\]
in the completed double product is a cocycle, maps to $dt/t$ under CI-3 and represents a nonzero class. The degree-one infinitesimal/de Rham cohomology is one-dimensional over $\mathbb C$.

Source: canonical lines747–768; CR25.

### BC-8. Integral ordinary infinitesimal comparison over W(k)

Let $k$ be algebraically closed of characteristic $p$, let $X/k$ be smooth and proper, and put $W=W(k)$. Form the ordinary infinitesimal site from nilpotent thickenings over $\operatorname{Spec}W$, without divided powers. Let continuous étale cohomology mean
\[
 R\Gamma_{\rm et}(X,\mathbb Z_p)=
 R\varprojlim_nR\Gamma_{\rm et}(X,\mathbb Z/p^n).
\]
The indexed assertion is a natural integral isomorphism, for every $i$,
\[
 H^i((X/W)_{\rm inf},\mathcal O)\simeq
 H^i_{\rm et}(X,\mathbb Z_p)\otimes_{\mathbb Z_p}W,
\]
with ordinary tensor product and including $p$-power torsion. This is not a rational-only assertion.

Source: E:RESEARCH_SA15:thm:DE-inf, library229.115; native statement D.tex:781–789, cleaned and integration witnesses separately retained. Finite-Witt transition compatibility, ordinary-site versus derived-limit realization, and the historical Spec/Spf reading are not assumed by notation; they are part of the mathematical comparison to be checked.

### BC-9. Finite-Witt comparison at its embedding scope

Let $k$ be algebraically closed of characteristic $p$, $n\geq1$, $S=\operatorname{Spec}W_n(k)$, and $Y/k$ proper and embeddable in a smooth $W_n(k)$-scheme. There are natural isomorphisms
\[
 H^i_{\rm et}(Y,\mathbb Z/p^n)\otimes_{\mathbb Z/p^n}W_n(k)
 \xrightarrow{\sim}H^i_{\rm et}(Y,\underline{W_n(k)})
 \xrightarrow{\sim}H^i((Y/S)_{\rm inf},\mathcal O).
\]
The middle coefficient sheaf is constant. This is the finite-$n$ statement of Ogus Corollary4.7, printed p.314. No transition-in-$n$ compatibility beyond that exact displayed statement is imported here; the integral comparison in BC-8 has its own obligation.

### PD-1. Integral Chern vanishing for locally free PD crystals

Let $k$ be perfect of characteristic $p>0$, $W=W(k)$ and $X$ a smooth $k$-variety. For a finite locally free crystal $E$ on the PD-crystalline site of $X/W$,
\[
 c_i^{\rm crys}(E_X)=0\quad\text{in }H^{2i}_{\rm crys}(X/W)
 \qquad(i\geq1).
\]
In particular a line bundle arising in this precise way has zero first integral crystalline Chern class. This does not assert the historical converse or replace a PD crystal by an ordinary stratification.

Sources: CL-SA15-002; supplied Esnault–Shiho main theorem. The ambiguous historical coefficient/topos formulation is HQ-1.

## IV. Differential operators and singular models

### DO-1. Differential smoothness and ordinary D-modules

Suppose $X/S$ is locally of finite type and differentially smooth: $\Omega^1_{X/S}$ is locally projective and the canonical map
\[
 \operatorname{Sym}_{\mathcal O_X}\Omega^1_{X/S}
 \longrightarrow\bigoplus_{n\geq0}\mathcal J^n/\mathcal J^{n+1}
\]
is an isomorphism for the diagonal ideal $\mathcal J$. Then the principal-parts modules $\mathcal P^n_{X/S}$ are finite locally free. Put
\[
 \mathcal D_{X/S}=\varinjlim_n
 \mathcal H\!om_{\mathcal O_X}(\mathcal P^n_{X/S},\mathcal O_X)
\]
with its usual differential-operator multiplication. Ordinary stratifications on an arbitrary $\mathcal O_X$-module are equivalent to left $\mathcal D_{X/S}$-actions extending its given scalar action. Formal smoothness implies differential smoothness, but the converse is not asserted and is false in general. Differential smoothness alone is not a local lifting assertion for crystals.

Source: mandatory STACKS_EXT_01_LIBRARY:remark-differential-operators, EGAIV16.10 and BerthelotII4.1.1–4.1.3.

### DO-2. Integrable derivations and the operator symbol algebra

For a $k$-algebra $A$, a Hasse–Schmidt integral of a derivation $\delta$ is a sequence of $k$-linear maps $D_n:A\to A$ with $D_0=1$, $D_1=\delta$ and $D_n(ab)=\sum_{i+j=n}D_i(a)D_j(b)$. Write $\operatorname{IDer}_k(A)$ for the integrable derivations. If $\operatorname{Der}_k(A)$ is finite projective, the following are equivalent:
\[
 \theta:\operatorname{gr}\operatorname{Diff}_{A/k}
 \xrightarrow{\sim}(\operatorname{Sym}\Omega_{A/k})^*_{\rm gr};
 \qquad
 \vartheta:\Gamma_A\operatorname{IDer}_k(A)
 \xrightarrow{\sim}\operatorname{gr}\operatorname{Diff}_{A/k};
 \qquad
 \operatorname{IDer}_k(A)=\operatorname{Der}_k(A).
\]
Here $\theta$ is the iterated-commutator symbol map; $\vartheta$ sends the $n$th divided power of $\delta$ to the order-$n$ symbol of $D_n$ for any Hasse–Schmidt integral. If $\Omega_{A/k}$ is finite projective and $A/k$ is differentially smooth, all three conditions hold.

Source: Narvaez-Macarro Theorem2.14 and Corollary2.16, pp.3008–3009, currently opened primary PDF. This supplies the remaining operator-symbol component of the mandatory composite row.

### DD-0. Derived differential-operator conventions

For complexes $M,N$ over a $k$-algebra $R$, let $F\to M$ be semiprojective and $N\to J$ semiinjective as $R$-complexes. The complex of operators of order at most $r$ from $F$ to $J$ uses that same order bound in every cochain degree, with differential $d_Jf-(-1)^{|f|}fd_F$. Define $\mathsf RD_{R\mid k}(M,N)$ by the union over finite $r$. When its derived endomorphisms are used as an algebra below, fix one of the source's compatible differential graded algebra models. A supported complex means that all its cohomology modules are set-theoretically supported on the specified closed subset.

### DD-1. The complex affine generator

Let $R$ be a reduced affine algebra of finite type over $\mathbb C$, with a presentation $R=S/I$ where $S$ is smooth over $\mathbb C$. Let $D_S$ be the ordinary operator ring, $P_X=R\otimes_SD_S$ as a right module and
\[
 \mathcal E_X=R\operatorname{End}_{D_S}(P_X).
\]
Then $P_X$ is a compact generator of the derived category of right $D_S$-modules supported on $V(I)$, that category is equivalent to derived right modules over $\mathcal E_X$, and $H^0(\mathcal E_X)$ identifies with the ordinary differential-operator ring of $R$.

Source: LIT:YANG:1.1; canonical lines994–1011. The opposite-side convention must be preserved in the actual Morita functor.

### DD-2. Hypersurface and nodal Ext computations

Let $S$ be smooth over a characteristic-zero field, $D=D_{S/k}$, and $f\in S$ a non-zero-divisor. Set $P=(S/(f))\otimes_SD$. For a right $D$-module $N$,
\[
 R\operatorname{Hom}_D(P,N)\simeq[N\xrightarrow{\cdot f}N]
\]
in degrees zero and one. A differential graded endomorphism model of $P$ has underlying terms $D,D\oplus D,D$ in degrees $-1,0,1$ and differentials
\[
 a\longmapsto(fa,af),\qquad(\alpha,\beta)\longmapsto\alpha f-f\beta.
\]
Its product is composition on the two-term resolution and
\[
 H^1R\operatorname{End}_D(P)=D/(fD+Df).
\]

For $S=\mathbb C[x,y]$, $f=xy$ and the right module $N=\mathbb C[x,v]$ with actions $x$, $-\partial_x$, $\partial_v$, $v$ for $x,\partial_x,y,\partial_y$, respectively,
\[
 \operatorname{Ext}^0_D(P,N)=\mathbb C[x],\quad
 \operatorname{Ext}^1_D(P,N)=\mathbb C[v],\quad
 \operatorname{Ext}^j_D(P,N)=0\ (j>1).
\]
Source: canonical lines1013–1054; CR24.

### DD-3. Derived D-modules and the relative de Rham stack

Let $S$ be an underived Noetherian scheme and $X\to Y$ a separated finite-Tor-amplitude morphism between underived finite-type separated $S$-schemes. On the site of underived finite-type separated $S$-schemes define
\[
 (X/Y)_{\rm dR}(T)=
 \operatorname{Hom}(T_{\rm red},X)
 \times_{\operatorname{Hom}(T_{\rm red},Y)}
 \operatorname{Hom}(T,Y).
\]
Use quasi-coherent complexes and derived pullback to define $\operatorname{QCoh}$ of this presheaf by the limit over all such test maps. The category of modules for the intrinsic derived differential-operator monad $D_{X/Y}$ is equivalent to $\operatorname{QCoh}((X/Y)_{\rm dR})$. For a closed immersion $X\hookrightarrow Y$, this latter category is the limit over finite thickenings, equivalently derived complete modules locally; it is also equivalent to the category of complexes supported on $X$ by the completion/torsion equivalence. No enlargement to spectral test schemes is asserted.

Source: LIT:JIANG:6.3; Jiang Definition6.1, Proposition6.2 and Theorem6.3 in the supplied version.

### DD-4. Perfect supported generator in arbitrary characteristic

Let $k$ be a commutative Noetherian ring, let $S$ be Noetherian and essentially smooth over $k$, and let $M$ be a perfect $S$-complex whose support is $V(I)$. Set $\mathcal E_M=\mathsf RD_{S\mid k}(M,M)$. There are equivalences of derived categories of left modules and, separately, right modules,
\[
 D_I(D_{S/k}\text{-Mod})\simeq D(\mathcal E_M\text{-Mod}),
 \qquad
 D_I(\text{Mod-}D_{S/k})\simeq D(\text{Mod-}\mathcal E_M),
\]
restricting to their perfect subcategories. The left functor is
$\mathsf RD_{S\mid k}(S,M)\otimes_{D_{S/k}}^{\mathbf L}-$ and the right functor is
$-\otimes_{D_{S/k}}^{\mathbf L}\mathsf RD_{S\mid k}(M,S)$.
A Koszul complex on finitely many generators of $I$ is an admissible perfect complex with support $V(I)$, whether or not those generators form a regular sequence.

Source: LIT:DDO:6.3; thm:derived-kashiwara-model; supplied DDO Theorem6.3 at its essentially smooth, perfect-object scope.

### DD-5. Bounded coherent supported category

In DD-4, assume further that $k$ is a Noetherian regular ring containing $\mathbb Q$. Then the bounded derived categories of finitely generated left or right $D_{S/k}$-modules supported on $V(I)$ correspond to perfect left or right $\mathcal E_M$-modules.

Source: LIT:DDO:6.13; supplied DDO Corollary6.13. It does not assert unrestricted boundedness of derived operators for a finite module over a singular base.


## V. Four isolated inline targets

### NF-1. Ordinary Hodge-completed derived de Rham versus the t-scaled complex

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

### NF-2. Unbounded derived relative differential operators over a singular base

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

### NF-3. Full and truncated Kähler de Rham complexes of the rational cusp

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

**Historical convention.** The inherited finding concerns cote 7, scan 036, whose supplied reading uses the full exterior algebra. It is an editorial mathematical correction with no priority claim. The exact convention and any differently posed manuscript comparison must remain separate from this example.

### NF-4. The Legendre connection and characteristic-three p-curvature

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

## VI. Supplementary site statements and explicit source questions

### BS-7. The absolute perfect-field point: specified meaning of absolute

Let $k$ be a perfect field of characteristic $p>0$, and interpret the absolute ordinary infinitesimal site as $(\operatorname{Spec}k/\operatorname{Spec}\mathbb Z)_{\rm inf}$ with the small tests of Section 0. Consider quasi-coherent crystals whose values on the canonical tests $\operatorname{Spec}k\hookrightarrow\operatorname{Spec}W_n(k)$ are finite $W_n(k)$-modules. The proposed equivalence is with compatible finite modules $M_n$ satisfying
\[
 W_n(k)\otimes_{W_{n+1}(k)}M_{n+1}\simeq M_n,
\]
and hence with finite $W(k)$-modules. Evaluation on $k$ is $M\mapsto M/pM$. This is an exact target for checking the recorded absolute assertion, not an identification of an unspecified absolute site by convention.

Source: CL-SA15-069. BS-1 states the separate relative closed-immersion result over $W(k)$.

### BS-8. Lift comparisons and smooth affine formal Frobenius lifts

Let $E$ be an ordinary crystal on $X/S$, $U\hookrightarrow T$ a nilpotent thickening, and $f,g:T\to X$ two $S$-maps agreeing on $U$. Its stratification gives a canonical isomorphism $g^*E_X\simeq f^*E_X$, functorial in $T$, equal to the identity for $f=g$, and transitive for three such maps.

For a precise formal specialization, let $R$ be a Noetherian ring complete for an ideal $I$ containing $p$, let $\sigma:R\to R$ preserve $I$ and induce Frobenius on $R/I$, and let $\mathfrak X=\operatorname{Spf}A$ be affine and smooth over $\operatorname{Spf}R$, with $A$ topologically of finite presentation. Put $\mathfrak X^{(\sigma)}=\mathfrak X\times_{\operatorname{Spf}R,\sigma}\operatorname{Spf}R$. Relative Frobenius on $\mathfrak X_0$ admits a compatible formal lift $\mathfrak X\to\mathfrak X^{(\sigma)}$. For a compatible system of ordinary stratified modules on the reductions of $\mathfrak X^{(\sigma)}$, any two such lifts induce canonically isomorphic pullback systems; the comparisons obey identity and transitivity. No statement about a canonical choice of the lift itself is included.

Sources: CL-SA15-219; SA15-129; SA15-258. The formal Frobenius specialization also has a Chapter 3 destination.

### OC-17. Failure without local finite presentation over an imperfect field

Let $k=\mathbb F_p(z)$ and $K=k^{\rm perf}$. On the ordinary infinitesimal site of $\operatorname{Spec}K/k$ there exists a nonzero endomorphism of the structure crystal whose induced morphism of ordinary stratifications is zero. The morphism $\operatorname{Spec}K\to\operatorname{Spec}k$ is not locally of finite presentation.

Source: the exact example attributed to Tonini–Zhang, Example 6.16, in STACKS_EXT_01:section-counterexamples. This is separate from OC-14 and OC-15.

### PD-2. Restricted nilpotent PD tests

Define a site whose objects are nilpotent thickenings $U\hookrightarrow T$ of opens of $X/S$, together with a PD structure on the ideal which is truncated at some finite divided-power order. Coverings are Zariski coverings of $T$, and arrows preserve the PD structure. The restricted subsite consists of those objects admitting, locally on $T$, an $S$-retraction $T\to U$; a retraction is not part of an object's data.

If $X/S$ is formally smooth, restriction from this site to its restricted subsite induces an equivalence of topoi. If $X$ is a $\mathbb Q$-scheme, forgetting the PD structure identifies these topoi with their ordinary nilpotent-test analogues. These statements concern the specified nilpotent, truncated-PD sites; no comparison with every convention for a crystalline site is implicit.

Sources: CL-SA15-082; SA15-41; literal cote 5, scans 028–029. The two-index nerve claim on scans 030–031 is separately retained as HQ-8.

### PD-3. Smooth PD coefficient comparison and its category boundary

Fix a PD base $(S,I,\gamma)$ on which $p$ is locally nilpotent, and a smooth lifting $Y/S$ of an $S_0$-scheme $X$, where $S_0=V(I)$. Quasi-coherent crystals on the PD crystalline site of $X/(S,I,\gamma)$ correspond to modules on $Y$ with integrable quasi-nilpotent connection, equivalently with the corresponding hyper-PD stratification. Here quasi-nilpotence means that, in étale coordinates, every local section is killed by all sufficiently high mixed iterates of the commuting connection operators. For an immersion into a smooth ambient scheme the corresponding coefficient module is on its PD envelope.

An ordinary crystal restricts to nilpotent PD tests by forgetting the divided powers. This restriction alone asserts neither an equivalence nor essential surjectivity. The distinction between ordinary, PD and hyper-PD stratifications is part of the target.

Sources: CL-SA15-076; STACKS_EXT_01_LIBRARY:remark-divided-power-comparison; Berthelot 1974, IV, Theorem 1.6.5; Berthelot–Ogus 1978, Theorem 6.6 and Corollary 6.8. The mixed-characteristic completed-operator, convergent/isocrystal and log variants in that composite remark are retained under LP-2 and LP-3 for Chapter 3, with their original finiteness and topology requirements.

### DD-6. Derived Frobenius formula with bounded finite source

Let $R$ be a Noetherian $F$-finite ring of characteristic $p>0$ containing a perfect field $k$. For each $e$, write $R_e=R$ with map $R_e\to R$ given by $r\mapsto r^{p^e}$; regard complexes over $R_e$ by restriction. If $M$ has bounded finitely generated cohomology over $R$ and $N\in D(R)$ is arbitrary, there is a natural quasi-isomorphism
\[
 \mathsf RD_{R|k}(M,N)\simeq
 \operatorname*{hocolim}_{e}\mathsf R\operatorname{Hom}_{R_e}(M,N).
\]
It induces the graded bimodule identities
\[
 H^\ast(\mathsf RD_{R|k}(M,N))
 \simeq\varinjlim_e\operatorname{Ext}^\ast_{R_e}(M,N).
\]
The bounded finite source hypothesis is not removed.

Source: arXiv 2610.23778 v2, Theorem 7.1, with the convention in paragraph 2.7; the formula is one component of STACKS_EXT_01_LIBRARY:remark-cohomological-and-pro-comparisons.

### HQ-1. The recorded first-Chern converse

The historical question asks whether vanishing of the first Chern class displayed on cote 5, scan 003 is sufficient for an invertible module to come from the indicated crystalline or stratification topos. The superscript, coefficient group and relevant topos in that passage are not securely identified. PD-1 records a precisely stated necessary condition. No converse to PD-1 is asserted here. A resolution of the historical question must specify these three missing data and distinguish an integral PD crystal from an ordinary crystal or an isocrystal.

Sources: CL-SA15-003; SA15-3.

### HQ-2. Meaning and coefficient convention at the absolute point

The wording “absolute infinitesimal crystal” in CL-SA15-069 must be matched to an actual base and test category. BS-7 fixes $\operatorname{Spec}\mathbb Z$ as a concrete target for that matching; BS-1 over $W(k)$ is not by itself the absolute assertion. “Finite type” must also be compared with the finiteness on canonical Witt tests in BS-7.

### HQ-3. The Witt-base vanishing assertion

The literal cote 7, scan 017 follows an inverse system over $W_n(k)$ and names $\operatorname{Spec}W(k)$ or $\operatorname{Spf}W(k)$, with that reading unresolved. It asserts that the ordinary infinitesimal cohomology of an ordinary abelian variety of dimension $g$ vanishes above $g$. The later curated claim CL-SA15-188 instead says “the indicated Artin base.” These are distinct source versions. CI-6 is the field statement, BC-9 is finite-Witt cohomology under its embedding hypothesis, and BC-8 is the completed/integral claim over $W(k)$. None of these formulations is declared equivalent merely from the wording of the passage.

Sources: CL-SA15-188; SA15-216; SA15-217; MP-SA15-66; supplied 7/017, lines 4 and 11–18.

### HQ-4. Broader nilpotent invariance and comparison of lifting sites

The historical requests include nilpotent invariance of infinitesimal cohomology beyond the rational ambient-completion statement BC-4 and comparison of two proposed lifting sites, with integral, torsion and rational coefficients kept separate. The precise base, coefficient class, topology and comparison maps must be specified before strengthening BS-4 from a coefficient equivalence to a cohomology comparison.

Sources: CL-SA15-235; SA15-234. Weak-formal components have the Chapter 13 destination below.

### HQ-5. Integral models of generic-fibre connections

Characterize generic-fibre connections or higher ordinary stratifications which arise from integral crystals. The source explicitly withdraws unrestricted essential surjectivity. The base, integrality, finiteness, completion and Frobenius conditions are to be specified in Chapter 3; no general characterization is asserted here.

Sources: CL-SA15-107; LINK:58.

### HQ-6. Beyond the verified coefficient categories

The historical extension to arbitrary fibre categories and the removal of smoothness from a connection-only comparison are questions. OC-1 and OC-2 are particular coherent/flat ordinary-module assertions. DO-1 concerns differential smoothness and all ordinary differential operators. Neither is an assertion for every fibre category or for every integrable connection on a singular scheme.

Sources: SA15-106; STACKS_EXT_01:section-scope.

### HQ-7. Classification of points

Determine the points of the connection, stratification, ordinary infinitesimal and PD topoi in the historical comparison diagram. BS-6 gives a conservative family for the specified ordinary site; it is not a classification of all points of all these topoi, nor an identification with Zariski points.

Sources: CL-SA15-088; SA15-1; supplied cote 5, scan 003.

### HQ-8. The two-index PD nerve and its acyclicity claim

On the restricted PD site of PD-2, let $\widetilde X$ denote the sheaf represented by the trivial thickening. For each simplicial degree $a$, form the finite ordinary diagonal neighborhoods of $X$ in $X^{a+1}$, indexed by $n$, and then their universal augmented PD algebras with finite PD truncation indexed by $m$. The recorded assertions identify $\widetilde X^{a+1}$ with the filtered colimit of these represented objects, identify the slice cohomology on a represented test with its Zariski cohomology, and, for affine $X$, assert vanishing of positive cohomology on $\widetilde X^{a+1}$ and identify degree zero with the double inverse limit over $(n,m)$. The resulting cosimplicial ring is claimed to compute the site's cohomology.

These statements are retained as source assertions requiring precise universal PD-envelope and truncation definitions, comparison maps and acyclicity hypotheses. The original slice-cohomology assertion is itself marked “to verify.” BC-1 is the separately qualified ordinary-site statement and does not settle the two-index PD assertions.

Sources: LINK:93; CL-SA15-082; supplied cote 5, scans 030–031.

## VII. Targets retained with later-chapter destinations

These statements remain part of the source reconciliation. Their primary destination is stated separately from Chapter 2's ordinary coefficient claims.

### GM-1. Gauss–Manin connection and cohomology/base-change warning

For smooth morphisms $X\to S\to\operatorname{Spec}k$ with $k$ a field, relative de Rham cohomology has its canonical integrable $k$-connection
\[
 \nabla:R^qf_\ast\Omega^\bullet_{X/S}\to
 \Omega^1_{S/k}\otimes R^qf_\ast\Omega^\bullet_{X/S},
\]
compatible with the usual products and the smooth base-change comparisons where those are defined. A statement that an individual cohomology module commutes with arbitrary base change is additional.

In particular, for $R=k[t]$ and $K=[R\xrightarrow{t}R]$ in degrees $0,1$,
\[
 H^0(K)=0,\qquad
 H^0(K\otimes_R^{\mathbf L}R/(t))=k.
\]
Thus the operation of taking a cohomology module does not commute with this derived base change. In positive characteristic a Gauss–Manin connection need not underlie an ordinary stratification; NF-4 is the explicit elliptic example.

Sources: CLASSICAL:KATZ_ODA:GAUSS_MANIN; canonical section 770–909; CR26. Primary destination: Chapter 11.

### GM-2. Nilpotent p-curvature for the smooth proper curve case

Let $f:X\to S$ be a smooth proper curve over a smooth scheme over a perfect field of characteristic $p$. The Gauss–Manin connection on $H^1_{\rm dR}(X/S)$ has nilpotent p-curvature of exponent at most two: every product of two p-curvature operators is zero. NF-4 supplies a case where one operator is nonzero.

Source: the curve specialization of Katz 1970, Theorem 5.10, used by CLASSICAL:KATZ1970:5.10 in the canonical unit. Primary destination: Chapter 11. The theorem's broader coefficient-nilpotence formulation is not silently inferred from this specialization.

### GM-3. Complete derived Gauss–Manin filtration

For maps $k\to R\to A$ of derived commutative rings, the Hodge-filtered Hodge-completed derived de Rham object has a complete multiplicative Gauss–Manin filtration with
\[
 \operatorname{gr}_{\rm GM}^n
 F^\bullet_{\rm H}\widehat{\mathrm{dR}}_{A/k}
 \simeq
 F^\bullet_{\rm H}\widehat{\mathrm{dR}}_{A/R}
 \widehat\otimes_R
 \operatorname{ins}^{n}\bigl(\textstyle\bigwedge^nL_{R/k}[-n]\bigr).
\]
Here $\operatorname{ins}^n(V)$ is the decreasing filtration equal to $V$ in indices at most $n$ and zero afterwards; the tensor product is completed in the filtered category. The induced connections form a coherent cochain complex, with all higher coherences and the corresponding shifts in Hodge filtration. The relative factor in the displayed formula is $A/R$, not $A/k$.

Source: Antieau, arXiv 2511.14731 v1, Theorem 4.12; CLASSICAL:ANTIEAU:4.12. Primary destination: Chapter 11. NF-1 concerns the separate Theorem 10.3, not this filtration theorem.

### GQ-1. The universal abelian-deformation assertion

The indexed proposition DE-R7 records the following assertion: for an abelian variety $A_0/k$ in characteristic $p$, a base-change-compatible functorial full ordinary $k$-stratification on $H^1_{\rm dR}(A/\Lambda)$ for every infinitesimal deformation of $A_0$, horizontal for relative $F:H^{(p)}\to H$ and $V:H\to H^{(p)}$, exists if and only if $A_0$ is ordinary; it is then claimed to be unique and to preserve $H=\omega\oplus\operatorname{im}F$.

This is retained as an indexed assertion to check. The deformation category, scalar twists, maps and meaning of “functorial” have to be made precise before it is treated as a theorem. The historical records distinguish this universal quantifier from a single constant nonordinary family. No current acceptance is implied by the earlier source's “proved” status.

Sources: E:RESEARCH_SA15:prop:DE-R7; CL-SA15-328; MP-SA15-113; SA15-339–340. Primary destination: Chapter 11, with the deformation-theoretic part in Chapter 5.

### GQ-2. Withdrawn lifting-independence and purity extensions

The historical pages withdraw a general ordinary-case lifting-independence conjecture and a purity/gluing extension argument, and leave an everywhere-ordinary positive-characteristic possibility with separate Frobenius and arithmetic gluing questions. A canonical choice of lift, independence across all lifts, an integrable connection, an ordinary stratification and Frobenius compatibility are distinct assertions. The withdrawn assertions are source-history records, not theorem targets asserted by this packet.

Sources: CL-SA15-127–128; SA15-152; SA15-155–156. Primary destination: Chapter 11; arithmetic deformation components cross to Chapter 5.

### RWF-1. Weak-formal integral comparison

For $X/k$ smooth proper over a perfect field and $W=W(k)$, the source-defined weak-formal object $C_X$ has a claimed integral degree-one comparison
\[
 H^1(C_X)\simeq
 \varprojlim_n H^1((X/W_n)_{\rm inf},\mathcal O),
\]
with a finite free $W$-module as its value, independent of existence of a global smooth proper lift. With $k$ algebraically closed and a smooth proper $W$-lift specified, the source additionally compares this limit with the corresponding constant-Witt étale groups. The exact weak-formal construction of $C_X$ is part of the separate Chapter 13 statement packet; it is not replaced here by the ordinary site.

Sources: POLISH_CRISTAUX:thm:proper-integral-comparison; VOL_III_B_CRYSTALS_papers:thm-wf-proper-integral-comparison@paper. Primary destination: Chapter 13. The original statements and their exact source locations are retained in the row map.

### RC4-1 and RC4-2. PD crystalline Dieudonné class and closure assertions

The two source assertions concern the contravariant crystalline Dieudonné functor from Barsotti–Tate groups to crystals with $F,V$ on the PD crystalline site relative to the canonical divided powers on $(p)$. They do not concern the ordinary non-PD infinitesimal coefficient functor.

With $\mathcal Q$ the characteristic-$p$ quasisyntomic rings, $\mathcal P_F$ the reduced $F$-finite PD-torsion-free rings and $\mathcal P_E$ the reduced excellent Noetherian PD-torsion-free rings, the asserted full-faithfulness class is the étale-local closure of $\mathcal U=\mathcal Q\cup\mathcal P_F\cup\mathcal P_E$. The literal union and the étale-local closure have different closure properties. The complete definitions and both exact, separate source statements are reproduced without proofs in INVENTORY_CHAPTER02_SUPPLEMENTARY_BOUNDARIES.md.

Sources: E:RESEARCH_SA17:B:largest-literature-class (699.231); E:RESEARCH_SA17:B:positive-closure (699.228). Primary destination: Chapter 4. Their earlier Chapter 2 routes were based on the ambiguous word “ordinary.”

### LP-1, LP-2 and LP-3. Composite literature rows with distinct categories

LP-1 is the already treated pro-coherent comparison of Fiorot over a smooth separated finite-type $\mathbb C$-scheme, with the ordinary pro-category and the specified localization of bounded complexes. Its Chapter 1 statements and source/version limits remain in force.

LP-2 is the log-smooth, coherent (isocoherent in the formal version) coefficient comparison on exact logarithmic infinitesimal thickenings with the étale topology, as cited to Shiho 2000, Definitions 3.2.12–3.2.13 and Proposition 3.2.14. Its complete definitions belong to Chapter 3; it is not an ordinary nilpotent-test theorem.

LP-3 comprises the finite-presentation, chosen smooth formal Witt-lift operator descriptions of mixed-characteristic ordinary coefficients and the different completed operator descriptions for crystalline, convergent and infinitesimal isocrystals in Esnault–Shiho 2018, §1. Inversion of $p$, finiteness and the completed operator algebra are part of those source statements. Their exact full formulations are later Chapter 3 extraction obligations. The PD cohomology results cited to Illusie and Bhatt–de Jong in the same composite remark likewise keep their PD-envelope and coefficient scope.

Sources: STACKS_EXT_01_LIBRARY:remark-cohomological-and-pro-comparisons; STACKS_EXT_01_LIBRARY:remark-divided-power-comparison. These source-context components are individually retained; their mention does not supply an unproved ordinary comparison.
