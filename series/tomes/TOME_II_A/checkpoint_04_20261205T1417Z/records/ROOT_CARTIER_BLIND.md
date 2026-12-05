# Independent derivation from the Cartier statement packet

Writer: TOME_II_A parent worker, GPT-6 Astra (OpenAI), ChatGPT Pro mode as designated in the task; reasoning-effort value not exposed. Date: 5 December 2026. This is a separate-worker re-proof by the same model, not an independent model and not human review.

## Exposure record

Before writing this record, the writer read `BLIND_STATEMENTS_FIRST.md` and the task, but did not open the proof body of `c_cartier_trace_pairing.tex`, its audits, or its decisive-step computations. The packet supplies theorem statements, hypotheses and conventions. It supplies no proposed proofs. The writer has separately seen statements and some embedded explanations from the divided-power algebra draft; no claim of blindness is made for those examples. This record concerns CT9-1 through CT9-5 only. It must be preserved before comparing the source proof.

## CT9-1: the quotient pairing

The monic relation makes B free on 1,x,...,x^(p-1) over Lambda, independently of whether Lambda is reduced or a field. In the relative differential module its derivative is zero, so Omega^1_(B/Lambda)=B dx. For a normalized polynomial h=sum h_i x^i, dh=sum_(i=1)^(p-1) i h_i x^(i-1) dx. In particular C(dh)=0.

Adding a constant lambda to f changes C(f dg) by lambda C(dg)=0. Adding a constant to g leaves dg unchanged. Thus the formula descends in each variable and is Lambda-bilinear. This descent uses that Lambda is held constant; it is not a statement about absolute differentials.

For 1<=i,j<=p-1, x^i d(x^j)=j x^(i+j-1) dx. The exponent is between 1 and 2p-3. It contributes to the coefficient of x^(p-1) exactly when i+j=p. If it is at least p, reducing x^p to a leaves exponent at most p-3, so creates no additional contribution. Consequently the pairing matrix has one nonzero entry j in each row and column, on the anti-diagonal i+j=p. These integers are units in every F_p-algebra. The associated map Q->Hom_Lambda(Q,L) is therefore an isomorphism even over a nonreduced base.

The identity f dg+g df=d(fg) proves skew-symmetry after C, because C kills exact forms. For odd p, substituting f=g and using that 2 is a unit gives beta(f,f)=0. For p=2 the matrix consists of the single entry 1, so beta(x mod Lambda,x mod Lambda)=ell. It is symmetric and is not alternating on a nonzero base. The literal differential identity fails, for example for p=3, Lambda=F_3, a=0, f=g=x: d(x^2)=2x dx is nonzero. Its Cartier image is zero.

The matrix formula is the decisive step. A test must compute products and derivatives in F_p[x]/(x^p-a), reduce them, and extract coefficients; merely regenerating the claimed matrix would not test it. The incorrect index condition i+j=p-1 must fail, as must the claim of alternatingness at p=2.

## CT9-2: determinant, Pfaffian and invariance

Write p=2r+1 and n=2r. The determinant of the anti-diagonal matrix is the sign of the reversing permutation, (-1)^(n(n-1)/2)=(-1)^r, times the product 1*2*...*(p-1). Wilson's identity gives (p-1)!=-1 in F_p. Thus det beta=(-1)^(r+1)=Delta.

For the standard Pfaffian, the only nonzero matching is (1,2r),(2,2r-1),...,(r,r+1). Its matching permutation has r(r-1) inversions, an even number. Its value is therefore the product (p-1)(p-2)...(p-r)=(-1)^r r!=c_p. The factorial r! is invertible. This identifies the exterior expression beta^(wedge r)/r! with c_p times the map sending the ordered basis wedge to ell^r. Since (p-1)!=(-1)^r(r!)^2=-1, we have c_p^2=Delta. The standard alternating-matrix identity Pf^2=det consequently gives psi^2=Delta^(-1) delta_beta for psi=c_p^(-1)Pf. It does not generally give psi^2=delta_beta. At p=3, Delta=+1; at p=5, Delta=-1, so neither constant sign is valid for all odd primes.

To justify that the pairing, hence its Pfaffian normalization, is coordinate independent in the relative setting, an elementary coordinate calculation suffices. Let y=sum_(j=0)^(p-1) b_j x^j, with b_j in Lambda, and use d b_j=0. Put y'=dy/dx. The target generator transforms by ell_y=(y')^p ell_x. We claim that the coefficient of x^(p-1) in y^(p-1)y', reduced modulo x^p-a, is (y')^p.

