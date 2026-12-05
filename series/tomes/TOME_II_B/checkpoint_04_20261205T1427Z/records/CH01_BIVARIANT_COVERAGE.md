# Chapter 1: bivariant reconstruction and morphism coverage

Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode, `TOME_II_B/recent_sources`.
Audit date: 5 December 2026. This is a source comparison and a completed derivation with explicit definitions; it is **not** a new statement-only independent reproof. The source and current chapter had been opened before this completion was written.

## 1. Coverage verdict

The chapter snapshot inspected here does **not yet cover the full indexed categorical-equivalence assertion**. Its `prop:finite-set-reconstruction` states object reconstruction and identifies the structural pullbacks and adjoint pushforwards. It does not define morphisms of the systems or prove full faithfulness on the indexed bivariant adjoint pairs. A citation to Kock's finite-set universal property does not by itself specify this different morphism category.

A short, valid completion is available: define a system morphism by a tensor-compatible natural family of algebra pullbacks, and pair each component with its trace adjoint. The adjoints commute with the structural pushforwards by taking adjoints of the pullback naturality square. With these definitions, evaluation on one factor is fully faithful and essentially surjective. A complete proof appears below. It must be printed, or explicitly incorporated into the chapter's theorem, before the indexed result is marked fully covered.

The inspected chapter was `chapters/01_correspondences.tex`, SHA-256 `eae9aefdee29503483128e3cdb9f9019b61e333cd3635415a36603adfd2e4860`. The existing theorem's printed target was `prop:finite-set-reconstruction`, lines 200–215 at that snapshot. Later root edits may change the line numbers and hash.

## 2. Exact inventory rows and duplicate evidence

| Row or candidate | Exact source identity | Current printed target | Disposition in this audit |
| --- | --- | --- | --- |
| `IDX-05510` | `E:RESEARCH_SA05:c:bivariant-equivalence`; library 442.109; indexed original locator `part_c.tex:1765–1779` | `prop:finite-set-reconstruction` supplies only the object portion; `prop:trace-adjoint` supplies the adjoint mechanism; `prop:correspondence-category` is the existing target for composition/identity | Full categorical coverage remains pending until system morphisms and full faithfulness are printed. |
| `IDX-07923` | `E:VOL_III_A_MOTIVES_papers:thm-chow-bivariant-equivalence`; library 453.20; supplied paper lines 1253–1266 | Same partial targets | Exact duplicate theorem core and proof; recommended alias to IDX-05510 after the completed assertion receives its printed target. No merge was applied by this worker. |
| `ADD-952c685b03622ba6` | Definition `def-chow-bivariant-def`, supplied paper lines 1236–1250; candidate `STMT-952c685b03622ba6` | No complete explicit definition printed in the inspected chapter | Needs an explicit definition target, proposed `def:special-bivariant-system`, including its morphism clause. |
| `STMT-2b7a5221d93c0e32` | Canonical-paper theorem candidate at line 1253, mapped to IDX-05510 | Same partial target | This is an occurrence/crosswalk of the theorem, not a third independent theorem. |

The supplied paper is
`source/volumes/VOL_III_A_MOTIVES/papers/chow_relations/VOL_III_A_MOTIVES_papers_chow_relations.tex`.

Direct comparison of the two objects in `source/index/LIBRARY_UNITS.jsonl` establishes:

- Their proof strings are **byte-identical**, 2,603 characters, SHA-256 `8408a27420fdb5c1fa96485b988894b5ce9a9f220b648106b015e376e0a0c1cb`.
- The canonical library statement adds a clarification of the usable system/morphism structure and then ends with the **exact complete statement** of the duplicate.
- The duplicate has `same_as = E:RESEARCH_SA05:c:bivariant-equivalence`.
- The generated merge record correctly warns that the separate survivor column is blank. The documentary equality and alias can be recorded without pretending that the blank field was populated or that a mathematical review had already occurred.

The original SA05 file is not supplied under its exact indexed origin. This audit therefore uses the preserved library statement/proof and the supplied canonical paper. It does not claim to have opened the absent original path.

## 3. What the cleanup and Stacks records establish

The canonical cleanup record says that the complete formal category specification was absent from the **extracted units** and retains that limitation. The full supplied paper now available here does contain a definition at lines 1236–1250: perfect product traces, coherent external-product identifications, both finite-set maps, product-square exchange, and bivariant adjoint pairs. Thus it would be inaccurate to say that no definition exists anywhere in the supplied archive. The remaining editorial task is to print that structure precisely, especially what its morphism compatibilities mean.

The paper's phrase “corresponding pullback and pushforward compatibilities” is made explicit below as two same-variance naturality identities. It must not be silently expanded to cross-variance naturality or preservation of the diagonal by pullback. Those stronger conditions are false for allowed bivariant pairs.

