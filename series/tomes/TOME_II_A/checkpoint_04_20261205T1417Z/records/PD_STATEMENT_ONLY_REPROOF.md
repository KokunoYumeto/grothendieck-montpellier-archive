# Chapter 1 statement-only re-proof record

## Exposure, identity and scope

This is a fresh same-model mathematical reconstruction by **GPT-6 Astra (OpenAI)**, in the ChatGPT Pro mode designated by the task. The numerical effort setting is not exposed. It is not an independent-model review and it is not a formal certificate.

Before writing these derivations I read only `BLIND_STATEMENTS_CHAPTER_01.md`, whose SHA-256 I recomputed as `9f17f63b74d27e2dd6896aa3bdc310d6716f04203aed2b87fe24c5f696d5edec`, and subsequently the statement-only supplement `BLIND_STATEMENTS_CHAPTER_01_SUPPLEMENT_01.md`, whose SHA-256 I recomputed as `b47714010689c0001f1d770a928b9e3da27346e703551fe6f23667129bf89b4f`. I have not opened the printed/source proofs, current chapter drafts, previous mathematical derivations, audit proof steps, or proof-ledger key-step columns. The packet itself contains historical provenance; reading that provenance does not make those historical checks current checks.

The assigned mathematical scope is DP-1 through DP-23 and TR-1 through TR-6. CI-1 through CI-6 are reserved for Chapter 2. DOC-1 is documentary, not a proof claim. No source or theorem statement external to these packets has been opened for this reconstruction. Ordinary definitions of tensor products, polynomial rings, localization and Kähler differentials are used. The étale-coordinate argument below uses the defining unique-lifting property of an étale morphism against nilpotent thickenings; it does not use a cited proof of the connection/stratification equivalence.

This file is to be preserved before any later comparison with the source proofs. The arguments below are mathematical arguments, not claimed computer or formal verification. The parent worker is carrying out separate definition-based computations and checkpoint preservation.

## Arithmetic preliminaries used in several proofs

Write \(v_p(n!)=\sum_{j\ge1}\lfloor n/p^j\rfloor=(n-s_p(n))/(p-1)\). The first equality counts how often each integer contributes a factor of \(p\); writing \(n\) in base \(p\) and summing the geometric series gives the second.

Let \(U_p(n!)=n!/p^{v_p(n!)}\). Separating the multiples of \(p\), reducing the other factors in complete blocks of length \(p\), and iterating gives

\[
U_p(n!)\equiv(-1)^{v_p(n!)}\prod_i a_i!\pmod p,
\qquad n=\sum_i a_i p^i.
\]

Here Wilson's congruence follows directly by pairing each nonzero residue with its inverse; the unpaired residues are \(1,-1\). For \(p=2\) the sign is harmless. These formulas in particular show

\[
\frac{(p^{a+b})!}{(p^a)!((p^b)!)^{p^a}}\equiv1\pmod p.
\tag{A1}
\]

The quotient in (A1) is an integer of valuation zero. More generally the same argument gives \((kp^b)!/[k!((p^b)!)^k]\equiv1\pmod p\).

A second useful elementary fact is

\[
\gcd_{1\le i<n}\binom ni=
\begin{cases}p,&n=p^e,\ e\ge1,\\1,&n>1\text{ is not a prime power}.\end{cases}
\tag{A2}
\]

Indeed, a prime \(\ell\) divides every interior binomial coefficient exactly when \((1+T)^n=1+T^n\) over \(\mathbf F_\ell\). Writing \(n=\ell^e h\), with \(\ell\nmid h\), the coefficient of \(T^{\ell^e}\) in \((1+T^{\ell^e})^h\) shows that \(h=1\) is necessary. It is sufficient by Frobenius. For \(n=p^e\), the valuation of \(\binom{p^e}{p^{e-1}}\) is one, by the factorial formula, so the common divisor has no higher power of \(p\).

## DP-1 — torsion-free uniqueness and existence

Repeated application of the PD product axiom gives \(x^n=n!\gamma_n(x)\). If \(A\) is torsion-free over \(\mathbf Z\), it injects into \(A\otimes\mathbf Q\), so any divided powers must equal \(x^n/n!\). Their required membership is membership in \(I\), not merely in \(A\).

Conversely, if every \(x^n/n!\) belongs to \(I\), define the operations by that formula. Every PD identity is the usual polynomial identity in the rational algebra. Injection into that algebra proves the identity in \(A\). For a \(\mathbf Q\)-algebra, \(x^n/n!=x(x^{n-1}/n!)\) lies in every ideal containing \(x\). This proves existence and uniqueness with exactly the stated hypothesis.

## DP-2 and DP-17 — zero-product classification

I prove the general zero-product assertion first. In a nonunital algebra \(M\) with zero multiplication, the PD addition axiom says that every \(\gamma_n\) is additive. The product axiom says

\[
\binom ni\gamma_n(m)=0\quad(0<i<n).
\]

By (A2), \(\gamma_n=0\) unless \(n=1\) or \(n=p^e\); and \(p\gamma_{p^e}=0\). Put \(\phi_p=\gamma_p\). Scalar homogeneity gives \(\phi_p(rm)=r^p\phi_p(m)\). Formula (A1), together with \(p\)-torsion of the output, turns the iteration axiom into

\[
\gamma_{p^{e+1}}=\gamma_p\gamma_{p^e}.
\]

If \(p\ne q\), the iteration axiom for \(\gamma_p\gamma_q\) has an operation of non-prime-power index on the right, hence \(\phi_p\phi_q=0\).

Conversely, suppose the displayed conditions on the \(\phi_p\)'s hold. Define the operations as in the packet. They are additive and homogeneous of the required degree. For the product axiom, its left side is zero; if the operation on the right can be nonzero, its index is \(p^e\), and (A2) makes the binomial coefficient divisible by \(p\). For the iteration axiom, two indices which are powers of the same prime give the prescribed iterate, since the coefficient is one modulo that prime by (A1). Indices involving distinct primes give zero on both sides. An index that is not a prime power likewise gives zero, and indices equal to one are immediate. Thus all axioms hold.

For DP-2 take the scalar ring to be the ambient \(\mathbf F_p\)-algebra \(A\) and the zero-product module to be its square-zero ideal \(I\). Every other prime is invertible, so all \(\phi_q\), \(q\ne p\), vanish. This gives precisely the one Frobenius-semilinear map in the statement. In \(\mathbf F_p[\epsilon]/\epsilon^2\), both zero and \(c\epsilon\mapsto c^p\epsilon\) satisfy the scalar rule: the nilpotent part of a scalar has no effect on its action on \(I\), and its \(p\)-th power has no nilpotent part. The latter map is the identity on the underlying one-dimensional \(\mathbf F_p\)-space. Its iterates give the stated nonterminating powers.

## DP-3 — free algebras, arbitrary modules and base change

For a free module on variables \(X_i\), form the free \(R\)-module with basis \(X^{[\alpha]}=\prod_i X_i^{[\alpha_i]}\), where multi-indices have finite support, and multiplication

