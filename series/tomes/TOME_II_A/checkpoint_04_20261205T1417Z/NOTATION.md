# Notation and normalization crosswalk

This crosswalk is being extended as the tome is written; it does not yet cover the whole supplied corpus. The mathematical chapter numbers follow TOME_PLAN.md. Labels are descriptive and remain stable when chapter order changes.

## Cartier and curve duality

| Source notation or choice | Tome notation | Convention |
| --- | --- | --- |
| X^(p/S), X^(p), X^(1) | X′ | X ×_(S,F_S) S, the relative Frobenius twist |
| f_(X/S), F_(X/S) | F:X→X′ | Relative Frobenius; F on rings sends b⊗a to b^p a |
| image of O_(X^(p/S)) | Lambda | A[B^p], the coefficient/image ring in a p-basis chart |
| source Q | Q=B/Lambda, or F_*O_X/O_X′ | Rank p−1 over Lambda or O_X′, not over the arbitrary base ring A |
| C tilde, top Cartier | C | Top coefficient of bounded p-basis monomials |
| source bracketed differential line | L | Omega^1_(B/A) tensor_(B,F_B) Lambda; coefficient map is Frobenius |
| phi(f,g), b(f,g) | beta or b | C(f dg), with f in the first position |
| e_i | e_i=x^i mod Lambda | Indices 1 through p−1 |
| anti-diagonal source index p−1 | i+j=p | Derivative contributes exponent i+j−1 |
| source margins Delta=±1 | Delta=(−1)^((p+1)/2) | Odd p; not a constant sign as p varies |
| half-determinant | Pf(b), psi | r=(p−1)/2; c_p=(−1)^r r!; psi=c_p^(−1)Pf(b) |
| normalized square | psi^2=Delta^(−1)delta_b | Pf(b)^2=delta_b |
| B^j for boundaries | B_ex^j | Avoid confusion with coefficient algebra B |
| boundary pairing | b_i(d alpha,d beta)=C(alpha wedge d beta) | Swap sign (−1)^(i(n+1−i)) |
| H^(1,0), f_*Omega^1 | W | Rank-g Hodge subbundle |
| H^(0,1), R^1f_*O | V | Rank-g coherent quotient |
| H^1_DR | H | Relative degree-one de Rham cohomology, rank 2g |
| prime on W,V,H | W′,V′,H′ | Frobenius pullback F_S^* |
| F on R^1f_*O | F_V=q alpha | Coherent Frobenius, possibly rank less than g |
| F_(H^1) | F_H=alpha q′ | Full de Rham Frobenius, rank g |
| transpose of F_(H^1) | V_H=iota′ beta | Adjunction uses z↦⟨−,z⟩ |
| total differential | D=delta+(−1)^r d | r is Cech degree |
| total product | sign (−1)^(s r′) | s is first form degree, r′ second Cech degree |
| Serre pairing | S(v,w) | V precedes W; ⟨z,iota w⟩=S(qz,w) |

## Label map for the first verified unit

The existing descriptive source labels prop:c-trace-quotient-pairing, prop:c-trace-pfaffian, ex:c-trace-imperfect-conic, thm:c-trace-curve-sequences, prop:c-trace-curve-transpose and prop:c-trace-higher-boundaries are retained. The inline imperfect-field quantifier correction is given the stable label prop:c-trace-imperfect-quantifier. Source finding CT9 identifiers remain inventory provenance and are not printed as theorem numbers.

## Divided powers and coefficient rings

