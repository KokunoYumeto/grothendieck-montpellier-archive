# Chapter 1: the initial 136 row decisions for root review

These are **unapplied proposals** against the accepted body 786236e205115ca026550efb62e379c7d0774312394abe731f47df191ce1963e. The full exact source IDs, original statements, scopes and intended inventory fields are in the TSV and JSONL companions. Each table row below is one independently retained inventory record; physical copies and source versions are not merged. The status column is the candidate disposition after root approval.

Main exact library links from the accepted aux: 229.66 → 1.8, p.5; 699.224 → 1.29, p.17. Reader pages are 5 and19. See the receipt for the exact PDF/aux hashes; future insertions require fresh number extraction.

## thm:transport-rational

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00462 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-001 | known, cited | If X/S is smooth and S is a Q-scheme, modules with ordinary stratification are equivalent to modules with integrable connection. |
| TA-I01462 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-2 | known, cited | For a smooth morphism over a Q-scheme, ordinary stratifications on modules correspond to integrable connections. Factorial invertibility is essential; the phrase characteristic zero is insufficient for arbitrary base rings. |
| TA-F5012cf969323 | DRAFT_RESULT:CLASSICAL:GROTH_CRYSTALS:APPENDIX | known, cited | On a smooth scheme over a Q-scheme, finite locally free stratifications are equivalent to integrable connections. |
| TA-S00001 | source-body thm:connection-stratification-Q | known, cited | \begin{theorem}[Transport over a rational base] \label{thm:connection-stratification-Q} Let $S$ be a scheme over $\QQ$ and let $X\to S$ be smooth. On finite locally free $\OO_X$-modules, giving a stratification is equivalent to giving an integrable $S$-connection. On a coordinate chart the inverse construction is \[ D_\alpha=\frac{\nabla_1^{\alpha_1}\cdots\nabla_d^{\alpha_d}} {\alpha_1!\cdots\alpha_d!}. \] \end{theorem} |

## thm:pd-finite-initial

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00467 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-006 | proved | q_i=(p^(i+1))!/((p^i)!)^p has p-adic valuation one. λ_i=p^(p^i)/(p^i)! lies in pW. |
| TA-I00468 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-007 | proved | The algebra with Λ_i^p=q_iΛ_(i+1) and Λ_ν^p=0 is W-free on monomials with all exponents below p; translation Θ_i=Λ_i−λ_i preserves this basis. |
| TA-I00471 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-010 | proved | Every Λ-monomial of weight at least p^(ν+1) vanishes in the displayed algebra. |
| TA-I01352 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-10 | proved | A monomial in the Λ_i vanishes whenever its p-weight Σa_i p^i is at least p^(ν+1), by successive carries and Λ_ν^p=0. |
| TA-I06867 | E:hua-hexagon-2611.00125v3:unnumbered-part17-6 | proved | For positive integral block sizes the factorial quotient is integral; for prime p its p-adic valuation is one. |
| TA-I06864 | E:hua-hexagon-2611.00125v3:unnumbered-part17-20 | proved | Over the stated characteristic-zero integral coefficient ring W, with integers prime to p invertible, the truncated presentation represents the indicated PD maps with the required vanishing on powers of p. |
| TA-D00107 | physical IDEA CR05 (TA-D00107) | proved | Construct the truncated free PD ring and universal coefficient ring for p; prove the exact additive normal form, scalar annihilator and shifted quotient formula, while separating ordinary quotients from PD descent. Example and computed content: Compute W[theta]/(8,2theta,theta²−4) at p=2,nu=1, and W/p^7 plus two W/p summands at p=3,nu=1; derive the length p^(nu+1). |
| TA-D00228 | physical IDEA CR05 (TA-D00228) | proved | Construct the truncated free PD ring and universal coefficient ring for p; prove the exact additive normal form, scalar annihilator and shifted quotient formula, while separating ordinary quotients from PD descent. Example and computed content: Compute W[theta]/(8,2theta,theta²−4) at p=2,nu=1, and W/p^7 plus two W/p summands at p=3,nu=1; derive the length p^(nu+1). |
| TA-Fa167141a53ca | DRAFT_RESULT:HUA:PD:TRUNCATED | proved | The free divided-power algebra truncated at weight p^(nu+1) has the displayed finite carry presentation and box basis. |
| TA-F6bd7dbafaad2 | DRAFT_RESULT:HUA:PD:UNIVERSAL | proved | The quotient Lambda_0=p represents choices of divided powers on p with gamma_n(p)=0 for n≥p^(nu+1). |
| TA-Bf7541fcc7020 | BODY DP-10 | proved | Let p be prime, W a characteristic-zero integral domain which is a Z_(p)-algebra, with p not invertible, and nu a nonnegative integer. Set N=p^(nu+1) and \[ c_i=\frac{(p^{i+1})!}{((p^i)!)^p},\qquad A_\nu=W[\Lambda_0,\ldots,\Lambda_\nu]/ (\Lambda_i^p-c_i\Lambda_{i+1}\ (i<\nu),\ \Lambda_\nu^p). \] Then v_p(c_i)=1, and the box monomials product_i Lambda_i^(a_i), with 0 at most a_i less than p, are a W-basis. With Lambda_i corresponding to X^[p^i], this is the free divided-power algebra on X modulo all basis elements X^[n] with n at least N. Its positive-weight ideal J_nu inherits a PD structure. Assign weight p^i to Lambda_i. Every Lambda-monomial of total weight at least N vanishes in A_nu. |
| TA-Bd1aaed69ec2b | BODY DP-11 | proved | Retain DP-10 and put W^(nu)=A_nu/(Lambda_0-p). The PD structure on J_nu descends to its image. The resulting pair is initial among W-algebras B equipped with a PD ideal J containing the image of p and satisfying gamma_n(p)=0 for every n at least N. The unique map sends Lambda_i to gamma_(p^i)(p). The target condition applies to the distinguished element p. It does not impose a uniform cutoff on every element of J. Compatibility with a separately fixed canonical PD structure on (p) in W is not part of this initial problem. |

