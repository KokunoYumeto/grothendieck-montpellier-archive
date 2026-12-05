# Root derivations before source-proof exposure — Chapter 1

5 December 2026. Worker: TOME_II_A / root, GPT-6 Astra (OpenAI), ChatGPT Pro mode designated by the task; numerical effort not exposed. This record was written from BLIND_STATEMENTS_CHAPTER_01.md before reading the current chapter, the earlier DP/TR body proofs, or CHAPTER_01_SOURCE_CHECKS.md. Earlier exposure consists of the finite-PD statement in BLIND_STATEMENTS_FIRST.md and the separately reported Stacks07LJ characteristic-two detector correction. The latter is not claimed to be a blind discovery here. The other packet's mathematical statements and source locators, but not its source proofs, were read. A fresh worker supplies an additional same-model reconstruction.

## The finite coefficient ring: DP-10–DP-13

### Free presentation and positive ideal

Work first over Z_(p), then extend scalars to W. Write e_n=X^[n] in the free divided-power algebra, with e_a e_b=binom(a+b,a)e_(a+b). Quotient out all e_n with n≥N=p^(nu+1). The discarded span is an ordinary and PD ideal: products and every iterated divided power have at least the discarded weight. The surviving e_0,…,e_(N−1) are a free basis.

For n=sum a_i p^i, the product of e_(p^i)^a_i is n!/prod((p^i)!)^a_i times e_n. Its p-adic valuation is zero by Legendre's formula, so it is a unit multiple. The bounded digit monomials therefore give a basis. The relations are Lambda_i^p=c_i Lambda_(i+1) for i<nu and Lambda_nu^p=0, with c_i=(p^(i+1))!/((p^i)!)^p of valuation one. These relations reduce all monomials to the digit basis and give the free presentation. Weight is preserved on reduction; a monomial of weight≥N is zero in the truncated divided-power algebra. This argument proves the needed presentation without assuming a field.

### Why the first ordinary quotient is a PD quotient

The constant term map A_nu→W has kernel J_nu. Let K=(Lambda_0−p). If (Lambda_0−p)b lies in J_nu, its constant coefficient is −p b_0. Since p is a nonzerodivisor in the stated domain W, b_0=0 and b∈J_nu. Thus K∩J_nu=K J_nu. Every element of this intersection is a single multiple (Lambda_0−p)b with b in the PD ideal. The scalar axiom gives gamma_m((Lambda_0−p)b)=(Lambda_0−p)^m gamma_m(b), which lies in K. The quotient criterion therefore gives genuine PD descent. This is the precise point where p-regularity of the base enters this proof.

The free-PD universal property sends Lambda_i to gamma_(p^i)(p) in a target pair. The cutoff on the distinguished element p kills all e_n with n≥N. Conversely, a map from the displayed quotient respects p=Lambda_0 and all its divided powers. This gives the stated initial property; it does not impose a cutoff on every target element, nor compatibility with a previously chosen PD structure on pW.

### Shifted basis and diagonal coefficient ideal

Set lambda_i=p^(p^i)/(p^i)!, m_i=v_p(lambda_i)=p^i−(p^i−1)/(p−1), and Theta_i=Lambda_i−lambda_i. All m_i≥1. The identities lambda_i^p=c_i lambda_(i+1) hold as rational equalities and hence in W. Translation in the finite digit basis is triangular, with diagonal entries one. Thus the Theta digit monomials are another W-basis.

Write c_i=p u_i with u_i a unit. The translated relations, for i<nu, are

Theta_i^p+p Theta_i h_i(Theta_i)=p u_i Theta_(i+1),

where h_i has degree≤p−2; its coefficients are in pW because the other terms are binom(p,k)lambda_i^(p−k)Theta_i^k, 1≤k<p. The terminal relation is

Theta_nu^p+p Theta_nu h_nu(Theta_nu)+lambda_nu^p=0.

