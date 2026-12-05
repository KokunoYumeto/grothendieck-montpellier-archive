# Ordinary product trace: tensor adjoints

## Exposure and order of work

Date label: 2026-12-05. Agent: GPT-6 Astra Pro, `/root/inventory`, inherited reasoning setting. The parent supplied the assertion and requested a derivation before reading `b_correspondences.tex` lines 181–209. The retained reading record from my earlier Chapter 1 assignment records lines 539–652 and classical reference verification; it does not record a direct reading of lines 181–209. Because earlier conversation history has been compacted, this is **not a certification that no incidental prior exposure occurred**. This document is being saved before any opening of that range in the present continuation. No source proof has been opened for this calculation during this continuation. The comparison will be a separate document, with this file's saved hash recorded first.

## Statement and adjoint convention

Let the coefficient ring be concentrated in degree zero. Let A, B, C, D be finite projective graded modules equipped with unital graded-commutative algebra structures and perfect traces of respective degrees −D_A, −D_B, −D_C, −D_D. Let f*: B → A and g*: D → C be degree-zero unital algebra maps. For avoidance of an otherwise real convention ambiguity, define their adjoints by

κ_B(b f!a) = κ_A(f*b · a),     κ_D(d g!c) = κ_C(g*d · c).

Thus the testing class is on the left on both sides. With right testing classes an apparently different sign formula results; one must not change this convention silently. The degree shifts are δ_f = D_B − D_A and δ_g = D_D − D_C. Tensor algebras have the Koszul multiplication

(b ⊗ d)(b' ⊗ d') = (−1)^{|d||b'|} bb' ⊗ dd',

and the traces in this statement are the **ordinary product traces**

κ_{A⊗C}(a⊗c) = κ_A(a) κ_C(c),

and likewise for B⊗D. No additional graded tensor-of-functionals sign is built into these trace definitions. The tensor map f*⊗g* has adjoint, for homogeneous a,c,

(f×g)!(a⊗c) = (−1)^{δ_f(D_C−|c|)} f!a ⊗ g!c.

The formula extends by linearity to inhomogeneous inputs.

## Derivation from the statement

First, perfectness and the degree of the traces force f! to have degree δ_f: an output component of degree t can pair nontrivially with B^{D_B−t}, whereas the defining input pairing can be nonzero only against B^{D_A−|a|}. Therefore t = |a|+D_B−D_A. The same argument gives |g!c|=|c|+δ_g. This component argument also proves vanishing of every other homogeneous component, by perfectness, including when a particular input is annihilated by f!.

The ordinary tensor trace is perfect. Indeed its pairing on pure tensors is the product of the two perfect pairings, modified by the invertible Koszul signs coming from moving the second tensor factor past the first. Finite projectivity identifies the relevant tensor duals, so this pairing identifies the tensor module with its dual and determines an adjoint uniquely. It is consequently enough to test the asserted formula against every homogeneous b⊗d placed on the left.

The pairing of the pulled-back test element with a⊗c is

κ_{A⊗C}((f*b⊗g*d)(a⊗c))
 = (−1)^{|d||a|} κ_A(f*b · a) κ_C(g*d · c).

Set ε = δ_f(D_C−|c|). Pairing the proposed answer on the left gives

κ_{B⊗D}((b⊗d)((−1)^ε f!a⊗g!c))
 = (−1)^{ε+|d|(|a|+δ_f)} κ_B(b f!a) κ_D(d g!c)
 = (−1)^{ε+|d|(|a|+δ_f)} κ_A(f*b · a) κ_C(g*d · c).

The **support-of-trace constraint** is essential here. If |d|+|c|≠D_C, the common second trace factor is zero, so both sides vanish; there is no need to assert equality of the two signs off that support. If |d|+|c|=D_C, then ε=δ_f|d|, and

ε+|d|(|a|+δ_f) ≡ |d||a| (mod 2).

The two pairings therefore agree in all cases. Perfectness yields the asserted adjoint. The analogous support restriction |b|+|a|=D_A is consistent with the first trace factor; it is not the restriction that cancels the displayed sign. No cancellation of potentially zero trace values, or division in the coefficient ring, is used.

## Familiar even-degree case

When the trace degrees and the relative trace degree δ_f are even, as for the usual cohomological trace degrees 2 dim(X) of smooth projective varieties, the exponent is even and the formula reduces to the customary unsigned exterior product formula for adjoints. As a completely explicit algebraic instance, take A=Q[h]/(h²), |h|=2, κ_A(h)=1, B=Q, f*:Q→A the unit, and g*=id_C for any such C. Then f!h=1, f!1=0, δ_f=−2, and the formula gives (f×id)!(h⊗c)=1⊗c and (f×id)!(1⊗c)=0. These equalities follow directly from the trace pairings and require no appeal to a geometric convention beyond the algebras just specified.

## Odd-degree example and negative control

Work over Q. Set A=Q with D_A=0, B=Λ(x) with |x|=1 and κ_B(x)=1, and f*:B→Q the augmentation. Set C=D=Λ(y), |y|=1, κ_C(y)=κ_D(y)=1, and g*=id. These are the standard exterior Frobenius algebras occurring in the cohomology of a point and a circle, but the following verification is purely algebraic. Here f!1=x, g!=id, δ_f=1 and D_C=1. The asserted formula gives

(f×id)!(1⊗1)=−x⊗1,     (f×id)!(1⊗y)=x⊗y.

For the first equality, test against 1⊗y. The source pairing is κ_C(y)=1. In the target,

(1⊗y)(−x⊗1)=x⊗y,

whose ordinary product trace is 1. This verifies the nontrivial sign. The second equality is checked against 1⊗1 and gives trace 1 on each side; all other homogeneous tests vanish by the trace supports.

The **negative control** is the unsigned answer x⊗1 for the first input. Pairing it against 1⊗y gives −κ_B(x)κ_D(y)=−1, whereas the source pairing is +1. Thus omitting the displayed sign fails in characteristic different from 2. A constant replacement sign (−1)^{δ_f D_C} would also fail on the second input 1⊗y, whose correct sign is positive. The degree |c| is indispensable.

## Convention boundary

If one instead defines adjoints using right test classes, κ_A(a f*b)=κ_B(f!a b), then the corresponding direct calculation produces a sign involving δ_g(D_A−|a|). That is not a contradiction: the adjoints themselves are convention-dependent in odd trace degrees. Likewise a graded tensor product of the trace maps can introduce a further sign. The present assertion is established precisely for the left-test adjoints and the ordinary product traces explicitly fixed above.