\[
X^{[\alpha]}X^{[\beta]}=
\prod_i\binom{\alpha_i+\beta_i}{\alpha_i}X^{[\alpha+\beta]}.
\]

Associativity follows by cancelling factorials in the integer multinomial coefficients. On a nonconstant basis monomial put

\[
\gamma_n(X^{[\alpha]})=
\frac{\prod_i(n\alpha_i)!}{n!\prod_i(\alpha_i!)^n}
X^{[n\alpha]}.
\tag{F1}
\]

The coefficient is integral: it counts partitions into \(n\) unordered nonempty blocks, each having \(\alpha_i\) objects of colour \(i\). Define operations on finite sums using the PD addition and scalar formulas. All axioms now hold as integral polynomial identities. One way to check the identities without cancellation in a torsion ring is to check them first in the corresponding free algebra over \(\mathbf Z\), whose basis makes it torsion-free and embeds it into the rational polynomial algebra by \(X^{[\alpha]}\mapsto X^\alpha/\alpha!\). The resulting identities have integral coefficients, so remain true after every base change. Evaluation of the variables in a target PD ideal gives a unique PD map, proving the free universal property.

For an arbitrary module, choose a free presentation \(L\twoheadrightarrow M\) with kernel \(N\). In \(\Gamma_R(L)\), let \(K\) be the ordinary ideal generated by all \(\gamma_n(z)\), \(z\in N\), \(n\ge1\). It is PD-stable. For a generator multiplied by a scalar in the algebra, the scalar and iteration axioms give

\[
\gamma_m(b\gamma_n(z))=
b^m\frac{(mn)!}{m!(n!)^m}\gamma_{mn}(z)\in K.
\]

For sums of such terms, every positive-degree term in the addition formula contains a factor already in \(K\). The quotient therefore has divided powers. Its PD maps to \((B,J)\) are exactly the linear maps \(L\to J\) killing \(N\), hence exactly \(M\to J\). This proves both the presentation and its independence of choices. It also proves the stated kernel assertion, including PD stability.

The same generators and relations, or the same universal property over \(S\), show that \(S\otimes_R\Gamma_R(M)\to\Gamma_S(S\otimes_RM)\) is an isomorphism, degree by degree. Tensor right-exactness suffices for the module presentation; no flatness enters.

If \(au=bu\), scalar homogeneity forces \((a^n-b^n)d_n=0\). The degree-two computation in DP-4 below shows why replacing this condition by \(\operatorname{Ann}(u)d_n=0\) would be wrong.

## DP-4 — polynomial laws and degree-two torsion

For a free module with finite chosen basis, evaluate a law at \(\sum_i T_i x_i\) over the polynomial ring \(R[T_i]\). Its value is a finite polynomial with coefficients in \(N\). Naturality recovers every evaluation by substituting the desired scalars for the \(T_i\). Homogeneity, tested with a further independent variable \(z\), says that only monomials of total degree \(d\) occur. Thus such a law is exactly an assignment of an element of \(N\) to each divided monomial of weight \(d\), or an \(R\)-linear map from \(\Gamma_R^d(M)\). For an infinite free basis apply this argument on finite subsets and use compatibility under their inclusions.

For arbitrary \(M\), use a free presentation \(L\twoheadrightarrow M\). Over every \(R\)-algebra \(S\), the map \(S\otimes L\to S\otimes M\) is surjective, and its kernel is the image of \(S\otimes N\). A law on \(L\) descends precisely when it is invariant under adding these kernel vectors. Comparing coefficients after adjoining independent polynomial variables says precisely that the associated functional kills the degree-\(d\) part of the ideal generated by the \(\gamma_n(z)\), \(z\in N\). The quotient is \(\Gamma_R^d(M)\) by DP-3. This proves the claimed representation for all scalar extensions, including nonflat ones.

A free rank-two module in degree two has basis \(x^{[2]},xy,y^{[2]}\), giving the three arbitrary coefficients \(a,b,c\). Polarization cancels the square terms in characteristic two.

For \(M=\mathbf Z/2\), use \(L=\mathbf Zx\), \(N=2\mathbf Zx\). In degree two, the quotient ideal is generated by

\[
\gamma_2(2kx)=4k^2x^{[2]},\qquad (2kx)x=4kx^{[2]}.
\]

It is exactly \(4\mathbf Zx^{[2]}\), proving \(\Gamma^2_\mathbf Z(\mathbf Z/2)=\mathbf Z/4\). The tensor square is \(\mathbf Z/2\), on which the switch is the identity. The canonical divided-power-to-invariant-tensor map sends \(x^{[2]}\) to \(x\otimes x\), so is reduction modulo two and has the asserted kernel. In particular \(2x=0\) does not imply \(2x^{[2]}=0\).

## DP-5 — quotient, envelope and gluing

If divided powers descend through \(B\to B/K\), an element of \(K\cap J\) must have every divided power in \(K\). Conversely, suppose this stability holds. If \(x-y\in K\cap J\), expand \(\gamma_n(y+(x-y))\). All terms except \(\gamma_n(y)\) contain a divided power of \(x-y\), hence lie in \(K\). Thus the quotient operation is well-defined and all axioms descend.

For the envelope take the free PD algebra over \(A\) on symbols \(t_x\), one for each \(x\in I\). Start with the ordinary ideal generated by \(t_x-x\). Repeatedly adjoin all \(\gamma_n(z)\) with \(z\) in the current ideal intersected with the positive PD ideal, and take the union. An element of that union appears at a finite stage, so the union has the required PD stability. Its quotient is a PD pair receiving \(A\), with \(I\) in the PD ideal. Every target in the stated category gives the free evaluation map \(t_x\mapsto f(x)\); this kills the initial relations and every subsequent closure step. It therefore factors uniquely. This construction asks for no compatibility with an unmentioned base PD structure.

For gluing, use the generating series \(G_I(x;t)=\sum\gamma_n^I(x)t^n\). It satisfies \(G_I(x+y)=G_I(x)G_I(y)\) and \(G_I(-x)=G_I(x)^{-1}\), coefficientwise. Define \(G(x+y)=G_I(x)G_J(y)\). If another presentation differs by \(z\in I\cap J\), the two common factors \(G_I(z)\) and \(G_J(-z)\) cancel because the operations agree there. Thus the proposed formula is well-defined.

Addition and scalar homogeneity follow immediately. For product and iteration identities, expand in the divided monomials in two formal variables. Mixed terms belong to \(I\cap J\); their operation can be computed in either ideal and agrees. Scalar homogeneity and the iteration formula reduce every expanded term to the image of a divided monomial in the free two-variable algebra. The remaining identities are the integral identities verified in (F1). They therefore hold in \(B\), without dividing by any integer. Finally the addition axiom forces the formula, proving uniqueness.

## DP-6 — reconstruction from the prime operation

Necessity of the two rules follows from the PD scalar and addition axioms; for \(i<p\), \(\gamma_i(x)=x^i/i!\) because these factorials are units.

