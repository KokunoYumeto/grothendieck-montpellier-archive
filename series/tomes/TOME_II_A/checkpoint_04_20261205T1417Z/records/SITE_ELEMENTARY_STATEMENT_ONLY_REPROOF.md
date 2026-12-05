# Elementary site targets: statement-only reconstruction checkpoint

5 December 2026. Worker /root/cohomology_reproof, inheriting the
parent's GPT-6 Astra model. No independent-model or exposed-effort
claim is made.

## Exposure and status

Only statements in BLIND_STATEMENTS_CHAPTER_02.md, SHA-256
3ba0b2cacddf6cc6a2a70882a32ce364938186e4ca2e2cfa7d6ddb0187394520,
and this worker's own two already frozen reconstruction records were
used. No source proof, other worker's derivation, current chapter,
archive proof, or outside reference was read. The precise target
statements BS-1, BS-2, BS-4, BS-6, BS-7, BS-8, BC-7, DD-0 and DD-2
were read in full.

This is a checkpoint reconstruction. Its main unresolved verification
is the exact all-target-ring universal property of Witt vectors used
for BS-7. The indicated standard theorem is named explicitly; an
unproved property of W(k) is not being silently imported from the
different relative-base assertion BS-1. Further checking may be
recorded in a separate appendix after checkpoint capture.

## 1. BS-1: the closed-immersion system

Let X=Spec(R/I) over Spec R. On a test U↪T with nilpotent ideal H,
the image of I in O_T lies in H, because U maps to X. Thus some
I^n maps to zero locally, and T has its canonical map to Spec(R/I^n).
The closed part maps compatibly to X.

A crystal is consequently recovered from its values M_n on the
canonical tests X↪Spec(R/I^n). The crystal maps give
M_{n+1}⊗R/I^n≅M_n. Conversely define the value on T by ordinary
pullback of M_n for any sufficiently large n. The compatibility
isomorphisms remove the choice of n, and give the crystal maps
and open gluing. The argument works on both sites; no lift of U
to X or finiteness of I is needed.

For Noetherian R and finite M_n, use the standard affine adic
existence theorem: a compatible system of finite quotient modules
is the system of reductions of a finite module over Rhat_I.
One elementary route lifts a finite generating set of M_1 through
the surjective transition maps. Nilpotent Nakayama gives the same
generator bound at every level; the kernels of the resulting
finite-free presentations form a surjective system. Passing to
the limit gives a finite presentation over the Noetherian
completion and recovers every quotient. This is the usual
Noetherian complete-module theorem, not an assertion for arbitrary
non-Noetherian rings.

For R=W(k), the two finite modules W(k) and W(k)/p reduce to the
same module k. At W_2(k) their values are W_2(k) and k. Multiplication
by p on the structure crystal is nonzero on W_2(k), but zero on k.
This concerns base W(k), not yet base Z.

## 2. BS-2: formal unramifiedness and constant-base coefficients

On a finite diagonal neighbourhood, its two maps to X agree on
the diagonal. Formal unramifiedness forces them to agree on the
whole nilpotent thickening. Locally, every tensor factor in its
ring then has the same image, so the multiplication quotient and
the diagonal section are inverse. Thus the finite neighbourhood
is exactly X. The same applies to the higher diagonal powers.
The only transport compatible with its diagonal normalization is
the identity; every module has a unique stratification.

This says nothing about recovering all test values from that
module. Independently, for N quasi-coherent on S set
E_T=O_T⊗_{O_S}N. Associativity of ordinary tensor products gives
the crystal maps, without flatness of N. For X=S=Spec Z and
N=Z/p, the value on X is coherent and nonflat.

## 3. BS-4: coefficient invariance under a fixed-base nilpotent immersion

Let X_0↪X be nilpotent. Given a test U↪T for X, put
U_0=U×_X X_0. Its composite immersion into T is nilpotent.
A crystal on X_0 evaluated on (U_0,T) therefore defines a crystal
on X.

For the big sites, a test (U_0,T) over X_0 is already a test over
X by composition U_0→X_0→X. Restriction gives the inverse.
For a general big X-test, the identity on T and U_0→U give a
morphism of tests; the crystal isomorphism shows that its value
is unchanged by replacing U with U_0.

