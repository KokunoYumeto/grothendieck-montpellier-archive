# Independent checks of NF-EARLY-14 through NF-EARLY-17

Auditor: `/root/read_documents`, GPT-6 Astra Pro, inherited setting. Date: 4 December 2026. These are nonauthor checks of the four findings authored by `/root/read_early`. Each verdict concerns the specified source version and assertion, not every theorem in the source. The calculations below were independently reconstructed after reading the primary statements and proofs.

## Source identity and reading scope

| Finding | Primary source actually read | SHA256 of cached PDF | Independent reading and visual collation |
|---|---|---|---|
| NF14 | S. Srimathy, *Artin-Schreier-Witt lifts of purely inseparable extensions*, arXiv:2410.21612v2, 14 January 2025, `WEB_SOURCES_EARLY/Srimathy2026.pdf` | `e28e712470ab254c656984663c62d4ef291bdb077ab2f753f0be2d6dbb0dcf09` | PDF pp. 1, 3–4, 12–16: exact ramification and splitting definitions, main-theorem dependency statements, all of Appendix A and B. Original p. 14 visually inspected. The public appendix of the published 25 July 2026 article was separately read on the publisher's page. |
| NF15 | L. Alonso Tarrío, R. Alvite Pazó, and A. Jeremías López, *Homotopy limits of complexes*, arXiv:2607.28117v1, 30 July 2026, `WEB_SOURCES_EARLY/AlonsoEtAl2026.pdf` | `2f601660750ed144e241250b4cb734ff3e19ece93e3aa0bb6da41f0af62b58ed` | PDF pp. 1, 4, 8–23: inverse-system conventions, flabbiness, full Proposition 2.2 homotopy, Lemmas 2.3–2.4, and complete Theorems 2.6–2.7 proofs. Original p. 20 visually inspected. The current arXiv landing page failed to load; the specific version and date are established by the cached primary PDF, not by a later-version assertion. |
| NF16 | F. Baldassarri, *Closed exact categories of modules over generalized adic rings. Part 1: The bounded case*, arXiv:2510.00848v4, 31 March 2026, `WEB_SOURCES_EARLY/Baldassarri2026.pdf` | `e82392ed91b7336100ab644c1127fd43f16f2609394715ba05086e2a0eb2f604` | PDF p. 1 and pp. 11–18 in full, including Definitions 2.2.11/2.2.13, the separated-completion proof, and both examples in 2.4.8. Original p. 18 visually inspected. The primary arXiv landing page independently confirms v4 and its date. |
| NF17 | N. Cavallucci, D. Marti, A. Mondino, and R. Perales, *Orientability of metric manifolds and metric spaces with curvature bounds*, arXiv:2610.03968v1, 2 October 2026, `WEB_SOURCES_EARLY/CavallucciEtAl2026.pdf` | `3ed4399f180c9f414ea4ea86c5055c2955e7ea00424b3491ccfcc41c268f15ba` | PDF pp. 1, 9–10, 20–24, 34–40 in full: pushforward and mass conventions, Definition 4.6, equation (4.1), complete Lemma 4.10, and the disjoint-chart construction and proofs through Theorem 6.5. Original p. 23 visually inspected. The primary arXiv landing page independently confirms v1 and its date. |

The publisher's public source for the version comparison in NF14 is https://link.springer.com/article/10.1007/s00209-026-04105-5. Its subscription main text was not read. No full-source reading is claimed beyond the ranges above.

## NF14 — PASS: the split-then-unramified assertion in deposited Lemma A.8

The source does not impose a henselian or complete base. Its Definition 2.3 treats splitting of a finite field extension over a valuation ring through the primes of the integral closure. In particular, a nontrivial field extension can be split at the chosen valuation. The split-then-unramified direction of Lemma A.8 on p. 14 is therefore subject to the proposed example.

Let

\[
K=\mathbf F_2(t),\quad u^2+u=t,\quad L=K(u),
\qquad v^2+v=1+tu,\quad M=L(v).
\]