The two rules also force \(p!\pi(x)=x^p\). Add \(x\) to itself \(p\) times using the addition rule. Comparing with the scalar rule gives

\[
(p^p-p)\pi(x)=\frac{p^p-p}{p!}x^p.
\]

The coefficient \((p^p-p)/p!= (p^{p-1}-1)/(p-1)!\) is a unit of \(\mathbf Z_{(p)}\). Cancelling this unit, rather than cancelling \(p\), gives the assertion.

Set \(y_i=\pi^{\circ i}(x)\). Then \(y_i^p=p!y_{i+1}\). In a genuine PD algebra the digit product and iteration formulas give

\[
\gamma_n(x)=\frac{(p!)^{v_p(n!)}}{n!}\prod_i y_i^{a_i}.
\tag{P1}
\]

For clarity, this identity also supplies an existence argument that does not assume torsion-freeness of \(A\). The free divided-power algebra over \(\mathbf Z_{(p)}\) on any set of variables has the ordinary ring presentation on their prime iterates \(Y_{s,i}\), with relations

\[
Y_{s,i}^{p}=p!Y_{s,i+1}.
\tag{P2}
\]

Indeed \(Y_{s,i}\) is a unit multiple of \(X_s^{[p^i]}\), and digit monomials give the free divided basis; monic reduction in (P2) has those same monomials as a basis. For a map \(\pi\) satisfying the two rules, map \(Y_{s,i}\) to \(\pi^{\circ i}(s)\), with one formal generator for every \(s\in I\). The forced identity above makes this a ring map. It commutes with \(\pi\) on the generators. Since every element of the positive ideal is an ordinary finite sum of scalar multiples of these generators, the two assumed rules make it commute with \(\pi\) on the entire ideal. Formula (P1) then makes it commute with every reconstructed operation. The free PD axioms descend to its image \(I\). This proves existence.

The same formula proves uniqueness. Its scalar is a unit because numerator and denominator have the same \(p\)-valuation; no factorial with a factor of \(p\) is being inverted in \(A\).

## DP-7 — digit coefficient and characteristic-p presentation

Multiplying the divided powers with indices \(p^i\), including repetitions, gives

\[
\prod_i\gamma_{p^i}(x)^{a_i}
=\frac{n!}{\prod_i((p^i)!)^{a_i}}\gamma_n(x).
\]

Legendre's formula shows that the displayed multiplier has valuation zero. The unit-factorial congruence in the preliminaries gives the inverse multiplier

\[
u_n\equiv\prod_i(a_i!)^{-1}\pmod p.
\]

For \(p=3,n=2\), this is \(1/2=2\) in \(\mathbf F_3\). In the free algebra, each \((X^{[p^i]})^p\) is a coefficient of valuation one times \(X^{[p^{i+1}]}\), so vanishes in characteristic \(p\). The box monomials in the resulting truncated polynomial presentation map to unit multiples of the distinct divided basis elements, indexed by base-\(p\) digits. Thus the map is an isomorphism. It proves both \(x^p=0\), \(x^{[p]}\ne0\), and, for \(p=2\), \(u_0u_2=\binom51x^{[5]}=x^{[5]}\).

## DP-8 — valuation boundary

The displayed valuation identity is Legendre's formula applied to \(u^n/n!\). By DP-1, a PD structure on \((u)\) is equivalent to

\[
na-v_p(n!)\ge a\quad(n\ge1),
\]

because scalar multiples of \(u\) then satisfy the same condition. Taking \(n=p\) gives \(a\ge1/(p-1)\). Conversely, for that bound,

\[
(n-1)a-v_p(n!)\ge\frac{s_p(n)-1}{p-1}\ge0.
\]

If the inequality is strict, the linear term in the valuation tends to positive infinity. At equality the subsequence \(n=p^j\) has constant valuation \(1/(p-1)\), so the terms do not tend to zero. Below the boundary that subsequence tends to negative infinity. Since \(v(\varpi)=1/e\), the two uniformizer criteria follow. A valuation tending to infinity is a convergence-to-zero assertion; summing a series still needs a complete, separated receiving topology.

## DP-9 — failure of ideal membership

In \(A=\mathbf Z_{(2)}[t^2,2t]\), even-degree coefficients can be arbitrary elements of \(\mathbf Z_{(2)}\), while odd-degree coefficients must be divisible by two. The coefficient \(2^n/n!\) has valuation \(s_2(n)\ge1\), so its degree-\(n\) monomial lies in \(A\) for every \(n\). In \((2t)A\), however, the degree-two coefficient is divisible by four: it comes from \(2t\) times the degree-one coefficient of an element of \(A\). Thus \(2t^2\notin(2t)A\). The domain is torsion-free, so DP-1 rules out a PD structure on this ideal.

## DP-10 — finite free truncation

Legendre's formula gives \(v_p(c_i)=1\). Construct the quotient successively, starting with the top variable \(\Lambda_\nu\), then adjoining \(\Lambda_{\nu-1}\), and continuing downwards. At each step the relation is monic of degree \(p\) in the variable just adjoined. Division by a monic polynomial works over every coefficient ring, so the box monomials are a \(W\)-basis.

In the free divided-power algebra, \((X^{[p^i]})^p=c_iX^{[p^{i+1}]}\). Digit monomials are unit multiples of \(X^{[n]}\), by DP-7. The presentation therefore identifies with the quotient by all basis elements of weight at least \(N=p^{\nu+1}\). This is an ordinary ideal and is PD-stable: every term in the divided power of a homogeneous positive-weight term has multiplied weight, and the sum formula preserves the lower weight bound. Hence the positive ideal inherits its operations. Every monomial of weight at least \(N\) maps to zero. No infinite completion occurs.

## DP-11 — imposing the distinguished value p

Let \(K=(\Lambda_0-p)\subset A_\nu\), and let \(J\) be its positive-weight ideal. The augmentation \(\epsilon:A_\nu\to W\) has kernel \(J\). If \((\Lambda_0-p)b\in J\), then \(-p\epsilon(b)=0\). Since \(W\) is a characteristic-zero domain, \(\epsilon(b)=0\), and consequently

\[
K\cap J=(\Lambda_0-p)J.
\]

The scalar axiom gives \(\gamma_n((\Lambda_0-p)b)=(\Lambda_0-p)^n\gamma_n(b)\in K\) for \(b\in J\). Thus DP-5 proves descent. A target with \(p\in J_B\) and \(\gamma_n(p)=0\) for \(n\ge N\) receives the unique truncated free PD map \(X\mapsto p\). It kills \(\Lambda_0-p\), hence factors uniquely, with \(\Lambda_i\mapsto\gamma_{p^i}(p)\). Conversely the displayed quotient has those properties. The universal condition concerns this element \(p\); it adds no cutoff condition on all elements of an arbitrary target ideal.

## DP-12 — independent reconstruction of all coefficient normal forms

This is the principal finite-ring reconstruction. All ideals in this paragraph are ordinary ideals unless PD stability is explicitly mentioned.

Legendre gives

