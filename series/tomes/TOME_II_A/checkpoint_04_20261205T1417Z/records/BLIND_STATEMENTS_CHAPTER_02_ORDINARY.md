# Chapter 2 ordinary coefficient theorems — frozen statement-only subpacket

Frozen for independent reconstruction. This file contains definitions and exact claims only; no source proof or method is included. The source-exposed extractor cannot serve as its blind re-prover. Source status and prior checks do not certify the claims. All physical source versions remain separately identified in CHAPTER_02_STATEMENT_SOURCE_MAP.tsv. The full 189-row packet is still being reconciled; this isolated ordinary coefficient subpacket is stable.

## 0. Conventions

Rings are commutative with identity. Schemes and tests are classical unless derived objects are explicitly specified. A quasi-coherent module has no finiteness or flatness condition unless stated.

**Ordinary sites.** A small test for $X/S$ is a nilpotent closed immersion $U\hookrightarrow T$ of $S$-schemes with $U\subseteq X$ open. A big test permits an arbitrary $X$-scheme $U$. Coverings are induced by open coverings of $T$. A quasi-coherent ordinary crystal assigns a quasi-coherent module $E_T$ to every test, with ordinary tensor pullback isomorphisms $h^*E_T\simeq E_{T'}$ for maps $h:T'\to T$, satisfying composition. No divided powers occur in this definition. “Coherent on $X$” refers to $E_X$, “flat on $X$” to flatness over $\mathcal O_X$, and “flat-valued” to flatness on every test.

**Stratifications.** On an affine chart $R\to A$, put
\[
 P^a_n=A^{\otimes_R(a+1)}/J_a^{n+1},\qquad
 J_a=\ker(A^{\otimes_R(a+1)}\longrightarrow A).
\]
An ordinary stratification on $M$ is a compatible family $\epsilon_n:p_1^*M\to p_0^*M$ on all finite first diagonal neighborhoods, equal to the identity on the diagonal and satisfying $\epsilon_{01}\epsilon_{12}=\epsilon_{02}$ on finite triple diagonal neighborhoods. Use affine charts and their compatible restrictions when the morphism is nonseparated. A horizontal morphism commutes with every $\epsilon_n$.

**Frobenius division.** For a characteristic-$p$ base, put $X^{(n)}=X\times_{S,F_S^n}S$ and $F_n:X^{(n)}\to X^{(n+1)}$ for relative Frobenius. An $F$-divided module is a sequence of quasi-coherent modules $M_n$ with isomorphisms $F_n^*M_{n+1}\simeq M_n$; morphisms commute with these. A ring map $A\to B$ is pure when $N\to B\otimes_A N$ is injective for every $A$-module $N$.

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

