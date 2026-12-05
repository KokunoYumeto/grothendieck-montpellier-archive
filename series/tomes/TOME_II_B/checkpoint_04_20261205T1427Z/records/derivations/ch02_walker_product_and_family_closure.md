# Product ideals, Walker kernels, and the generic-point family test

Worker `/root/proof_structure`, 2026-12-05.

## Exposure and chronology

This is an exposed derivation and primary comparison. The earlier saved
sixfold comparison had already read the inherited morphic/adequate-relation
proof objects at `LIBRARY_UNITS.jsonl:2034–2039`. The initial Chapter2
statement-first file, SHA256
`8bd4218d81930c5cb85d58f6fa06a09dc1cfd778a808305141c7ac08e55fcb49`,
therefore marked these identities as exposed and retained an unresolved
constructibility gate for the generic-point test.

After saving that file, I opened the primary Saito publication in full
page images at pp.296–297 and321–326, resolving the primed/unprimed
quotient and integral/rational homology notation. I derived the product
kernel identity below from the finite quotient and Walker divisibility,
and reported it to root. Root then supplied a simpler dominant-model
spreading proof for the generic-point test. Section4 below is a detailed
verification of that communicated proof, **not** a newly blind proof by
this worker. No supplied `albanese_parameters` proof has been opened.

## 1. Exact primary statements, with the quotient distinction retained

Saito, H. (1992). Generalization of Abel's theorem and some finiteness
property of zero-cycles on surfaces. *Compositio Mathematica, 84*,
289–332. <https://www.numdam.org/article/CM_1992__84_3_289_0.pdf>

The original is outside the returned tree at
`tmp_sources/saito1992_abel_surfaces.pdf`, SHA256
`e800d08b401168d958bc44185193d75c803d1820dc3b137ea073e6be9616615e`.

The exact locators are:

* §1.7, p.296: the zero-cycle-generated closure of an adequate relation.
* Example1.8, p.296: `H=H_Z` is **integral** homological equivalence;
  `H_Q` is separately the rational version.
* Example1.9 and Lemma1.10, p.297: `A=⟨H⟩_0`; products with `A`
  are divisible.
* Lemma6.2.1, p.321, and the first two paragraphs of its continuation
  into the proof of Theorem6.2 on p.323: the **primed** quotient is
  `A^i/(A*H)^i`, and its map to the ordinary algebraic intermediate
  Jacobian has finite kernel.
* Corollary6.3 and Remark6.4, p.325: in the endpoint degrees, the
  displayed product, intersection, and ordinary Abel–Jacobi kernels
  coincide exactly.

Theorem6.2 itself is formulated for the **unprimed** quotient
`Gr^1=A/(A∩H^{*2})`. It must not be cited as if its displayed statement
were literally `A/(A*H)`. The necessary finite-kernel assertion for
the primed quotient is explicitly proved on p.323, so the stronger
precision does not leave a mathematical gap.

Modern input: Achter, Casalaina-Martin and Vial,
*The Walker Abel–Jacobi map descends*, arXiv:2101.07506v2,
Theorem2.3 (Suzuki), p.12, proves divisibility of `ker ψ_W`.
The full theorem and proof have been read. Its local original SHA256 is
`9a98f1111ccf741e7e3783438a9ea9e91333f2e5d64ce69e7d535560fc96fa55`.

## 2. The zero-cycle-generated identity is exactly `N`

For a smooth projective complex `T` of dimension `d`, integral
homological triviality of a zero-cycle is its degree-zero condition.
Thus `H^{*2}CH^d(T)⊂CH_0(T)^0=A^d(T)`.

Apply Saito's endpoint comparison in codimension `d`. The ordinary
Abel–Jacobi map is the Albanese map, and Corollary6.3 with Remark6.4
gives

\[
 (H^{*2})^d(T)=(A*H)^d(T)
 =\ker\bigl(CH_0(T)^0\to\operatorname{Alb}_T(C)\bigr)=K_T.
\]

Taking the zero-cycle-generated closure on an arbitrary target gives,
by its definition,

\[
 \langle H^{*2}\rangle_0^i(X)
 =\sum_{T,Z}Z_* (H^{*2})^{\dim T}(T)
 =\sum_{T,Z}Z_*K_T=N^i(X).
\]

This argument identifies the exact generating subgroup. The previously
proved square-zero statement on `CH_alg/N` is neither used nor sufficient
on its own. In particular no equality `N=H^{*2}` in all codimensions is
being asserted.

## 3. The modern Walker kernel is exactly `A*H`

First show `(A*H)^i(X)⊂ker ψ_W`. It suffices to treat a generator
`p_{X*}(a·b)` on `T×X`, with `a` algebraically trivial and `b` of zero
integral Betti class. Parameterize `a` by a smooth projective curve:
`a=Γ_c−Γ_{c_0}`, allowing a finite sum of such terms if necessary.
On `C×T×X`, multiply `Γ` by the pullback of `b` and push to `C×X`.
The resulting cycle `V` has zero integral cohomology class. Its fibre
difference is the original generator.

The ordinary Abel–Jacobi morphism of this curve family has zero map on
`H_1`, since that map is induced by the cohomology class of `V`.
The based morphism to the ordinary algebraic intermediate Jacobian is
therefore zero. The regular Walker morphism of the same family maps
into the finite kernel of `J_W→J_a`; connectedness of `C` makes it
constant, and its base value is zero. This proves the claimed inclusion.
Equivalently one can use Walker's correspondence functoriality and the
zero action of the homologically trivial multiplying correspondence.

Saito's p.323 argument gives a finite group