\[
v_p(\lambda_i)=p^i-\frac{p^i-1}{p-1}=m_i\ge1.
\]

Thus \(\lambda_i=p^{m_i}\) times a unit of \(\mathbf Z_{(p)}\), so it belongs to \(pW\). Direct cancellation in the rational coefficients gives \(\lambda_i^p=c_i\lambda_{i+1}\). Translation by \(\lambda_i\) is triangular with diagonal one on the box bases, so the \(\Theta\)-boxes form a \(W\)-basis.

Put \(B_{ij}=\binom pj\lambda_i^{p-j}\), \(1\le j<p\). The shifted relations are

\[
\Theta_i^p=c_i\Theta_{i+1}-\sum_{j=1}^{p-1}B_{ij}\Theta_i^j
\quad(i<\nu),
\tag{N1}
\]

\[
\Theta_\nu^p=-\lambda_\nu^p-\sum_{j=1}^{p-1}B_{\nu j}\Theta_\nu^j.
\tag{N2}
\]

Here \(c_i\) is \(p\) times a unit, \(v_p(B_{ij})=1+(p-j)m_i\ge2\), and \(v_p(\lambda_\nu^p)=pm_\nu\).

Fix \(0\le r\le\nu\). Define the coefficient lattice \(L_r\) in the \(\Theta\)-box basis by requiring its constant coefficient to belong to \((p^{C_\nu-r})\), and the coefficient at a nonconstant box with least nonzero index \(i\) to belong to \((p^{\max(i-r,0)})\).

First, \(L_r\subset I_r\). The generators \(\Theta_0,\ldots,\Theta_r\) already lie in \(I_r\). Apply (N1) at \(i=r\) to get \(p\Theta_{r+1}\in I_r\); repeat to obtain \(p^{i-r}\Theta_i\in I_r\) for every \(i>r\). At each step, the lower powers in (N1) are multiples of the preceding known element. Applying (N2) to \(p^{\nu-r}\Theta_\nu\) gives \(p^{\nu-r}\lambda_\nu^p\in I_r\), hence \(p^{C_\nu-r}\in I_r\). Multiply these elements by the remaining box factors to obtain all the module generators of \(L_r\).

For the reverse inclusion, \(L_r\) is an ideal. It is enough to multiply a lattice basis generator by one \(\Theta_k\) and reduce with (N1)–(N2). If no exponent reaches \(p\), the least index can only decrease, which weakens its required divisibility. A carry from \(i\) to \(i+1\) contributes \(c_i\), hence one factor of \(p\); deleting the old least index can increase the required exponent by at most one. A lower-power term in (N1) or (N2) retains the relevant index and introduces an additional coefficient divisible by \(p\), so cannot violate the bound. Successive carries obey the same rule. A constant can be produced only by a chain reaching the top relation and then choosing \(-\lambda_\nu^p\). If the least index at the beginning of that chain is \(h\), its coefficient has at least

\[
\max(h-r,0)+(\nu-h)+pm_\nu\ge C_\nu-r
\]

factors of \(p\). If lower indices remain, the term is nonconstant and the weaker nonconstant bound applies. Finally multiplying the constant generator \(p^{C_\nu-r}\) by any variable satisfies the nonconstant bound since \(C_\nu-r\ge\nu-r\). These reductions terminate in the box basis, so the argument checks every term, not just its leading weight. Thus \(L_r\) is an ideal containing \(\Theta_0,\ldots,\Theta_r\), and \(I_r\subset L_r\).

This proves equality of the coefficient ideals and all the displayed additive decompositions. For \(r=0\), \(I_0=(\Lambda_0-p)\), and its constant coefficient ideal proves the exact kernel \((p^{C_\nu})\) of \(W\to W^{(\nu)}\).

If \(W\) is a DVR with uniformizer \(p\), there are \((p-1)p^{\nu-i}\) box monomials with least index \(i\). The length is consequently

\[
C_\nu+(p-1)\sum_{i=1}^{\nu}i p^{\nu-i}.
\]

The geometric-sum identity

\[
(p-1)\sum_{i=1}^{\nu}i p^{\nu-i}
=\frac{p^{\nu+1}-(\nu+1)p+\nu}{p-1}
\]

together with \(C_\nu=\nu+[(p-2)p^{\nu+1}+p]/(p-1)\), gives length \(p^{\nu+1}\).

For \(p=2,\nu=1\), one has \(\lambda_1=2\), \(C_1=3\). The shifted equations after \(\Theta_0=0\) give \(2\theta=0\) and \(\theta^2+4\theta+4=0\); they imply \(8=0\), and are equivalent to \((8,2\theta,\theta^2-4)\). The additive form is \(W/8\oplus(W/2)\theta\). For \(p=3,\nu=1\), \(m_1=2\), so \(C_1=7\), and the two nonconstant boxes both have coefficient quotient \(W/p\). The length is \(7+1+1=9\). These are ring computations with no claim of PD descent through the ideals \(I_r\).

## DP-13 — both PD incompatibilities

In the first example, \(\Lambda_1=\gamma_2(2)\) and the cutoff kills \(\gamma_4(2)\). Hence

\[
\gamma_2(\Lambda_1)=3\gamma_4(2)=0,
\qquad
\gamma_2(\Lambda_1-2)=0-2\Lambda_1+\Lambda_1=-\Lambda_1.
\]

Modulo \(\theta=\Lambda_1-2\), this is \(-2\) in \(W/4\). It is nonzero: if \(2\in4W\), cancellation in the domain would make \(2\) invertible. Thus \((\theta)\) is not PD-stable.

For \(\nu=0\), the presentation is \(W[\Lambda_0]/\Lambda_0^p\), followed by \(\Lambda_0=p\), giving \(W/(p^p)\) and \(\gamma_p(p)=0\). The rational canonical value is \(p^{p-1}/(p-1)!\). If this vanished modulo \(p^p\), cancellation would make \(p\) a unit. Therefore the two structures are incompatible under the stated map from the base.

## DP-14 — generator cutoff bound

If \(y=\sum a_i x_i\), the addition and scalar formulas expand \(\gamma_n(y)\) into terms \(\prod_i a_i^{k_i}\gamma_{k_i}(x_i)\), \(\sum k_i=n\). In a product of such terms, the product axiom combines all factors belonging to a fixed \(x_i\) into an integer multiple of one \(\gamma_{\ell_i}(x_i)\). The total \(\sum\ell_i\) equals the original total weight. If it exceeds \(\sum N_i\), some \(\ell_i>N_i\), and the term vanishes. This proves the PD-filtration bound and, since \(J^n\subset J^{[n]}\), the ordinary nilpotence bound. No claim follows here about a uniform bound when there are infinitely many required generators.

## DP-15 — finite exponential and logarithm

For each \(x\in J\), a sufficiently large ordinary power \(x^n=n!\gamma_n(x)\) vanishes. Therefore \(1+x\) is a unit, with finite geometric inverse; \(1+J\) is a subgroup. The PD addition formula immediately gives \(\operatorname{Exp}(x+y)=\operatorname{Exp}(x)\operatorname{Exp}(y)\), all sums being finite under the hypothesis.

