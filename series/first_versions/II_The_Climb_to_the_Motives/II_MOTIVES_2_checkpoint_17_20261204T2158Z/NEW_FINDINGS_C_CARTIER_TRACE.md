# Cartier trace and curve pairing: bounded editorial findings

Status: all five bounded findings independently PASSED by Agent B at final TeX SHA256342a31ae8236bcc78e9fcba9f8ad317c85fab8a03e68fdf3b33f55c3ba037240. I read the complete independent report and final structural/coverage record before applying this status. The report at work/book/c_cartier_trace_pairing/audit_b/INDEPENDENT_AUDIT_B.md records147 individually authored judgments,34 independent events,29 actual final-page outcomes,45 matching source identities, twelve verified HTML/text bindings and25 fresh bounded computations. The ordinary14-page PDF492c321fa0e25632e0ad1fa4e415bd288ad7763bab709610a432cd0e1f8d30e5 and historical15-page PDF5b9ea9f42bc3c1bcc76146a1a1b5112556b13b7837a6f82824e130142e9a2ae3 are unchanged by this status update. The proper-smooth qualification for top-form duality and every bounded original-source/import limit remain in force. Several diagnoses were already present in the inherited notes; no priority or novelty claim is made.

## CT9-1. Anti-diagonal index and the exact differential

Source:93/183:13,19–31; rank wording93/182:16. Work over an arbitrary ring of characteristic p with B=Lambda[x]/(x^p-a), and let L be the Frobenius-twisted differential line with basis dxprime. On Q=B/Lambda define beta(fbar,gbar)=C(f dg).

For1<=i,j<=p-1, the exponent in x^i d(x^j) is i+j-1. Cartier extracts exponents congruent to p-1. Since2<=i+j<=2p-2, the only nonzero case is i+j=p. Consequently beta(x^i,x^j)=j delta_(i+j,p) dxprime. The printed p-1 condition is incompatible with its own displayed matrix. The matrix itself has the correct anti-diagonal pattern and all its nonzero entries are units, so the perfectness conclusion survives.

The equality f dg+g df=d(fg) is an equality of forms, but d(fg) need not vanish. Its image under Cartier vanishes because it is exact. For example, take f=x,g=1: d(fg)=dx is nonzero while C(dx)=0. Thus the corrected argument proves skew symmetry; for odd p it proves alternation, while for p=2 the form can be nonalternating. In fact beta(x,x)=dxprime for p=2.

The rankp-1 is over Lambda. It need not be the rank over the original lower base: for B=F_p[x] and Lambda=F_p[x^p], Q has infinite dimension over F_p. This corrects the coefficient-ring wording without changing the perfect pairing.

## CT9-2. Determinant, Pfaffian and coordinate normalization

Source:93/183:31 and184:19–185:normalization. For odd p, put m=p-1. Reversing m columns has sign(-1)^(m(m-1)/2), and the anti-diagonal product is(p-1)!=-1 in F_p. Hence

Delta=(-1)^(m(m-1)/2)(p-1)!=(-1)^((p+1)/2).

The values for p=3,5,7 are1,-1,1. Thus neither the universal Delta=-1 margin nor the universal Delta=+1 conclusion is correct. The determinant remains a unit in every case.

For odd p, put r=(p-1)/2. The alternating perfect pairing defines the canonical Pfaffian

Pf(beta)=beta^r/r!: det Q -> L^r.

The division is valid because r! is a unit. In the ordered basis x,x^2,...,x^(p-1), the only nonzero matching pairs are(i,p-i),1<=i<=r. Their nested ordering has even permutation sign, and their product is(-1)^r r!. Thus Pf(beta) has coefficient c_p=(-1)^r r!, with c_p^2=Delta. The standard polynomial Pfaffian identity, or local symplectic elimination, gives Pf(beta)^2 equal to the determinant pairing.

The coordinate normalization requested on185 is instead psi=c_p^(-1)Pf(beta). It sends the ordered power wedge to(dxprime)^r independently of the selected p-basis. Its square is Delta^(-1) times the determinant pairing. In characteristic5 the normalized psi therefore squares to the negative of that pairing. The canonical half-determinant exists; the claimed normalization and a literal square-root normalization must not be conflated.

The scheme of p-bases supplies a second verification. Write y=sum_(i=0)^(p-1) a_i x^i. It is a p-basis precisely when D_x y is a unit. On a geometric fibre, B becomes kbar[z]/z^p, and this condition says that the coefficient of z is nonzero. The fibre is therefore A^(p-1) times G_m and is geometrically connected. The quotient of two normalized candidates has values in the étale group mu_2. It is1 at y=x and hence1 on every fibre, so the candidates agree. The corrected constant is essential when identifying which square is being normalized.

