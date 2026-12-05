# Chapter 2 Albanese-parameter families: statement-first derivation record

Date: 2026-12-05. Worker: /root/proof_structure. This file is opened before reading any proof from the supplied albanese_parameters paper for the present task. It will retain the derivations and exact unresolved input gates before any inherited-source comparison.

## Exposure record at the start

The statements and definition contexts in records/STATEMENTS_ONLY_CH02.tsv were read. Its SHA256 is 36ac97191bb446203978e9730c7c1e6fb82a614d689fe888e8e05cbb53b410cb. From records/CH02_SOURCE_MAP.tsv, SHA256 6b8df25559b45ffe4137f5bf05c2df319fe229b05894a87c99700d263cd1afcd, only map_id, record_role, source_id, title_or_summary and related_source_ids have so far been displayed. Inherited proof-route fields and original_metadata_json have deliberately not been opened at this stage.

This worker's earlier exposure is not reset. Cylinder and sixfold derivations were saved before their respective source comparisons. The later sixfold comparison read b_cycle_equivalence.tex lines735–918 and the complete library proof objects at LIBRARY_UNITS.jsonl lines2034–2039, including the general morphic-family and adequate-relation claims. Accordingly a new derivation using the Walker/product-relation identities is not blind with respect to those known inherited arguments. The proof of the new nonproper-parameter, rational-target, surface-generation, sheaf, defect, support and even-degree statements in the albanese_parameters paper has not been opened by this worker.

The separate worker /root/bivariant_reproof is deriving the basic projective-parameter correspondence ideal/endpoints, parameter multiplier and tau-invariance, and curve/Jacobian/abelian generation from its statement packet. No proof hints have been exchanged for that work. The present derivations may state those claims as dependency inputs without representing them as already freshly proved here.

## Statements assigned for the present investigation

The exact statement packet supplies thm-albanese-parameters, lem-albanese-open-movement, prop-albanese-divisibility, thm-albanese-bundle, thm-albanese-rational, prop-albanese-surface-generators, thm-albanese-sheaf, prop-albanese-rectangles, thm-albanese-defect, prop-albanese-families-walker, prop-albanese-support and prop-albanese-even-degree. The torsion/cylinder theorem is already covered by the saved cylinder derivation and is not being re-labelled as a new independent result.

The task permits opening classical primary literature for necessary inputs. Any such readings will be identified below. This file is a derivation record, not a chapter draft or an automatic admission of all the supplied statements.

## Derivations

The following arguments were developed before opening any supplied proof from
`albanese_parameters`. They were saved on 2026-12-05, after the 13:55:10 UTC
clock reading. A missing primary locator is distinguished from a missing
mathematical argument. A claim marked conditional is not admitted by this
record. No source comparison is silently incorporated below.

## 1. Integral projective-bundle decomposition

Dependency: the basic correspondence-ideal assertions for `N` and the
correspondence functoriality of algebraic equivalence. The separate basic
worker has saved its proof, but I have not opened it at this saving stage.

Let `p:P(V)→X`, with `rank(V)=r`, and put `ξ=c_1(O(1))`. The integral Chow
projective-bundle formula gives

\[
 CH^i(P(V))=\bigoplus_{j=0}^{r-1}\xi^j p^*CH^{i-j}(X).
\]

Its inverse is made from integral correspondence operations. If
`α=Σ ξ^j p^*β_j`, then `β_{r−1}=p_*α`. Subtract that term; the next
coefficient is `p_*(ξ·remainder)`, and repeat. This uses only
`p_*ξ^{r−1}=1` and `p_*ξ^j=0` for `j<r−1`. Thus no rational splitting or
division by a degree is used. Each operation preserves `CH_alg` and `N`.
The quotient therefore satisfies, integrally,

\[
 P^i(P(V))\simeq\bigoplus_{j=0}^{r-1}P^{i-j}(X).
\]

This also gives the analogous formula for `CH/N`. The statement is valid
with the convention that out-of-range groups vanish. The primary Chow
input was opened in the Stacks Project, Lemma 42.36.2, Tag 02TX,
<https://stacks.math.columbia.edu/tag/02TX>; the statement and proof were
read. The present quotient argument is additional to that classical input.