Equip K with its valuation at t=0. If b has a pole of order m>0 at any place, then b²+b has pole order 2m. Since t has a pole of order one at infinity, it is not an Artin–Schreier coboundary in K. Thus [L:K]=2. At t=0 the integral equation for u has derivative one and reduces to U(U+1). The finite étale algebra over the local ring consequently has two primes over t=0, each with ramification index one and residue field F₂. Thus L/K is split in the source's precise sense.

The second right-hand side has trace

\[
\operatorname{Tr}_{L/K}(1+tu)=t.
\]

Were it b²+b in L, taking trace would express t as an Artin–Schreier coboundary in K. Hence [M:L]=2. At either prime of L over t=0, its defining polynomial reduces to V²+V+1, an irreducible separable quadratic over F₂. The extension M/L is therefore unramified at each of these valuations, with residue extension F₄/F₂.

The proposed automorphism is verified directly:

\[
\sigma(u)=u+1,\qquad \sigma(v)=v+u.
\]

Indeed, (v+u)²+(v+u)=1+tu+t=1+t(u+1). Moreover σ² fixes u and sends v to v+1; thus σ has order four. Since [M:K]=4, the extension is cyclic. It is an Artin–Schreier–Witt extension in the source's sense.

The precise invalid inference in the first paragraph of the printed proof is that the unramified residue extension must occur as a degree-p subfield M′/K inside M. Here the unique quadratic subfield is L, and it is split, while the decomposition group of a prime of M has order two. A decomposition subgroup is not a residue-lifting intermediate field of the asserted kind.

The example also violates the unrestricted tower classification in deposited Theorem A.1. The extension M/K has two primes, each with e=1 and residue degree two. Its only possible intermediate fields are K, L, and M. Taking L′=K makes M/L′ neither trivial nor completely ramified; taking L′=L leaves an unramified quadratic top stage; taking L′=M requires M/K to be split or to have separable residue degree four, neither of which holds. This verifies the claimed consequence without treating an unexplained local-degree convention as equivalent to total extension degree.

**Version and theorem boundary.** The current publisher's public Appendix A consists of Definition A.1, Remark A.2, Definition A.3, and Lemma A.4, concerning optimal Artin–Schreier representatives. It contains neither the old tower-structure Theorem A.1 nor old Lemma A.8. This does not establish what is or is not stated elsewhere in the unread subscription body. The main construction theorem in the deposited source is linked to Theorems 5.9/6.7 and Appendix B. This audit confirms the counterexample and the published-appendix change, not an independent full certification of that main construction theorem. The reverse, unramified-then-split direction of old A.8 is not refuted by this example.

The minor Appendix B.3 sign issue is also visible algebraically. For a term b_s Z^(p^s) in f, reducing t^(-p^ell)(f^p-f) modulo Artin–Schreier coboundaries gives a contribution to the linear coefficient

\[
b_s^{p^{-s}}t^{-p^{\ell-s-1}}
-b_s^{p^{-s}}t^{-p^{\ell-s}}.
\]

The second term has the leading pole for large ell, so its coefficient is negative, rather than the positive coefficient printed on p. 15, when p is odd. This changes neither its valuation nor the dominance argument. It is separate from the tower counterexample.

## NF15 — PASS: nonnatural evaluations; natural augmentations repair the proof

The paper uses contravariant diagrams F:Λᵒᵖ→C(R). Its reduced Roos double complex has horizontal degree-zero term ∏_{s∈E}F(s). For a finite E with maximum μ_E, Proposition 2.2 constructs both evaluation φ_E:holim(F|E)→F(μ_E) and the augmentation ψ_E in the opposite direction, and proves that they are homotopy inverses.

