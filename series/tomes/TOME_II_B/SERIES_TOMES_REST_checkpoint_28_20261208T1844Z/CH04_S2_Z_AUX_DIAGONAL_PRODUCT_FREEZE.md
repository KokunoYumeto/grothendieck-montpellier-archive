Freeze UTC: 2026-12-06T13:57:33.711106+00:00

# CH04_S2_Z_AUX — independent analytic freeze

## Scope and provenance

This is a same-model bounded THEORY auxiliary for the strict effective-weight-three zero-space gate in TOME_II_B. Provenance: GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. No human verification. This was statement-plus-accepted-lemmas intake, not a bare-statement clean reproof.

Before this freeze I read no project file, root proof, inherited S2 proof, prior worker derivation, or Li2611.03124. I performed no numerical sampling and no literature lookup. The argument below was derived from the exact statement and five accepted lemmas supplied by the parent. A subsequent parent message reported, as a statement only, that an older theorem already covers strict prefix length at most five; no proof or proof route for it was supplied or used. Therefore the short-prefix corollary below is explicitly NOT presented as a new extension of that older theorem.

Only the auxiliary's own records are written. No production/master edits.

## Exact problem retained

W has complex dimension 2d, with antilinear j satisfying j^2=-1 on W and extended multiplicatively. E=(Lambda^2 W)^j is real. A physical positive reference has the form h=sum_i e_i wedge j e_i. A complex-linear top functional tau has tau(h^d)>0. A strict ordered prefix theta_1,...,theta_s has s=d-3, Theta=theta_1...theta_s, and each theta_a lies in the open positive component of p_(a-1)(x)=tau(theta_1...theta_(a-1) x^(d-a+1)) containing h. The quotient is M=Lambda W/Ann(Theta).

The sought assertion is positivity of
Q_Theta(alpha,beta)=-tau(Theta alpha wedge j beta)
on nonzero h-primitive degree-three quotient classes. Accepted lemmas reduce the outstanding issue to positivity on Z_u=ker K_u in M^3, where all four operators m_u,m_ju,m_u^dagger,m_ju^dagger vanish on Z_u. Simultaneous annihilation in this quotient does not provide an ambient u wedge ju factor.

This record does NOT solve that remaining gate for arbitrary noncommuting strict prefixes.

## Result proved here: diagonal product class

Assume there is a physical quaternionic basis u_1,j u_1,...,u_d,j u_d such that, writing eta_i=u_i wedge j u_i and h_0=sum_i eta_i,

    Theta = sum_(|I|=d-3) c_I eta_I.

The factors theta_a need not individually be diagonal in this basis. The hypothesis is on their actual exterior product Theta. Coefficients c_I are real because j Theta=Theta and j eta_i=eta_i.

Then, for every strict actual prefix producing this Theta:

1. Ann(Theta)^3=0.
2. Q_Theta has signature (binom(2d,3)-2d, 2d) on ambient Lambda^3 W.
3. Q_Theta is strictly positive on the primitive degree-three space for every physical positive reference.
4. In particular it is strictly positive on every Z_u for the physical reference in the problem.

This is an actual positive orthogonal decomposition in this structural subclass, with no free tensor identity.

### A. Physical references can be changed

For any partial prefix Theta_a=theta_1...theta_a, and any physical positive x, diagonalize x in a physical basis as x=sum_i lambda_i eta_i with lambda_i>0. Expanding x^(d-a), the scalar p_a(x) is a positive linear combination of

    tau(Theta_a eta_J),  |J|=d-a.

Each such coefficient is, up to a positive orientation/normalization factor, the top product of the restricted prefix on the quaternionic coordinate a-plane complementary to J. Iterating the accepted physical-hyperplane restriction statement gives a strict prefix of weight zero there. Its final scalar is positive by strictness and the accepted degree-zero positivity. Hence p_a(x)>0.

The physical positive cone is connected, and it lies in the nonvanishing positive locus of every p_a. It therefore lies in the same component G_a that contains the original h. Thus replacing the reference h by any physical positive h_0 does not change any G_a or the strict admissibility of the ordered prefix. All accepted lemmas apply at h_0.