## thm:pd-normal-form

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00469 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-008 | proved | For I_r=(Θ_0,…,Θ_r), its Θ-monomial coefficient ideals have weight 0 if the first nonzero index is ≤r, weight i−r if that index is i>r, and constant weight c(ν)−r. Thus the asserted W(ν,r) decomposition and the exact order of 1 follow. |
| TA-I00472 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-011 | proved | The constants λ_i satisfy λ_i^p=q_i λ_(i+1), so Θ_i=Λ_i−λ_i centers the finite universal algebra at the canonical divided powers of p. |
| TA-I01684 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-7 | proved | Translation by λ_i=p^(p^i)/(p^i)! centers the universal presentation at the canonical divided powers of p. |
| TA-I01695 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-8 | proved | For A=W[Λ_0,…,Λ_ν]/(Λ_i^p−q_iΛ_(i+1),Λ_ν^p), q_i=(p^(i+1))!/((p^i)!)^p, write Θ_i=Λ_i−λ_i. The quotient by (Θ_0,…,Θ_r) has independent bounded monomials with coefficient moduli p^(i−r) at first nonzero index i>r and constant modulus p^(c(ν)−r). |
| TA-I06865 | E:hua-hexagon-2611.00125v3:unnumbered-part17-38 | proved | The recurrence gives p^i Theta_i=0 and the stated power of p annihilating the constant term. |
| TA-I06866 | E:hua-hexagon-2611.00125v3:unnumbered-part17-52 | proved | Under the same hypotheses, shifted monomials give the stated direct sum of cyclic W-modules, the exact order of one, and the DVR length. |
| TA-I06868 | E:hua-hexagon-2611.00125v3:unnumbered-part17-83 | proved | The further quotient by Theta1 through Thetar is presented as a proposed coefficient-divisibility formula. |
| TA-F36b8222b9bba | DRAFT_RESULT:HUA:PD:NORMAL_FORM | proved | The translated box basis has coefficient order p^i at first nonzero index i and constant order p^C_nu. |
| TA-F1771630c6b24 | DRAFT_RESULT:HUA:PD:QUOTIENT | proved | Killing Theta_0 through Theta_r gives ordinary coefficient exponents i−r and scalar exponent C_nu−r. |
| TA-Bbb5fa3e97b2f | BODY DP-12 | proved | Retain DP-10 and set \[ \lambda_i=\frac{p^{p^i}}{(p^i)!},\quad m_i=p^i-\frac{p^i-1}{p-1},\quad \Theta_i=\Lambda_i-\lambda_i,\quad C_\nu=\nu+p m_\nu. \] The elements lambda_i belong to pW; their rational p-adic valuations are m_i, and lambda_i^p=c_i lambda_(i+1) for i less than nu. The box monomials Theta^a, with 0 at most a_i less than p, form a W-basis of A_nu. For a nonzero multi-index a let i(a) be its least nonzero index. The ideal (Theta_0) consists exactly of combinations whose constant coefficient belongs to (p^C_nu), and whose coefficient of Theta^a belongs to (p^i(a)). Consequently, as W-modules, \[ W^{(\nu)}\simeq W/(p^{C_\nu})\ \oplus\!!! \bigoplus_{\substack{\mathbf a\ne0\\0\le a_i<p}} W/(p^{i(\mathbf a)})\,\Theta^{\mathbf a}. \] For 0 at most r at most nu, put I_r=(Theta_0,...,Theta_r) and R_(nu,r)=A_nu/I_r. In the full Theta-box basis, the coefficient ideals of I_r are W for monomials whose first nonzero index is at most r, (p^(i(a)-r)) for the remaining nonconstant monomials, and (p^(C_nu-r)) for the constant monomial. As W-modules, \[ R_{\nu,r}\simeq W/(p^{C_\nu-r})\ \oplus\!!! \bigoplus_{\substack{\mathbf a\ne0,\ 0\le a_i<p\\a_0=\cdots=a_r=0}} W/(p^{i(\mathbf a)-r})\,\Theta^{\mathbf a}. \] These are additive decompositions; their summands are not asserted to be subrings. The kernel of W to W^(nu) is exactly (p^C_nu). If W is a DVR with uniformizer p, length_W(W^(nu))=p^(nu+1). For p=2,nu=1, with theta=Lambda_1-2, \[ W^{(1)}=W[\theta]/(8,2\theta,\theta^2-4),\qquad W^{(1)}\simeq W/8\oplus(W/2)\theta. \] For p=3,nu=1, the additive form is W/p^7 direct-sum (W/p)Theta_1 direct-sum (W/p)Theta_1 squared. The length in the DVR case is 9. The statements about R_(nu,r) are statements about ordinary rings. They do not assert PD descent. |

## prop:pd-valuation-boundary

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00478 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-017 | proved | v_p(n!)=(n−s_p(n))/(p−1), and sup_(n≥1) v_p(n!)/n=1/(p−1). |
| TA-I00501 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-040 | proved | For a mixed-characteristic DVR V, uniformizer π and e=v_π(p), the maximal ideal has a PD structure iff e≤p−1; it is unique. |
| TA-I01570 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-297 | proved | For a mixed-characteristic DVR with v_π(p)=e, the canonical rational divided powers π^n/n! lie in πA for every n exactly when e≤p−1. |
| TA-D00110 | physical IDEA CR30 (TA-D00110) | proved | Separate ideal membership, integrality, PD nilpotence and topological convergence, with exact ramification and completion hypotheses. Example and computed content: Compare e≤p−1 with e<p−1; compute constant valuations on n=p^j at equality and the nonnormal principal ideal (2t) in Z_(2)[t²,2t]. |
| TA-D00231 | physical IDEA CR30 (TA-D00231) | proved | Separate ideal membership, integrality, PD nilpotence and topological convergence, with exact ramification and completion hypotheses. Example and computed content: Compare e≤p−1 with e<p−1; compute constant valuations on n=p^j at equality and the nonnormal principal ideal (2t) in Z_(2)[t²,2t]. |
| TA-Fd84883171e61 | DRAFT_RESULT:PD:VALUATION | proved | For a mixed-characteristic DVR with v(p)=1, (u) admits the forced rational PD structure exactly when v(u)≥1/(p−1). |
| TA-Fb336c7d4e228 | DRAFT_RESULT:PD:CONVERGENCE | proved | The same divided-power sequence tends to zero exactly when v(u)>1/(p−1). |
| TA-Be87a3aae4894 | BODY DP-8 | proved | Let V be a mixed-characteristic discrete valuation ring, normalized by v(p)=1. Let u be a nonzero element of its maximal ideal, and put a=v(u)>0. Then \[ v(u^n/n!)=n\left(a-\frac1{p-1}\right)+\frac{s_p(n)}{p-1}, \] where s_p(n) is the sum of the base-p digits. The ideal (u) admits a PD structure if and only if a at least 1/(p-1). The sequence u^n/n! tends to zero in the valuation topology if and only if a greater than 1/(p-1). At equality its values for n=p^j have constant valuation 1/(p-1). If varpi is a uniformizer and v_varpi(p)=e, the conditions on (varpi) are respectively e at most p-1 and e less than p-1. Any assertion about evaluating an infinite sum additionally assumes the required completeness and separatedness of the receiving ring. |

## cor:pd-generated-envelope

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00487 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-026 | known, cited | The positive-degree ideal of Γ_A(M) carries the free divided-power structure; its universal property identifies Γ(Sym(M),Sym⁺(M)) with Γ(M). |
| TA-I00489 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-028 | known, cited | A quotient of a PD algebra inherits its divided powers iff the quotient ideal is PD-stable; the PD ideal generated by x_i is generated ordinarily by all γ_n(x_i), n≥1. |
| TA-I01607 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-33 | known, cited | The graded divided-power algebra Γ(M) with its positive ideal is the free PD algebra on M; Γ(Sym(M),Sym⁺(M)) identifies with Γ(M) by matching their universal properties. |
| TA-I01640 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-36 | known, cited | A quotient of a PD algebra inherits the operations exactly when the quotient ideal is stable under divided powers. The smallest such ideal killing generators x_i is generated by all γ_n(x_i), n≥1. |

