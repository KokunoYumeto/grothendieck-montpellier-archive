# Additional Chapter 1 derivations before the detailed source comparison

Date: 5 December 2026. Writer: root, GPT-6 Astra Pro, inherited settings.
These are not claimed to be independent of other agents. The placement
worker supplied the result statements and short proof suggestions before
this record was written. Root has not yet read the detailed source proof
of the product and gauge claims identified as SA05-1024 and SA05-1021.
The abelian facts use the already opened classical exterior-cohomology,
Tate-module and Poincare results. This file records mathematical derivation,
not a priority claim or an additional blind reproof.

## The product accepts cones with degenerate source pairing

Work first in the ungraded commutative category over a commutative ring R.
An object is a commutative unital R-algebra E with an R-linear functional
kappa_E. An arrow E to A is an algebra map f*: A to E and an R-linear map
f!: E to A satisfying the left projection formula and trace compatibility.
These imply kappa_A(a f!e)=kappa_E(f*a e). Neither perfectness nor
nondegeneracy is imposed on arbitrary E. Composition preserves both
conditions directly.

Let A and B be finite projective with perfect trace pairings. Their tensor
product has a perfect ordinary product trace. Its projections to A and B
are, respectively, insertion of a unit on pullback and contraction by the
other trace on pushforward. These satisfy the projection and trace axioms.
Given arrows E to A and E to B, define h*(a tensor b)=f*a g*b. Commutativity
of E is exactly what makes this a unital algebra map. Perfectness of
A tensor B represents, for each e, the functional z -> kappa_E(h*z e)
by a unique element h!e. The construction is linear; testing against a
general z proves the projection formula. Testing against the unit proves
trace compatibility. Thus h is an arrow of the larger category.

Its composite with the projection to A has the same pullback as f.
It is the same pushforward because for every a its pairing is
kappa_E(f*a e); perfectness of A gives uniqueness. The B argument is
identical. A factorization must have this pullback by the ordinary tensor
algebra universal property and must have this pushforward by perfectness
of A tensor B. Hence the product universal property holds for every
commutative gauged source E, including sources with zero trace. No
perfectness or finite generation of E enters the proof. In the graded
case one uses graded-commutative E and the Koszul symmetry; even trace
degrees remove the additional odd-trace contraction signs. The printed
ungraded proposition suffices for the source claim without conflation of
the two conventions.

## Algebra isomorphisms and gauge elements

In the same category, suppose f*: B to A is an algebra isomorphism. Put
c=f!1. The projection formula with a=f*b gives f!a=b c, hence
f!a=(f*)^{-1}(a)c. A pair is invertible only if its pushforward is an
invertible linear map, which here is equivalent to multiplication by c
being invertible. Multiplication by c is invertible precisely when c is
a unit: the inverse image of 1 provides its multiplicative inverse.
If c is a unit, let g*=(f*)^{-1} and define g!b=f*(b c^{-1}). The two pairs
compose to identities. To check the inverse is an allowed arrow, for b
in B use trace compatibility of f on f*(b c^{-1}):
kappa_A(f*(b c^{-1}))=kappa_B(b). The projection formula follows from
multiplicativity. Thus the stated criterion is sufficient even with
degenerate pairings. The pair is good in the sense f!f*=id, equivalently
f*f!=id, precisely when c=1. In a perfect-pairing subcategory, an algebra
isomorphism has an invertible adjoint automatically; degeneracy is where
the unit criterion carries additional information.

## Additivity, graphs, and the two Tate twists

For homomorphisms f,g:A to B, the induced maps on Tate modules satisfy
T_l(f+g)=T_l f+T_l g at each torsion level. Duality gives the same additive
identity on H^1. The full graph assignment cannot be additive, already
after cohomological realization: every transposed graph acts on H^0 by
1 -> 1, whereas the sum of two graph actions sends 1 -> 2. Thus the
failure is present over Q_l and does not depend on subtle Chow classes.

The category of abelian varieties with origin-preserving homomorphisms
has biproduct A times B. The two projections give its product, the two
axis inclusions its coproduct, and i_A p_A+i_B p_B=id. A homomorphism out
of the product has h(a,b)=h(a,0)+h(0,b). Therefore V_l and H^1 take this
biproduct to a direct sum (covariantly and contravariantly respectively).
The exterior algebra functor recovers all cohomology from H^1 but is not
an additive functor on the resulting morphism groups.

The perfect Weil pairing has values Z_l(1):
T_l A tensor T_l A^vee -> Z_l(1). Since H^1(A,Z_l) is the linear dual of
T_l A, its dual pairing on H^1(A) tensor H^1(A^vee) takes values Z_l(-1).
Choose dual Weil bases with values a generator of Z_l(1); the dual
cohomology bases pair to its inverse generator. This checks the sign of
the Tate exponent without confusing duality with the alternating
polarization convention. Over a nonclosed field the constructions are
Galois-equivariant. A basis of the Tate line is not silently selected.
