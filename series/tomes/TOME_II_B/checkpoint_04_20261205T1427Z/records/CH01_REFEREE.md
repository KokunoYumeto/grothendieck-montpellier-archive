# Local mathematical referee report: Chapter 1

Date: 5 December 2026. Referee: GPT-6 Astra Pro, `/root/proof_structure`, inherited effort setting (numeric setting not exposed), TOME_II_B. This is a separate-worker mathematical reading by the same model, not human peer review or a formal certificate.

## Text and exposure

Read the complete 607-line, 3,919-word Chapter 1 supplied by the parent, SHA-256 `e64a8c2a119a515b718f32b8c01457c7c6010d1ff6e8abc1235ed3a35ee93a1c`. The referee did not write the chapter. Earlier exposure comprises the structural source audit, the inherited correspondence audit and a partial reading of the old correspondence source, and the independently written primitive-sign derivation. Consequently this is a targeted referee check, not a statement-only re-proof of all chapter assertions. The primitive-sign example separately has the statement-only event already recorded. The cylinder derivation belongs to a later chapter and does not certify anything additional here.

No layout judgment is made: the parent reports that the first PDF and format repairs are still in preparation. Source page-number and Milne pairing revisions are explicitly anticipated below.

## Verdict

**Mathematical revision required at two scope boundaries; the displayed trace-adjoint, transpose, abelian-lattice and primitive-sign calculations pass the present targeted check.** The resolution-generation paragraph needs an actual additional hypothesis, with a concrete counterexample to its unrestricted product-family wording given below. The stable-family definition must name its allowed class of morphisms. Both can be repaired locally without changing the proved seed formula. After those changes and the announced source-convention repairs, a short recheck should suffice for this local mathematical gate. This is not a completeness or whole-tome verdict.

## Required revisions

### R1 — Major: resolution domains must belong to the allowed category

**Place:** unnumbered paragraph beginning “For a family of varieties closed under products,” immediately after `thm:seed-extension`, before the cohomological-comparison section.

**Problem:** existence of degree-one smooth projective resolutions in the ambient world does not make their pushforwards available in an arbitrarily chosen product-closed family. The asserted equality between the smallest stable theory and the image of the cycle map therefore needs a category hypothesis.

**Counterexample to the literal broad scope:** Let A be a polarized complex abelian variety of dimension g>=2, and take as objects only A^n for n>=0, with all geometric morphisms between these objects. This family is closed under products. Every integral complex subvariety has a smooth projective resolution, but those resolutions need not be objects of the family. Starting from units, pullback preserves codimension, multiplication adds codimensions, and pushforward between A^m and A^n changes codimension by g(n-m). External products and graph operations also preserve the property “codimension is a multiple of g.” Thus every generated class has codimension divisible by g. A nonzero polarization divisor on A has codimension one and lies in the image of the cycle map, but cannot lie in that generated theory. The primitive grading obstruction is exact and needs no unproved assertion about all morphisms of abelian varieties.

**Repair:** State the assertion on the category of all smooth projective k-varieties, with the displayed resolution hypothesis, or require the chosen family to contain a smooth projective degree-one resolution of every integral subvariety of each of its objects, together with the resulting maps. Then prove both inclusions in a sentence each: units and the allowed geometric operations preserve cycle classes; the resolution map pushes its unit to each integral fundamental class, and coefficient-linear closure gives the entire cycle-map image. Specify that “image” includes the coefficient extension used by the Weil realization.

**Outcome at this reading:** open editorial correction; mathematically resolved by the stated hypothesis repair. This is a scope error in the current paragraph, not a disproof of the all-smooth-projective statement.

### R2 — Medium: define the class of maps in “stable”

**Place:** `thm:seed-extension`, its opening hypothesis and the sentence “Here stable includes multiplication and the geometric pullbacks and pushforwards”; also the preceding unnumbered converse paragraph after `prop:coordinate-closure`.

**Problem:** the preceding proposition concerns only finite-set coordinate maps, whereas the seed theorem's conclusion refers to geometric maps without specifying whether this means the same maps or every morphism between powers. Its hypotheses mention structural graph classes only. The proof composes with the graph of every allowed map; that graph must belong to C.

