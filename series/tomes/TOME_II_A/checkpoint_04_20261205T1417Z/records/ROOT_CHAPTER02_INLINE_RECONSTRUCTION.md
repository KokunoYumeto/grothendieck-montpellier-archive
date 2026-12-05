# Four Chapter 2 findings: root statement-only reconstruction

5 December 2026. Root, GPT-6 Astra (OpenAI), task-designated Pro mode; effort not exposed. The only new source input is the proof-free INVENTORY_CHAPTER02_INLINE_STATEMENTS.md, SHA256 b2e3816a121944e1b8b71b3996e9be18118b9a2bc8a6ecc8d61d4c5176c47aa1. No original finding proof or inherited program has been opened. The separate fresh worker is deriving the same targets without access to this record. Earlier accepted Chapter12 curve duality and Chapter1 divided-power/transport facts are prior exposure and permitted background. Source version and attribution claims remain to be checked against the exact opened papers after this mathematical reconstruction.

## NF1. The ordinary completed complex and the scaled complex

For the explicit two-term complexes, coefficientwise rational integration in x defines an antiderivative of every element sum_n f_n(x)t^n of B=Q[x][[t]]. Each integrated coefficient remains a polynomial, so the resulting series lies in B; no common bound on its x-degree is needed. The derivative kernel consists exactly of Q[[t]]. Since t is a nonzerodivisor, the scaled derivative has the same kernel and image tB. Its cokernel is B/tB=Q[x]. Thus the claimed distinction between C and C_t follows without a completion exchange.

There is also a direct characteristic-zero dg model for the ordinary Hodge-completed derived de Rham object. Over A=Q[[t]], resolve R=A[x]/(t) by the graded-free dg algebra P=A[x,e] with |e|=-1 and differential e→t. Its only cohomology is R because t is a nonzerodivisor. In total de Rham grading let u=de have degree0 and dx degree1. A compatible total differential has D(e)=t+u, D(x)=dx and D(u)=D(dx)=0. Hodge completion allows all powers of u. The coefficient module is S=A[x][[u]], with an odd e factor and the exterior dx factor. This is the standard characteristic-zero graded-free model for derived de Rham; using that modeling theorem is the classical input, not a purported proof of the general Bhatt comparison.

The map S→B given by u→-t is well-defined coefficientwise t-adically and is surjective: sum_n q_n(x)t^n lifts to sum_n(-1)^n q_n(x)u^n. Its kernel is (t+u). For completeness, if f=sum f_nu^n evaluates to0, solve f=(t+u)g by g_0=f_0/t and g_n=(f_n-g_(n-1))/t. At every step the zero-evaluation identity modulo the required power of t proves divisibility by t in A[x], so every g_n lies in A[x]. Multiplication by t+u is injective since S is a domain. Taking the elementary Koszul cohomology in e therefore leaves B and its induced x derivative, yielding the explicit two-term model C. The standard dg-model identification and its completed filtration convention still need an exact opened reference, or may be replaced by the exact completed-comparison theorem quoted in the statement packet.

The distinction B≠Q[[t]][x] is substantive: sum_n t^n x^n belongs to B but has unbounded x-degree. It nevertheless has a coefficientwise polynomial antiderivative. The cokernel Q[x] of the scaled map is an unfiltered cohomological obstruction, so no change in filtration labels can make these underlying complexes quasi-isomorphic. Whether the exact Antieau source asserts this ordinary object, or some different filtered/Rees object, is a separate source comparison and is not presumed from the packet alone.

## NF2. The singular identity base

Let R=K[epsilon]/epsilon² and M=R/(epsilon). The infinite free resolution

... →R --epsilon→ R --epsilon→ R →M→0

is exact: the annihilator of epsilon is precisely epsilon R, and the final kernel is the same ideal. Applying Hom_R(-,M) makes every differential zero because epsilon acts trivially on M. Hence Ext_R^n(M,M)=K for every n≥0. In particular M cannot be perfect: a bounded finite projective resolution would force all sufficiently high Ext groups to vanish.

For the identity relative map k=R, the diagonal ideal in R tensor_k R=R is zero. Every principal-parts quotient is R; the derived differential-operator construction reduces to the usual derived Hom, with no differential direction left to localize or complete. Thus its cohomology is unbounded above. The identity map is flat and smooth even though the common ring is singular as a K-algebra, and M has the entire one-point spectrum as support. The exact definition in the targeted paper still must be opened to confirm this identity specialization and the normalization bullet's quantifier. This example leaves its perfect-object theorem untouched.

## NF3. Full cusp complex and the two-term truncation