| Source notation or choice | Tome notation | Convention |
| --- | --- | --- |
| Gamma^n(x), x^[n], gamma_n(x) | gamma_n(x), or x^[n] in a free algebra | gamma_0(x)=1; positive operations take values in the specified ideal |
| free nonunital Gamma(M) | Gamma_R^+(M) | Gamma_R(M)=R direct-sum Gamma_R^+(M) is the unital graded algebra |
| A+ in the Beck source | A_+=R direct-sum A | A is nonunital here; multiplication is (r,a)(s,b)=(rs,rb+sa+ab) |
| repeated p-operation | pi^i | Composition, not an ordinary power; pi=gamma_p |
| factorial reconstruction coefficient c_n | (p!)^(v_p(n!))/n! | Used with iterated pi; a p-local unit |
| digit reconstruction coefficient | u_n=product_i((p^i)!)^(a_i)/n! | Used with gamma_(p^i); residue product_i(a_i!)^(-1) |
| adjacent carry coefficient | c_i=(p^(i+1))!/((p^i)!)^p | v_p(c_i)=1; distinct from the reconstruction coefficient |
| source finite PD ring A | A_nu | Free truncated algebra before setting Lambda_0=p |
| source truncated coefficient ring | W^(nu) | Initial for the cutoff on the distinguished element p; canonical-base PD compatibility is not automatic |
| Lambda_i | gamma_(p^i)(X) | Weight p^i before the coefficient quotient |
| lambda_i | p^(p^i)/(p^i)! | Scalar in pW; m_i=v_p(lambda_i) |
| Theta_i | Lambda_i−lambda_i | Translated basis variable |
| scalar-annihilator exponent | C_nu=nu+p m_nu | Exact exponent; not deduced from module length alone |
| first nonzero index | i(a)=min{i:a_i nonzero} | Determines p^i(a) coefficient ideal in the ordinary quotient |
| further quotient index r | (Theta_0,...,Theta_r) | Ordinary quotient; PD stability requires a separate test |
| J^[n] | ideal of products of total divided weight at least n | Different from exact weight n and from ordinary J^n |
| e_(p,t)(m) | tm−v_p(m!) | Exact-weight valuation; not assumed monotone in m |
| b_p(i) | min_(n>=i)(n−v_p(n!)) | Exponent of the whole canonical tail ideal |
| exponential/logarithm | Exp(x)=sum gamma_n(x); Log(1+x)=sum(−1)^(n−1)(n−1)!gamma_n(x) | Finite under pointwise eventual vanishing of divided powers; logarithm linear term +x |
| coefficient prime operators | phi_p | Additive, p-torsion, Frobenius-semilinear on R, annihilate positive-algebra multiples |
| ordinary PD-algebra differentials | Omega_(A/R) with U(A)-action | Represents Beck derivations, including higher target operations |
| crystalline-compatible differentials | quotient with all phi_p=0 | d gamma_n(a)=gamma_(n−1)(a) da |
| principal normalized sequence | d_n=pi^[n], d_n=pi b_n | Iteration is d_m b_n^m=((mn)!/(m!(n!)^m))d_(mn); no division by pi |

## Principal parts and transport

| Source notation or choice | Tome notation | Convention |
| --- | --- | --- |
| principal parts of order n | P^n_(A/R) | (A tensor_R A)/I^(n+1), with two scalar actions |
| principal-parts module | P^n(M)=P^n tensor_(A,right) M | Its displayed A-module structure is the unchanged left action |
| coordinate displacement | u=y−x | Transport from the second vertex to the first gives the positive connection sign |
| Taylor coefficient | partial^[alpha] | Hasse derivative; ordinary repeated derivative divided by alpha! only when invertible |
| stratification coefficients | D_alpha | D_alpha D_beta=binom(alpha+beta,alpha)D_(alpha+beta) |
| higher diagonal with order n | P_n^q | q+1 vertices; q is a cosimplicial index and n a truncation index |
| coefficient extra vertex | Q_n^q(M)=P_n^(q+1) tensor_(A,last) M | q+1 ordinary vertices plus one coefficient vertex |
| contraction | s_q=(−1)^q h_q | h_q merges the last ordinary vertex into M |
| order-r prolongation | P^(n+r)(M)->P^n(N) | No same-index or final-scalar-linearity assertion |
| sequence shift | X[r]_n=X_(n+r) | One uniform shift for every n |
| AR(C) | colim_r Hom_Seq(X[r],Y) | Quotient by uniformly shift-zero systems; distinct from the usual pro-category |
| ordinary Pro(C) | usual pro-category in the indicated coefficient category | May allow cofinal reindexing not achievable by a fixed additive shift; arbitrary module sheaves need not be coherent |
| cartesian base-change comparison | beta_n:P_n^j tensor_(P_n^i) Q_n^i(M) -> Q_n^j(M) | The monotone map fixes the additional coefficient vertex; scalars vary with the cosimplicial ring |
| cartesian cofinal bound | 2n -> n | Uniform on all affine charts; no quasi-compactness or coefficient flatness required |
| derivative of coefficient systems | Q_(n+r)^q(M) -> Q_n^q(N) | One global differential-order bound r; coefficient operators and induced cochains are R-linear |
| adic completion | hat(M)=lim M/I^nM | Quotient recovery uses finitely generated I; not arbitrary-system recovery |

The packet-to-current-label map is records/CHAPTER_01_PRINTED_LABELS.tsv. Original indexed labels, alternate source versions and exact source IDs remain in the row-specific inventory maps. The three original finite-ring labels and the two differently named reconstruction coefficients are never merged by typography alone.