Here is a torsion-safe verification of the inverse formulas. In the free integral divided-power algebra on one generator, every coefficient of a fixed total weight in either composite is an integral expression in its divided monomials. Embed that torsion-free algebra into its rationalization. The proposed series become the usual \(e^X\) and \(\log(1+X)\), so both composite identities hold weight by weight. They consequently hold integrally. If \(\gamma_n(x)=0\) for \(n>L\), evaluation factors through the quotient by weights exceeding \(L\). In that finite quotient all the relevant series and their composites are finite, and the integral identities apply. This proves \(\operatorname{Log}(\operatorname{Exp}(x))=x\). The same argument with \(y\) proves \(\operatorname{Exp}(\operatorname{Log}(1+y))=1+y\). These arguments do not divide in the receiving ring. The coefficient at weight one is \(+y\), as asserted.

## DP-16 — weighted logarithm cutoff is insufficient

The rational divided powers on \((2)\subset\mathbf Z_{(2)}\) descend modulo four: for an element of \((4)\), \(v_2(4^n/n!)=n+s_2(n)\ge2\). In the quotient,

\[
v_2(2^n/n!)=s_2(n),
\]

so \(\gamma_n(2)=2\) when \(n\) is a power of two and zero for other positive indices. In particular \(J^{[n]}=J\) for every \(n\), because some \(2^e\ge n\) has divided power equal to two. Nevertheless \((n-1)!J^{[n]}=0\) for \(n\ge3\). The only surviving logarithm terms at three are \(2-2=0\). Exponential is not a finite expression. For the alternative square-zero structure with \(\phi_2=0\), the higher operations all vanish, and the two finite formulas give \(\operatorname{Exp}(2)=3\), \(\operatorname{Log}(3)=2\).

## DP-23 — canonical powers, exact weights and least cutoff

For every positive \(m\), the coefficient \(p^m/m!\) belongs to \(p\mathbf Z_{(p)}\). If \(pa=pb\), then \(p(a-b)=0\); since \(a^m-b^m\) is a multiple of \(a-b\), multiplication by this coefficient kills the difference. Thus the canonical formula is well-defined even with arbitrary \(p\)-torsion. Its PD identities are integral polynomial identities over \(\mathbf Z_{(p)}\), obtained from their rational identities after writing each input as \(pa\). This establishes the operations without assuming completeness or separatedness.

For \(p^t a\), the same operation is \(p^{tm}a^m/m!\); its coefficient has valuation \(tm-v_p(m!)\ge t\), so it lies in \(p^tA\). Formation is compatible with every map of \(\mathbf Z_{(p)}\)-algebras, in particular \(A\to A/p^NA\), which proves the asserted descent.

For a monomial of exact weight \(m\), its coefficient has valuation

\[
tm-\sum_j v_p(m_j!)\ge tm-v_p(m!),
\]

because \(m!/\prod_jm_j!\) is an integer. In \(\mathbf Z_p\), \(\gamma_m(p^t)\) has valuation exactly \(e_{p,t}(m)\), so no larger uniform exponent is possible. It follows that a number \(K\) is a uniform cutoff exactly when \(e_{p,t}(m)\ge N\) for every \(m\ge K\); each failure is witnessed already in \(\mathbf Z_p/p^N\).

Legendre rewrites the exponent as

\[
e_{p,t}(m)=m\left(t-\frac1{p-1}\right)+\frac{s_p(m)}{p-1}.
\]

Except for \(p=2,t=1\), its linear coefficient is positive, so the exceptional set is bounded. In that exceptional case \(e=s_2(m)\), which is at least one, but equals one at every \(m=2^j\). Thus no finite cutoff exists exactly when additionally \(N\ge2\); for \(N=1\) the least cutoff is one. The maximum formula in the statement is now immediate, including its empty-set convention. For \(p\ge3,t=1\), \(e(m)\ge m/2\), giving the sufficient cutoff \(2N\). For \(p=2,t=2\), \(e(m)=m+s_2(m)\ge m\), giving cutoff \(N\). The exact-weight function need not increase: for example \(s_2(3)=2\) and \(s_2(4)=1\). Thus the warning about the full filtration is necessary.

## DP-18 — Beck modules and the semidirect construction

First identify the underlying algebra of a group object over \(A\). Its zero section splits its projection as an \(R\)-module, so it is \(A\oplus M\). The group addition is an \(R\)-linear map from \(A\oplus M\oplus M\) to \(A\oplus M\); the two unit laws force it to be \((a,m,n)\mapsto(a,m+n)\). Because this addition is also multiplicative, multiply the two elements supported in the separate kernel coordinates before and after applying it. Before addition their product is zero; afterwards it is the product of the two kernel elements. Thus \(M^2=0\). The ordinary multiplication is necessarily

\[
(a,m)(b,n)=(ab,an+bm),
\]

and the action is an \(A_+\)-module action.

The divided powers on \(M\) have the classification in DP-17. For \(a\in A\), scalar homogeneity and the factorial identity give

\[
\phi_p(am)=a^p\phi_p(m)=p!\gamma_p(a)\phi_p(m)=0.
\]

Expanding \((a,m)=(a,0)+(0,m)\) with the PD addition formula forces exactly the operations printed in DP-18.

Here is an existence argument for these operations that avoids leaving their iteration axiom unchecked. First construct the proposed operator ring explicitly. Its \(U(0)\) normal form as a left \(R\)-module is

\[
R\ \oplus\ \bigoplus_{p,e\ge1}(R/p)\phi_p^e.
\tag{B1}
\]

Multiplication moves a scalar to the left by \(\phi_p^e r=r^{p^e}\phi_p^e\), multiplies symbols with the same prime by adding their exponents, and makes different-prime products zero. These rules are well-defined and associative: on each \(R/p\) component the relevant power maps are Frobenius endomorphisms, and all mixed-prime products are zero. They verify the defining relations and give a normal form for every word, so impose no hidden extra relations.

Replace the coefficient module in (B1) by \(A_+\), respectively \(A_+/p\). For a right coefficient \(b\in A_+\), use its augmentation \(\epsilon(b)\in R\):

\[
\phi_p^e b=\epsilon(b)^{p^e}\phi_p^e.
\tag{B2}
\]

The same multiplication check constructs \(U(A)\), with underlying left module \(A_+\otimes_RU(0)\). Formula (B2) is precisely the extra relation \(\phi_pa=0\), \(a\in A\). Its left modules are exactly the stated modules with operations.

Now suppose first that \(F=\Gamma_R^+(V)\), with \(V\) free, and take a free module \(W\). In \(C=\Gamma_R^+(V\oplus W)\), let \(J\) be the kernel of projection onto \(F\). The ideal \(J^2\) is PD-stable: for \(b,c\in J\), \(\gamma_n(bc)=b^n\gamma_n(c)\in J^2\), and sums and scalar multiples follow from the addition and scalar formulas. Thus \(C/J^2\) is a PD algebra split over \(F\), with square-zero kernel