The indexed Stacks-integration object records `origin = known`, `as_tag = 02EM`, `beside = 0FGS`, `relation = new`, and an empty official-tags list. These are inherited placement fields, not an independent proof or a novelty verdict. The opened official Tag 0FGS is *Classical Weil cohomology theories*, §45.7. It supplies Poincaré-dual adjoints and projection/functoriality in Lemma 45.7.1, product traces in Lemma 45.7.5, projection integration in Lemma 45.7.6, and the diagonal calculation in Lemma 45.7.7. It does not print this exact equivalence with bivariant adjoint-pair morphisms. No official-tag identity for the full theorem is established by the inherited `beside` field.

Kock's short notes supply the finite-set symmetric-monoidal universal property in Theorem 3.3.11 and the Frobenius comultiplication in Proposition 2.4.10. However, Kock's **Frobenius algebra homomorphism** in §2.4.17 preserves both algebra and coalgebra structures, and Lemma 2.4.18 says such a morphism is invertible. That is not the bivariant morphism category used by the indexed theorem, which includes noninvertible algebra pullbacks and their separate adjoints. The distinction must remain explicit.

## 4. Minimal precise definitions for the completion

Fix a characteristic-zero coefficient field k. Use graded vector spaces with the Koszul symmetry. Every object below has a specified perfect homogeneous trace of even degree. If the terminology “top degree D” is used, retain the corresponding concentration in degrees 0 through D; the proof itself only needs finiteness, perfectness, and even trace degree.

### 4.1 Frobenius objects with bivariant adjoint-pair morphisms

An object is a finite-dimensional graded-commutative unital k-algebra A with a chosen perfect trace κ_A of degree −D_A, where D_A is even. The trace is actual object data; it is not identified with a scalar multiple.

A morphism from A to B is a pair `(f*, f!)`, where

\[
 f^*:B\longrightarrow A
\]

is a degree-zero unital graded algebra map and f!:A→B is its unique trace adjoint:

\[
 \kappa_B(b f_!a)=\kappa_A(f^*b\,a).
 \tag{M1}
\]

Its degree is D_B−D_A, hence even. For A→B→C, pullbacks compose as f* g* and pushforwards as g! f!. Identity pairs are the two identity maps. Neither f!1=1 nor κ_A f*=κ_B is required. In particular this is not the ordinary category of trace-preserving Frobenius homomorphisms.

### 4.2 Systems and their morphisms

A special gauged system S has finite-dimensional graded-commutative algebras S(I), indexed by finite sets; S(∅)=k with trace id; one even integer D_S; and traces κ_I of degree −D_S|I|, with perfect pairings. It has coherent unital symmetric external-product algebra isomorphisms

\[
 S(I)\otimes S(J)\xrightarrow{\sim}S(I\sqcup J)
\]

whose traces are the product traces. A map α:I→J gives a degree-zero unital algebra map α_S*:S(I)→S(J), functorial in α and compatible with the external products and their unit. Its reverse map α_{S!} is its trace adjoint, of degree D_S(|I|−|J|). Product-square exchange is retained; no arbitrary self-intersection exchange is asserted. In the reconstruction below this particular exchange is a consequence of the tensor description.

A morphism F:S→T is a family of degree-zero unital algebra maps

\[
 F_I^*:T(I)\longrightarrow S(I)
\]

compatible with the external products, with F_∅*=id, and satisfying, for every α:I→J,

\[
 \alpha_S^*F_I^*=F_J^*\alpha_T^*.
 \tag{M2}
\]

Pair F_I* with its trace adjoint F_{I!}:S(I)→T(I). The corresponding pushforward naturality is

\[
 F_{I!}\alpha_{S!}=\alpha_{T!}F_{J!}.
 \tag{M3}
\]

It follows from (M2) by adjunction and is not an extra restriction. Likewise the adjoints are tensor compatible, as proved below. We do **not** require F* to commute with structural pushforwards or F! to commute with structural pullbacks. These are cross-variance conditions and define a smaller, different category.

This specifies precisely the compatibility used in the supplied theorem proof. It must not be advertised as an equivalence for every possible stronger interpretation of “morphism of a bivariant functor.”

## 5. Completed theorem and proof

**Theorem, proposed printed target `thm:special-bivariant-equivalence`.** With the definitions above, evaluation on a singleton is an equivalence from special gauged systems with these bivariant morphisms to finite-dimensional graded-commutative Frobenius algebras with even trace degree and bivariant adjoint-pair morphisms. In particular,