Give u,du weight2 and v,dv weight3. The relation v²-u³ is homogeneous of weight6, so the weighted Euler derivation E=2u partial_u+3v partial_v descends to A and contraction i_E descends to its full exterior differential algebra. Cartan's identity d i_E+i_E d=L_E is checked on the generators and extended by the graded Leibniz rule. On a homogeneous weight-w component, L_E is multiplication by w. Every positive-weight component is contractible over Q by i_E/w. The only weight0 component is Q in form degree0. This proves full Kähler de Rham cohomology Q in degree0 and zero in positive degree, without a smoothness hypothesis on the cusp.

The presentation of Ω¹ is (Adu⊕Adv)/(2v dv-3u²du). Wedge that relation with du and dv. The resulting two relations on du wedge dv generate the ideal (v,u²), proving Ω²=(A/(v,u²))du wedge dv, with basis du wedge dv and u du wedge dv. There are only two differential generators, so Ω³=0.

The normalization substitution gives tau=3vdu-2udv→6s⁴ds-6s⁴ds=0. Direct differentiation gives d tau=-5du wedge dv and d(u tau)=-7u du wedge dv. Both target basis vectors are therefore reached. Since the full H¹ and H² vanish, d induces an isomorphism Ω¹/dA→Ω². This gives the two-dimensional cohomology of the deliberately different two-term truncation. The same identities prove that tau and u tau are nonzero. The convention about which complex the manuscript uses must be checked on its exact page before assigning the correction.

## NF4. Legendre identity, basis and p-curvature

Write q=x(x-1)(x-lambda), y²=q. Relative parameter differentiation gives

partial_lambda(1/y)=x(x-1)/(2y³),
partial_lambda²(1/y)=3x²(x-1)²/(4y⁵).

Insert these expressions into the proposed differential equation and differentiate the proposed rational primitive in x using y_x=q_x/(2y). Clearing y⁵ reduces the identity to an ordinary polynomial identity in x and lambda. This is a finite exact test to execute from these definitions; it does not depend on numerically integrating a period. The resulting cohomology relation gives the stated companion connection matrix once omega and its first derivative form a basis.

To verify that basis, start with eta=x dx/y. The classes omega and eta are independent in H¹_dR of a smooth cubic in every characteristic different from2. Near infinity choose z=x/y. Then x has leading term z^-2, y leading term z^-3, omega has leading term -2dz and eta has leading term -2z^-2dz. The involution y→-y makes the relevant coefficient expansions even, so eta has no z^-1dz term. Its polar part is d(2/z). Thus eta is represented by a Cech-de Rham cocycle whose function is 2/z, and pairing it with omega has residue -4, a unit when the characteristic is not2. The curve duality already established in Chapter12 therefore proves independence; its rank-two Hodge sequence proves they form a basis. This uses only the polar primitive of eta, not a generally nonexistent characteristic-p formal primitive of omega.

A direct rational differential reduction gives

partial_lambda omega = -omega/(2(lambda-1)) + eta/(2lambda(lambda-1))
 + d_x((x-x²)/(lambda(lambda-1)y)).

Root solved the coefficient identity from the ansatz (a+bx)dx/y+d((c0+c1x+c2x²)/y), by expanding against y³. The coefficient of eta is a unit on the specified Legendre base. Consequently omega and partial_lambda omega are a basis both rationally and generically in characteristic3. The original Picard–Fuchs relation then gives A with the stated column convention.

For the connection D=partial_lambda+A acting on column vectors, set B_0=I and B_(m+1)=partial_lambda B_m+A B_m. This computes D^m on the constant basis. In characteristic3, partial_lambda³ is a derivation and kills lambda and the constant field, hence vanishes on F_3(lambda). The p-curvature is therefore B_3. In characteristic0 notation its matrix numerator is A''+A'A+2AA'+A³; reduce this exact rational expression modulo3, where all denominators used by A remain invertible generically. It must equal the displayed matrix in the packet. Its factorization as the outer product ((1),-(lambda+1))^T times ((lambda+1),1), divided by lambda²(lambda-1)², makes its square zero and makes nonzeroness immediate. This gives the nonzero nilpotent obstruction to ordinary stratification from the already established p-curvature implication. The matrix equality and rational primitive identity will be checked by an independent exact program before acceptance.

## Next gates

These reconstructed proofs are frozen before opening the original unit2 arguments or programs. Computation outputs, exact primary-source versions and a separate-worker reconstruction remain independent required checks. The current broader Chapter2 packet may add hypotheses, variants or further statements; none is silently covered by this four-finding record.