## prop:pd-quotients

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00488 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-027 | known, cited | An ideal I⊂A has a universal divided-power envelope, constructed by imposing the PD identities and γ_1(x)=x; any relative version must respect the base PD structure. |
| TA-I01629 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-35 | known, cited | The manuscript presents a universal PD envelope of an ideal map by generators and relations, including the relation γ_1(x)=x. Quotient descent requires PD stability; a canceled multiplication calculation does not prove the proposed more general pushout. |
| TA-F1c10d0501250 | DRAFT_RESULT:PD:QUOTIENT_CRITERION | known, cited | A PD structure on J descends through B/K exactly when K intersection J is PD-stable. |
| TA-F332445103005 | DRAFT_RESULT:PD:ENVELOPE | known, cited | The PD envelope is initial for maps of a ring-and-ideal pair into PD pairs. |
| TA-B8cfe0e310fc9 | BODY DP-5 | known, cited | Let (B,J,gamma) be a PD pair and K an ordinary ideal of B. The PD structure descends to the image of J in B/K if and only if K intersection J is stable under every gamma_n for n at least 1. For a ring A and ideal I, there exists an initial PD pair receiving a ring map from A which carries I into its specified PD ideal. This is the PD envelope of (A,I); its initial property is among pairs with an explicitly chosen PD structure. If I and J are ideals of a ring B with PD structures whose values agree on I intersection J, there is a unique PD structure on I+J restricting to both structures. For x in I and y in J it satisfies \[ \gamma_n(x+y)=\sum_{i=0}^n\gamma_i^I(x)\gamma_{n-i}^J(y). \] |

## prop:pd-generator-cutoff

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00490 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-029 | proved | If J is generated by N elements each with (n+1)st power zero, J^(Nn+1)=0. |
| TA-I01649 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-38 | proved | A nil ideal with N generators each killed by exponent n+1 satisfies J^(Nn+1)=0. Uniform and elementwise PD truncation differ. Under suitable terminating PD sums, exp(x)=Σγ_n(x) and log(1+x)=Σ(−1)^(n−1)(n−1)!γ_n(x) are inverse group maps. |
| TA-Fc51ba707de95 | DRAFT_RESULT:PD:NILPOTENCE_BOUND | proved | If ordinary generators x_i have gamma_n(x_i)=0 for n>N_i, then J^[1+sum N_i]=0. |
| TA-B7c81c253d8a0 | BODY DP-14 | proved | For a PD ideal J, let J^[n] be the ideal generated by all products gamma_(n_1)(x_1)...gamma_(n_r)(x_r) with x_i in J and sum_i n_i at least n. This filtration contains J^n. If J is generated as an ordinary ideal by x_1,...,x_r and gamma_n(x_i)=0 whenever n>N_i, then \[ J^{[1+\sum_iN_i]}=0. \] In particular J^(1+sum_i N_i)=0. No finite-generation or uniformity conclusion is implicit in the weaker assumption that the cutoff depends on each individual x in J. |

## thm:pd-exp-log

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00491 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-030 | proved | For a uniformly nilpotent divided-power ideal with finite terminating sums, exp(x)=Σγ_n(x) and log(1+x)=Σ_(n≥1)(−1)^(n−1)(n−1)!γ_n(x) are inverse homomorphisms between (I,+) and (1+I,×). |
| TA-I00492 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-031 | false as stated; corrected statement proved | The transcribed logarithm with coefficient (−1)^n(n−1)! is asserted to invert exp. |
| TA-I01650 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-39 | proved | IM01 L680 confirms the logarithm coefficient (-1)^n(n-1)!. On Q[epsilon]/epsilon² it takes exp(epsilon) to -epsilon. |
| TA-Fa520f93cd75f | DRAFT_RESULT:PD:EXP_LOG | proved | Elementwise terminating divided powers give inverse Exp:(J,+) to (1+J,times) and Log with coefficient (−1)^(n−1)(n−1)!. |
| TA-B0fa70da969e3 | BODY DP-15 | proved | Let (A,J,gamma) be a PD pair such that, for every x in J, gamma_n(x)=0 for all sufficiently large n, with a bound allowed to depend on x. Then 1+J is a subgroup of A units, and the finite formulas \[ \operatorname{Exp}(x)=\sum_{n\ge0}\gamma_n(x),\qquad \operatorname{Log}(1+y)=\sum_{n\ge1}(-1)^{n-1}(n-1)!\gamma_n(y) \] give mutually inverse group isomorphisms from (J,+) to (1+J,multiplication). In particular the logarithm has linear term +y. |

## prop:pd-digit

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00493 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-032 | known, cited | Over a Z_(p)-algebra, all divided powers are generated by γ_(p^ν) through the p-adic digit expansion and p-unit coefficients. |
| TA-I00498 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-037 | known, cited | The page asks whether the p-unit c_n=(p!)^(v_p(n!))/n! always reduces to 1 modulo p. |
| TA-Fe3e913102da7 | unit3 finding 2. The base-p digit coefficient is a unit, not always 1 | proved | 2. The base-p digit coefficient is a unit, not always 1 For n=Σa_i p^i and a divided-power element x, |
| TA-F7dee17d88960 | DRAFT_RESULT:PD:DIGIT | known, cited | The p-power digit product has coefficient prod((p^i)!)^a_i/n!, reducing modulo p to prod(a_i!)^(-1). |
| TA-B11748a73e72d | BODY DP-7 | known, cited | For a PD ideal in a Z_(p)-algebra and n=sum_i a_i p^i as above, \[ \gamma_n(x)=u_n\prod_i\gamma_{p^i}(x)^{a_i},\qquad u_n=\frac{\prod_i((p^i)!)^{a_i}}{n!}\in\mathbf Z_{(p)}^\times, \qquad u_n\bmod p=\prod_i(a_i!)^{-1}. \] The residue need not be 1: it is 2 for p=3,n=2. In particular the algebra map taking u_i to x^[p^i] is an isomorphism \[ \mathbf F_p[u_0,u_1,\ldots]/(u_0^p,u_1^p,\ldots) \simeq\Gamma_{\mathbf F_p}(\mathbf F_p x). \] Thus x^p=0 while x^[p] is nonzero. When p=2 the monomial u_0u_2 equals x^[5]. |