For a sixfold `X_6` with the saved codimension-four elliptic family `Z_0`,
put `X_d=X_6×P^{d−6}` and multiply the family by `h^{i−4}`. This is possible
exactly when `i≥4` and `d≥i+2`. The corresponding direct-summand projection
is an integral correspondence, so nonzero `u_{Z_0}⊗Q` remains nonzero. Its
integral cohomology class remains zero. This argument alone does not assert
the rationality of `X_d`.

## 2. A rational eightfold and the rational range

Use the already independently proved sixfold in the form `C=Y×E`, where
`Y` is a smooth fivefold hypersurface in a smooth six-dimensional quadric
`Q^6`, and `E` is a smooth plane cubic. The earlier saved derivation and
comparison establish the required elliptic family on `C`; this is not a
fresh blind reproof of that input.

The ambient `B=Q^6×P^2` is a rational smooth projective eightfold. Its
smooth centre `C=Y×E` has codimension two. Let

\[
 R=\operatorname{Bl}_{C}B,\quad j:F\hookrightarrow R,
 \quad q:F=P(N_{C/B})\longrightarrow C,
 \quad \xi=c_1(O_F(1)).
\]

The map `j_*q^*:P^4(C)→P^5(R)` is split injective, with left inverse
`−q_*j^*`. Indeed,

\[
 -q_*j^*j_*q^*z
 =q_*(\xi q^*z)=z,
\]

because `N_{F/R}=O_F(−1)` and `q_*ξ=1`. All operations descend through
`N`; this is an integral calculation. Applying the same operations to the
family produces a codimension-five family on `R` with zero integral class
and nonzero rational point homomorphism. The blowup is birational to `B`,
so `R` is rational. No inference from rationality to the vanishing of this
middle-codimension group is made.

For `i≥5` and `d≥i+3`, use `R×P^{d−8}` and `h^{i−5}`. The same split
projection proves survival. Since `P^*(P^d)=0`, these examples also show
that the relevant middle `P^i` is not a birational invariant. This does not
conflict with the two special defect degrees discussed below.

The classical ingredients are the Cartier self-intersection formula and
the rank-two projective-bundle push formula. A full integral blowup
decomposition is not needed for this particular split injection.

## 3. Evaluation on nonproper parameters and movement

For a nonproper parameter `T`, the evaluation of a zero-cycle is the sum
of its refined fibres in `CH^i(X)`. One must not write an unrestricted
proper pushforward along `T×X→X`, which is not proper. This distinction
is part of the proof, not a harmless notation convention.

Evaluation factors through `H_0^S(T,Z)`. A generator of a Suslin relation
comes from a finite correspondence over the affine line. Normalize its
curve, compactify it over `P^1`, pull back the cycle on `T×X`, and take
closure in the compact curve times the proper variety `X`. The rational
function `t/(t−1)` has zero and pole exactly at the two finite fibres and
is a unit with value one at infinity. Its divisor on the extended cycle
therefore gives equality of the two evaluations, with no boundary term.
The refined pullback formulation handles fibres that are not proper
intersections.

Let `U⊂T` be a dense affine open, where `T` is smooth, connected,
separated and of finite type over an algebraically closed field. The
ordinary abelian Albanese is unchanged by deleting a proper closed set:
a rational map from a smooth variety to an abelian variety extends, and
the universal properties identify `A_U` with `A_T`. This uses the Weil
extension theorem, whose exact primary locator remains to be recorded.

To move a point outside `U`, choose an affine neighbourhood of that
point and a smooth curve through it which meets `U`. On the smooth
completion of the curve, the generalized-Jacobian description, or the
Riemann–Roch moving argument with reduced boundary modulus, represents
its class by a zero-cycle supported in the intersection with `U`, with
the same degree and the same Suslin class. Perform this separately at
each point in the finite support. There is no assumption that all points
of a nonquasiprojective `T` lie in one affine open. It follows that
`H_U→H_T` is surjective. Together with `A_U≃A_T`, the same diagram proves
`K_U→K_T` surjective. The factorization of evaluation through Suslin
homology proves the asserted preservation of all cycle evaluations.

Classical inputs still requiring exact opened locators: Bertini curves
through a prescribed finite set, and the generalized-Jacobian/Suslin
description for smooth affine curves. These are not assertions about
resolution of arbitrary varieties.

## 4. Divisibility, including characteristic-primary torsion: an independent route

### 4.1 Divisibility of `H_T`