Let r lie between 0 and nu, let K_r=(Theta_0,…,Theta_r), and let C=nu+p m_nu. In A_nu/K_r, the relation at r gives p Theta_(r+1)=0. Inductively, multiplying the next relation by p^(i−r) gives p^(i+1−r)Theta_(i+1)=0. The terminal relation multiplied by p^(nu−r) gives p^(nu−r)lambda_nu^p=0. Since lambda_nu^p is a unit times p^(p m_nu), the scalar p^(C−r) vanishes. Consequently every claimed coefficient generator lies in K_r: coefficients are unrestricted on monomials whose first nonzero index≤r, divisible by p^(i−r) when the first nonzero index is i>r, and divisible by p^(C−r) on the constant monomial.

For the reverse inclusion, call this diagonal W-submodule D_r. It contains Theta_0,…,Theta_r. It is an ideal. Multiplication by a Theta_j either stays in the digit box or uses one translated relation. If j is greater than the least nonzero index, that index persists and its required p-power is still present. If the least index i overflows, the term carrying to i+1 acquires a further p; the other terms retain index i. Further carries each acquire the next required p. At the final carry, the constant term has exactly the required factor p^(nu−r)lambda_nu^p. Terms with an earlier nonzero index retain that earlier index. Multiplying the constant generator p^(C−r) by a variable also stays in D_r, since C−r≥nu−r. These are all basis-generator products. Hence K_r⊂D_r, and the previous paragraph gives equality.

Reading off the free basis quotient proves every additive decomposition in DP-12, including the exact scalar annihilator and all ordinary shifted quotients. The proof uses only integer p-powers and units of Z_(p), so extension to every stated W preserves the exact coefficient ideals. No direct-summand subring or PD-quotient conclusion is introduced.

For r=0, the number of digit monomials with first nonzero index i is (p−1)p^(nu−i). The length over a DVR with uniformizer p is therefore C+sum_(i=1)^nu i(p−1)p^(nu−i). Summing the finite geometric series gives p^(nu+1)=N. Equivalently, multiplication by Lambda_0−p on the homogeneous basis has determinant (−p)^N, which independently predicts the total length; that determinant alone would not prove the individual coefficient ideals.

### Small examples and failed PD descent at the next quotient

For p=2,nu=1, lambda_0=lambda_1=2. The quotient first sets Lambda_0=2, and the relation Lambda_0²=2Lambda_1 gives 2Theta_1=0. Expanding Lambda_1²=0 gives Theta_1²+4Theta_1+4=0. Since 2Theta_1=0, Theta_1²=−4=4 modulo8. The scalar annihilator is8, so the presentation W[theta]/(8,2theta,theta²−4) and its additive decomposition follow.

In this PD quotient, gamma_2(Lambda_1)=3e_4=0, gamma_2(Lambda_0)=Lambda_1, and Theta_1=Lambda_1−Lambda_0. The sum formula gives gamma_2(Theta_1)=−Lambda_0 Lambda_1+Lambda_1=−Lambda_1. Setting theta=0 sends this to−2 in W/4, which is nonzero. Thus the ideal (theta) is an ordinary ideal without PD stability.

At nu=0 the truncated structure has gamma_p(p)=0 in W/(p^p). The rational canonical value is p^(p−1)/(p−1)!, which is nonzero modulo p^p: after cancelling the nonzerodivisor p^(p−1), its vanishing would make p a unit. Hence the cutoff universal problem is genuinely different from the one with canonical base compatibility.

## Elementary PD consequences and controls

### DP-1, DP-8, DP-9

Torsion freedom embeds A into A⊗Q. The product axioms force n!gamma_n(x)=x^n, so a possible structure is unique. If every rational value belongs to I, all axioms follow by the rational polynomial identities and injectivity. This requires membership in I itself.

Legendre's identity gives v(u^n/n!)=n(a−1/(p−1))+s_p(n)/(p−1). Subtracting a gives (n−1)(a−1/(p−1))+(s_p(n)−1)/(p−1). If a≥1/(p−1), every value belongs to(u); n=p shows the converse for ideal membership. If a>1/(p−1), valuations tend to infinity. At equality the p-power subsequence has constant valuation; below equality that subsequence tends to negative infinity. This also separates integrality from convergence and requires completeness only when a limit is actually evaluated.

In Z_(2)[t²,2t], even-degree coefficients can be arbitrary in Z_(2), whereas odd-degree coefficients must be even. The coefficient 2^n/n! has valuation s_2(n)≥1, so every stated rational power belongs to the ambient ring. But the coefficient of t² in (2t)A is divisible by4, while 2t² has coefficient2. The forced gamma_2 is outside the ideal. This supplies a direct control against confusing ambient integrality with PD-ideal membership.