**Repair:** Define an allowed category of maps before the theorem. For the finite-set version, replace “geometric” by “finite-set coordinate” throughout. For a larger geometric category, require C to contain the graph and transposed-graph classes of every allowed morphism, with the expected product closure. If “stable subtheory” is defined to mean unital and closed under all those geometric pushforwards, graph containment follows by applying the graph morphism to the unit, but this implication and the available graph morphism must be stated. The formula and proof then work as written.

**Why the distinction matters:** for a CM elliptic curve E, the even tautological cohomology algebra generated on E^n by point classes and pairwise diagonals is stable under finite-set operations. On E^2 its mixed divisor line acts on H^1(E) by scalar multiples of the identity. Pulling the diagonal back along `(id,i)` produces the graph of a non-scalar CM endomorphism, which is not in that mixed line. Coordinate stability alone therefore does not imply stability under arbitrary geometric endomorphisms.

**Outcome at this reading:** definition/scope clarification required; no failure of the explicitly restricted seed formula is found.

### R3 — Minor: make the primitive intersection calculation type-exact

**Place:** proof of `cor:primitive-intersection-sign`.

The inference from disjoint algebraically equivalent fibres proves vanishing of the numerical/cohomological self-intersection, which is all this counterexample needs. If `F_1^2=F_2^2=0` is intended as an equality in integral Chow rather than numerical classes, give the equally short stronger justification: each fibre has trivial normal line bundle, so the self-intersection formula gives zero in CH^2. Replace `F_1F_2=1` by `deg(F_1F_2)=1`, or write its cycle class as `[0,0]`. This prevents a point class from being identified with a scalar without naming the degree map.

The sign, primitivity, nonzero class, ampleness and optional positive multiple of the polarization are otherwise correct. The normal-bundle argument works in every characteristic, although the counterexample only needs one field.

### R4 — Minor: tensor conventions in the reconstruction proposition

**Place:** `prop:finite-set-reconstruction` and the transition from abstract trace algebras to the geometry of powers of X.

The general trace-adjoint proposition permits odd trace degrees, while the subsequent geometry has even trace degrees. State that the tensor/finite-set arguments use the Koszul symmetry and even geometric traces, or explicitly specify the graded tensor trace convention for the abstract version. Kock's cited ordinary Frobenius formulation should not silently be treated as an arbitrary odd-trace theorem. With the geometric even-trace convention already mentioned earlier in the chapter, the formulas used here are consistent; the requested sentence removes an avoidable ambiguity.

## Anticipated source-convention revisions

The parent reports that Milne locators and the explicit relation between the Weil pairing and the first Chern class are being revised. This report does not count those pending items as already resolved.

- At `eq:abelian-exterior`, `prop:abelian-exterior-push`, and the Hom-injectivity paragraph, the actual 2008 version and statement/page locators must agree; the mathematical use is the torsion-free integral exterior algebra and injectivity only, not the Tate fullness theorem.
- At `eq:mixed-divisors` and the preceding divisor paragraph, state the chosen sign `c_1(L)=-e_L` if that is the convention supported by the exact source. Self-duality of phi_L and alternation of its Tate form remain compatible regardless, but their identification must carry the declared sign.
- At `cor:primitive-intersection-sign`, attribution to the specific 2026 display depends on the source worker's original-page comparison. This referee independently establishes the formula counterexample, but has not opened that 2026 source in this pass. It must remain a bounded displayed-sign correction, as the chapter already says, not a refutation of an adjoining general theorem.

## Verified mathematical points

### Correspondence degrees and graded signs

`eq:kernel-action` has the correct degree/twist shift: codimension d_X+r followed by integration over X changes degree by 2r and twist by r. A forward graph has degree d_Y-d_X, and its transpose has degree zero. The change to “later kernel on the left” for arbitrary homogeneous cohomological kernels is stated explicitly; the original order in the Chow formula is harmless because its classes are even. Factor interchange and reversal of two kernels give the factor `(-1)^(|u||v|)` in `eq:transpose-composition`. Moving b past u in the common product integral gives `(-1)^(|u||b|)` in `eq:transpose-adjunction`. The even trace dimensions remove any further integration-parity correction. No equality of realized operators is substituted for equality of cycle kernels.