Take Λ={a<b}, the constant system Z in cochain degree zero, E={a,b}, and E′={a}. Restriction of degree-zero Roos cochains is (x_a,x_b)↦x_a. Thus restriction followed by φ_E′ is x_a, while φ_E followed by the identity transition F(b)→F(a) is x_b. At (1,0) these maps differ. Naturality of chain maps requires equality on all cochains, not merely on cocycles; agreement after passage to the derived category does not make the displayed strict cone diagram a diagram of complexes.

The proof of Theorem 2.6 on pp. 20–21 nevertheless forms C(E)=Cone(φ_E), treats its source and target as the stated restriction diagrams, and takes lim φ_E. This step is unsupported with those maps. The same triangle is invoked at the end of Theorem 2.7 on p. 23.

There is a direct repair using the paper's own ψ_E. For E′⊂E, every component of ψ_E at a node s∈E′ is F(μ_E)→F(s). It equals the composite through F(μ_E′), by functoriality. The positive horizontal-degree components vanish. Therefore ψ:u*F→H, where H(E)=holim(F|E), is a genuine natural map of diagrams of complexes. Each ψ_E is a homotopy equivalence by the complete contraction calculation of Proposition 2.2, pp. 12–16.

Set C=Cone(ψ). This gives an actual short exact sequence

\[
0\longrightarrow H\longrightarrow C\longrightarrow u^*F[1]\longrightarrow0
\]

of diagrams, split on the underlying graded diagrams. Under the weak-flabbiness hypothesis of Theorem 2.6, Lemma 2.4 proves that u*F is degreewise weakly flabby. The degree-n diagram H is flabby: its limit over a downward open collection of finite subsets is the product of the cochain coordinates indexed by chains appearing in that collection. A chain itself is a finite subset with maximum, so intersections impose precisely the requisite coordinate consistency. Restriction is a coordinate projection and hence is surjective. Thus C^n=H^n⊕(u*F)^(n+1) is also weakly flabby and lim-acyclic.

The paper's cardinality hypothesis #Λ<aleph_omega supplies a uniform finite bound on the cohomological dimension of lim over the finite-subset poset. For completeness, this bound is enough to pass from the acyclic complex C of lim-acyclic terms to exactness of lim C: write Z^n=ker(C^n→C^(n+1)). The short exact sequences 0→Z^n→C^n→Z^(n+1)→0 identify R^i lim Z^(n+1) with R^(i+1) lim Z^n for i≥1. Repeated dimension shifting reaches the uniform vanishing range, giving R^1 lim Z^n=0 for every n. Applying lim to those sequences is therefore exact. Since finite direct sums commute with inverse limits, lim C is the cone of the natural map lim F→holim F and is acyclic. This proves the claimed conclusion of Theorem 2.6 using the repaired map.

For Theorem 2.7, ψ is an objectwise quasi-isomorphism, so Rlim ψ is an isomorphism. The independently stated derived-cofinality argument on pp. 22–23 identifies Rlim u*F with Rlim F, and degreewise flabbiness plus the same finite cohomological-dimension bound identifies Rlim H with lim H=holim F. Thus the repair also supplies the required derived isomorphism. The external finite-cohomological-dimension and derived-functor inputs are used with the same hypotheses as the source; their original published proofs were not newly read in this check.

**Scope.** This is a repairable strict-naturality defect in the printed proof, not a counterexample to Theorems 2.6–2.7 or to Corollary 3.2. No alternate homotopy-coherent structure on the printed evaluations is assumed without construction.

## NF16 — PASS: the tail-product ideal is closed and nonopen

Definitions 2.2.11 and 2.2.13 on p. 14 define clop by openness of the closure of every product of open additive subgroups; it suffices to test a basis of open ideals in this example. Put R=Z[X_i:i∈N], I_j=(X_i:i≥j), and J=I_a I_b. The product J is the monomial ideal generated by X_i X_j with i≥a and j≥b. Its membership is coefficientwise because the polynomial monomials form a Z-basis of R.

For f∉J, choose N larger than every index of a variable appearing in f. The quotient map R→R/I_N=Z[X_i:i<N] leaves f unchanged. At least one of its nonzero monomials is not divisible by a generator of J; the same remains true for the image ideal. Consequently f∉J+I_N. The general formula for closure in a linear topology now gives