The bracketed tensor expression184:17 is not refuted. It is valid with the explicit scalar map B -> Lambda, b maps to b^p:

Omega_(Bprime/A) tensor_(Bprime,F) Lambda
 = Omega_(B/A) tensor_(B,F_B) Lambda.

This map is not a retraction of Lambda included in B. Leaving the scalar map unstated is a notation ambiguity, not evidence that the displayed module cannot exist.

## CT9-3. A characteristic-two theta characteristic lives on the twist

Source:93/184:8–12. For a smooth proper curve X/k in characteristic2, the perfect rank-one pairing gives Q^2=omega_(Xprime/k), with Xprime the relative Frobenius twist and Q=F_*O_X/O_Xprime. Euler characteristics give deg Q=g-1. Over a perfect field the projection Xprime -> X is an isomorphism of schemes and the root transports to X. Over an imperfect field this step is unavailable.

Take k=F_2(s,t) and the smooth projective conic

C: X^2+XY+sY^2+tZ^2=0.

Its partial derivatives are Y,X,0, which cannot vanish simultaneously at a projective point of C because t is nonzero. It has no k-point. Indeed embed k into K=F_2(s)((t)). The polynomial u^2+u+s is irreducible over F_2(s): a pole of h^2+h has even order, whereas s has a simple pole at infinity. It defines an unramified quadratic extension of K. The binary form X^2+XY+sY^2 is the norm of X+uY. A nonzero norm from this unramified quadratic extension has even t-adic valuation; tZ^2 has odd valuation if Z is nonzero. If Z=0, a zero norm forces X=Y=0. Both cases exclude a point.

If omega_C had a square root M, then deg M=-1. The inverse line bundle has degree1, and genus-zero Riemann–Roch supplies a nonzero section, whose effective degree-one zero divisor would give a k-point. Thus the original conic has no theta characteristic.

Its Frobenius twist has equation Xprime^2+XprimeYprime+s^2Yprime^2+t^2Zprime^2=0 and the rational point[t:0:1]. It is a split conic, and the canonical Q is O_P1(-1), whose square is its canonical bundle. This checks the relative target directly; it does not merely observe that k is imperfect.

## CT9-4. The universal imperfect-field existence phrase is false

Source:the final phrase of93/184:12, with its question mark and uncertain attribution preserved. Let k be the separable closure of F_2(t). It is imperfect: a square root of t is purely inseparable over F_2(t), hence is not in this separable closure. Nevertheless every nonempty smooth k-variety has a k-point. Choose an étale chart onto a nonempty open of affine space, choose a k-point in that open, and use that every nonempty finite étale fibre over a separably closed field has a rational point. In particular every smooth conic over k has a point.

Therefore a pointless smooth conic does not exist over every imperfect field of characteristic2. CT9-3 proves the intended phenomenon over a specific field; CT9-4 bounds the incorrect universal wording. No identification of the questioned Serre–Tate–Fröhlich example is claimed.

## CT9-5. Two different Frobenius ranks in the curve diagram

Source:93/180–181 and the complete diagram with deleted alternatives93/186. For a proper smooth geometrically connected genus-g curve over a noetherian characteristic-p base, write W=f_*omega, V=R^1 f_*O, H=H^1_dR and use primes for Frobenius base change. The Hodge and conjugate sequences are

0 -> W -> H -> V -> 0,
0 -> Vprime --alpha--> H --beta--> Wprime -> 0.

Cartier on top cohomology is an isomorphism: it is surjective by the sheaf-level trace and the vanishing of degree-two coherent cohomology, and both sides are line bundles. Since Cartier kills exact forms, R^1 d=0. This proves the Hodge sequence without misusing O_X-linear duality on d. Cartier cohomology and coherent dimension one prove the conjugate sequence.

Frobenius on de Rham cohomology is alpha composed with the Hodge quotient Hprime -> Vprime. It consequently has rankg in every fibre. The induced quotient map Vprime -> V is the Hasse–Witt map, whose transpose is Cartier W -> Wprime; these may have smaller rank. Their invertibility is equivalent to transversality of the Hodge and conjugate subbundles, not to the existence of the two exact sequences.

The distinction is explicit for elliptic curves over F_2. On y^2+xy=x^3+1, the regular differential dx/x is Cartier fixed. On y^2+y=x^3, the regular differential dx is Cartier zero. Their Hasse–Witt ranks are1 and0 respectively, while Frobenius on the two-dimensional de Rham space has rank1 in both examples.

All primes denote Frobenius pullback, not ordinary p-fold tensor powers. For a general perfect complex in180, the initial statement belongs to derived base change. Passing to individual cohomology groups requires its own base-change hypotheses. The Picard/Verschiebung interpretation is stated with representability, smoothness and base-change assumptions; the unrestricted margin is not silently resolved by cancelling a potentially non-flat Frobenius map.