This uses only the supplied restriction property through weight zero and its scalar positivity. If an alternative formulation limits that restriction property to positive effective weight, its extension to the terminal weight-zero scalar is the explicit interface needed for this paragraph; under the present supplied statement, it is included.

### B. Ambient decomposition of Lambda^3 W

There are two types of exterior monomials of degree three.

Type I has one complete quaternionic pair and one singleton. For every i and epsilon in {+, -}, put

    v_(i,+)=u_i,   v_(i,-)=j u_i,
    T_(i,epsilon)=v_(i,epsilon) wedge span_C{eta_j : j != i}.

Every vector in T_(i,epsilon) has the fixed ambient factor v_(i,epsilon).

Type II has one singleton from each of three distinct quaternionic pairs. For i<j<k and epsilon_i,epsilon_j,epsilon_k in {+,-}, let

    R_(i,j,k;epsilon_i,epsilon_j,epsilon_k)
      = C [v_(i,epsilon_i) wedge v_(j,epsilon_j) wedge v_(k,epsilon_k)].

Then

    Lambda^3 W =
      direct_sum_(i,epsilon) T_(i,epsilon)
      direct_sum_(i<j<k,epsilon_i,epsilon_j,epsilon_k) R_(...).

The dimension check is 2d(d-1)+8 binom(d,3)=binom(2d,3).

### C. The decomposition is Q_Theta-orthogonal

Since Theta is a linear combination of products of complete pairs eta_i, a term in Theta alpha wedge j beta can reach the top degree only when each quaternionic index contributes either zero or its complete pair.

For different T blocks, singleton index mismatch leaves two unmatched indices; at the same index, a mismatch between + and - produces a repeated identical one-form after applying j to beta. Both give zero. T blocks are orthogonal to R lines by their different singleton-index patterns.

Two R lines can pair nontrivially only when the three indices agree and all three choices epsilon agree. If an epsilon differs, alpha and j beta use the same one-form at that index and their wedge vanishes.

Thus distinct displayed summands are Q_Theta-orthogonal. This reasoning does not assume the c_I are positive.

### D. Primitivity splits over these blocks

Let F(alpha)=Theta h_0 alpha. Every R line is annihilated by F. A nonzero diagonal summand of Theta h_0 uses d-2 complete pairs, whereas an R monomial already uses singletons at three indices. Avoiding repetition would require those d-2 pairs to fit in the remaining d-3 indices, which is impossible.

For a T_(i,epsilon) block, the image of F lies in the single line

    C [v_(i,epsilon) wedge product_(k != i) eta_k]

inside Lambda^(2d-1) W. These lines are distinct for distinct (i,epsilon), hence linearly independent. Therefore, if alpha is F-primitive, each T component is F-primitive separately; every R component is already F-primitive.

Consequently the ambient primitive space P_0=ker F is the orthogonal direct sum of the primitive parts of the T blocks and all the R lines.

### E. Positivity on P_0 from the accepted common-factor lemma

Every nonzero vector in P_0 intersect T_(i,epsilon) is an ambient primitive three-form with fixed factor v_(i,epsilon). Every nonzero vector on an R line is likewise a primitive three-form with a fixed factor. The accepted common-factor strict-positivity lemma applies to each of these vectors at the physical reference h_0.

The orthogonal sum in D therefore gives

    Q_Theta(alpha,alpha)>0

for every nonzero ambient alpha in P_0. There are finitely many summands, and a nonzero alpha has a nonzero component. This proves positivity on the entire ambient primitive space in the diagonal-product class.

In particular this is stronger than positivity only modulo Ann(Theta). Any ambient radical vector would be primitive and would have zero Q norm, which the just-proved assertion excludes.

### F. Ambient nondegeneracy and transfer to the original h

By accepted degree-one HL/HR and Ann(Theta)^1=0,

    beta -> Theta h_0^2 beta

is an isomorphism from W to Lambda^(2d-1) W, and the Hermitian form

    B_0(beta,gamma)=tau(Theta h_0^2 beta wedge j gamma)