\[
 \operatorname{Hom}_{\mathrm{Sys}_{\mathrm{biv}}}(S,T)
 \simeq
 \operatorname{Hom}_{\mathrm{grAlg},1}(T(1),S(1))
 \simeq
 \operatorname{Hom}_{\mathrm{Frob}_{\mathrm{biv}}}(S(1),T(1)).
 \tag{M4}
\]

The singleton diagonal coevaluation is determined by the trace, so recording it as additional object data does not alter this equivalence. No diagonal-preservation condition is added to the morphisms.

### 5.1 Construction from one algebra

Given A, put S_A(I)=A^{⊗I}, with product trace and the canonical coherent external identifications. For α:I→J, define α* by multiplying all factors in each fibre α^{-1}(j), using the unit in an empty fibre. Use the Koszul permutation when placing the input factors into those fibres. Graded commutativity and associativity make the result independent of the choices of fibre ordering and make these pullbacks functorial. They are unital algebra maps and respect disjoint unions.

Perfectness of the product pairing gives a unique α_!, its trace adjoint. Adjoints of compositions give contravariant functoriality. The projection formula follows by testing both sides against an arbitrary class and using multiplicativity of α*. Its two product-order variants agree without an extra degree-shift sign here because D_A is even. Tensor compatibility follows from product traces and even adjoint degrees.

The unit map k→A has adjoint κ_A. The fold map A⊗A→A is multiplication, and its adjoint is the Frobenius comultiplication δ_A. In particular Δ_A=δ_A(1) is the coevaluation class whose kernel action is the identity. Existence and uniqueness are consequences of the perfect pairing.

Product-square exchange is checked on tensors. Integration of an omitted factor is its trace, while a pullback on the retained factors acts only on those factors; they commute. The same computation after taking adjoints supplies the corresponding paired identity. This is the exchange used in correspondence composition. A diagonal self-pullback is a different square and can contain its Euler self-intersection.

Thus every Frobenius object supplies a system: this proves essential surjectivity, not just uniqueness of a pre-existing system.

### 5.2 Reconstruction of an existing system

Coherent specialness identifies S(I) with S(1)^{⊗I}. The inclusion of a summand I→I⊔J is id_I disjoint-union the map ∅→J. Therefore compatibility with the external-product unit forces its pullback to be the canonical insertion of units in the J-factors. In particular the two inclusions into a two-element set give a↦a⊗1 and a↦1⊗a.

The fold pullback is an algebra map whose composites with both those inclusions are the identity. Multiplicativity consequently forces a⊗b↦ab. Every finite-set map is built from such folds, unit insertions and permutations. Hence every structural pullback is the fibrewise product already constructed from S(1). Every structural pushforward is then forced by its trace adjointness. Product traces force κ_I=κ_1^{⊗I}. This gives a coherent isomorphism S≅S_{S(1)}.

### 5.3 Extension and uniqueness on morphisms

Let f*:B→A be any degree-zero unital graded algebra map and let f! be its trace adjoint. Define

\[
 F_I^*=(f^*)^{\otimes I},\qquad
 F_{I!}=(f_!)^{\otimes I}.
 \tag{M5}
\]

The first maps commute with fibrewise multiplication, because f* preserves multiplication and the unit. Degree zero makes them commute with the Koszul symmetries. Thus they satisfy (M2), including empty fibres and the empty set.

To check that the second maps really are the adjoints of the first, test on homogeneous elementary tensors b_1⊗⋯⊗b_n and a_1⊗⋯⊗a_n. The product pairing on the B-side contributes the sign

\[
 (-1)^{\sum_{i>j}|b_i||a_j|},
\]

because |f!a_j|≡|a_j| modulo two. The A-side contributes the same sign because f* has degree zero. The remaining scalar equality is the product of the n one-factor equalities (M1). Linearity and perfectness prove (M5). This is where the even trace-degree difference is used; no unrecorded tensor convention is necessary.

Taking adjoints of (M2) now gives exactly (M3), with no cross-variance assertion. All system-morphism axioms hold. Conversely, external-product compatibility forces any system pullback family to be the tensor powers of its singleton component. Its adjoints are unique, so the entire pair is determined by that component. This proves both fullness and faithfulness, and also the hom-set bijections (M4).

Composition is respected because the adjoint of f*g* is g!f!, and all of these extensions are tensor compatible. Combined with the preceding object construction this proves the equivalence.

### 5.4 Geometric realization and correspondence composition

For a fixed smooth projective connected variety X in a Weil theory, S(I)=H^*(X^I) has D_S=2 dim X. Künneth provides the specified external identifications; Poincaré duality supplies perfectness; the product trace and projection formula supply the structural adjoints. The geometric map attached to α:I→J is X^J→X^I, so its two variances agree with the displayed system maps. This realizes the geometric clause of the indexed theorem.