### Trace adjoint

For `prop:trace-adjoint`, the functional representing f_!a has degree D_A-|a|, hence its representing element has degree |a|+D_B-D_A. The left projection formula follows by testing against c. Two swaps in the right projection formula contribute `|b||a|+|b|(|a|+delta)=delta|b|` modulo two. Composition follows from the trace identity with the correct variance. The statement concerning an injective trace pairing correctly separates existence from uniqueness; the subsequent projective-domain lift is valid degreewise because the graded pieces are direct summands of the finite projective domain.

`ex:cartesian-trace-exchange` is correct in the category whose morphism consists of a unital algebra pullback together with its determined trace adjoint. Every displayed arrow is an isomorphism there, the square commutes, and either path has the same source/target trace ratio. The two base-change composites nevertheless have ratios one and two. It would be helpful to name this category once, but no computational error is present.

### Finite-set and seed operations

The variance in `ex:partition-singleton` is correct: a set map I->J induces a partition map Pi(J)->Pi(I), then a pullback on function algebras B_I->B_J. Fibre summation is its trace adjoint. Empty and singleton values are Q and the two-point algebra has dimension two, so external-product reconstruction fails without its explicit hypothesis.

The dual-number coproduct, counits, coassociativity and kernel matrix in `ex:dual-number-kernels` are correct. In particular mu Delta is not the identity.

The identity `p_*(alpha d_*1)=d^*alpha` in `prop:coordinate-closure` uses only the projection formula and p d=id. Factorization of finite-set maps supplies all coordinate operations. External products, kernel actions and composition then follow by pull–multiply–push. The nonvacuous target is C, as stated.

Subject to R2, `thm:seed-extension` has the correct minimality proof. Disjoint input tuples avoid inadvertently treating repeated occurrences of a seed as a linear operation. With even kernels, an inhomogeneous seed causes no crossing sign. With graded kernels and homogeneous seeds, homogeneous decomposition leaves only scalar signs, which the span absorbs. Multiplication by a base element is incorporated into the output kernel. Closure under coordinate operations and multiplication also gives actions by kernels of the enlarged family itself.

### Topos comparisons

The supplied original-language SGA 4, Exposé V text was reopened at Corollaries 3.3–3.5, Proposition 4.3, Corollary 4.5 and Proposition 4.9. The chapter retains their actual scopes: limit over coverings versus one cover, lower-presheaf vanishing range, all topos objects for intrinsic flasqueness, and the inverse-image condition on chosen generating families. The regular C_2-object example and the noninjective Z example are correct. The underlying-module cohomology assertion does not falsely require the forgetful functor to preserve injectivity.

### Abelian classes and lattices

`prop:abelian-exterior-push` has the correct complementary exponent and target twist `-h+(h-g)=-g`. In `prop:abelian-image-recognition`, dimension drop forces proper cycle pushforward of the unit to vanish. In the generically finite case the fundamental class determines the rational image via the annihilator of its decomposable top wedge. This remains valid in dimension zero. The two degree-ell^2 isogenies have the same pushed unit and different Tate-image sublattices; the prime-to-two multiplications distinguish total degree from a two-adic index. The graph-recognition paragraph recovers the linear map first and uses only Hom injectivity to recover the homomorphism. The quotient argument for equal rational Tate subspaces of abelian subvarieties is sound.

### Primitive sign

`eq:primitive-signed-form` has sign `(-1)^r` for codimension-r algebraic primitive classes under the ordinary intersection convention. For D=F_1-F_2, L D=0 and D^2=-2. The sign correction gives +2, while applying the signed form to nonprimitive L gives -2. This tests both the sign and the primitive hypothesis. No general standard conjecture is inferred from the example.

## Check classification

Record this as a current-run targeted proof/referee check by a separate same-model worker. It is not a fresh independent re-proof for every result because the exposure list above includes inherited derivations. The primitive-sign statement has its separate statement-only re-proof record. The original source diagnosis for the 2026 display and the forthcoming layout check must remain separate events.