### DP-6 and DP-7: coefficient checks

The two stated pi identities imply p!pi(x)=x^p. Compute pi(px) by repeated addition and separately by scalar homogeneity. The resulting equality is (p^p−p)pi(x)=((p^p−p)/p!)x^p. The integer (p^(p−1)−1)/(p−1)! is a unit in Z_(p), so it can be cancelled, without cancelling p in a torsion ring.

Iterating the composition axiom gives gamma_(p^i)(x)=(p!)^((p^i−1)/(p−1))/(p^i)! times pi^i(x). Multiplying the digit powers and using the product axiom gives the displayed reconstruction scalar (p!)^(v_p(n!))/n!. Its valuation is zero. This proves necessity and uniqueness. Sufficiency of the single-operation criterion is a classical theorem to be opened; this record does not rename the preceding necessity calculation as a complete independent proof of sufficiency.

For the digit coefficient u_n, Legendre gives valuation zero. Removing p-factors from factorial blocks, or the coefficient version of Lucas' congruence, gives u_n modp=prod(a_i!)^{-1}. The p=3,n=2 example is2, so the coefficient need not be1. Distinct digit monomials give the free algebra over F_p, and every pth power of a digit generator is zero because its coefficient c_i is divisible byp. This identifies the free algebra with the truncated polynomial algebra in the digit variables.

### DP-14–DP-16

Expand each divided power of a linear combination of the ordinary ideal generators by the scalar and addition axioms. Products of powers of the same generator combine into a single gamma_k with an integer coefficient. In a product of total divided degree>sum N_i, some generator receives degree>N_i. Every term then vanishes. This proves the stated PD filtration bound. Pointwise finite bounds do not give a global bound for infinitely generated ideals: over Q, the ideal generated by all x_i in Q[x_1,x_2,…]/(x_i²) has finite support and nilpotent powers element by element, while products of arbitrarily many distinct variables remain nonzero.

If the divided powers of x eventually vanish, ordinary x is nilpotent by x^n=n!gamma_n(x), so1+x is a unit. The finite addition formula proves Exp(x+y)=Exp(x)Exp(y). To prove inverse identities integrally, use the truncated free divided-power algebra on a single variable. It is free over Z on e_0,…,e_N and embeds into Q[X]/X^(N+1) by e_i↦X^i/i!. The usual finite formal exponential/logarithm identities hold there over Q and hence in the torsion-free integral model; evaluation proves them in any target with the chosen cutoff. A bound for the particular input suffices. This proves both inverse identities without division in the target ring.

For the canonical PD structure on (2) in Z/4, gamma_n(2) is2 modulo4 precisely when n is a power of2, and0 otherwise, by the valuation s_2(n). Thus J^[n]=J for every n, while (n−1)!J=0 for n≥3. The logarithm on3 is2−2=0; higher terms vanish. The exponential is not a finite expression. For the other square-zero structure with higher operations zero, Exp(2)=3 and Log(3)=2. This tests the exact strength of the convergence/cutoff hypothesis.

## Zero-product and differential-module diagnostics

### DP-2 and DP-17

In a zero-product algebra, the addition axiom makes every gamma_n additive, and the product axiom says binom(n,i)gamma_n=0 for0<i<n. The gcd of these binomial coefficients is the prime p when n is a power ofp and is1 otherwise. Thus only prime-power operations can survive, and their images are p-torsion. The composition coefficient connecting gamma_p with gamma_(p^(e−1)) is a unit congruent to1 modp, by the p-free factorial blocks. Hence gamma_(p^e)=phi_p^e. Distinct-prime composites vanish. Conversely the stated semilinear operations satisfy the product, addition and composition identities, since the only potentially nonzero composite case is a power of a single prime and its integer coefficient is1 modulo that prime. This also gives DP-2 and its two dual-number structures.

### DP-18 and DP-19