By the preceding movement it suffices to treat a smooth affine `T`.
Any finite support of a degree-zero cycle lies on a smooth affine curve
in `T` (in dimension one take `T` itself). The degree-zero Suslin group of
a smooth curve is the group of points of its generalized Jacobian with
reduced modulus. This is a semiabelian variety. Multiplication by every
positive integer is surjective on its points over an algebraically
closed field, including integers divisible by the characteristic.
Consequently `H_T` is generated by images of divisible groups and is
divisible.

### 4.2 The precise geometric lemma needed for all torsion

For a smooth connected affine `T`, ordinary Albanese `a:T→A`, and any
positive integer `n`, one can choose a smooth affine curve `C→T` such
that:

1. the induced map from its generalized Jacobian to `A` is surjective;
2. the pullback to `C` of the finite étale isogeny
   `λ_n:A/A[n]^0→A` is connected.

Here `A[n]^0` is the connected component of the finite group scheme,
and the kernel of `λ_n` on geometric points is `A[n](k)`. The following
is a proposed direct proof of this geometric lemma, with a precise
primary Bertini locator still to be checked.

First the pullback of `λ_n` to `T` is connected. Otherwise its monodromy
lies in a proper subgroup of the finite étale kernel, and `a` lifts to
a nontrivial intermediate finite étale isogeny `B→A`. After choosing a
base point, Albanese universality supplies a homomorphism `A→B` whose
composite to `A` is the identity. A nontrivial isogeny between abelian
varieties of the same dimension cannot have a section: degrees of the
two isogenies would multiply to one. This is a contradiction.

Take a normal projective compactification of the graph of `a`, so that
the map to `A` extends. Normalize it in the connected finite étale cover
over `T`. Sufficiently general successive ample hyperplanes give a
complete-intersection curve whose open part `C⊂T` is smooth and whose
inverse image in this normalization remains irreducible. This is the
simultaneous Bertini irreducibility assertion for one specified finite
cover; it involves neither infinitely many covers nor an uncountable
intersection. A general complete-intersection curve avoids the
codimension-at-least-two singular locus of the normal compactification.

The image of this curve generates `A`. Otherwise a nonzero quotient
`A→A/B` is constant on the curve. The pullback of an ample divisor from
that quotient has degree zero on the complete-intersection curve.
But a nonconstant map from the compactification to that quotient pulls
back a suitable ample divisor to a nonzero effective divisor; its
intersection with sufficiently ample powers is strictly positive.
Albanese universality excludes a nonzero quotient on which the entire
image of `T` is constant. This proves the claimed generation.

The argument intentionally does not choose finitely many `k`-points
which are claimed to generate `A`: over an algebraic closure of a finite
field all such points are torsion, and that shortcut would be false.

### 4.3 Group-scheme and torsion argument, conditional only on that geometric lemma

Write `J` for the generalized Jacobian of `C` and `f:J→A` for the
surjection. Let `K=ker f`. Its connected component has a divisible
group of `k`-points; the finite component group `D=π_0(K)` is étale.
If `D/nD` were nonzero, quotienting `J` by the preimage of `nD` would
give a nontrivial finite étale isogeny `h:B→A`, with kernel killed by
`n`, to which `C→A` lifts.

Every such `h` is dominated by `λ_n`. Since `[n]_B` kills `ker h`, it
factors as `B→A→B`; write the second map as `v`. Then `h v=[n]_A`.
The connected group scheme `A[n]^0` maps under `v` into the étale
`ker h`, hence to zero. Therefore `v` factors through `A/A[n]^0`,
and `λ_n` factors through `h`. A lift of `C` to `B` would disconnect
the pullback of `λ_n`, a contradiction. Thus `D=nD`, and `K(k)` is
`n`-divisible.

For `a∈A(k)[n]`, choose `x∈J(k)` with `f(x)=a`. Then `nx∈K(k)`;
choose `y∈K(k)` with `ny=nx`. The element `x−y` is an `n`-torsion
lift of `a`. Its image in `H_T` proves

\[
 H_T[n]\twoheadrightarrow A_T(k)[n]
\]

for every `n`, including characteristic powers. Finally, for `z∈K_T`,
choose `w∈H_T` with `nw=z`. Its Albanese lies in `A_T[n]`; subtract a
torsion lift with that Albanese. The resulting element is in `K_T` and
is an `n`th root of `z`. This proves divisibility of `K_T`.

### 4.4 Verification boundary