## prop:pd-free

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00495 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-034 | known, cited | For prescribed γ_n(λ), the formula γ_n(λx)=x^nγ_n(λ) is representative-independent only if (x^n−y^n)γ_n(λ)=0 whenever λ(x−y)=0. |
| TA-I04429 | E:RESEARCH_SA09:A1.1 | known, cited | \paragraph{A1.1 (Known: polynomial-law representability).} Let $k$ be any commutative ring, including rings with torsion, and let $M,N$ be arbitrary $k$-modules. A homogeneous polynomial law $f:M\rightsquigarrow N$ of degree $d\geq0$ means a family of maps \[ f_R:R\otimes_k M\longrightarrow R\otimes_k N \qquad(R\in\operatorname{CAlg}_k) \] natural in the commutative $k$-algebra $R$, with $f_R(rx)=r^d f_R(x)$. It is not merely its function $f_k$ on $k$-points. There is a natural isomorphism of $k$-modules \[ \operatorname{Pol}^d_k(M,N) \simeq\operatorname{Hom}_k(\Gamma^d_k M,N). \tag{A1.1} \] Here $\Gamma^d$ is the degree-$d$ part of the universal divided-power algebra; $\Gamma^0 M=k$, $\Gamma^1M=M$. The isomorphism sends $u$ to $(1\otimes u)\gamma_{d,R}$. Divided powers commute with arbitrary scalar extension and satisfy \[ \Gamma^d(M\oplus N)\simeq \bigoplus_{a+b=d}\Gamma^a M\otimes_k\Gamma^b N. \tag{A1.2} \] The exact references are Roby, Theorem IV.1, pp.~266--267, Theorem III.3, p.~262, and Theorem III.4, pp.~262--263 \cite{Roby1963}. We opened these statements and their surrounding definitions. No projectivity or characteristic restriction occurs in these results. For nonflat modules one must use the universal divided-power construction, not silently replace it by invariant tensors. |
| TA-D00109 | physical IDEA CR29 (TA-D00109) | known, cited | Recover every divided power from the p-operation; represent homogeneous polynomial laws using universal scalar extension and retain relations of a cyclic generating module. Example and computed content: Polarize a rank-two quadratic law, compute the p=3,n=2 digit coefficient, and show Gamma²_Z(Z/2)=Z/4 whereas symmetric invariant tensors give Z/2. |
| TA-D00230 | physical IDEA CR29 (TA-D00230) | known, cited | Recover every divided power from the p-operation; represent homogeneous polynomial laws using universal scalar extension and retain relations of a cyclic generating module. Example and computed content: Polarize a rank-two quadratic law, compute the p=3,n=2 digit coefficient, and show Gamma²_Z(Z/2)=Z/4 whereas symmetric invariant tensors give Z/2. |
| TA-F31119e4b428a | DRAFT_RESULT:PD:FREE | known, cited | The positive ideal of Gamma_R(M) is the free PD algebra on the R-module M. |
| TA-F1fee5b3a4bef | DRAFT_RESULT:PD:BASE_CHANGE | known, cited | S tensor_R Gamma_R(M) is Gamma_S(S tensor_R M). |
| TA-F5e5922c0c2dc | DRAFT_RESULT:PD:MODULE_QUOTIENT | known, cited | For M=L/N, the kernel of Gamma_R(L) to Gamma_R(M) is generated by z^[n] with z in N and n≥1. |
| TA-F8f84c6490fbd | DRAFT_RESULT:PD:BASE_CHANGE@b31a8537b878 | known, cited | Formation of the universal divided-power algebra commutes with arbitrary commutative scalar extension. |
| TA-F3e49690f74ee | DRAFT_RESULT:PD:FREE@67da8646eb56 | known, cited | The positive ideal of Gamma_R(M) is the free PD algebra on the R-module M, with the arbitrary-module quotient construction. |
| TA-Fe346ee2b1536 | DRAFT_RESULT:PD:FREE@adbadd1bf6cc | known, cited | The positive ideal of Gamma(M) is the free PD algebra on M. |
| TA-F8ce754a86a2f | DRAFT_RESULT:PD:BASE_CHANGE@dd15cc6121ab | known, cited | Divided-power algebra formation commutes with arbitrary scalar extension. |
| TA-B01d2e7f012ec | BODY DP-3 | known, cited | For a commutative ring R and an R-module M, let Gamma_R(M)=direct-sum_(n at least 0) Gamma_R^n(M) denote the graded divided-power algebra. It has degree-zero part R and generators x^[n], subject to the divided-power addition, scalar, and product relations. Its positive-degree ideal Gamma_R^+(M) has a canonical PD structure, and naturally \[ \operatorname{Hom}_{\mathrm{PD}/R} ((\Gamma_R(M),\Gamma_R^+(M)),(B,J)) \simeq \operatorname{Hom}_R(M,J). \] For M free on x_1,...,x_r, the elements product_i x_i^[a_i], with all a_i nonnegative, are an R-basis. For any R-algebra S there is a natural graded S-algebra isomorphism \[ S\otimes_R\Gamma_R(M)\simeq\Gamma_S(S\otimes_R M). \] If L maps onto M with kernel N, the kernel of Gamma_R(L) to Gamma_R(M) is the ordinary ideal generated by z^[n] for z in N and n at least 1; that ideal is stable under the PD operations on Gamma_R^+(L). No flatness assumption is imposed on M or S. For a cyclic generating module with generator u and proposed images d_n of u^[n], the necessary scalar-relation condition is \[ (a-b)u=0\quad\Longrightarrow\quad(a^n-b^n)d_n=0. \] It is not a general requirement that every annihilator of u also annihilate d_n. |

## prop:pd-single-operation

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00496 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-035 | known, cited | For a Z_(p)-algebra, a PD structure is uniquely determined by γ_p. The iteration coefficient (pm)!/((p!)^m m!) is a p-unit. |
| TA-I00497 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-036 | known, cited | A map δ:I→I satisfying the pth divided-power addition, scalar and factorial identities extends uniquely to a PD structure on I over a Z_(p)-algebra. |
| TA-I00608 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-147 | known, cited | For every prime p and n≥1, (p!)^(v_p(n!))/n! is a p-adic unit; its residue need not be1. |
| TA-I01674 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-60 | known, cited | All γ_n are determined by γ_p over a p-local ring. The two iteration orders have coefficients with valuations s_p(n)−1 and0 respectively, so the unit orientation must be used. |
| TA-I01677 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-63 | known, cited | A candidate p-th divided power with the displayed addition and scalar rules is proposed to extend to all divided powers. The digit formula has p-unit coefficients c_n=(p!)^(v_p(n!))/n!, but their reductions need not equal1. |
| TA-I05225 | E:RESEARCH_SA15:thm:DE-PD-pi | known, cited | \begin{theorem}\label{thm:DE-PD-pi} \status{Proved under stated hypotheses} Let $A$ be a $\mathbb Z_{(p)}$-algebra and $I\subset A$ an ideal. Divided-power structures on $I$ correspond bijectively, by $\gamma\mapsto\gamma_p$, to maps $\pi:I\to I$ satisfying \[ \pi(ax)=a^p\pi(x),\qquad \pi(x+y)=\pi(x)+\pi(y)+\sum_{i=1}^{p-1}\frac{x^iy^{p-i}}{i!(p-i)!}. \] The divided powers are given by the formula below, for every prime $p$, including $p=2$. \end{theorem} |
| TA-F8ee17ce5c95e | DRAFT_RESULT:PD:P_OPERATION | known, cited | Over Z_(p), scalar p-homogeneity and the divided binomial addition law determine and characterize gamma_p. |
| TA-Bf86d61984c69 | BODY DP-6 | known, cited | Let p be prime, A a Z_(p)-algebra, I an ideal, and pi:I to I a map. There is a unique PD structure on I with gamma_p=pi if and only if, for all a in A and x,y in I, \[ \pi(ax)=a^p\pi(x),\qquad \pi(x+y)=\pi(x)+\pi(y)+\sum_{i=1}^{p-1}\frac{x^iy^{p-i}}{i!(p-i)!}. \] The condition p! pi(x)=x^p is a consequence, not an additional hypothesis. If n=sum_i a_i p^i with 0 at most a_i less than p, then \[ \gamma_n(x)=\frac{(p!)^{v_p(n!)}}{n!} \prod_i(\pi^{\circ i}(x))^{a_i}, \qquad\pi^{\circ0}(x)=x. \] The displayed scalar is a unit of Z_(p). |

