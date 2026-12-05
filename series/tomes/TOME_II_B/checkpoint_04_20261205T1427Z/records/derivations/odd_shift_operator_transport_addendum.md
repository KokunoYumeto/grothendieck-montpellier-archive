# Finite-perfect operator transport after the odd-trace obstruction

## Chronology and scope

This is an optional constructive addendum, derived **after** the saved
odd-trace obstruction and its current-source comparison. It is not a
blind reproof. The prior comparison read the chapter snapshot
9270a01d54dc1114cefe67ab2c9d2244c01ea5242eae05999a6111dde8fab37b
and the exact MP-SA05-1001 / cote 11:019 records.
No additional inherited source or literature was opened while deriving
this addendum.

The parent requested this investigation after accepting the complete
counterexample. The construction below works with finite-dimensional
perfect Frobenius algebras and exact tensor products. Its proof uses
the kernel/operator isomorphism. It therefore does **not** fill the
general nonperfect or addition-free odd-shift axiom problem.

The purpose is to identify exactly how a changed convention can repair
the odd finite-perfect case while retaining the printed convention
when all trace dimensions are even. No literature priority is claimed.

## 1. Data and notation

Let H_X be finite-dimensional graded-commutative Q-algebras with
perfect homogeneous traces κ_X of arbitrary integer degree -d_X.
Products are tensor products with Koszul multiplication and **ordinary**
scalar product traces. All structural pushforwards used below are
the current left-test trace adjoints.

Let P_X(a)=(-1)^{|a|}a. For a homogeneous kernel
K∈H_X⊗H_Y, put

  k=|K|,  r=k-d_X.

For L∈H_Y⊗H_Z put l=|L| and s=l-d_Y.
Retain the notation T_K and L⋆K for the old kernel-left action and
old later-left convolution, even when those old operations fail
the category identities.

Define the normalized action and composition by

  U_K(a)=(-1)^{d_X|a|} T_K(a),                                (1.1)

  L⋄K=(-1)^{d_Y(|K|-d_X)+d_Xd_Z} (L⋆K).                       (1.2)

The action is extended linearly in a and K. The composition is
extended bilinearly from homogeneous kernels.

## 2. Kernel/operator isomorphism

For comparison set

  S_K(a)=p_{Y!}((a⊗1)K).                                     (2.1)

For homogeneous a,

  S_K(a)=(-1)^{k|a|}T_K(a),
  U_K(a)=(-1)^{r|a|}S_K(a).                                  (2.2)

Write d=d_X, e=d_Y. If K=u⊗v is homogeneous with
α=|u| and β=|v|, the ordinary tensor-adjoint formula gives

  S_{u⊗v}(a)=(-1)^{d(e-β)} κ_X(a u)v.                         (2.3)

The basic contraction map

  H_X⊗H_Y -> Hom_Q(H_X,H_Y),
  u⊗v -> [a↦κ_X(a u)v]

is an isomorphism by perfectness. Formula (2.3) changes it only
by the invertible output operator (-1)^{de}P_Y^d.
Formula (2.2), on the homogeneous Hom-degree-r summand, changes
it by the invertible input parity operator P_X^r. Hence

  U: H_X⊗H_Y ≅ Hom_Q(H_X,H_Y)                                (2.4)

is a graded linear isomorphism, where the left side has degree
|K|-d_X. This establishes faithfulness from perfectness and
Künneth explicitly; it is not available in the abstract theorem
without those hypotheses.

## 3. Direct derivation of the normalization factor

Write d=d_X, e=d_Y, f=d_Z.
Take K=u⊗v and L=w⊗z, of component degrees
α,β,γ,η respectively.

The old later-left product has Koszul factor
(γ+η)α+ηβ. Its middle integration contributes e(f-η).
Consequently

  L⋆K
    =(-1)^{(γ+η)α+ηβ+e(f-η)}
       κ_Y(wv) u⊗z.                                         (3.1)

When the contraction is nonzero, γ+β=e, and
κ_Y(wv)=(-1)^{γβ}κ_Y(vw). Using (2.3) twice, the
difference between the sign of S_{L⋆K}(a) and that of
S_L(S_K(a)) is

  (γ+η)α+ηβ+γβ+d(f-η)-d(e-β)
    ≡ l(k-d)+df    (mod 2).                                  (3.2)

This reduction uses γ+β=e, k=α+β and l=γ+η.
If either contraction vanishes the same identity holds because
both corresponding terms vanish. Thus, by linearity,

  S_{L⋆K}=(-1)^{lr+df} S_L S_K.                              (3.3)

For input degree p, the signs converting S_L S_K to U_L U_K
are rp+s(p+r). The sign for U_{L⋆K} is (r+s)p.
Therefore (3.3) gives

  U_{L⋆K}=(-1)^{lr+df+rs} U_L U_K
          =(-1)^{er+df} U_L U_K,                             (3.4)

because l=s+e. This is precisely the factor in (1.2), so

  U_{L⋄K}=U_L U_K.                                           (3.5)

It follows from the isomorphism (2.4) that ⋄ is associative.

This derivation does not assume associativity of the old ⋆.
Indeed, that old operation is nonassociative in the odd example.

## 4. The adjoint diagonal is the normalized identity

Let δ_X=Δ_{X!}1. Its raw degree is d_X, hence its correspondence
degree is zero. By (2.2), U_{δ_X}=S_{δ_X}. The left projection
formula gives

  Δ_{X!}(a)=(a⊗1)δ_X.