An internal additive-group object over A has underlying split extension A⊕M. Its kernel has square-zero multiplication, and mixed multiplication gives the A_+-module action. Restricting the divided powers to the kernel supplies the operations from DP-17. Applying the scalar axiom to (a,0)(0,m), and using a^p=p!gamma_p(a) and p phi_p=0, gives phi_p(am)=0. Expanding gamma_n((a,0)+(0,m)) gives the stated semidirect formula. This proves necessity of the module relations and derives the section identity directly. Verification that all those relations suffice for every PD axiom is left as a classical source match in this root record; the fresh worker may supply a full independent check.

For a PD section, its M-component must satisfy s(gamma_n(a))=sum_j gamma_(n−j)(a)phi_j(s(a)). In a Z_(p)-algebra all other-prime operations vanish, giving the displayed two-term degree-p identity. In the rational example, all prime operations vanish but d(x^p/p!)=x^(p−1)/(p−1)! dx is nonzero. Omitting that product term is therefore false already over Q; no subtle torsion example is needed.

### DP-22 and the free-variable control

Over F_p, the ordinary underlying ring of Gamma^+(F_p x), after unitalization, is B=F_p[u_0,u_1,…]/(u_i^p), with u_i=gamma_(p^i)(x). Its ordinary Kähler module is free over B on du_i, because differentiating u_i^p gives zero. The universal PD derivation identity gives phi_p(dx)=d gamma_p(x)−gamma_(p−1)(x)dx. Applying phi_p kills the second term, whose scalar belongs to A. Therefore phi_p(d gamma_p(x))=phi_p²(dx). Modulo AΩ, its image is the generator du_2 (the iterated composition coefficient is1 modp), so it is nonzero. But gamma_p(x) is zero in the stated PD indecomposable quotient. This refutes the proposed factorization. On ordinary products, phi_p(d(ab))=phi_p(a db+b da)=0, so the ordinary indecomposable factorization survives with its additive/Frobenius-semilinear scope.

The general canonical U(A)-structure on all ordinary Kähler modules, and its arbitrary-module free universal property in DP-20, are not established solely by this free-variable diagnostic. They must be cited only after the exact published theorem and its scope are opened, or supplied with a separate full proof. The distinction between ordinary and PD-compatible differential modules is essential.

## Principal parts and infinitesimal transport: TR-1–TR-6

### Universal operators and composition

An R-linear D:M→N gives the left A-linear map A⊗_R M→N, a⊗m↦aD(m). Multiplication by1⊗b−b⊗1 corresponds under this map to the commutator[D,b]. These differences generate the diagonal ideal. Induction therefore identifies annihilation of I^(n+1) with order≤n, giving the universal property without flatness or finiteness. The identity[ED,a]=E[D,a]+[E,a]D proves the sum-of-orders bound by induction. On a polynomial line, y=x+u gives the binomial formula directly. The coefficient at u^p of(x+u)^p is1 over F_p, whereas the pth ordinary derivative is zero.

### Stratification coefficients and the rational equivalence

The right scalar rule expands a(x+u)e into the Hasse Leibniz identity. With consecutive differences u and v, the cocycle equates D_alpha D_beta with the coefficient binom(alpha+beta,alpha)D_(alpha+beta) of(u+v)^(alpha+beta). Degree zero is the identity. Conversely these coefficient identities give the cocycle at every finite order; an endomorphism equal to the identity modulo a nilpotent ideal is invertible. Degree-one Leibniz gives a connection, and the cross-coordinate iterativity identities make its covariant derivatives commute. The sign is positive for u=y−x and transport from the second vertex to the first.

Over Q, iterativity forces D_alpha=prod nabla_i^alpha_i/alpha!. Integrability makes the factors commute; repeated Leibniz proves the Hasse product identity, hence existence. Coordinatewise uniqueness makes the construction glue. A map commuting with the connection commutes with every D_alpha, so the functor is fully faithful as well as essentially surjective. A characteristic-zero ring alone is not enough: on Z[x], the rank-one connection d+dx would require2D_2(1)=1. This cannot hold.

### Two characteristic-p controls

With N²=0, (1+u^pN)(1+v^pN)=1+(u+v)^pN, so the first example is a stratification. Its linear coefficient is zero, so it induces the constant-basis connection. The identity is horizontal but does not commute with the transports. The example need not assert nonisomorphism: the gauge1+x^pN already explains why that stronger claim is unsafe. For the rank-one connection d+dx, the operator along partial_x is partial_x+1. An ordinary stratification forces its pth iterate to be p!D_p=0. But(partial_x+1)^p=1 on F_p[x], since partial_x^p=0. The connection is therefore outside the essential image.