## prop:pd-torsion-free

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00499 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-038 | known, cited | If A is torsion-free over Z and π^n/n! lies in πA for all n≥1, the unique rational formula defines divided powers on (π), including representative independence. |
| TA-I01596 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-32 | proved | The earlier run notes that the factorial identity forces uniqueness in torsion-free rings but leaves factorial-torsion ambiguity otherwise. |
| TA-D00108 | physical IDEA CR06 (TA-D00108) | proved | Define PD ideals, free algebras and envelopes; prove the stable-kernel criterion and distinguish ordinary, uniform PD and elementwise PD nilpotence; compare Beck and crystalline-compatible differentials. Example and computed content: Compute divided monomial multiplication and iteration, finite Exp/Log, the two PD structures on (2) in Z/4, and the extra phi_p^e(dx) directions for a free divided variable. |
| TA-D00229 | physical IDEA CR06 (TA-D00229) | proved | Define PD ideals, free algebras and envelopes; prove the stable-kernel criterion and distinguish ordinary, uniform PD and elementwise PD nilpotence; compare Beck and crystalline-compatible differentials. Example and computed content: Compute divided monomial multiplication and iteration, finite Exp/Log, the two PD structures on (2) in Z/4, and the extra phi_p^e(dx) directions for a free divided variable. |
| TA-F9f476897c029 | DRAFT_RESULT:PD:TORSION_FREE | known, cited | In a Z-torsion-free ring, rational divided powers define a structure on I exactly when every x^n/n! remains in I. |
| TA-Fabb8e1b1cabf | DRAFT_RESULT:PD:TORSION_FREE@437914acb1ce | known, cited | In a Z-torsion-free ring, rational divided powers restrict to an ideal exactly when all x^n/n! stay in it. |
| TA-B03138d872bfa | BODY DP-1 | known, cited | Let A be torsion free as a Z-module, and let I be an ideal of A. There is a PD structure on I if and only if x^n/n! belongs to I, as a subset of A tensor_Z Q, for every x in I and n at least 1. Such a structure is unique and has gamma_n(x)=x^n/n!. If A is a Q-algebra, every ideal has this unique structure. |

## ex:pd-nonnormal

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00500 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-039 | false as stated; corrected statement proved | Membership π^n/n!∈A for every n suffices for divided powers on the principal ideal πA. |
| TA-Fa17dc6fa149f | unit3 finding 1. Landing in the ambient ring is weaker than preserving the ideal | proved | 1. Landing in the ambient ring is weaker than preserving the ideal Let A=Z_(2)[t²,2t] inside Q[t], and let I=(2t)A. This is a Z-torsion-free ring. Put x=2t. For every n≥1, |
| TA-Bdb16db18e54e | BODY DP-9 | proved | Let A=Z_(2)[t squared,2t] inside Q[t], and I=(2t)A. For every n at least 1, (2t)^n/n! belongs to A. Nevertheless (2t)^2/2!=2t squared does not belong to I, and I admits no PD structure. |

## cor:pd-dvr-quotient

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00502 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-041 | proved | For V/(π^m), m>1, the induced maximal-ideal divided powers are nilpotent exactly when e<p−1. |
| TA-I01697 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-81 | proved | For a mixed-characteristic DVR with uniformizer π and v_π(p)=e, the maximal ideal admits its unique divided powers exactly when e≤p−1. On V/(π^m), m>1, the structure induced from V is PD nilpotent exactly when e<p−1. |

## prop:pp-universal

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00642 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-181 | proved | Principal-parts diagonal neighbourhoods form the cosimplicial pro-system with its multiple O_X-actions; adjoining a vertex gives the shifted augmentation; finite-order differential operators are represented through principal parts. |
| TA-I01466 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-202 | proved | For X/S locally of finite type, infinitesimal neighbourhoods of the diagonal in X^(n+1) form a cosimplicial pro-object; its structure sheaves have n+1 distinct O_X-actions. The shifted construction adjoining a vertex has an augmentation. |
| TA-D00001 | physical IDEA CR01 (TA-D00001) | proved | Two scalar actions define principal parts; commutators prove the universal property; finite-order prolongation shifts the diagonal index; the extra last vertex contracts the augmented resolution. Example and computed content: For R[x], expand x^r at x+u and calculate Hasse derivatives, the derivative order shift and the signed contraction in degree zero. |
| TA-D00148 | physical IDEA CR01 (TA-D00148) | proved | Two scalar actions define principal parts; commutators prove the universal property; finite-order prolongation shifts the diagonal index; the extra last vertex contracts the augmented resolution. Example and computed content: For R[x], expand x^r at x+u and calculate Hasse derivatives, the derivative order shift and the signed contraction in degree zero. |
| TA-D00220 | physical IDEA CR01 (TA-D00220) | proved | Two scalar actions define principal parts; commutators prove the universal property; finite-order prolongation shifts the diagonal index; the extra last vertex contracts the augmented resolution. Example and computed content: For R[x], expand x^r at x+u and calculate Hasse derivatives, the derivative order shift and the signed contraction in degree zero. |
| TA-B687ed411430c | BODY TR-1 | known, cited | Let R to A be a homomorphism of commutative rings, I the kernel of multiplication A tensor_R A to A, and n a nonnegative integer. Set \[ P^n_{A/R}=(A\otimes_R A)/I^{n+1},\qquad P^n_{A/R}(M)=P^n_{A/R}\otimes_{A,\mathrm{right}}M. \] The left A-action comes from a to a tensor 1; the right action comes from a to 1 tensor a. Regard P^n_(A/R)(M) as an A-module by the left action. The universal map j_M^n:M to P^n_(A/R)(M), m to 1 tensor m, is R-linear. For A-modules M,N, define an R-linear map D:M to N to have order at most zero when it is A-linear, and order at most n when every commutator [D,a](m)=D(am)-aD(m) has order at most n-1. Only the zero map has order at most -1. There is a natural bijection \[ \operatorname{Hom}_A(P^n_{A/R}(M),N) \simeq\operatorname{Diff}^n_{A/R}(M,N),\qquad \phi\longmapsto\phi\circ j_M^n. \] For differential operators D:M to N and E:N to L of orders at most r and s, E composed with D has order at most r+s. No flatness or finite-generation hypothesis is imposed on the three modules. For A=R[x], writing u=y-x, \[ P^n_{A/R}=A[u]/(u^{n+1}),\quad j_A^n(x^r)=\sum_{m=0}^{\min(n,r)}\binom rm x^{r-m}u^m, \] and the right action sends a(x) to a(x+u). The coefficient operator partial^[m] satisfies partial^[m](x^r)=binom(r,m)x^(r-m). If m! is invertible it is partial^m/m!. Over F_p, partial^[p](x^p)=1 whereas partial^p(x^p)=0. |