For the small sites, let U be the unique open of X corresponding
to an open U_0 of X_0. Given U_0↪T, form the nilpotent pushout
T'=T∪_{U_0}U. Locally its ring is the fiber product
A×_{A_0}B of the two surjections A→A_0 and B→A_0.
These local pushouts glue because all three spaces have the
same underlying open topology. Both U and T are closed nilpotent
subschemes of T'. Evaluate an X-crystal on U↪T' and pull it back
to T. This defines its inverse restriction to X_0.

To compare the composites, use the maps from the pushouts
induced by the original immersion U↪T. The crystal pullback
identities identify both composites with the original values.
They also identify morphisms. Ordinary pullback preserves finite
local freeness, so the finite locally free restriction is an
equivalence. The base S has stayed fixed throughout. No
cohomological invariance is deduced.

## 4. BS-6: the stated stalks really are topos points

Fix a test (U,T) and t∈T. Restrict a site sheaf E to the open
subtests of T; this is its Zariski sheaf E_T. Define

p^*(E)=colim_{t∈V⊂T} E_T(V).

Limits of sheaves are computed objectwise, and filtered colimits
of sets commute with finite limits. Thus p^* preserves finite
limits.

It also preserves arbitrary colimits. Sheafification on this
site is computed using the specified open coverings; after
restriction to the open subtests of a fixed T it is precisely
ordinary Zariski sheafification. Stalks ignore this sheafification
and commute with colimits of presheaves. Thus taking a sheaf
colimit and then this stalk gives the colimit of the stalks.

An accessible functor between these topoi preserving colimits
has a right adjoint. Together with finite-limit preservation this
makes p^* the inverse-image functor of a geometric morphism
Sets→the infinitesimal topos, namely a point. Equivalently one
may use the filtered neighbourhood pro-object and the standard
point construction from a flat continuous functor.

If a morphism induces bijections at all such stalks, its
restriction to every T is an isomorphism of Zariski sheaves.
It is then bijective on sections at every site object, hence
is an isomorphism of site sheaves. The family is conservative.
No classification of all points is claimed.

## 5. BS-7: the absolute perfect-field point

The crucial extra fact needed to pass from base W(k) to base Z
is the following standard perfect-Witt lifting property:

(W) If k is perfect of characteristic p, B has a nilpotent ideal
H, B/H is supplied with a k-algebra structure, and p∈H, then
the structural map k→B/H has a unique lift W(k)→B as a ring map
whose reduction is the specified one.

For the small point site B/H=k. Property (W) implies that each
absolute test has a canonical W(k)-algebra structure. Since p is
nilpotent in B, this factors through W_n(k) for some n. Uniqueness
makes these structures compatible with every map of absolute
tests. The canonical Witt tests are therefore sufficient to
determine a crystal, by precisely the pullback argument of BS-1.
Finite values on those tests give compatible finite W_n(k)-modules,
and the Noetherian complete-module theorem gives finite W(k)-modules.
Evaluation is reduction modulo p.

Why (W) is plausible, and exactly what still needs source checking:
first B/pB has characteristic p and its kernel over B/H is nilpotent.
A map from the perfect ring k lifts uniquely through such a kernel:
lift a^(1/p^m) and raise it to p^m, for m killing the kernel.
The usual universal property of perfect Witt vectors then uniquely
lifts that map from k to a map W(k)→B, since B is p-adically complete
(p is nilpotent).

There is also a direct Teichmüller construction. If b and c agree
modulo H and p∈H, then b^p−c^p lies in pH+H^p; iteration sends
differences into arbitrarily high powers of H. Thus, for large m,
the p^m-th power of a lift of a^(1/p^m) is independent of every
choice. These multiplicative representatives satisfy the Witt
addition identities, giving the desired map. The verification of
all Witt identities is the named standard Witt-vector theorem,
not a new proof in this checkpoint.

No counterexample was found at this scope. For k=F_p the statement
reduces directly to the unique map Z_p→a p-nilpotent ring.
For general perfect k, the proposed equivalence is conditional
here only on verification of the exact all-ring formulation (W).
It has not been justified merely by relabeling BS-1.

## 6. BS-8: comparison of lifts and existence of a formal Frobenius lift

For f,g:T→X agreeing on U, the pair (f,g) pulls the diagonal
ideal into the nilpotent ideal of U in T. It therefore factors
through a finite diagonal neighbourhood. Pulling back its
stratification transport gives g^*E_X→f^*E_X.
Compatibility in the order index removes the bound choice.
The diagonal identity and triple-diagonal cocycle give identity
and transitivity, and construction gives functoriality in T.