\[
 \ker\psi_a/(A*H)^i(X).
\]

The subgroup `ker ψ_W` lies inside `ker ψ_a`. By the modern
Theorem2.3 it is divisible. Its quotient by `(A*H)^i(X)` is therefore
divisible and is a subgroup of the finite displayed group. It is zero.
Consequently

\[
 \boxed{\ker\psi_W=(A*H)^i(X).}
\]

This uses finiteness only after quotienting a divisible group. It does
not assert that the ordinary Abel–Jacobi kernel is always divisible;
the latter assertion is false in the known higher-codimension examples.
It also explains exactly how a 1992 result is combined with a modern
Walker theorem, without falsely attributing Walker notation to Saito.

Together with Section2, this proves

\[
 \ker(P^i(X)\to J_W^i(X)(C))
 =(A*H)^i(X)/\langle H^{*2}\rangle_0^i(X).
\]

## 4. Generic-point detection by a dominant witness model

Fix a finitely generated field of definition `F⊂C` for `(X,A,Z)`, and
let `a∈A(C)` be generic over `F`. Suppose `u_Z(a)` is torsion in `P`.
There is a positive integer `m` and a **finite** relation

\[
 m(Z_a-Z_0)=\sum_j (W_j)_*\tau_j
 \quad\text{in }CH^i(X_C),\qquad
 \operatorname{alb}_{T_j}(\tau_j)=0.
\]

Include in a field `L⊂C` all coefficients of the smooth projective
parameters `T_j`, their correspondences and point cycles, and the
finitely many rational functions/cycles witnessing the Chow equality.
Then `L/F(A)` is finitely generated. It need not be finite: additional
transcendental parameters are allowed and must not be silently omitted.

Choose an integral finite-type model `B→A_F` with function field `L`.
After shrinking, `B` can be taken smooth and the map dominant and smooth
onto a nonempty open `U⊂A_F`. Spread the parameters as smooth projective
families, the point cycles as differences of sections, and the cycles
and rational-equivalence witnesses over `B`. The generic Albanese
identity spreads as the zero section in the relative Albanese scheme;
its equality is closed. The Chow equality spreads after shrinking
because a cycle relation and its rational-equivalence witnesses use
finite data, equivalently because the Chow group of the generic fibre
is the direct limit over nonempty opens of the base.

Refined pullback to every complex fibre of this smooth model therefore
gives the same relation with the **same integer `m`**. Every point of
`U(C)` has a point above it in `B(C)`: a nonempty finite-type fibre over
an algebraically closed field has a closed rational point. Hence
`m u_Z=0` on `U(C)`.

Since `u_Z` is a group homomorphism, and the difference of two nonempty
open subsets of a connected abelian variety covers its point group,
`m u_Z=0` on all of `A(C)`. Multiplication by `m` on `A(C)` is
surjective, so for `x=my`,
`u_Z(x)=m u_Z(y)=0`. Thus `u_Z=0`.

This proves the stated generic-point test for `u_Z⊗Q`, and in fact its
conclusion is integral. It also proves that a torsion-valued complex
abelian family is zero: take one generic complex point over a finitely
generated field of definition. Such a point exists because that field
is countable. The argument does not require the much broader
constructibility lemma contemplated in the initial derivation file.

The standard geometric inputs used here are relative Albanese schemes
for smooth projective families with a section in characteristic zero,
spreading of a finite rational-equivalence witness, and refined Gysin
specialization. Those are the precise hypotheses under which the model
argument is valid. An arbitrary abstract point-group homomorphism has
none of this finite witness data.

## 5. The four fixed-target criteria

If `P→J_W(C)` is an isomorphism, every family with zero rational
cohomological cylinder maps to zero in `J_a`, hence in `J_W` by
regularity and its finite isogeny, and therefore has `u_Z=0`.

Conversely, every generator of `(A*H)^i(X)` in Section3 is a value of
a curve family with zero integral class. Passing from the curve to its
Jacobian via the integral Poincaré-divisor correspondence produces an
abelian family containing that value and still having zero cylinder.
If all such families vanish on `P`, then `(A*H)^i(X)⊂N^i(X)`. The
opposite inclusion follows from Section2 and the endpoint product
identity. Thus `P→J_W(C)` is an isomorphism.

The rational-family criterion is equivalent to the integral one by
Section4: vanishing of `u_Z⊗Q` makes that family torsion-valued, hence
zero. Finally Section3 identifies the injectivity of `P→J_W` exactly
with the equality
`⟨H^{*2}⟩_0=(A*H)^i(X)`. Surjectivity is part of the Walker cycle map.
This proves all four claimed equivalences with their fixed-target
quantifiers retained.

## 6. Negative controls and remaining scope

* The finite group `ker(J_W→J_a)` concerns the ordinary versus Walker
  target. Its existence alone says nothing about a whole abelian family
  in `P`; the product-generator or spreading argument is required.
* Over an algebraic closure of a finite field, a positive-dimensional
  abelian variety has no point generic over that finite field inside
  the ground field. Section4 therefore cannot be transplanted there.
  This agrees with the saved rationalized-premise counterexample.
* `N=⟨H^{*2}⟩_0` retains the zero-cycle-generated closure. Removing it
  would change the statement and is not justified by this proof.
* The identity is a complex-characteristic-zero theorem with integral
  Betti homology. It is not an all-characteristic assertion about an
  arbitrary Weil cohomology realization.

The substantive product and family gates from the initial file are
closed at this scope. The original source-paper proof is still to be
compared separately if requested; no fresh independent certification
of its proof is asserted here.