This is an attempted complete geometric proof with a specific Bertini
lemma to be verified, not a citation to an unqualified all-characteristic
Rojtman theorem. Geisser, arXiv:1402.1831v2, Theorem 1.1, printed p.2,
states the torsion comparison away from characteristic, removing that
restriction under resolution in the relevant dimensions. Its abstract
must not be used to erase this qualification. Spieß–Szamuely,
arXiv:math/0009017, Theorem 1.1, likewise concerns prime-to-characteristic
torsion and smooth compactification. Neither result alone proves the
all-`n` sentence in the packet. This exact gap remains open in the
present record until the curve-selection lemma is fully checked.

## 5. Integral equality of all parameter classes

The following proof is conditional on the divisibility of `K_T` proved
in Section 4 with its stated geometric gate.

It suffices first to show that a family on an affine parameter contributes
no additional relations. Compactify the affine `T`, and take a smooth
projective alteration `π:P→\bar T` of degree `d`. Shrink to a dense
affine `U⊂T` such that `V=π^{-1}U→U` is finite flat of degree `d`.
The movement statement permits replacement of a kernel class by one
in `K_U`. Pull the correspondence to `V×X` and extend it by closure
to a cycle `Γ` on `P×X`. Modulo the projective-parameter relation `N`,
evaluation by `Γ` factors through a homomorphism

\[
 h:A_P(k)\longrightarrow P^i(X).
\]

The map `V→U` induces `u:A_P→A_U`: a map from the dense open `V`
to the abelian variety `A_U` extends to `P`. The finite flat fibres,
viewed as degree-`d` zero-cycles on `P`, give a morphism
`U→Sym^d(P)→A_P`, hence a homomorphism `b:A_U→A_P` after base-point
normalization. A norm/transfer construction in arbitrary characteristic
is essential here; merely dividing a trace by `d` would not suffice.

For a difference of points in `V`, comparison of its image with the
sum of the finite-flat fibre shows

\[
 d h=h\circ b\circ u\quad\text{on }A_P(k).
\]

Indeed every term of a fibre evaluates under `Γ` to the same original
fibre of the family on `U`, counted with its scheme-theoretic length.
Differences of points from a dense open generate the ordinary Albanese
on `k`-points, so this equality holds on the whole group.

For a degree-zero zero-cycle `v` representing an element of `K_U`,
choose point lifts on `V`, giving `w` with `π_*w=v`. Then
`u(alb_P(w))=0`, and the evaluated class is `h(alb_P(w))`. The
displayed relation proves that its image in `P^i(X)` is killed by `d`.
Thus the image of the whole divisible group `K_U` is both divisible
and of exponent dividing `d`, and is zero. This proves the desired
inclusion for ordinary abelian Albanese and separated finite-type
parameters. The degree `d` is fixed for the parameter and family; no
unjustified limit of varying annihilators is used.

For the reverse inclusion using affine semiabelian parameters, take a
projective parameter `T` and remove one smooth irreducible ample divisor
`D` (one point if `T` is a curve). The character lattice of the torus in
the semiabelian Albanese of `U=T\D` is the group of boundary divisors
algebraically equivalent to zero. There is only the generator `D`,
whose ample Néron–Severi class has infinite order. This lattice is zero,
so `G_U=A_T`. Move the kernel zero-cycle to `U`; its semiabelian
Albanese is zero. The same restricted family evaluates it. Consequently

\[
 N_{\rm proj}\subseteq N_{\rm aff}^{\rm sa}
 \subseteq N_{\rm aff}^{\rm ab}
 \subseteq N_{\rm sep}^{\rm ab}\subseteq N_{\rm proj}.
\]

The intermediate quasiprojective and semiabelian versions are squeezed
between these equal groups. This supplies all four parameter classes,
both Albanese conventions, and integral coefficients simultaneously.

Primary-input gates still to close: the geometric lemma of Section 4;
de Jong's projective alteration theorem in the stated arbitrary
characteristic; Weil extension; the reduced-boundary character-lattice
description. The finite-flat norm construction is explicitly present in
Spieß–Szamuely, arXiv:math/0009017, Section 3 (printed p.5,
lines 169–178 in the opened web extraction); its exact continuation
still needs to be recorded. These gates are named so that a later source
comparison cannot silently count the whole theorem as established.

## 6. Surface parameters: independent proposed reduction and exact remaining input