Work first in Z[b_0,...,b_(p-1),X]. Since d(Y^p)/dX=pY^(p-1)Y', the coefficient of X^(mp-1) in Y^(p-1)Y' is m times the coefficient of X^(mp) in Y^p. After reduction modulo p the latter is b_m^p. Terms whose degree is not congruent to p-1 do not contribute after X^p=a. Summing over m=1,...,p-1 gives sum m b_m^p a^(m-1), which is precisely (y')^p in characteristic p. This polynomial identity is universal, so applies to arbitrary Lambda, including rings with nilpotents.

Now every class in the one-dimensional differential quotient B dx/dB is represented uniquely by a Lambda multiple of x^(p-1)dx, because dB spans the other p-1 coefficient directions with unit coefficients. The preceding calculation makes the coefficient map from that quotient to L independent of x. The condition that y is another p-basis ensures that dy is a basis of the differential module and ell_y is a basis of L. Thus beta is intrinsic, Pf(beta) is intrinsic, and division by the constant c_p is intrinsic. No unproved determinant transformation rule is needed.

For computational checking, compute the Pfaffian by recursive matchings, the determinant by modular elimination, and the pairing by quotient-polynomial arithmetic. Check their agreement and use p=5 as a negative control for conflating the ordered-wedge normalization with a literal square root of the determinant pairing. Coordinate changes should be checked independently on nonconstant y, including y=x^m when gcd(m,p)=1 and a is invertible; translations alone would miss much of the transformation rule.

## CT9-3: the line on the Frobenius twist and an imperfect-field obstruction

For a smooth curve in characteristic 2, relative Frobenius F:X->X' is finite locally free of rank 2. In an etale coordinate its algebra has basis 1,x over O_(X'), so O_(X') injects and Q=F_*O_X/O_(X') is locally free of rank 1. Relative Cartier identifies the target line of CT9-1 with Omega^1_(X'/k). The coordinate-invariant pairing is an isomorphism Q tensor Q -> omega_(X'/k), since locally its matrix is (1). Degrees give 2 deg Q=2g-2, so deg Q=g-1. This construction lives on X'. The structural source needed for these local statements is the relative Cartier theorem for smooth curves; the local calculation above verifies the particular pairing and the characteristic-two distinction.

For the conic over k=F_2(s,t), let k_0=F_2(s). The polynomial T^2+T+s is irreducible over k_0: if s=u^2+u with u in k_0, the pole order at infinity of u^2+u is either zero or an even positive integer, whereas s has pole order one. Let alpha be a root. The quadratic form U^2+UV+sV^2 is the norm of U+alpha V from k_0(alpha) to k_0.

Embed k into K=k_0((t)). The extension L=k_0(alpha)((t))/K is unramified of degree 2. Every nonzero norm has even t-adic valuation: conjugation preserves the valuation, and v(N(z))=v(z)+v(conj z)=2v(z). A projective point of U^2+UV+sV^2+tZ^2=0 with Z nonzero would yield a norm equal to t after dividing by Z^2, which has odd valuation. With Z=0, anisotropy of the binary norm forces U=V=0. Thus the conic has no point even over K, and hence none over k.