## prop:ar-quotient

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00644 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-183 | known, cited | The intended Artin–Rees pro-module category is abelian, with no quasi-coherence assumption needed. |

## prop:transport-contraction

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I00645 | E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-184 | proved | The augmented shifted diagonal complex is contractible after forgetting the stratification, and its inverse limit is exact under the asserted coefficient conditions. |
| TA-I01472 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-208 | proved | The augmented shifted diagonal complex Q^bullet[M] is contractible after forgetting stratification, via an extra degeneracy; the author also asserts exactness after inverse limit under quasi-coherence. |
| TA-Bae7942e0b66f | BODY TR-6 | proved | For R to A, put \[ J_q=\ker(A^{\otimes_R(q+1)}\to A),\quad P^q_n=A^{\otimes_R(q+1)}/J_q^{n+1},\quad Q^q_n(M)=P^{q+1}_n\otimes_{A,\mathrm{last}}M\quad(q\ge0). \] The last vertex is the coefficient vertex. The cofaces insert 1 among the first q+1 ordinary factors, and their alternating sum gives the differential. With augmentation m to 1 tensor m, the complex \[ 0\longrightarrow M\longrightarrow Q^0_n(M) \longrightarrow Q^1_n(M)\longrightarrow\cdots \] is exact as a complex of additive groups and of modules for the final scalar action. The complexes of inverse systems and the compatible inverse-limit complex have the same augmentation exactness. Stationary elements of Q^0_n(M), namely the equalizer of its two cofaces, are exactly the image of M; the analogous assertion holds for the inverse system and its limit. This assertion does not make the entire complex linear for one common left scalar action. It also makes no claim that its exactness data commute with an arbitrary differential operator on M, or that arbitrary unrelated inverse limits are exact. |

## prop:pd-principal-sequence

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I01691 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-76 | proved | A normalized sequence π^[n] already lying in πA, satisfying multiplication and iteration, defines γ_n(πy)=π^[n]y^n. Membership in πA kills annihilator ambiguity. The canonical sequence for π=p is p^n/n!. |

## ex:pd-three-generator-ring

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I01692 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-77 | proved | IM01 L681 confirms the surviving torsion-free criterion pi^n∈n!A. The rank-three counterexample forces gamma_2(x)=y outside xA, so the claimed sufficiency is false. |
| TA-I01694 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-79 | proved | Earlier-run counterexample A=Z1⊕Zx⊕Zy, x²=2y,xy=y²=0, π=x. All π^n/n! lie in A, but γ_2(x)=y∉xA. |

## prop:transport-prolongation

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I01470 | E:DOSSIER_CRISTAUX_DESCENTES:SA15-206 | proved | For k[t], the commutator [d/dt,t]=1 verifies that differentiation is first order but not O_X-linear; formalization should turn it into a left-linear pro-map. |
| TA-B14006b37fd80 | BODY TR-5 | proved | Let R to A be as in TR-1, and D:M to N an R-linear differential operator of order at most r. Acting by D in the final factor defines, for every n at least zero, natural maps \[ P^{n+r}_{A/R}(M)\longrightarrow P^n_{A/R}(N). \] These are compatible with the transition maps and are linear for the unchanged left A-action. The same assertion holds with any number of unchanged factors, using the powers of the small-diagonal ideal. On the inverse limits the induced operator is continuous. It is not asserted to preserve each fixed index or to be linear for the final scalar action. For A=R[x], M=N=A and D=partial_x, this is partial_u from A[u]/(u^(n+2)) to A[u]/(u^(n+1)). It obeys partial_y(yf)-y partial_y(f)=f. |

## thm:pd-canonical-weight

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-I05378 | E:RESEARCH_SA17:B:PD-bounds | proved | \begin{lemma}[Proved: canonical divided powers, including torsion] \label{B:PD-bounds} Every $p$-adically complete ring $A$ has the canonical divided powers \[ \gamma_m(pa)=\frac{p^m}{m!}a^m\quad(m\geq1) \] on $pA$. They descend to $A/p^NA$. If $p\geq3$, these divided powers are nilpotent modulo $p^N$: every divided-power monomial of total weight at least $2N$ is zero. For $p=2$, their restriction to $4A$ is nilpotent modulo $2^N$, with weight $N$ sufficient. The divided powers on $2\mathbb Z_2/2^N\mathbb Z_2$ need not be nilpotent when $N\geq2$. \end{lemma} |
| TA-I03131 | E:DOSSIER_DE_RHAM:SA08-C206 | proved | For the canonical PD ideal pZ_p, a_p(n)=((p-2)n+s_p(n))/(p-1); the ideal generated by p^n/n! for n>=i is p^{b_p(i)}Z_p, b_p(i)=min_{n>=i}a_p(n). |

## ex:pd-theta-quotient

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-F0653cdeb1da4 | unit3 finding 3. The finite normal-form quotients need not inherit divided powers | proved | 3. The finite normal-form quotients need not inherit divided powers Work over W=Z_(2), with p=2 and ν=1. The truncated free divided-power ring has coordinates Λ₀,Λ₁ and relations Λ₀²=2Λ₁, Λ₁²=0. Impose Λ₀=2. Put θ=Λ₁−2. The resulting ring is |
| TA-Beaf2a155411f | BODY DP-13 | proved | Take p=2,nu=1 in DP-12, with the descended structure of DP-11. The principal ideal (theta) of W^(1) is not PD-stable. In the quotient by theta, which is W/4, the image of gamma_2(theta) is -2 and is nonzero. For general p and nu=0, W^(0)=W/(p^p) has its cutoff structure gamma_p(p)=0. The value of the canonical rational divided power on (p) in W is p^(p-1)/(p-1)!, whose image in W/(p^p) is nonzero. The cutoff structure therefore is not compatible with that canonical base structure. |

## ex:pd-derivation-term

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-Fb119642ea723 | unit3 finding 4. A missing term in the specialized derivation formula | proved | 4. A missing term in the specialized derivation formula The correct formula from their Lemma 5.2 is |

