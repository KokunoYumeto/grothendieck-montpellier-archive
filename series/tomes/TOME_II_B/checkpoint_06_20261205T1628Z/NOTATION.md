# Notation concordance

Status: actively extended; this file is not yet a complete concordance of the source archive.

| Concept | Tome convention | Source reconciliation |
|---|---|---|
| Chow group | CH^r(X;R), abbreviated CH^r(X) for rational coefficients in the motives chapters; integral coefficients always displayed when relevant | Source units use both integral and rational CH without a uniform default; each use is normalized explicitly |
| Correspondence | Corr^r(X,Y)=CH^{dim X+r}(X×Y;Q) | b_correspondences convention retained; forward graph of f:X→Y has degree dim Y−dim X; transposed graph has degree zero |
| Composition | v∘u=(p_XZ)_*(p_XY^*u·p_YZ^*v) for algebraic cycle kernels | Even cycle degrees make the displayed product order immaterial; arbitrary graded cohomology kernels require Koszul signs |
| Tate twist | A codimension-r cycle has class in H^{2r}(X)(r) | The twist is printed in every realization identity where omission could change a map |
| Lefschetz operator | L(α)=h∪α for a fixed ample divisor class h | Inverse and normalized lowering operators are named separately; their factorial coefficients are not identified |
| Primitive degree 2r | P^{2r}=ker(L^{d−2r+1}:H^{2r}→H^{2d−2r+2}), for 2r≤d | Primitive algebraic classes are the intersection with the algebraic-cycle subspace |
| Primitive algebraic pairing | Q_r(x,y)=(-1)^r deg(h^{d−2r}xy) | Ordinary intersection is used in the degree expression; the sign is not absorbed into the dot product |
| Algebraic equivalence | CH^r_alg(X) is the subgroup algebraically equivalent to zero | A quotient by an Albanese-parameter ideal is a separate construction, not ordinary algebraic equivalence |
| Arbitrary cohomological kernel | T_K(a)=p_*(K cup p*a), kernel on the left | Composition has the later kernel on the left; T_(K external L)(a external b)=(-1)^(|L||a|) T_K(a) external T_L(b) |
| Divisor Weil form | e_L(a,b)=e(a,T(phi_L)b) | Milne's corrected 2022 author version, p.31, identifies c_1(L) with −e_L as an alternating form; self-duality of phi_L is a distinct statement |
| Allowed maps in stable systems | An explicitly specified category, closed under composition/products and containing finite-set coordinate maps | Coordinate stability alone does not include multiplication-by-m or every geometric endomorphism |
| Seed-generated extension | Smallest stable unital submodule algebra family; not automatically graded for inhomogeneous seeds | Even kernels or homogeneous seeds are the two sufficient parity regimes proved in the text |
| Characteristic | p=char(k)>0 when a positive characteristic is fixed; ℓ is a prime invertible in k | No characteristic-primary conclusion is inferred from an ℓ-adic result |

Stable labels and the source-to-tome label map are maintained alongside the inventory. No unreviewed source label is silently assigned to a stronger statement.


## Central signs and the finite-perfect odd-trace convention

| Concept | Tome convention | Source reconciliation |
|---|---|---|
| Global epsilon action | Central degree-zero epsilon with square one, acting in every degree | Extra sufficient data for cote11/019; the balanced central-C2 tensor category is credited to Bertram (2021) |
| Parity involution | sigma(a)=epsilon to the degree of a, times a | It fixes even components; global epsilon need not fix an even output |
| Homogeneous zeros | A zero retains its degree tag in the disjoint-union graded monoid | Zero tags in different degrees are distinct elements |
| Point unit | u_X=1 in A(X)=Hom(e,X) | It differs from the identity kernel delta_X in A(X times X); the generator theorem requires point units explicitly |
| Trace and correspondence degrees | Trace degree is -d_X; raw kernel degree is deg K; correspondence degree r=deg K-d_X | Odd kernels are already allowed in the even-shift theorem; an odd trace dimension is a separate condition |
| Normalized action | U_K(a)=(-1) to the power d_X deg(a), times T_K(a) | Finite perfect rational algebras with ordinary tensor traces |
| Normalized composition | L diamond K=(-1) to the power d_Y r+d_X d_Z, times L star K | Transports ordinary operator composition; reduces to star when all trace dimensions are even |
| Ordinary operator adjoint | K-dagger=(-1) to the power r+d_Y, times (P_Y to the power t tensor id_X)(tau K), where t=r+d_X-d_Y | P_X is parity. Dagger represents the left-test operator adjoint and need not be involutive; it differs from the factor flip |

