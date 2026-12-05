# Chapter 2 bounded K-theory and pencil restriction: statement-first proofs

Worker: `/root/proof_structure`. Saved 2026-12-05, after the 13:55:10 UTC
clock reading. This record was written before opening any supplied proof
of `prop:bce-bounded-k`, `prop:bce-factorial` or `prop:bce-pencil`.

## Exposure and exact packet

The statements and definition contexts of these three labels were read
from `records/STATEMENTS_ONLY_CH02.tsv`, SHA256
`36ac97191bb446203978e9730c7c1e6fb82a614d689fe888e8e05cbb53b410cb`.
Only the statement/context/subclaim columns were displayed. The source
map's titles and IDs were previously read, but the inherited proof-route
fields for these claims were not. No other worker's derivation of these
claims has been opened. This is a same-model statement-only derivation,
not an external independent certification.

The definitions are: a collection of vector bundles on projective `X`
is bounded if it occurs among fibres of finitely many bundles on
`X×T_a`, with every `T_a` of finite type; a subset of `K_0(X)` is bounded
if it is contained in differences of two such collections. The ample
bundle `O_X(1)` is fixed throughout.

## A. The three boundedness conditions

The precise statement to prove is the equivalence of:

1. `M⊂K_0(X)` is bounded in the preceding sense;
2. there are integers `n,N` and a finite set of Hilbert polynomials such
   that each `ξ∈M` has the form `[F]−[G]`, where `F` and `G` are vector
   bundle quotients of `O_X(−n)^N` with polynomials in that finite set;
3. the Hilbert polynomials `P_ξ` form a finite set, and fixed bundles
   `A,B` exist such that every `ξ+[A]` is the class of a vector bundle
   quotient of `B`.

### A.1 Classical parameter-space inputs

For a fixed coherent bundle `B` on a projective scheme and a fixed
Hilbert polynomial, the Quot functor is represented by a projective
scheme of finite type. Its universal quotient is flat over the parameter
scheme. The locus of points where its fibre on `X` is locally free is
open; restricted to this locus the universal quotient is a vector bundle.
In an exact sequence with locally free middle and quotient, the kernel
is locally free as well.

A finite-type family of vector bundles on a projective scheme has only
finitely many Hilbert polynomials, is uniformly generated after a single
sufficiently positive twist, and has a uniform bound on the number of
generators. To see the last statement without assuming a proper
parameter scheme, cover it by finitely many affine opens and apply
relative Serre generation on each; the maximum twist and number of
generators work on all fibres. These are the standard projective Quot
and relative Serre inputs. Their precise primary citations must be
included in the chapter's known-input bibliography; their proofs are
not being advertised as new here.

### A.2 Proof that (1) implies (2)

Take finite-type families containing the numerator and denominator
bundles. Uniform relative Serre generation gives one twist `n` and one
integer `N` such that every bundle in either family is a quotient of
`O_X(−n)^N`, adding zero generators if necessary. Flatness of each
bundle family implies that its Hilbert polynomial is locally constant;
a finite-type parameter scheme has finitely many connected components.
The union of the finitely many resulting sets of polynomials is finite.
The original presentations of the elements of `M` now give (2).

### A.3 Proof that (2) implies (1)

For each polynomial in the fixed finite list, take the locus of locally
free quotients in the corresponding Quot scheme of `O_X(−n)^N`.
The finite disjoint union is of finite type and carries a universal
vector bundle whose fibres include every possible `F` and `G` from
(2). Their differences form a bounded set. One does not need to choose
the presentations algebraically as functions of `ξ`; the universal
parameter spaces contain all the choices at once.

### A.4 Proof that (2) implies (3)

Put `A=O_X(−n)^N`. For a selected presentation `ξ=[F]−[G]`, choose
the quotient `A→G` supplied by (2), and write its kernel as `K`.
Then

\[
 \xi+[A]=[F]+[K]=[F\oplus K].
\]

The kernels `K` form a bounded family: they are the universal kernels
on the finite union of the locally free quotient loci used above.
The bundles `F⊕K` also form a bounded family, using the product of
the numerator and denominator parameter spaces. By uniform generation
there is one bundle `B=O_X(−m)^R` surjecting onto each of them.
Finally, `P_ξ=P_F−P_G` ranges over a finite set. This gives (3).

This is the step that requires control of the **kernels of the chosen
quotients**, not merely control of their ranks. The universal Quot
family supplies precisely that control.

### A.5 Proof that (3) implies (1)

If `H_ξ` is the vector-bundle quotient of `B` representing `ξ+[A]`,
its Hilbert polynomial is `P_ξ+P_A`, in a finite set. The locally free
loci in the finitely many corresponding Quot schemes of `B` give a
bounded family containing every `H_ξ`. Since
`ξ=[H_ξ]−[A]`, the desired boundedness follows.

All three conditions are therefore equivalent. The argument works for
the stated projective scheme with vector bundles and a fixed ample
polarization; it does not need smoothness for this equivalence.

### A.6 Falsifiable scope checks

The finite-polynomial condition alone does not provide boundedness.
It omits exactly the common-quotient condition in (3). On a smooth
projective surface, all degree-zero zero-cycles have the same Hilbert
polynomial after their image in the support filtration of `K_0`; on a
complex surface with a nonzero two-form, Mumford's theorem obstructs
a fixed finite-type parameterization of all such classes. The exact
translation of that obstruction to the bounded `K_0` set uses the
surface endpoint below and should not be asserted before that input.