is positive definite. Consequently F:Lambda^3 W -> Lambda^(2d-1) W is surjective, and

    Lambda^3 W = P_0 direct_sum h_0 W.

These summands are Q_Theta-orthogonal: Q_Theta(alpha,h_0 beta)=-tau(Theta h_0 alpha wedge j beta). The form on h_0 W is -B_0, hence negative definite. Along with E this proves the claimed ambient signature and Ann(Theta)^3=0.

For the original physical h, the same accepted degree-one positivity makes Q_Theta negative definite on h W. Its Q_Theta-orthogonal complement is exactly the original primitive space ker(Theta h : Lambda^3 W -> Lambda^(2d-1) W). Since the total negative index is 2d=dim h W, this orthogonal complement is positive definite. Thus the original physical-reference claim follows.

## Short-prefix consequence and its scope

For prefix length zero, Theta=1 is diagonal. For prefix length one, theta_1 is physical positive: p_0 is the determinant/Pfaffian volume polynomial, and continuity of the real quaternionic eigenvalues along the component containing h prevents any eigenvalue from changing sign without p_0 vanishing. A physical basis diagonalizes theta_1.

For prefix length two, theta_1 is positive. Use theta_1 as physical reference and apply the finite-dimensional quaternionic spectral theorem to the selfadjoint operator representing theta_2 relative to theta_1. Its quaternionic eigenspaces have an orthonormal quaternionic basis, giving theta_1=sum eta_i and theta_2=sum lambda_i eta_i. Thus Theta=theta_1 theta_2 is diagonal as required, even when theta_2 has negative eigenvalues.

This proves the weight-three assertion for d<=5 by the present route. The parent has separately stated that an older theorem already covers strict prefix length <=5; this consequence therefore does not extend that older theorem. The structural diagonal-product result above permits arbitrarily long prefixes and is the relevant independent reduction.

No theorem about arbitrary products of three or more noncommuting forms is inferred from simultaneous diagonalization of a pair.

## Why this does not close the general zero-space gate

For general Theta, off-diagonal terms couple distinct singleton-index patterns. Both steps C and D can fail: the Q pairing has cross terms, and total primitivity need not imply primitivity of each fixed-factor component. The accepted common-factor positivity then controls only individual primitive common-factor vectors, not their nonorthogonal sums or components that are nonprimitive separately.

Averaging Theta over a diagonal torus makes it diagonal but changes the primitive constraint and the space Z_u; no valid implication from positivity of that average to positivity of the original form was derived.

Likewise, writing Theta as a linear combination or average of diagonal products would not suffice without a common primitive constraint, control of the cross terms, or an inertia argument preserving ambient nondegeneracy throughout the deformation.

The exact unproved interface is a positive decomposition, or an equally strong inertia-preserving deformation, for genuinely noncommuting strict products. No such interface is proved here.

## Other analytic avenue examined and not promoted

For each physical u, g(K_u v,v)>=0 follows from the accepted positive nonzero K_u blocks; its nullspace is Z_u. Intersecting all Z_u gives zero: if every m_u annihilates a middle class, then every degree-three exterior product annihilates it, and Poincare duality forces the class to vanish.

Nevertheless these facts alone do not prove g>0. In an indefinite Hermitian space, g-orthogonal projections onto positive subspaces can have zero common kernel while their positive ranges span the whole indefinite space. The sum of the resulting g-positive quadratic forms may be positive definite while g itself remains indefinite. No scalar or positivity identity for sum_i K_(u_i) was derived from the supplied relations. Treating that sum as a positive scalar multiple of the identity would be an unsupported free-algebra step.

This observation explains why varying u does not presently remove the remaining Z_u obstruction.

## Status at freeze

PROVED SUBCLASS: the strict actual diagonal-product class for arbitrary prefix length, with full physical-reference middle positivity and no ambient degree-three radical.

OPEN GENERAL GATE: arbitrary genuinely noncommuting strict prefixes, including the sign on Z_u. No actual-class counterexample has been obtained.

This record is an analytic partial result only. No numerical experiment, classical-source lookup, or human verification occurred before its freeze.