## Chapter2 normalization

All unmarked Chow coefficients inChapter2 are integers, overriding Chapter1's local rational default. N^i(X)=Σ Z_*ker(alb_T), with smooth projective parameters initially; A_Alb^i=CH^i/N^i and P^i=CH_alg^i/N^i. Tau-trivial means a positive multiple is algebraically trivial. The codimension-i transpose cylinder is H^(2n−2i+1)(X,Z_l(n−i))→H1(A,Z_l). The Lawson index is r=n−i; Walker's L_rH_(2r+1) already has weights[-1,0] and receives no extra Tate twist. J_W uses the integral coniveau lattice modulo torsion; J_mor is the full countable-inductive target. Only J_W→J_a is asserted to be an isogeny.

| Further Chapter2 symbol | Exact convention | Reconciliation |
|---|---|---|
| H_T | Degree-zero integral Suslin homology for a smooth separated parameter | Ordinary CH0 on a nonproper variety need not admit the degree map used here |
| K_T^ab | Kernel of the ordinary abelian Albanese on H_T | Kept distinct from the semiabelian kernel; both give the same target ideal only after the comparison theorem |
| Hom_alg | Saturation of the image of integral correspondences inside the actual integral-group Hom | A fraction c/m acts exactly when c kills domain m-torsion; not every rational correspondence acts |
| D^i | Kernel of P^i→J_a^i(C) | Ordinary Abel–Jacobi defect |
| M^i | Kernel of P^i→J_W^i(C) | Maximal divisible subgroup of D^i; D^i/M^i is the finite isogeny kernel |
| H*H, A*H | Correspondence ideals generated by two homologically trivial factors, respectively algebraically trivial times homologically trivial | Integral Betti realization in the Walker/Saito section; Saito's primed quotient is essential |
| e and B | Exponential characteristic and B=Z[1/e] in the one-motivic sheaf section | B is a coefficient ring there, not the ambient threefold parameter product used in the fourfold construction |
| F^iK0 | Topological support filtration | Leading Chern scalar is (−1)^(i−1)(i−1)!; surface inverse is −c2 |
| Exceptional hyperplane | ζ=c1(O_E(1)), with O_E(E)=O_E(−1) | j*j_* is −ζ; the projective-bundle convention is the quotient convention for the conormal bundle |
| Stabilized endpoint | D^(3+a)(X×P^a) for the fourfold X | Fixed codimension3 is not the one-cycle endpoint when a>0 |

## Chapter2 closing conventions

`C_alg^i=(CH^i/CH_alg^i)⊗Q`, `G^i=(CH_hom^i/CH_alg^i)⊗Q`, and the rational cycle-class image are kept distinct; a Q_l-valued realization is not silently replaced by its Q_l-linear span. Ordinary tau means that a positive multiple is algebraically trivial. For a pointed curve, pi0=[c0]×C acts on H0 and kills CH0, pi2=C×[c0] acts on H2 and by degree on CH0, and pi1 is their diagonal complement. The first factor is always the correspondence source. `D^i` in the unresolved rectangle discussion is the sum of abelian-parameter images Z_*K_B and equals the adequate square A*A; `N^i` permits every projective parameter and may be larger. A left Galois cocycle satisfies a_gh=a_g+g a_h, with basepoint change a'_g=a_g+g b−b.