### Prolongation and the order shift

An operator of order r acting on the final factor lowers powers of the small-diagonal ideal by at most r. Move it past each factor a(last)−a(first) using the commutator identity; differences in unchanged factors commute with the operator. Every term from a product of n+r+1 differences retains at least n+1 differences after the possible r commutators. This gives the claimed quotient map and left linearity. On completions, this same filtration estimate is continuity. It supplies no right/final-scalar linearity. For the polynomial derivative, partial_u sends u^(n+2) into(u^(n+1)), whereas a same-order quotient would generally fail on u^(n+1).

### Explicit augmented contraction

Before quotienting, let h_q merge the last ordinary vertex with the coefficient vertex:

h_q(a_0⊗…⊗a_q⊗m)=a_0⊗…⊗a_(q−1)⊗a_q m.

It carries the small-diagonal ideal, and every power, into the corresponding ideal with one fewer vertex. Thus it descends at every fixed n and is linear for the final scalar action. For cofaces delta_i inserting1 in the ordinary vertices, h_(q+1)delta_i=delta_i h_q for i≤q, and h_(q+1)delta_(q+1)=id. Consequently H_q=(−1)^q h_q satisfies dH+Hd=id, with h_0 applied to the augmentation equal to id_M. This proves augmented exactness and the stationary-element statement at each truncation. All maps commute with the transition maps, so the same explicit identity holds in the inverse system and its inverse limit. No general exactness-of-inverse-limits theorem is used. Because h_q multiplies a coefficient into M, it need not commute with a non-A-linear differential operator on M, exactly as the statement warns.

## Remaining source and computation gates

The finite coefficient theorem and its ordinary-versus-PD quotient distinction have full independent arguments above. Definition-based coefficient matrices, rational p-valuations, exponential/logarithm controls, Hasse-operator identities and augmented contractions are to be executed separately. Classical statements DP-3–DP-5, the sufficiency part of DP-6, and the full general Beck/Kähler formalism require exact current source opening and scope comparison. Their known status must not be inferred solely from the packet. No Chapter2 CI result is certified by this record.

## DP-23 supplement: exact canonical weight bounds

Read from the isolated statement supplement before the integration/cleanup proof. For arbitrary Z_(p)-algebras, the canonical formula is well defined even with p-torsion: if pa=pb, then p(a−b)=0; the scalar p^m/m! belongs to p Z_(p), so multiplying the factorization a^m−b^m=(a−b)sum a^i b^(m−1−i) gives zero. The PD identities are universal identities over Z_(p), evaluated after writing the finitely many inputs as p times elements. They restrict to p^tA because tm−v_p(m!)≥t. Nested powers of p make the quotient by p^N stable under these operations, including when the image ideal is zero.

For x_j=p^t a_j, the exact-weight monomial is the product of p^(t m_j)/m_j! times a_j^(m_j). Its valuation is tm−sum v_p(m_j!), at least tm−v_p(m!), since the multinomial coefficient is integral. Taking one input p^t over Z_p attains equality. Thus the bound is sharp uniformly over every allowed algebra, although a particular algebra may have extra vanishing.

Legendre rewrites e_(p,t)(m) as m(t−1/(p−1))+s_p(m)/(p−1). The coefficient of m is positive except at p=2,t=1. In the positive case the exceptional set e(m)<N is bounded, and its largest member is both the obstruction to every smaller cutoff and the last obstruction to the displayed cutoff. For the binary boundary e(m)=s_2(m); if N≥2, every m=2^j is an obstruction, while for N=1 every weight already vanishes. This proves the exact existence criterion and minimum formula. For p≥3,t=1, e(m)≥m/2, so m≥2N suffices; for p=2,t=2, e(m)=m+s_2(m)≥m, so m≥N suffices. These are safe sufficient values, not the minima.

The nonmonotonicity warning is essential. For p=2,t=1, e(3)=2 but e(4)=1. The filtration J^[3] contains gamma_4(2), of valuation1, so it cannot be assigned the exact-weight exponent e(3). This provides an explicit adverse control for the distinction.