For the formal specialization, A^(σ) is formally smooth over R.
Start with relative Frobenius modulo I. Formal smoothness lifts
its algebra map successively to A/I^n, because the successive
kernels are nilpotent. Affineness permits this algebraic lifting
without a global gluing obstruction. Choose the successive lifts
compatibly and take the inverse limit; completeness of A gives
a continuous R-map A^(σ)→A, hence the formal lift.

Two such lifts agree modulo I. Modulo I^(n+1), the pair therefore
factors through a finite diagonal neighbourhood of the target
reduction. Its ordinary stratification supplies a canonical
comparison. These comparisons commute with n and satisfy the
same cocycle. The lift exists but no preferred lift is selected.

## 7. BC-7: the two completed nerves

For A/R finite étale faithfully flat, the ordinary augmented
Amitsur complex is exact: after faithfully flat tensoring with A
it contracts by the extra factor, and exactness descends.
Thus the uncompleted conerve totalizes to R.

The diagonal of a finite étale morphism is open and closed.
Its ideal in every tensor power is idempotent. Completing along
that ideal is therefore the quotient by the ideal, namely A.
All cosimplicial maps are identities, so the normalized completed
complex is A in degree zero. Its totalization is A, generally
different from R.

For A=C[t,t^(-1)], put u=(t_1−t_0)/t_0. The completed double
product contains log(1+u). The formal identity

log(t_2/t_0)=log(t_2/t_1)+log(t_1/t_0)

in the commutative rational completed triple product says exactly
that its alternating coboundary is zero. Under the factorial-free
degree-one map, only its linear u term survives; it maps to dt/t.

A derivative of a Laurent polynomial has zero coefficient at
t^(-1)dt, and every other Laurent monomial differential has an
antiderivative. Hence H^1_dR is C·dt/t, and the displayed
stratified class is nonzero. The smooth rational sheaf-complex
comparison in this worker's frozen CI record gives its
one-dimensional stratified hypercohomology. Identification with
ordinary infinitesimal-site cohomology uses the separately named
classical CI-5 theorem.

## 8. DD-2: right-module resolution, signs, and the node

Since D is flat as a left S-module, multiplication on the left
by the non-zero-divisor f is injective. For right modules use
P=D/fD and the resolution

K^(-1)=D → K^0=D,   d_K=−L_f.

The minus sign is an explicit harmless resolution choice.
A right-linear map D→N is determined by the image of 1.
The Hom differential from degree zero to one is
−φd_K, hence becomes n↦nf. This proves

RHom_D(P,N) ≃ [N →^(·f) N]

in degrees zero and one.

The displayed DG endomorphism formulas require an explicit
coordinate convention. Represent a degree −1 coordinate a by
the map −L_a:K^0→K^(-1). Represent degree zero (α,β) by
L_α on K^0 and L_β on K^(-1). Represent degree one c by
L_c:K^(-1)→K^0. The Hom differential
d(h)=d_Kh−(−1)^|h|hd_K then gives exactly

a ↦ (fa,af),    (α,β) ↦ αf−fβ.

Its product is actual composition of these represented maps.
Thus the two sign formulas are compatible; using naive positive
left-multiplication coordinates in every degree would change
one sign and must not be silently mixed with this convention.

The degree-one cokernel is the additive quotient
D/(fD+Df). This is not being asserted to be a quotient ring by
a two-sided ideal.

For the node, check that the proposed right actions satisfy
the Weyl relations. For example

(n∂_x)x−(nx)∂_x
=−x∂_x n+∂_x(xn)=n,

and the y relation is
∂_v(nv)−v∂_v n=n. Cross actions commute.
Thus N=C[x,v] is indeed the indicated right D-module.

Right multiplication by xy is x∂_v. Its kernel is C[x],
since x is a non-zero-divisor and characteristic is zero.
The derivative ∂_v is surjective on the polynomial ring,
so its image after multiplying by x is xN. Its cokernel
is N/xN=C[v]. The resolution has length one, giving
Ext^j=0 for j>1. This proves the claimed three Ext statements.

## Checkpoint boundary

All eight requested target groups have an explicit mechanism
recorded. BS-7 is retained with the named perfect-Witt lifting
property as its precise verification gate. Standard Noetherian
formal-module existence and topos point criteria have been
identified rather than claimed as newly proved.

The record is to remain unchanged during checkpoint ZIP capture.
No proof details have been sent to the parent while its own
elementary reconstruction remains unfrozen.