\[
F_+\otimes_R\bigl(\Gamma_R^+(W)/(\Gamma_R^+(W))^2\bigr).
\]

In this ordinary indecomposable quotient, a divided monomial involving two distinct basis variables is a product and vanishes. For a single basis variable, the degree-\(n\) relations are exactly multiplication by the coefficients \(\binom ni\). By (A2), the surviving module has one copy of \(R\) in degree one and one copy of \(R/p\) in each degree \(p^e\), for each basis variable of \(W\). The operations on these copies are the prime iterates from DP-17. The preceding necessity argument shows that positive elements of \(F\) on their right are annihilated by every \(\phi_p\). Consequently this kernel is the free \(U(F)\)-module on that basis of \(W\).

Every \(U(F)\)-module \(M\) is a quotient of one of these free modules. Its kernel is stable under the \(F\)-action and every \(\phi_p\), so is a PD ideal inside the square-zero kernel. Taking that quotient constructs a PD algebra \(F\oplus M\). Finally, for an arbitrary \(A\), take a free PD surjection \(F\twoheadrightarrow A\) and regard \(M\) as a \(U(F)\)-module. If \(K\) is its PD kernel, then \(K\) acts by zero on \(M\). The ideal \(K\oplus0\) of \(F\oplus M\) is PD-stable. Quotienting gives \(A\oplus M\) with the required operations. Since the forced operations were already computed, this proves their existence and all their axioms for arbitrary base rings and modules.

Addition, zero and negation in the square-zero coordinate are PD maps, either directly by additivity of the \(\phi_p\)'s and the displayed formula or by the construction. Thus the resulting object is a Beck module. Maps in both directions are exactly the corresponding module maps commuting with the operations. This proves the equivalence, not merely a necessary list of identities.

## DP-19 — sections and the full derivation formula

An \(R\)-linear section \(a\mapsto(a,s(a))\) is multiplicative exactly when

\[
s(ab)=a s(b)+b s(a).
\]

Comparing its value at \(\gamma_n(a)\) with the operation on \((a,s(a))\) in DP-18 gives exactly the full sum in the statement. In a \(\mathbf Z_{(p)}\)-algebra, \(q\phi_q=0\) kills every operation at a prime \(q\ne p\). Among indices \(1\le j\le p\), only \(j=1,p\) can then occur. This proves the two-term specialization with its indispensable first term.

For the counterexample, \(A=x\mathbf Q[x]\), \(A_+=\mathbf Q[x]\), and \(M=\mathbf Q[x]dx\). All \(\phi_q\)'s are zero because their annihilating primes are units. Ordinary differentiation is a derivation and satisfies

\[
d\gamma_p(x)=\frac{x^{p-1}}{(p-1)!}\,dx=\gamma_{p-1}(x)\,dx\ne0.
\]

The formula omitting the first term would give zero. This verifies the actual failure stated in the packet, while preserving the full lemma.

## DP-20 — ordinary differentials and their canonical operations

I first compute the ordinary differential module of the one-variable free algebra directly, before using any proposed module theorem. Write \(z_n=x^{[n]}\), \(z_0=1\), and \(F_+=\Gamma_R(Rx)\). It has a presentation with generators \(z_n\), \(n\ge1\), and relations

\[
z_mz_n=\binom{m+n}{m}z_{m+n}.
\tag{D1}
\]

Indeed, these relations reduce any product to its divided basis value, and that basis proves there are no further relations. Thus \(\Omega_{F_+/R}\) is generated by \(dz_n\), with precisely the differentials of (D1) as relations.

Use the formal series \(G(t)=\sum_{n\ge0}z_nt^n\). Relation (D1) is equivalent to \(G(t)G(s)=G(t+s)\). Its differential is equivalent, after multiplication by the invertible series \(G(t+s)^{-1}\), to

\[
F(t+s)=F(t)+F(s),\qquad
F(t)=G(-t)dG(t).
\tag{D2}
\]

All statements here are coefficientwise identities in formal variables, so require no topological convergence. Write

\[
F_n=\sum_{i=0}^{n-1}(-1)^iz_i\,dz_{n-i}.
\tag{D3}
\]

This is a triangular change of module generators with diagonal one. The coefficients of (D2) say precisely \(\binom niF_n=0\), \(0<i<n\), and impose no other relations. Applying (A2) therefore gives the direct decomposition

\[
\Omega_{F_+/R}=F_+F_1\ \oplus\
\bigoplus_{p,e\ge1}(F_+/p)F_{p^e}.
\tag{D4}
\]

For a free module \(V\) on any basis, its divided-power algebra is the tensor product of these one-variable algebras. The universal ordinary derivation property gives the usual direct-sum formula for differentials of a tensor product, without a flatness assumption. Thus (D4) gives one such collection of generators for every basis variable.

Now let \(F=\Gamma_R^+(V)\) with \(V\) free and put \(M=U(F)\otimes_RV\). The semidirect PD algebra exists by DP-18. The map on free generators

\[
v\longmapsto(v,1\otimes v)
\]

extends uniquely to a PD map \(F\to F\ltimes M\). Its projection is the identity by the free universal property; hence its second component \(s\) is a PD derivation. The ordinary universal property gives an \(F_+\)-linear map \(\Omega_{F/R}\to M\). By DP-19 and the inverse-series calculation (D3), this sends \(F_n(x_i)\) to \(\phi_n(1\otimes x_i)\). Formula (D4) on the source and the explicit normal form (B1)–(B2) on the target show that it identifies their respective direct-sum generators and relations. It is an isomorphism. Transfer the \(U(F)\)-action along it. This proves that the ordinary universal derivation on a free PD algebra is a PD derivation.

For every element \(a\), not just a free generator, inversion of the full derivation identity gives its operations explicitly:

\[
\phi_n(da)=\sum_{i=0}^{n-1}(-1)^i\gamma_i(a)d\gamma_{n-i}(a).
\tag{D5}
\]

In particular (D5), rather than a two-term prime formula over a general base, is the canonical definition forced by the proof.

For arbitrary \(A\), choose a free PD surjection \(F\twoheadrightarrow A\) with PD kernel \(K\). The ordinary differential presentation is

\[
\Omega_{A/R}=\Omega_{F/R}/(K\Omega_{F/R}+F_+dK).
\tag{D6}
\]

The denominator submodule is stable under the operations. For \(k\in K\), \(\phi_p(k\omega)=0\). Also (D5) says

\[
\phi_p(dk)=d\gamma_p(k)+
\sum_{i=1}^{p-1}(-1)^i\gamma_i(k)d\gamma_{p-i}(k),
\]

whose first term belongs to \(dK\) and whose other terms have coefficients in \(K\). Scalar coefficients obey the prescribed augmentation/Frobenius rule, so all of \(F_+dK\) is stable. Thus the action descends through (D6) and factors through \(U(A)\). Its universal derivation remains a PD derivation. Formula (D5) on the generators \(da\) proves that the descended action is independent of the chosen free presentation.