Its partial derivatives with respect to U,V,Z are V,U,0. A projective singular point would have U=V=0, which contradicts the equation because t is nonzero. Thus this is a smooth conic. Its Frobenius twist has coefficients s^2,t^2 and has the explicit point (U':V':Z')=(t:0:1). It is a split conic.

If the canonical line of the original conic had a square root M, then deg M=-1. The line M^(-1) has degree one. Riemann--Roch on a smooth proper genus-zero curve gives a nonzero section of every degree-one line (the dual correction term has negative degree). The zero divisor of such a section has degree one, hence is a k-rational point, contradiction. This proves that the missing Frobenius twist cannot be removed over arbitrary imperfect fields. Over a perfect field the base-change projection X'->X is an isomorphism of schemes; it is generally semilinear rather than an isomorphism of k-schemes. This distinction must be retained in exposition.

An exact program can verify smoothness and the displayed point by polynomial substitution. The no-point argument is a valuation proof, not a bounded finite-field search: every finite field is perfect, so a finite-field point search cannot test this imperfect-field obstruction. A legitimate negative control is the split twisted conic, which must acquire the displayed point.

## CT9-4: an imperfect separably closed field

Let k be a separable closure of F_2(t). If a square root of t belonged to k, it would be both purely inseparable and separable over F_2(t), hence would lie in F_2(t). The t-adic valuation rules out a square root there. Thus k is imperfect.

Let X be a nonempty smooth finite-type k-scheme. It has a nonempty open subset U equipped with an etale map to affine n-space. Its image is a nonempty open subset of affine n-space. Since a separably closed field is infinite, this open image has a k-rational point. The fibre over that point is nonempty and etale of finite type over k, hence has a closed point with finite separable residue field. Such a field is k itself. Therefore U, and hence X, has a k-rational point. This proves the claimed counterexample to the universal assertion about imperfect fields. A citation for the local etale chart and the open mapping property should be opened before this is used as known background in the printed text.

## CT9-5: the two ranks and the duality signs

We take the Hodge and conjugate exact sequences for smooth proper curves, and their compatibility with relative Cartier and trace, as classical background to be cited precisely. The root derivation verifies the consequences and signs, rather than purporting to prove the whole relative de Rham formalism from scratch.

Choose the total-complex convention in which the cup pairing on a local Hodge decomposition H=W direct-sum V is

< (w,v),(w_1,v_1) > = S(v,w_1)-S(v_1,w),

where S is Serre duality with V in the first position and W in the second. This gives <z,iota w>=S(qz,w), not its negative. Relative Cartier and trace compatibility gives <alpha a,z>=S(a,beta z). These are the two sign identities needed for the computation.

Define F_H=alpha q' and V_H=iota' beta. Then

<F_H z',z>=S(q'z',beta z)=<z',iota' beta z>=<z',V_H z>.

The composites vanish for separate reasons: F_H V_H=alpha (q'iota') beta=0 uses the Hodge sequence on X', whereas V_H F_H=iota' (beta alpha) q'=0 uses the conjugate sequence on X. Since q' and beta are surjective and alpha and iota' are injective, ker F_H=ker q'=W'=im V_H; ker V_H=ker beta=im alpha=im F_H. Consequently F_H has rank g on every fibre, whatever the coherent Frobenius rank is.

For a in V' and w in W, the two pairing identities give

S(F_V a,w)=S(q alpha a,w)=<alpha a,iota w>=S(a,beta iota w)=S(a,C_W w).

Thus coherent Frobenius and Cartier are transposes under perfect Serre pairings. Their invertibility is equivalent to the two rank-g subbundles W and im alpha being complementary in H: q restricted to im alpha is an isomorphism exactly when F_V is, and beta restricted to W is an isomorphism exactly when C_W is. Fibrewise invertibility suffices for invertibility of a map of same-rank vector bundles. The statement should say isomorphism/transversality on the specified base or locus; a rank calculation only at one point gives only that fibre's conclusion.

For E_s in characteristic 2, the invariant regular differential is dx and Cartier annihilates dx. Indeed x is a separating p-basis of the function field and the coefficient of x dx is zero. For E_o, the invariant regular differential is dx/x=x^(-2) x dx; Cartier takes it to dx'/x', which is nonzero. Thus C_W has ranks zero and one, respectively, and the transpose statement gives the same coherent Frobenius ranks. Both discriminants are nonzero: for y^2+xy=x^3+1 the characteristic-two discriminant is 1, and for y^2+y=x^3 it is also 1. In either case dim H=2 and the abstract exact-sequence calculation gives de Rham Frobenius rank one.

For a finite linear-algebra control take g=1 and H with basis (w,v), J=[[0,-1],[1,0]], iota=(1,0)^t, q=(0,1). In the ordinary model set alpha=(0,1)^t and beta=(1,0). In the nonordinary model set alpha=(1,0)^t and beta=(0,-1). These models satisfy the two exact sequences, transpose identity, zero composites, and constant rank of F_H, but coherent Frobenius ranks differ. A test that mistakenly identifies F_V with F_H must fail on the second model. This is a control for the linear-algebra consequence; the elliptic calculations above identify actual geometric examples.

## Status before source comparison

CT9-1, CT9-2, CT9-3 and CT9-4 have explicit independent derivations above, conditional only on precisely identified classical background in CT9-3/4. The algebraic consequences of CT9-5 and the geometric sample computations are derived above. The exact general family duality theorem underlying CT9-5 must still be matched against opened classical sources. No current-run final check status is assigned until the source comparison and programs have been recorded. No novelty judgment follows merely from these re-proofs.
