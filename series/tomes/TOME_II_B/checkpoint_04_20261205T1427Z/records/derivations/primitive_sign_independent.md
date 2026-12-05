# Primitive intersection sign: statement-only re-proof

Date: 5 December 2026. Worker: GPT-6 Astra Pro, `/root/proof_structure`, inherited effort setting (numeric setting not exposed). Run: TOME_II_B.

## Exposure and order

The parent supplied only the assertion below and the instruction to test it. This derivation was written before opening any supplied proof, recent-source report, or other worker's discussion of this assertion. No such proof was consulted. The argument uses the definitions of products, divisor intersections and primitive classes on an abelian surface. It is a same-model statement-only check, not a formal proof certificate and not a novelty claim.

## Assertion tested

For a polarized abelian variety A of dimension g, and 2r <= g, the ordinary cycle intersection form

    Q(a,b) = deg(L^(g-2r) a b)

is positive definite on primitive algebraic codimension-r classes, defined by L^(g-2r+1)a=0.

**Verdict: false as written.** The sign for the usual primitive Hodge/Lefschetz positivity convention is (-1)^r multiplying the displayed form. This note proves an explicit counterexample and the corrected positivity on its explicitly described primitive divisor subspace. It does not assert or prove a general standard conjecture in positive characteristic.

## Geometry and intersection computation

Let k be an algebraically closed field, let E/k be an elliptic curve with origin 0, and let A=E x E. Put

    F1 = E x {0},   F2 = {0} x E,   Delta = diagonal(E),
    H = F1 + F2.

The line bundle O_A(H) is the external tensor product of the degree-one ample line bundle O_E(0) on the two factors, so H is an ample polarization. It is not necessary to assume H is very ample.

The normal bundles of F1 and F2 are trivial: each is a fibre of a smooth projection to E, and its normal line is the fixed tangent line to the other factor at 0. Consequently their self-intersections vanish. Their intersection is the reduced transverse point (0,0), of length one. Thus

    F1^2 = F2^2 = 0,   F1 F2 = [0,0].

The normal bundle of Delta is the tangent line bundle of E, which is trivial. The diagonal meets each fibre transversely at (0,0). Hence

    Delta^2=0,   Delta F1=Delta F2=[0,0].

These are equalities of intersection classes, and in particular of intersection degrees, in every characteristic. They follow equally from the self-intersection formula and the tangent spaces of the three smooth curves. No conjectural algebraic-cycle comparison is used.

Take the codimension-one class D=F1-F2. Since

    H D = (F1+F2)(F1-F2) = F1^2-F2^2=0,

D is primitive already in CH^2(A), and therefore also in numerical or cohomological realization. Moreover

    Q(D,D)=deg(D^2)=-2.

D is nonzero modulo numerical equivalence because D F1 has degree -1 (and D F2 has degree 1). Thus the asserted positive definiteness fails for g=2 and r=1, with no ambiguity caused by a homologically trivial representative. The literal condition 2r<=g holds with equality.

## A two-dimensional primitive control space

Put P=Delta-F1-F2. The same intersection table gives

    H P=0,   D P=0,   P^2=-2.

D and P are linearly independent modulo numerical equivalence, because their intersection matrix is diag(-2,-2), which has nonzero determinant 4. Every rational class xD+yP is therefore nonzero when (x,y) is nonzero, and

    Q(xD+yP,xD+yP)=-2(x^2+y^2).

The corrected form (-1)^1 Q=-Q is positive definite on this entire two-dimensional primitive subspace. We do not need, and do not claim, that it is the full Neron-Severi primitive space for every E; extra endomorphisms can supply more divisors. The one-dimensional subspace spanned by D already refutes the universal assertion.

## Why the sign is (-1)^r

A codimension-r algebraic class has cohomological degree 2r and complex Hodge type (r,r). The usual primitive bilinear form includes the cohomological sign (-1)^(k(k-1)/2) in degree k=2r. Its parity is r(2r-1), which is congruent to r modulo 2. The Hodge-type factor i^(p-q) is 1 when p=q=r. Thus the relevant algebraic-cycle sign is (-1)^r. Identifying this convention is not a proof of positivity for all varieties or all fields.

There is a second scope issue in a universal formulation: positive definiteness must be on the chosen finite-dimensional space of algebraic classes modulo a realization relation or numerical equivalence, rather than automatically on the entire Chow group, which can contain nonzero classes annihilated by all intersections. The present counterexample survives even after numerical quotient, so it refutes the literal sign independently of that issue.

## Decisive step and falsifiable test

The decisive calculation is the intersection table for F1, F2 and Delta. A program written independently from these geometric pairings, using exact rational arithmetic, must produce H^2=2, H.D=H.P=0 and the primitive matrix diag(-2,-2). A separate coordinate expansion in the Chow-ring presentation Q[x,y]/(x^2,y^2), restricted to the fibre subspace, must produce D^2=-2xy. The raw positive-definiteness assertion must fail on D (negative control). Corrected positivity must fail if applied to the ample class H, because H is not primitive and -H^2=-2; this guards against dropping the primitive hypothesis.

The exact computations and output are supplied separately. They test this explicit example and its signs, not the general standard conjectures.