Given a Beck module \(M\), an ordinary derivation \(s:A\to M\) corresponds to an \(A_+\)-linear map \(f:\Omega_{A/R}\to M\). If \(s\) is PD, invert its full identity to see that \(f\) commutes with every \(\phi_p\) on every \(da\), hence everywhere by the scalar rule. It is then \(U(A)\)-linear. Conversely a \(U(A)\)-linear \(f\) sends the PD identity for \(d\) to that for \(s\). This proves the asserted representing bijection.

Finally, if \(A=\Gamma_R^+(V)\) for arbitrary \(V\), the free PD property identifies sections \(A\to A\ltimes M\) with linear lifts of \(V\to A\), hence with arbitrary \(R\)-linear maps \(V\to M\). These are represented by \(U(A)\otimes_RV\), using the right \(R\)-action of the possibly noncentral operator ring. The representing bijection just proved identifies this module with \(\Omega_{A/R}\). No freeness or flatness of \(V\) was used in this last step.

## DP-21 — the free variable and the restricted quotient

For one free generator, (D4) and its identification with \(U(A)dx\) give exactly

\[
A_+dx\ \oplus\ \bigoplus_{p,e\ge1}(A_+/p)\phi_p^e(dx).
\]

The full formula for \(d\gamma_n(x)\) is DP-19 for the universal derivation; its inverse is (D3), equivalently (D5). Thus both formulas hold over arbitrary \(R\), including rings with torsion.

Give any ordinary \(A_+\)-module zero prime operations. It is a Beck module, and a derivation into it is PD precisely when

\[
s(\gamma_n(a))=\gamma_{n-1}(a)s(a).
\]

By DP-20, representing such maps amounts to quotienting \(\Omega_{A/R}\) by the \(U(A)\)-submodule generated by the images of every \(\phi_p\). In the free case, this kills all the nonidentity operator symbols and leaves one ordinary free \(A_+\)-generator \(dx_i\) for each free variable. Over a rational base all prime operations already vanish because \(p\phi_p=0\), so this quotient changes nothing. This proves the claimed meaning and scope of the restricted differential module.

## DP-22 — the indecomposable obstruction

Over \(\mathbf F_p\), every prime operation except \(\phi_p\) is zero. The universal derivation identity at index \(p\) gives

\[
d\gamma_p(x)=\gamma_{p-1}(x)dx+\phi_p(dx).
\]

Applying \(\phi_p\) kills the first term, since its coefficient belongs to the positive algebra. The result is \(\phi_p^2(dx)\), which is nonzero by the direct summand \((A_+/p)\phi_p^2(dx)\) of DP-21. But \(\gamma_p(x)\) is zero in the specified PD indecomposable quotient. This proves that the proposed factorization through that quotient fails.

For every product, ordinary Leibniz gives \(d(ab)=a\,db+b\,da\), and applying \(\phi_p\) gives zero. Additivity therefore does give a factorization through \(A/A^2\). The scalar rule is Frobenius-semilinear in general, as claimed, and does not become an ordinary linear statement merely from passing to this quotient.

## TR-1 — principal parts and composition of operators

The multiplication kernel \(I\subset A\otimes_RA\) is generated by \(\delta_a=1\otimes a-a\otimes1\): imposing these relations identifies the two copies of \(A\), with quotient \(A\). Right-exactness of tensor products identifies

\[
P^n(M)=(A\otimes_RM)/I^{n+1}(A\otimes_RM).
\]

For an \(R\)-linear \(D:M\to N\), there is a unique left \(A\)-linear map \(F_D:A\otimes_RM\to N\) with \(F_D(1\otimes m)=D(m)\), namely \(F_D(a\otimes m)=aD(m)\). For every \(a\),

\[
F_D(\delta_a z)=F_{[D,a]}(z).
\]

Iterating this equality shows that \(F_D\) kills \(I^{n+1}\) exactly when every iterated commutator of length \(n+1\) vanishes. By induction on the definition of order, that is exactly order at most \(n\). It proves the natural representing bijection, with no module flatness assumption.

The identity

\[
[ED,a]=E[D,a]+[E,a]D
\]

and induction on the sum of orders give the composition bound. Equivalently, every iterated commutator of length \(r+s+1\) distributes more than \(r\) commutators to \(D\) or more than \(s\) to \(E\), so every term is zero.

For a polynomial algebra, \(A\otimes_RA=R[x,y]=A[u]\), \(u=y-x\), and the multiplication ideal is \((u)\). The binomial theorem gives the jet expansion and its coefficient operators. Multiplying the coefficient operator by \(m!\) gives the ordinary \(m\)-fold derivative on monomials, hence on all polynomials. Division is justified only when \(m!\) is a unit. In characteristic \(p\), the two evaluations at \(x^p\) are respectively one and zero.

## TR-2 — coordinate identities and the connection

On an étale coordinate chart, the unique lifting property for étale algebras identifies each finite diagonal neighbourhood with the truncated polynomial algebra in the differences \(u_i=y_i-x_i\). The right-coordinate map is the unique lift of \(x_i\mapsto x_i+u_i\). Its coefficients define the Hasse operators, and it is a ring map, so their higher Leibniz identity follows by multiplying expansions.

Expand the transport of a section as in the statement. The diagonal condition is \(D_0=\mathrm{id}\). Transport is linear over the coordinate ring of the neighbourhood, so transporting \(ae\) and expanding the right-coordinate scalar gives

\[
D_\alpha(ae)=\sum_{\beta+\gamma=\alpha}\partial^{[\beta]}(a)D_\gamma(e).
\]

On a triple neighbourhood use the independent differences \(u=y-x\) and \(v=z-y\). Transport by two successive edges has coefficients \(D_\alpha D_\beta\) at \(u^\alpha v^\beta\). Direct transport has argument \(u+v\), so its coefficients are \(\binom{\alpha+\beta}{\alpha}D_{\alpha+\beta}\). Equality is precisely the iterativity identity. All coefficient comparisons can be made in a finite total-degree quotient containing the coefficient in question.

Conversely, the higher Leibniz rule defines the linear transport on each finite neighbourhood, and these iterativity identities give its cocycle. The constant term is the identity; locally in a basis the remaining matrix entries lie in the nilpotent diagonal ideal, so a finite geometric series gives its inverse. The transports are compatible with truncation, hence form the required stratification.

At degree one the Leibniz formula reads \(D_{e_i}(ae)=\partial_i(a)e+aD_{e_i}(e)\), which is the connection rule with the stated positive sign. For distinct coordinate indices, iterativity gives \(D_{e_i}D_{e_j}=D_{e_j}D_{e_i}\). These commutators are the local curvature components in the closed coordinate basis \(dx_i\), hence the connection is integrable. The first-order construction is intrinsic to the diagonal conormal module, so it glues between charts.

## TR-3 — rational-base equivalence

Let \(\nabla_i\) be the coordinate components of an integrable connection. They commute, and \(\nabla_i(ae)=\partial_i(a)e+a\nabla_i(e)\). Induction gives the multivariable higher Leibniz formula