\[
\overline J=\bigcap_N(J+I_N)=J.
\]

No I_N is contained in J, because every I_N contains a degree-one variable while every nonzero monomial of J has degree at least two. Thus J and its closure are not open. In particular, if m=max(a,b) and N>m, then X_m∈I_m but X_m∉J+I_N, disproving the source's displayed closure I_m directly.

The error in the second example of 2.4.8, p. 18, is restricting the intersection to basic open ideals that contain J. Closure requires all open neighborhoods of J; the ideals J+I_N are such neighborhoods and need not themselves be basic tail ideals. The source ring is not clop. Its completion does not rescue this proposed example: the product of the completed basic ideals has the same closure as the image of J, by density and continuity, and openness of that closure would pull back to openness of J in R.

The first example on the same page remains correct. In Z_p[epsilon]/(epsilon²), with neighborhoods p^n epsilon Z_p, zero is closed but not open and (epsilon R)²=0, so that complete linearly topologized ring is not clop. The separated-completion assertion in Proposition 2.4.4 is not contradicted: in the linearly topologized setting used here, if closure_R(IJ) is open, its completed image is open and lies in closure_hatR(hatI hatJ). That inclusion proves the required clop property of the completion. Nothing in this check refutes the paper's general categorical results.

## NF17 — PASS: overlapping charts require orientation signs

Definition 4.6 on p. 22 allows signed integer functions and asks only for a current decomposition and additivity of its mass measures; it does not require the image charts of that parametrization to be disjoint. Equation (4.1) and the corresponding formulation of Lemma 4.10 on p. 23 then sum the signed chart coefficients without relative orientation signs.

Let X=R, K_1=K_2=[0,1], φ_1(t)=t, φ_2(t)=1−t, θ_1=1_[0,1], and θ_2=−1_[0,1]. Using exactly the pushforward convention on p. 9 and the integration convention (3.11) on p. 10,

\[
\begin{aligned}
\phi_{2\#}[\![\theta_2]\!](f,\pi)
&=\int_0^1(-1)f(1-t)\bigl(-\pi'(1-t)\bigr)\,dt\\
&=\int_0^1 f(x)\pi'(x)\,dx
=\phi_{1\#}[\![\theta_1]\!](f,\pi).
\end{aligned}
\]

Both chart currents are the same positive interval current. Their sum T is twice that current, its mass is twice Lebesgue measure on [0,1], and its mass is exactly the sum of the two chart masses. It is therefore an allowed parametrization. The proposed scalar θ of (4.1), however, is 1−1=0 almost everywhere on the interval. Its tangent space is Euclidean, so λ_E=1. The printed formula would give zero mass and is false for this allowed parametrization.

With overlapping charts, signed coefficients must be transported to a common measurable orientation before addition. Alternatively, require pairwise disjoint image charts. Under the existing additive-mass hypothesis one can also express the unsigned density by the sum of the absolute chart coefficients, rather than the absolute value of their unoriented signed sum. These fixes preserve the established integer-rectifiable-current framework.

**Main-construction boundary.** Section 6.1 on p. 34 explicitly chooses pairwise disjoint compact sets K_i in the target disk. Equation (6.1) on p. 35 uses their inverse charts together with local-degree signs. Proposition 6.2 again explicitly invokes their disjointness in its mass proof and in the area-formula sum. The following gluing proof through Theorem 6.5 was read in full on pp. 35–40. The overlapping-chart counterexample does not apply to that construction and does not refute the orientability correspondence. This audit does not claim a fresh full verification of every preliminary theorem or every later curvature-bound result in the article.

## Disposition

All four proposed findings pass this independent check, with the version and theorem boundaries stated above. They belong in `NEW_FINDINGS`, while the monograph should retain the corrected mathematics and precise source standing. This audit asserts no novelty or priority for any counterexample or repair.