For a projective parameter `T` of dimension at least three, choose a
smooth sufficiently ample complete-intersection surface `S⊂T` through
the finite support of the given zero-cycle, with `Alb_S→Alb_T` an
isomorphism. The same point sum then lies in `K_S`, and restriction of
the correspondence evaluates it exactly as on `T`. For a surface there
is nothing to do; on a curve the Albanese kernel is zero. This proves
the surface-generator assertion integrally if the asserted integral
Albanese weak-Lefschetz input is available in every characteristic.

The remaining input is deliberately stated at its necessary strength:
an isomorphism of ordinary Albanese varieties, not only an isomorphism
on `Q_ell` or on prime-to-characteristic torsion. For a sufficiently
ample hyperplane section in dimension at least three, vanishing of
`H^1(O_T(−D))` and `H^2(O_T(−D))` suggests equality of the Picard
tangent spaces, and the Lefschetz restriction theorem should give the
required Picard/Albanese isomorphism. The exact scheme-theoretic
statement, including the characteristic-primary issue and imposed
finite points, has not yet been verified here. This is a specific input
gate, not a completed proof from an ℓ-adic analogy.

Exposure qualification: a search inside the primary paper of Hiroshi
Saito (1992) displayed Lemma 7.1.1, printed p.326, and the beginning of
its proof while I was looking for §6.2. It concerns generation of the
zero-cycle-generated relation by surfaces. Therefore this section cannot
be described as blind with respect to every classical proof, even though
the supplied `albanese_parameters` proof remains unopened. The proposed
ample-surface route was developed separately and has the gate just
specified. Curves cannot replace surfaces: their Albanese kernels vanish,
whereas a complex K3 surface has nonzero Albanese kernel.

## 7. Rectangle assertions

Over an algebraic closure of a finite field, algebraically trivial cycles
are torsion: represent them by a smooth curve and its Jacobian, and use
that every point of an abelian variety over such a field is torsion.
They are also divisible, by the same curve/Jacobian parameterization.
For `mα=0`, write `β=mβ'`; then `α⊠β=0` integrally. Pullback by the
diagonal gives the internal-product assertion as well. This argument
does not require a general torsion-injectivity theorem for Chow groups.

If the maps `a↦[a]−[0]` are additive for all abelian varieties, apply
this to a product of Jacobians. It kills the rectangle

\[
 [(a,b)]-[(a,0)]-[(0,b)]+[(0,0)].
\]

Every degree-zero point cycle on each factor is represented by a curve
and then by its Jacobian using the integral Poincaré-divisor
correspondence. Applying the product correspondence sends this zero
rectangle to the product of the original degree-zero cycles. Thus
universal additivity implies universal rectangle vanishing with integral
coefficients.

For the specified elliptic curve over `Qbar` and two points whose
abscissae are algebraically independent, the pair is a geometric generic
point of `E×E`. If the corresponding rectangle were torsion, a rational
equivalence witness descends to a finite-type extension of its function
field. Specializing extra transcendental parameters and taking the norm
of a finite field extension gives a positive multiple of the universal
rectangle vanishing at the generic point. Localization then represents
that multiple of the universal correspondence by a cycle supported on
`D×(E×E)` for a proper closed source subset `D`. Its action on
`H^{2,0}(E×E)` is zero, while the universal rectangle projector acts as
the identity there. This contradiction proves infinite order.

This last argument still requires precise statements of the spreading/
specialization and support-action lemmas when written for the chapter;
it is a derivation, not a claim that the published references have been
fully checked. In particular a generic complex point is not silently
replaced by an arbitrary complex point.

## 8. Defect groups: formal proof from a precise Walker input

Write `A=CH^i_alg(X)`, `P=A/N`, `W=J_W^i(X)(C)`, `J=J_a^i(X)(C)`,
and let `α:W→J` be the finite isogeny on points. The cycle maps factor
through `P`; this factorization is a dependency of the projective-family
construction. Set `M=ker(P→W)` and `D=ker(P→J)`. Surjectivity gives

\[
 0\longrightarrow M\longrightarrow D\longrightarrow
 \ker\alpha(C)\longrightarrow0.
\]

The exact known input required is that the kernel of the Walker map
`A→W` is divisible. Its quotient `M` is therefore divisible. Every
divisible subgroup of `D` maps to zero in the finite group `ker α(C)`,
so lies in `M`. Thus `M` is exactly the maximal divisible subgroup and
the quotient is canonically `ker α(C)`.