\[
\nabla^\alpha(ae)=\sum_{\beta\le\alpha}\binom\alpha\beta
\partial^\beta(a)\nabla^{\alpha-\beta}(e).
\]

On a rational base divide by \(\alpha!\). In étale coordinates \(\partial^{[\beta]}=\partial^\beta/\beta!\), by uniqueness of the coordinate Taylor map. The operators \(D_\alpha=\nabla^\alpha/\alpha!\) therefore satisfy the higher Leibniz and iterativity identities of TR-2 and construct a stratification.

Conversely, iterativity in a stratification forces \(D_{e_i}^m=m!D_{me_i}\); combining different coordinates gives \(\prod_iD_{e_i}^{\alpha_i}=\alpha!D_\alpha\). Thus the connection determines all operators uniquely. This uniqueness also shows that the local constructions agree on overlaps and glue. A morphism horizontal for the connections commutes with every \(\nabla_i\), hence with every \(D_\alpha\); it is a stratified morphism. The converse follows by taking degree one. The two constructions are therefore inverse functors, including morphisms.

The proof uses invertibility of every factorial, supplied by a \(\mathbf Q\)-scheme. Characteristic zero alone supplies no such division and does not meet the argument's hypothesis.

## TR-4 — the two failures in characteristic p

For the rank-two example, write \(T(u)=1+u^pN\). Since \(N\) is constant and \(N^2=0\),

\[
T(u)T(v)=1+(u^p+v^p)N=T(u+v).
\]

Its inverse is \(1-u^pN\). With the specified right scalar extension, this proves the cocycle and isomorphism properties at every finite order. There is no degree-one contribution from \(u^pN\), so the constant-basis connection is unchanged. The identity map is horizontal, but its transport compatibility would require \(u^pN=0\) at every order, which fails already at order \(p\). This proves failure of fullness without claiming the two objects are nonisomorphic.

For the rank-one example the connection operator is \(L=\partial+1\); integrability holds because the relative differential module on a line has exterior square zero. Every ordinary stratification in characteristic \(p\) would satisfy \(D_1^p=p!D_p=0\). But the two commuting operators \(\partial\) and \(1\) give \(L^p=\partial^p+1=1\) on \(\mathbf F_p[x]\), since each \(p\)-fold derivative is zero. Thus this connection cannot occur. This independently proves failure of essential surjectivity.

## TR-5 — order shift and continuity

Before quotienting, let \(T_D\) act by \(D\) in the coefficient factor of \(A\otimes_RM\), or of the corresponding tensor product with any number of unchanged factors. It is linear for every unchanged scalar factor. The small-diagonal ideal is generated by differences between a scalar in an unchanged factor and the same scalar in the final factor. The commutator of \(T_D\) with such a difference is, up to the fixed sign convention, the corresponding extension of \([D,a]\). Every \((r+1)\)-fold such commutator is consequently zero.

Move \(T_D\) past a product of \(k\) generators of the diagonal ideal. Repeated use of \(T_Dg=gT_D+[T_D,g]\) expresses the result as a sum indexed by the generators on which a commutator was taken. At most \(r\) commutators can survive. Every surviving term retains at least \(k-r\) diagonal factors. Taking \(k=n+r+1\) proves

\[
T_D(J^{n+r+1})\subset J^{n+1},
\]

with coefficients in the relevant tensor module. This argument uses generators of the ideal, so applies without flatness or coordinate assumptions. It gives the announced maps and unchanged-left-action linearity. The unquotiented maps are the same at every level, so the maps commute with transitions. On the limit, the output at level \(n\) depends only on the input at level \(n+r\); that is continuity for the inverse-limit topology.

For the polynomial line, keeping \(x\) fixed and writing \(y=x+u\) turns \(\partial_y\) into \(\partial_u\). The derivative of \(u^{n+2}\) belongs to \((u^{n+1})\), proving the stated particular map over every coefficient ring. The ordinary Leibniz rule gives \(\partial_y(yf)-y\partial_yf=f\), which also shows why final-action linearity is not asserted.

## TR-6 — an explicit compatible contraction

Write an unquotiented element of \(Q^q(M)\) as \(a_0\otimes\cdots\otimes a_q\otimes m\), with \(q+1\) ordinary vertices and the final coefficient vertex. Define

\[
h_q(a_0\otimes\cdots\otimes a_q\otimes m)
=a_0\otimes\cdots\otimes a_{q-1}\otimes a_qm,
\]

where \(h_0(a_0\otimes m)=a_0m\) maps to the augmentation term \(M\). This merges the last ordinary vertex with the coefficient vertex. A generator of a small-diagonal ideal maps to zero or to a generator of the lower small-diagonal ideal. Hence every power maps into the same power. The maps descend to every fixed \(n\), commute with transition maps, and are linear for the final scalar action.

Let \(\delta_i:Q^q_n\to Q^{q+1}_n\), \(0\le i\le q+1\), insert an ordinary unit in position \(i\). Directly on tensors,

\[
h_{q+1}\delta_i=\delta_i h_q\quad(0\le i\le q),
\qquad h_{q+1}\delta_{q+1}=\mathrm{id}.
\tag{T1}
\]

The augmentation is \(j(m)=1\otimes m\), and \(h_0j=\mathrm{id}\). For the alternating differential \(d_q=\sum_{i=0}^{q+1}(-1)^i\delta_i\), put \(s_q=(-1)^qh_q\). Equations (T1) give

\[
d_{q-1}s_q+s_{q+1}d_q=\mathrm{id}\quad(q\ge0),
\qquad s_0j=\mathrm{id}.
\]

Thus the augmented complex is contractible as a complex of additive groups and of modules for the final action. In particular it is exact, with injective augmentation. Since the contraction commutes with every transition, the very same formulas apply to the inverse system and its actual inverse limit. This proves limit exactness here by a compatible contraction; it uses no general assertion that inverse limits preserve exactness.

At degree zero, the equalizer of the two cofaces is \(\ker d_0\), which is exactly \(j(M)\). The compatible system and limit have the same description. The proof does not give a common-left-action linear complex: inserting a unit before the first vertex changes which factor carries that action. Nor does merging a scalar into \(m\) commute with an arbitrary non-\(A\)-linear differential operator. These distinctions match the statement's scope.

## Completion status before source comparison

All assigned mathematical statements, DP-1 through DP-23 and TR-1 through TR-6, have now been independently rederived above from the statement packets and the explicitly described algebraic inputs. The finite-ring main theorem was reconstructed through both inclusions of the coefficient lattice, and the differential-module theorem through an ordinary presentation followed by a PD construction and descent. No counterexample to an assertion in these packets was found. The incompatibilities and failures asserted by the packets were themselves rederived, with the displayed nonzero witnesses.

This is a completed **same-model statement-only derivation record**. It is not a claim of independent-model verification, exhaustive computational testing, primary-source/version checking, formal verification, or final publication readiness. No printed proof or other worker's derivation has yet been read. CI-1 through CI-6 and DOC-1 remain outside this record's proof scope.