Kernel composition is contraction over the shared factor. The product-square exchange just checked and the projection formula turn both triple parenthesizations into one integral with the ordered three kernels. The diagonal coevaluation is the identity by perfect duality. For the chapter's kernel-left action, the later kernel is written on the left. This clause can reuse `prop:correspondence-category` after the abstract system definition has been printed; it does not require unrestricted Cartesian exchange.

## 6. Necessary exclusions and decisive controls

Take A=k[t]/(t²), |t|=2, with κ_A(t)=1 and κ_A(1)=0. Give the same algebra B the trace κ_B=κ_A/c for c≠0. The identity algebra pullback f*:B→A has adjoint f!=c id. This is the chapter's existing trace-gauge example expressed on all powers, not a new geometric theorem.

The corresponding system adjoints are F_{I!}=c^{|I|}id. The comultiplications obey δ_B=cδ_A. Consequently the **correct** naturality identity for the fold is

\[
 (f_!\otimes f_!)\delta_A=\delta_B f_!
 =c^2\delta_A.
\]

When c≠1, the following extra requirements all fail:

- f! preserves the unit;
- f* preserves the trace;
- (f*⊗f*)Δ_B=Δ_A;
- f* commutes with the structural comultiplications;
- f! commutes with the structural multiplications.

These are not missing conditions to impose. They would change the intended category and invalidate fullness onto the allowed bivariant pairs. The correct relation obtained by applying the fold identity to the unit is `(f!⊗f!)Δ_A=δ_B(f!1_A)`, not preservation of coevaluation.

For an explicit noninvertible permitted pullback, take f*(t)=0. With the same traces its adjoint has matrix diag(0,c) in the basis (1,t). Thus the indexed bivariant category is not Kock's groupoid of Frobenius algebra homomorphisms.

The exact script `code/bivariant_morphism_checks.py` verifies this more generally for f*(t)=λt. It computes the adjoint as diag(cλ,c), includes λ=0, and tests every map of finite sets of source and target sizes 0 through 3. There are 60 such maps and 12 pairs (c,λ), hence 720 map/parameter cases. Pullback naturality, adjoint pushforward naturality, trace compatibility, tensor compatibility, and degree shifts all pass. For c=2, λ=1, the deliberately stronger cross-variance and diagonal-preservation conditions fail as predicted. Output is `records/CH01_BIVARIANT_MORPHISM_TEST.json`.

This finite test controls the interpretation of the morphisms. The theorem is proved by the general argument in §5, not by extrapolating these cases.

## 7. Minimal integration and inventory recommendation

Print the following before assigning complete coverage to IDX-05510:

1. A definition of special gauged systems with fixed traces, coherent product identifications, even trace degree, the two structural variances, and product-square-only exchange. Proposed target: `def:special-bivariant-system`. This should also cover ADD-952c685b03622ba6.
2. The two precise morphism identities (M2) and (M3), with a statement that only the second is derived from the first by adjunction; no cross-variance condition is intended.
3. The full categorical equivalence, including construction on objects and extension/uniqueness on morphisms. Proposed target: `thm:special-bivariant-equivalence`. It may instead be an explicit extension of `prop:finite-set-reconstruction`, but the printed statement must then actually include full faithfulness and the specified morphism category.
4. The trace-gauge control showing why preserving coevaluation is not a morphism axiom. This can refer to the chapter's existing gauge example and print the fold equation above.

After those additions and their root check, both indexed theorem occurrences can point to the same complete theorem, with IDX-07923 explicitly recorded as the duplicate alias of IDX-05510. The extra definition keeps its own inventory row and printed definition target. This audit has not edited the master inventory, performed the alias merge, or certified the presently omitted material as printed.

The derivation is a completion of the existing source's intended category using classical tensor/duality arguments. It is not marked mathematically new. No separate independent same-model reproof of this new completion is claimed; the root must distinguish it from the earlier statement-only closure proof if applying an independent-check gate.

## References and inspected scope

Kock, J. (n.d.). *Frobenius algebras and 2D topological quantum field theories: Short version*. §2.4, especially Proposition 2.4.10 and §§2.4.17–2.4.18; Theorem 3.3.11. https://mat.uab.cat/~kock/TQFT/FS.pdf . Primary web references opened in this run: `turn814458472view0`, `turn175242901view0`.

The Stacks Project Authors. (2026). *Classical Weil cohomology theories*, §45.7, Tag 0FGS, Lemmas 45.7.1 and 45.7.5–45.7.7. https://stacks.math.columbia.edu/tag/0FGS . Primary web reference: `turn743544754view0`.

The supplied indexed theorem/proof, cleanup records, canonical-paper definition/theorem, crosswalk, and duplicate map were read at the exact identifiers listed above. Their inherited check records are provenance, not substituted for this run's mathematical argument.