This input has been located in the primary publication by Achter,
Casalaina-Martin and Vial, *The Walker Abel–Jacobi map descends*,
Theorem 2.3 (attributed there to Suzuki), DOI
10.1007/s00209-021-02833-4, arXiv:2101.07506. The publisher's displayed
theorem was read through search; the full primary PDF and precise page
are still to be opened for the receipt. The source also states that
`α` is an isomorphism in codimensions `1,2,dim X`; the codimension-two
case is a substantive known input, not a consequence of finite isogeny.

For a smooth centre `C⊂X` of codimension `c`, the integral Chow blowup
formula, its correspondence inverse, and the compatible integral
cohomology/Abel–Jacobi decomposition give

\[
 D^i(\operatorname{Bl}_C X)
 \simeq D^i(X)\oplus\bigoplus_{j=1}^{c-1}D^{i-j}(C).
\]

For `i=2`, the extra terms are `D^1(C)`, `D^0(C)` or out of range;
all vanish. For `i=n−1`, the only potentially in-range terminal term
is `D^{dim C}(C)`, which vanishes by the zero-cycle endpoint, and the
others are out of range. Weak factorization in characteristic zero
therefore proves birational invariance in these two degrees. Applying
the projective-bundle decomposition proves stable birational invariance,
with the one-cycle index adjusted to the new dimension.

If `Y⇢X` is generically finite of degree `d`, resolve the graph. The
two endpoint defect groups are unchanged under the birational resolution
of `Y`. On a smooth resolution the graph morphism has pullback and
pushforward satisfying `f_*f^*=d`. Hence `tD^i(Y)=0` implies
`dtD^i(X)=0` in the two claimed degrees. This does not assert birational
invariance of arbitrary `D^i`.

Remaining primary gates here are bibliographic rather than new inferred
equalities: exact Walker divisibility theorem page; integral blowup and
Abel–Jacobi compatibility; the characteristic-zero weak-factorization
theorem; the ordinary codimension-two Abel–Jacobi universality input.

## 9. Support on a surface and a diagonal annihilator

Assume the resolved-support decomposition specified in the packet:

\[
 M\Delta_X=Z_D+Z_S,
 \quad\operatorname{supp} Z_D\subset D\times X,
 \quad\operatorname{supp} Z_S\subset X\times S,
 \quad\dim S=s\le2.
\]

The coefficient `M` includes any degrees required to lift components
through smooth resolutions. Thus the following factorization takes place
integrally with this chosen coefficient, and does not assume degree-one
lifting through a resolution.

On `D^{n−1}(X)`, the first term factors through
`D^{n−1}(\widetilde D)=D^{dim\widetilde D}(\widetilde D)=0`.
The second term factors through `D^{s−1}(\widetilde S)=0`: this is
the divisor endpoint for a surface, `D^0` for a curve, or zero out of
range. Hence `M D^{n−1}(X)=0`.

For `D^2(X)`, use the **transposed** decomposition. The divisor-supported
term factors through `D^1(\widetilde D)=0`; the surface-supported term
factors through `D^2(\widetilde S)=0`, the zero-cycle endpoint or an
out-of-range group. Thus `M D^2(X)=0`.

In both cases the divisible kernel `ker(P→J_W)` from Section 8 is
killed by `M`, and is therefore zero. Surjectivity gives the claimed
integral Walker identifications. In codimension two use the additional
known isomorphism `J_W^2→J_a^2`. In the one-cycle degree the ordinary
kernel is exactly the finite isogeny kernel, and the same integer `M`
kills it. The orientation change is necessary: using only the original
decomposition in both degrees does not give the needed factors.

The remaining classical input is the Bloch–Srinivas theorem producing
such a diagonal decomposition from `CH_0` support over `C`, plus the
precise Walker inputs already isolated. The formal consequences of the
specified decomposition are proved above.

## 10. Fixed-target family equivalences and the generic-point test: exposed route, not a new blind proof

The earlier sixfold comparison exposed the inherited adequate-product
and morphic-family proofs. Any use of

\[
 N=\langle\mathcal H^{*2}\rangle_0,
 \qquad \ker\psi_W=\mathcal A*\mathcal H
\]

is therefore not independent of those proofs. Moreover, Saito's 1992
paper literally distinguishes two graded quotients and proves finite
comparison with ordinary Abel–Jacobi; it does not use modern Walker
notation. Identifying its quotient with `J_W` requires an actual argument
or a primary modern source, not a retrospective renaming. The opened
passages were Theorem 6.2, Lemma 6.2.1, its proof, and Remark 6.4,
printed pp.321–325.