Nor may `A` be allowed to depend on `ξ` in (3): the proof of (3)⇒(1)
uses subtraction of a single fixed class. The statement's fixedness is
mathematically essential to the argument.

## B. The integral leading Chern term and the surface endpoint

This is a classical theorem, not an original consequence of boundedness.
The precise required input is the integral leading-term formula for a
coherent sheaf supported in codimension at least `i`:

\[
 c_j([F])=0\quad(0<j<i),\qquad
 c_i([F])=(-1)^{i-1}(i-1)!
 \sum_{\operatorname{codim}V=i}
 \operatorname{length}_{\eta_V}(F)[V].
\]

With that integral formula, the rest of the packet follows formally.
The vanishing of the lower terms makes the Whitney product formula
additive in degree `i` on `F^iK_0`. The same formula gives zero on
`F^{i+1}`, so `c_i` descends to the associated graded and

\[
 c_i\rho_i=(-1)^{i-1}(i-1)!\,\mathrm{id}_{CH^i}.
\]

The cycle map `ρ_i` is surjective by the definition of the support
filtration and dévissage at the codimension-`i` generic points. The
displayed composite shows injectivity after tensoring with `Q`, hence
a rational isomorphism. For a surface, `F^3=0` and the scalar at `i=2`
is `−1`, a unit in `Z`. Thus

\[
 CH_0(X)\xrightarrow{\sim}F^2K_0(X),\qquad
 \rho_2^{-1}=-c_2.
\]

Negative normalization control: the surface inverse is `−c_2`, not
`c_2`. In codimension three the scalar is `+2`, so this argument does
not yield an integral isomorphism merely by repeating the surface
case. An exact primary citation for the integral leading-term theorem
must be supplied; a rational Chern character identity alone cannot
establish it.

## C. Pencil restriction with a rational parameter

Assume the exact packet hypotheses. Thus `X` is smooth projective,
`C⊂X` is smooth of codimension `j+1≥2`,
`f:X'=Bl_C X→X`, and `X'→S` is dominant with `S` a rational
`j`-fold. The exceptional divisor is isomorphic to `C×S` over `S`,
and the generic fibre `Y_η` is smooth. Let
`α_η:C_{k(S)}≃E_η→Y_η` be its inclusion.

### C.1 Chow groups after a purely transcendental field extension

For any `m≥0`, the map

\[
 CH^q(C)\longrightarrow CH^q(C_{k(t_1,\ldots,t_m)})
\]

is surjective. A cycle on the generic fibre spreads to a nonempty open
subset of affine `m`-space. Its closure in `C×A^m` gives a cycle whose
restriction is the original one. Homotopy invariance identifies
`CH^q(C×A^m)` with `CH^q(C)`. Localization ensures that taking the
closure and then passing to Chow groups gives the claimed surjection.
One can also obtain injectivity by specialization, but it is unnecessary
for the pencil proof. Rationality of `S` identifies its function field
with this purely transcendental extension.

### C.2 Reduction to the exceptional divisor

Every class `z∈CH^i(Y_η)` is the restriction of a class
`\widetilde z∈CH^i(X')`: spread the representing cycle over a nonempty
open of `S` and close it in `X'`. Over `X\C`, the blowup is an
isomorphism. Localization for `C⊂X` gives a class `β∈CH^i(X)` whose
restriction to this open agrees with that of `\widetilde z`.
Since pullback along `f` is defined on the Chow ring of the smooth
target and restricts to the identity over this open,

\[
 \widetilde z-f^*\beta=j_*\gamma
 \quad\text{for some }\gamma\in CH^{i-1}(E),
\]

where `j:E→X'` is the exceptional inclusion. This is precisely the
localization exact sequence; a full blowup direct-sum formula is not
needed.

Restricting to the generic fibre and using flat base change gives

\[
 z=(f^*\beta)|_{Y_\eta}+\alpha_{\eta*}(\gamma|_{E_\eta}).
\]

By `E_η≃C_{k(S)}` and C.1, the last class is the base change of a
class in `CH^{i-1}(C)`. This is exactly the asserted equality

\[
 CH^i(Y_\eta)=\operatorname{im}CH^i(X)
 +\operatorname{im}\bigl(CH^{i-1}(C)\xrightarrow{\alpha_{\eta*}}
 CH^i(Y_\eta)\bigr).
\]

The isomorphism `E≃C×S` is only required over `S`; this proof does
not silently require its first projection to equal the original
projective-bundle map `E→C`. The codimension shift is one because
`E_η` is a divisor in `Y_η`. The assumed `codim_X C=j+1` is consistent
with `dim E_η=dim C=dim Y_η−1`.

### C.3 Negative control for the rationality input

Replace the purely transcendental extension by `k(E)` for a positive
genus elliptic curve `E`, and take `C=E`. The generic point of `E`
defines a degree-zero class `[η]−[0]` in `CH_0(E_{k(E)})`. Its
Albanese point is the nonconstant generic point, so it is not the base
change of any class in `CH_0(E)`. Thus the generic-fibre Chow
surjectivity used in C.1 fails for an arbitrary parameter function
field. This is an exact negative control on the proof input, not a
claim of a counterexample satisfying all the other pencil hypotheses.

## D. Admission boundary and next comparison

The boundedness equivalence and pencil restriction have complete
statement-first proofs relative to standard Quot, relative Serre,
localization and homotopy-invariance theorems. The surface `K_0`
endpoint has a formal proof conditional on the explicitly stated
**integral** leading Chern formula. The source proofs have not been
opened at the saving time. Any later source comparison must be recorded
separately, retaining this file's hash and scope.