## ex:pd-indecomposables

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-Fe2fea943362f | unit3 finding 5. Prime-power differentials do not factor through DP indecomposables | proved | 5. Prime-power differentials do not factor through DP indecomposables Let R=F_p and A=Γ_R^+(x), the nonunital free divided-power algebra on one generator. Let QA be the quotient of A in which products and all γ_n(a), n>1, vanish. Thus the class of a=γ_p(x) in QA is zero. In the paper's Beck differential module, the valid derivation formula gives |
| TA-B37cc48bdc233 | BODY DP-22 | proved | Let A=Gamma_(F_p)^+(F_p x). Let Q_PD(A) be the quotient of A by the F_p-subspace generated by products ab and by gamma_n(a) for a in A and n at least 2. In Omega_(A/F_p) with its structure from DP-20, \[ \phi_p(d\gamma_p(x))=\phi_p^2(dx)\ne0. \] Consequently the additive function a to phi_p(da) does not factor through Q_PD(A). It does annihilate ordinary products, so it factors through the ordinary quotient A/A squared. The latter statement is an additive/Frobenius-semilinear factorization, not an assertion of ordinary scalar linearity over a general base ring. |

## prop:pd-polynomial-laws

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-F8a334cd5586c | DRAFT_RESULT:PD:POLYNOMIAL_LAWS | known, cited | Hom_R(Gamma_R^d(M),N) represents homogeneous degree-d polynomial laws, natural under every scalar extension. |
| TA-F28c19b8c3a8e | DRAFT_RESULT:PD:POLYNOMIAL_LAWS@7c4b6278b743 | known, cited | Hom(Gamma^d M,N) represents homogeneous degree-d laws for all modules over all commutative rings. |
| TA-F774ee1b73d50 | DRAFT_RESULT:PD:POLYNOMIAL_LAWS@5344cb9c34dd | known, cited | Gamma^d(M) represents homogeneous polynomial laws over every scalar extension. |
| TA-Be62874b4576d | BODY DP-4 | known, cited | Let M,N be R-modules and d a nonnegative integer. A polynomial law M to N is a family of maps f_S:S tensor_R M to S tensor_R N, natural for all commutative R-algebras S. It is homogeneous of degree d when f_S(sm)=s^d f_S(m). There is a natural bijection \[ \operatorname{Hom}_R(\Gamma_R^d(M),N) \simeq\{\text{homogeneous degree-d polynomial laws }M\to N\}, \] whose universal law is m to m^[d]. Naturality is required for every scalar extension, not only for evaluation on M. For M=R x direct-sum R y, a degree-two law is specified by arbitrary a,b,c in N and has value a s squared+b s t+c t squared on s x+t y after each scalar extension. In characteristic 2 the associated polarization does not determine a and c. There is an isomorphism Gamma_Z^2(Z/2)=Z/4, with x^[2] corresponding to 1. The symmetric invariant tensor module ((Z/2) tensor_Z (Z/2))^(S_2) is Z/2. The canonical map from the former module to the latter has kernel generated by 2x^[2]. |

## cor:pd-annihilator-length

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-F7e001248298f | DRAFT_RESULT:HUA:PD:ANNIHILATOR | proved | The exact scalar annihilator of W^(nu) is (p^C_nu), with C_nu=nu+p v_p(lambda_nu). |
| TA-F118300b74140 | DRAFT_RESULT:HUA:PD:LENGTH | proved | Over a DVR with uniformizer p, length_W(W^(nu))=p^(nu+1). |

## ex:pd-weak-logarithm

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-F9062c8e684e1 | DRAFT_RESULT:PD:WEAK_LOG | proved | The condition (n−1)!J^[n]=0 eventually ensures a finite logarithm but need not give a finite exponential or inverse. |
| TA-B99b6e5534792 | BODY DP-16 | proved | The condition (n-1)! J^[n]=0 for every sufficiently large n makes the formula for Log in DP-15 finite, but need not make Exp finite or Log injective. For the canonical rational PD structure on (2) inside Z/4, gamma_(2^e)(2)=2 for every e at least 0, the weighted-cutoff condition holds, and Log(3)=0. For the different structure on the same ideal with gamma_n=0 for all n at least 2, Exp(2)=3 and Log(3)=2. |

## prop:pd-zero-product

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-Fa225ac2cd1e7 | DRAFT_RESULT:KKM:ABELIAN | known, cited | Zero-product PD algebras are modules with additive prime-power operators satisfying p-torsion, Frobenius-semilinearity and distinct-prime annihilation. |
| TA-Ba808146c4067 | BODY DP-17 | known, cited | Let M be an R-module with zero multiplication. PD structures on M are equivalent to collections of additive maps phi_p:M to M indexed by primes, satisfying \[ p\phi_p=0,\qquad\phi_p(rm)=r^p\phi_p(m),\qquad \phi_p\phi_q=0\quad(p\ne q). \] The associated operations are gamma_1=id, gamma_(p^e)=phi_p iterated e times, and gamma_n=0 for n>1 not a prime power. |

## prop:pd-beck-module

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-F22d3fd7593ce | DRAFT_RESULT:KKM:BECK_MODULES | known, cited | Beck modules over A are left modules over U(A)=A_+ tensor_R U(0), with phi_p a=0 for a in A. |
| TA-Fccc95c23b234 | DRAFT_RESULT:KKM:DERIVATION | known, cited | A Beck PD derivation obeys the full sum s gamma_n(a)=sum_(j=1)^n gamma_(n−j)(a) phi_j(s(a)). |
| TA-B2ae75c20ff58 | BODY DP-18 | known, cited | A Beck module over a nonunital PD R-algebra A is an abelian group object in the category of PD algebras over A. Such objects are equivalent to A_+-modules M with additive operations phi_p satisfying the three relations in DP-17 and the additional relation phi_p(am)=0 for a in A. Let U(0) be the ring generated by R and the symbols phi_p with relations p phi_p=0, phi_p r=r^p phi_p, and phi_p phi_q=0 for distinct primes. Scalars need not be central. There is a ring U(A) with underlying left A_+-module A_+ tensor_R U(0) and additional multiplication relation phi_p a=0 for a in A. Beck modules are precisely left U(A)-modules. Put phi_1=id, phi_(p^e)=phi_p^e, and phi_n=0 for n>1 not a prime power. The corresponding PD semidirect extension has underlying R-module A direct-sum M and operations \[ (a,m)(b,n)=(ab,an+bm), \] \[ \gamma_k(a,m)=\left(\gamma_k(a),\ \phi_k(m)+ \sum_{\substack{i+j=k\\i,j\ge1}}\gamma_i(a)\phi_j(m)\right). \] |
| TA-B0e7997350b10 | BODY DP-19 | known, cited | Let M be a Beck module over A. An R-linear map s:A to M defines a PD section a to (a,s(a)) of A semidirect M to A if and only if \[ s(ab)=a s(b)+b s(a),\qquad s(\gamma_n(a))=\sum_{j=1}^n\gamma_{n-j}(a)\phi_j(s(a)), \quad\gamma_0(a)=1. \] In particular, over a Z_(p)-algebra, \[ s(\gamma_p(a))=\gamma_{p-1}(a)s(a)+\phi_p(s(a)). \] The formula with the first summand omitted is false in general. It is already false for the nonunital ideal x Q[x] with its rational divided powers, M=Q[x] dx, all prime operations zero on M, and s ordinary differentiation. |