There is a further exact gate in passing from torsion-valued complex
families to zero families and in testing a family at one generic point.
One needs the loci of bounded relation witnesses for `N` to be images
of countably many finite-type parameter schemes over a common field of
definition. These witnesses include families of smooth projective
parameters, Chow cycles, rational equivalences, and the relative
Albanese-kernel condition. Under that countability/constructibility
lemma, a torsion-valued family gives a countable union of kernels of
`n u`; uncountability forces one to contain an open subset. Being a
subgroup, that kernel is then the whole abelian variety. Divisibility
of its point group gives `u=0`. Likewise a generic-point witness forces
the appropriate kernel to contain an open subset and hence be all.

An arbitrary abstract homomorphism of complex point groups does not
satisfy this constructibility property. It must be proved for the
specified cycle-family quotient. Until that is done, neither the
integral-versus-rational family equivalence nor the generic-point
criterion is admitted merely from abstract group theory.

## 11. One-motivic sheaf: exact unresolved gate

The packet uses the **large** category of one-motivic étale sheaves with
transfers and coefficients `Z[1/e]`, where `e` is the exponential
characteristic. The two asserted identifications require an explicit
description of the left adjoint on the Chow presheaf and of its connected
component, with both boundary/torus relations and component groups
accounted for. Neither an ordinary finite-dimensional algebraic
representative nor the existence of a regular map supplies that
description. No independent proof of this sheaf assertion is claimed
in the present record. The precise gate is the adjoint-kernel theorem
for this large category, followed by its identification with the
already-defined integral parameter relation after inverting `e`.

## 12. The specified fourfold and the even-degree conclusion

The matrix model in the packet defines a threefold rank-at-most-one locus
in `P^1×P^2×P^2` by a `2×3` matrix with row multidegrees `(1,2,0)` and
`(1,0,2)`; the 72 coefficients and a further Legendre elliptic parameter
are required to have the specified geometric genericity. The assertion
of a nonzero two-torsion element in the resulting fourfold's defect is
a substantial primary input. A relevant exact paper has been located:
Ottem and Suzuki, *A pencil of Enriques surfaces with non-algebraic
integral Hodge classes*, Math. Ann. 377 (2020), 183–197,
DOI 10.1007/s00208-020-01969-8, arXiv:1906.08994. Its proof and the
literal matrix/genericity theorem have not yet been opened in this task.

Conditional on that order-two defect element, the even-degree conclusion
is formal and independently proved: a projective bundle over a curve or
surface has zero endpoint defect by the decomposition of Section 1 and
the divisor/zero-cycle endpoints. The same is true for a variety
birational to it. Stabilizing the target retains its one-cycle defect,
with the index adjusted. If such a source dominates the target with
degree `d`, Section 8 says that `d` kills the order-two element; therefore
`d` is even. This does not manufacture the required torsion element or
weaken the packet's genericity assumptions.

## Primary-reading chronology before any inherited-paper comparison

The following classical sources were opened during the derivation stage:

* Stacks, Tag 02TX: full projective-bundle statement and proof.
* Geisser, arXiv:1402.1831v2: introduction and Theorem 1.1, pp.1–4;
  the characteristic qualification was read directly.
* Spieß–Szamuely, arXiv:math/0009017: introduction, definitions and
  Theorems 1.1–1.2, pp.1–3; the finite-flat transfer passage in §3 was
  displayed by a search within the primary PDF.
* Hu, arXiv:1902.00932v3: introduction/group definitions only; not used
  as an all-characteristic theorem.
* Saito, Compositio Math. 84 (1992): introduction, §6.2/Remark 6.4
  passages, and incidentally Lemma 7.1.1 with the beginning of its proof.
* Milne, <https://jmilne.org/math/articles/1982e.pdf>: opened but without
  extractable page text; no theorem is certified here from that opening.
* The primary publisher search result for Achter–Casalaina-Martin–Vial
  displayed Theorem 2.3 on Walker-kernel divisibility; full-page receipt
  remains pending.

The supplied `albanese_parameters` proof has not been read for any of
Sections 1–12. The source-index proof-route fields for those claims have
not been used to construct these arguments. The mathematical gates and
the prior exposure to the morphic/adequate-relation proof are retained
even if later comparison closes them.