Functoriality of trace adjoints then gives

  U_{δ_X}(a)=p_{2!}Δ_{X!}(a)=a.                              (4.1)

Since U is an isomorphism, δ_X is a two-sided identity for ⋄.
This proves an arbitrary-trace-dimension category in the finite
perfect setting under the **changed** formulas (1.1)–(1.2).

When all trace dimensions are even, (1.1) and (1.2) reduce to
the chapter's kernel-left action and later-left convolution.
Thus this normalization extends that specific convention in
this restricted finite-perfect setting.

## 5. Exact normalization of the operator trace adjoint

The naive factor flip need not represent the ordinary left-test
trace adjoint of U_K. Let τK∈H_Y⊗H_X be the Koszul flip and put

  t=r+d_X-d_Y=k-d_Y.

Define

  K^dagger
    =(-1)^{r+d_Y}
       (P_Y^t ⊗ id_X)(τK).                                   (5.1)

Then

  κ_X(a U_{K^dagger}(b))=κ_Y(U_K(a)b)                         (5.2)

for all homogeneous a,b, hence all inputs.

Here is a direct proof. Write p=|a| and q=|b|.
Moving a and b through K, using the trace adjoint of the projection,
and using the ordinary-trace flip factor (-1)^{d_Xd_Y}, gives

  κ_Y(U_K(a)b)
    =(-1)^{r(d_Y+1)+d_Xd_Y+tq}
       κ_X(a U_{τK}(b)).                                     (5.3)

This identity needs a sign only on trace support
p+q+r=d_Y; off support both pairings vanish.
It can also be checked by substituting (2.3) termwise.

Input parity of exponent t can be transferred to the first
kernel factor by the nonzero contraction degree condition:

  U_{τK} P_Y^t
     =(-1)^{td_Y} U_{(P_Y^t⊗id_X)(τK)}.                       (5.4)

The total constant exponent in (5.3)–(5.4) is

  r(d_Y+1)+d_Xd_Y+td_Y ≡ r+d_Y,

which proves (5.1)–(5.2).

Ordinary left-test adjoints reverse operator composition without
a further sign. Hence

  (L⋄K)^dagger=K^dagger⋄L^dagger.                             (5.5)

This normalized trace adjoint is not asserted to be an involutive
transpose in every graded situation. Directly from (5.1),

  (K^dagger)^dagger=(P_X^r⊗P_Y^t)K.                           (5.6)

For example, if d_X,d_Y are even and r is odd, double adjunction
can give -K. This is the familiar effect of a nonsymmetric
ordinary pairing on odd graded components. The pure factor
flip τ remains an involution, but represents a different
signed-transpose convention.

The extra normalization in (5.1) is required even in some
even-dimension cases with odd kernel degree. This does not
contradict the chapter's graded transpose identity: that
identity includes the appropriate homogeneous test-class sign,
whereas (5.2) specifies the ordinary left-test linear adjoint.

## 6. Exact falsifiable checks

The new code is code/odd_shift_operator_transport_checks.py,
and its output is records/ODD_SHIFT_OPERATOR_TRANSPORT_CHECKS.json.
It imports only rational exterior arithmetic and the direct
trace-adjoint solver from the already saved obstruction checker.

For exterior algebras of dimensions d_X,d_Y,d_Z in {0,1,2},
the program verifies:

- 49 basis-kernel/operator isomorphism cases; each kernel maps to
  one distinct signed matrix unit;
- 1029 ordered basis-kernel composition pairs, comparing (1.2)
  with actual matrix composition;
- 49 normalized-transpose cases, comparing (5.1) with a fresh
  solution of the operator's trace-adjoint pairing equations;
- 98 two-sided diagonal-unit cases;
- all 64 direct associativity triples in the odd one-generator
  model, now with the normalized composition.

Three controls must fail, and do:

1. Omitting source parity from U restores the failed odd
   diagonal action.
2. Omitting the factor in (1.2) restores the failed action
   compatibility.
3. Replacing (5.1) by the naive factor flip does not yield the
   operator trace adjoint. A smallest witness has d_X=0,d_Y=1
   and K=1⊗1: U_K is the unit map Q->Λ(x), whose adjoint is κ,
   while the naive flipped kernel represents -κ.

The checker completed successfully before 2026-12-05 13:24:46 UTC.
No existing code or result was modified.

## 7. Relationship to the earlier counterexample and source comparison

The counterexample remains correct: it concerns the unchanged
action, convolution, trace symmetry and product exchange.
The present construction changes the action and composition,
and explicitly normalizes the operator adjoint.

It does not make ordinary tensor traces invariant under the
Koszul flip. It does not assert that the raw external kernel
product or the raw geometric graph kernels retain all the
chapter's graph and symmetric-monoidal formulas. Such structures
can be transported from graded linear operators, but their raw
kernel normalizations would require separate specification.

Therefore this addendum provides a concrete **finite-perfect**
repair and shows why the earlier obstruction is convention-specific.
It does not silently replace the chapter's abstract even-shift
theorem by a claimed arbitrary-odd, nonperfect, addition-free theory.

The exact MP-SA05-1001 statement requests one coherent convention;
the printed even-shift convention already supplies it. The
cote 11:019 program still lacks a uniquely specified arbitrary-odd
monoid axiom system. This addendum is an explicit conditional
construction, not a reconstruction of uniquely intended missing
axioms or a literature-priority assertion.