## thm:pd-beck-differentials

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-F2859804b5407 | DRAFT_RESULT:KKM:DIFFERENTIALS | known, cited | Ordinary Kahler differentials carry the canonical Beck-module structure and represent PD derivations. |
| TA-Ff4c661b15ccb | DRAFT_RESULT:KKM:FREE_DIFFERENTIALS | known, cited | For A=Gamma_R^+(V), Omega_A/R is U(A) tensor_R V. |
| TA-S00008 | source-body thm:beck-pd-differentials | known, cited | \begin{theorem}[Differentials in the category of PD algebras] \label{thm:beck-pd-differentials} The ordinary K\"ahler differential module $\Omega_{A/R}$ admits a canonical $U(A)$-module structure for which its universal derivation is a PD derivation. With this structure it represents PD derivations into Beck modules. If $A=\Gamma_R^+(V)$ is free, then \[ \Omega_{A/R}\simeq U(A)\otimes_R V \] as $U(A)$-modules. \end{theorem} |

## cor:pd-free-differentials

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-F9e2d315e212f | DRAFT_RESULT:KKM:ONE_VARIABLE | known, cited | For one free divided variable, ordinary Omega is A_+dx plus (A_+/p)phi_p^e(dx) over all prime powers. |
| TA-F6c1a4c956253 | DRAFT_RESULT:PD:RESTRICTED_DIFFERENTIALS | known, cited | Setting all phi_p to zero gives the differential module satisfying d gamma_n(a)=gamma_(n−1)(a) da. |
| TA-Bb46165d93c2b | BODY DP-21 | known, cited | For A=Gamma_R^+(R x), as an A_+-module, \[ \Omega_{A/R}=A_+\,dx\ \oplus\!!! \bigoplus_{\substack{p\ \mathrm{prime}\\e\ge1}} (A_+/p)\,\phi_p^e(dx). \] For every n at least 1, \[ d\gamma_n(x)=\sum_{j=1}^n\gamma_{n-j}(x)\phi_j(dx),\qquad \phi_n(dx)=\sum_{i=0}^{n-1}(-1)^i\gamma_i(x)d\gamma_{n-i}(x). \] For a general A, quotienting Omega_(A/R) by the U(A)-submodule generated by all images of the phi_p gives the module representing ordinary derivations satisfying \[ d\gamma_n(a)=\gamma_{n-1}(a)\,da. \] This is the PD-compatible differential module. For the free algebra on a free module with basis x_1,...,x_r, this quotient is free over A_+ on dx_1,...,dx_r. Over Q the ordinary and PD-compatible modules agree. |

## ex:pd-square-zero

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-B9bb00c762ea7 | BODY DP-2 | proved | Let A be an F_p-algebra and I an ideal with I squared zero. A PD structure on I is equivalent to an additive map phi:I to I satisfying phi(ax)=a^p phi(x) for a in A and x in I. The operations are gamma_1=id, gamma_(p^e)=phi iterated e times for e at least 1, and gamma_n=0 for n greater than 1 which is not a power of p. For A=F_p[epsilon]/(epsilon squared) and I=(epsilon), the two choices phi=0 and phi(c epsilon)=c^p epsilon give distinct PD structures. In the second one gamma_(p^e)(epsilon)=epsilon for every e at least 0, although I squared is zero. |

## prop:transport-coefficients

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-B89d013ccee34 | BODY TR-2 | known, cited | Let X to S be smooth and E a finite locally free O_X-module. A stratification is a compatible family of isomorphisms epsilon:p_2^*E to p_1^*E on all finite-order diagonal neighbourhoods in X times_S X, equal to the identity on the diagonal, and satisfying epsilon_12 epsilon_23=epsilon_13 on all finite-order small-diagonal neighbourhoods in X times_S X times_S X. On an étale coordinate chart x_1,...,x_d, put u_i=y_i-x_i and write \[ \epsilon(1\otimes e)=\sum_{\alpha\in\mathbf N^d}u^\alpha D_\alpha(e). \] The corresponding operators satisfy \[ D_0=\mathrm{id},\qquad D_\alpha(ae)=\sum_{\beta+\gamma=\alpha} \partial^{[\beta]}(a)D_\gamma(e),\qquad D_\alpha D_\beta=\binom{\alpha+\beta}{\alpha}D_{\alpha+\beta}. \] Here partial^[beta] is the multivariable Hasse operator on the étale coordinate chart. Conversely, an operator family satisfying these identities determines the stratification on that chart. Its degree-one part \[ \nabla e=\sum_i D_{e_i}(e)\otimes dx_i \] is an integrable S-connection, with the positive sign determined by u=y-x and transport from the second vertex to the first. |

## ex:transport-higher

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-Bbae6638614f9 | BODY TR-4 | proved | Let A=F_p[x] and E=A squared, with a fixed basis. Let N be a nonzero constant two-by-two matrix with N squared zero. The rule on constant basis vectors \[ \epsilon(1\otimes e)=(1+u^pN)e, \] extended by the right scalar rule, is a stratification to every order. It and the canonical constant-basis stratification induce the same connection. The identity map on E is horizontal for these two connections but is not a morphism between the two stratifications. This example does not assert that the stratified objects are nonisomorphic. On the rank-one module F_p[x] e, the connection \[ \nabla(fe)=(f'+f)e\otimes dx \] is integrable and does not arise from an ordinary stratification. Thus the forgetful functor in characteristic p can fail both to be full and to be essentially surjective. |

## prop:pd-binary-detector

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-C-STACKS07LJ-P2 | CURRENT_CORRECTION:Stacks07LJ:characteristic-two-detector | false as stated; corrected statement proved | In the displayed finite detector over F_2, for z=ax^2+bxy+cy^2+du+ev+fuv, the corrected operations are gamma_2(z)=au+cv+de uv, gamma_3(z)=(dc+ea)uv, gamma_4(z)=ac uv, and gamma_n(z)=0 for n>=5. The published gamma_p formula omits the de uv term when p=2 and fails PD addition at u+v. This correction proves only the characteristic-two detector, with uv nonzero; it does not certify the all-prime source assertions or the Dieudonne application. |

## ex:pd-presentation-sign

| Row | Source identity | Candidate status | Exact mathematical scope |
|---|---|---|---|
| TA-C-KKMV2-PRESENTATION-SIGN | CURRENT_CORRECTION:KKM2502.05956v2:universal-presentation-sign | false as stated; corrected statement proved | The second universal-module relation displayed just before Theorem 5.4 is printed as 1 tensor gamma_n(a) - phi_n tensor a + sum_(i+j=n) gamma_i(a) phi_j tensor a. The mixed sum must have a minus sign, consistently with the valid full derivation formula in Lemma 5.2. For n=2 over Q on the free PD algebra on x, the printed relation maps to d(gamma_2(x))+x dx=2x dx, which is nonzero. The corrected relation maps to zero. This version-specific printing correction is separate from the already assigned missing specialized derivation term and Remark 6.4 indecomposable diagnostic. |

