# Bivariant theorem — comparison after the statement-only reproof

## Result and scope

**Result:** The printed theorem at label **thm:special-bivariant-equivalence** is mathematically supported by the completed independent derivation. No incorrect identity, missing substantive hypothesis, or unproved categorical extension was found under the printed definition. The source-proof comparison confirms that the chapter makes several formerly compressed conventions explicit, notably external-product algebra isomorphisms, object-specific even trace dimensions, and same-variance naturality.

The explicit purity convention appears earlier in the chapter with wording local to its section. The theorem's phrase “smooth projective variety” has its usual pure-dimensional meaning, so this is not a counterexample to the theorem. If the editor intends “variety” to include arbitrary disconnected smooth projective schemes, repeating “of pure dimension” in the theorem would remove a possible scope ambiguity. This is the only suggested local wording clarification. The comparison agent has **not edited the chapter**.

This comparison reads the saved independent proof, the specified printed insertion and its immediately relevant conventions, the root's pre-comparison derivation, and the canonical source's bivariant statement/proof. It does not certify external bibliographic locators, and it does not extend the check to the later partition or mixed-tensor theorems.

## 1. Exposure chronology

The comparison uses the same inherited model as the independent proof: the parent identified it as GPT-6 Astra (OpenAI), ChatGPT Pro mode; the inherited developer context names ChatGPT, GPT-6 Astra Pro. No model override was made. An exact build identifier and a separately reportable reasoning-effort setting are not exposed.

1. The statement-only record was completed without opening a chapter, source proof, derivation, audit, or literature treatment. Its saved receipt was **2026-12-05 12:12:30 UTC**.
2. The parent accepted that record and explicitly authorized this comparison.
3. The first comparison-stage clock reading was **2026-12-05 12:14:53 UTC**. The first content reads then exposed the printed chapter's lines 45–439 and the root's 19-line pre-comparison derivation.
4. A file-name search identified the canonical chow_relations source. A targeted search exposed matching lines, and the agent then read its lines 1230–1269 in full. No external publication was opened.
5. The inline checks made before comparison were copied into a reproducible script and executed. The JSON record gives **2026-12-05T12:16:17.920912+00:00** as its run time. This was reproduction of the previously specified checks, not a new source-inspired search for counterexamples.
6. At **2026-12-05 12:16:26 UTC**, the chapter hash was still the same as the snapshot used for the line references below.
7. This comparison record was then saved. The original statement-only proof was not revised after source exposure.

## 2. Snapshot identities

Paths in the table are relative to the workspace root, except where the bundle prefix is displayed explicitly. Line references below refer to these exact snapshots.

| File | SHA-256 | Bytes |
|---|---|---:|
| TOME_II_B/records/derivations/bivariant_statement_only.md | 8ef6fe6619497be26ae28cc3bb0a0ad92f4cf7fcaa41f1e31daa168f00422f3e | 30,636 |
| TOME_II_B/chapters/01_correspondences.tex | efbca4196cc52f4c113dcfb63370c84efbfb49513c7560c6dbfbbb6110181be3 | 52,178 |
| TOME_II_B/records/derivations/bivariant_root_before_comparison.md | 9778d56bd565412dfbb06d785041797e0d1a37bdcf106f4b4a7fefc0a68a953e | 5,378 |
| source/volumes/VOL_III_A_MOTIVES/papers/chow_relations/VOL_III_A_MOTIVES_papers_chow_relations.tex | aefb6e9e1fce0fa7f3995fcf1b3dc6b0b5298ed7b3405b2bbb0f9e1e7272942c | 111,946 |
| TOME_II_B/code/bivariant_independent_checks.py | 62b98a8b4c16106e4ca5588a866ab8e82b64cbfc7d5e2ef822fc32b5c5d9aea2 | 8,448 |
| TOME_II_B/records/BIVARIANT_INDEPENDENT_CHECKS.json | b1e50c69deb077a4d22e4fd449681b065cf1af385c48f4d6a85e33a56f9e7b5f | 6,143 |

The statement-only hash agrees with the receipt transmitted before the parent opened that proof. This is the checkable boundary between the independent derivation and the subsequent comparison.

## 3. Printed hypotheses and categorical scope

| Printed location | Finding | Comparison with independent proof |
|---|---|---|
| Lines 306–309, immediately before def:special-bivariant-system | The theorem works over a characteristic-zero field and the adjoint is not required to preserve the unit. | Matches Sections 1 and 5 of the independent record. No hidden unit condition is imposed on the covariant map. |
| Lines 313–319, def:special-bivariant-system | Finite dimensionality, a degree-zero unit, an object-specific even integer \(D_{\mathcal A}\), perfect traces of degree \(-D_{\mathcal A}|I|\), and the identity empty trace are explicit. | Supplies every finiteness and parity hypothesis used for duality and tensor adjoints. |
| Lines 317–319, def:special-bivariant-system | The external-product maps are explicitly **algebra isomorphisms**, compatible with units, product traces, and Koszul symmetry. | This excludes the vector-space-only diagnostic in independent Section 11. That diagnostic does not contradict the chapter. |
| Lines 321–327, def:special-bivariant-system | Pullbacks are degree-zero unital maps, their reverse maps are trace adjoints, and exchange concerns product squares with a projection on an omitted factor. | Exactly the scope proved in independent Sections 2–4. No arbitrary self-intersection exchange is assumed. |
| Lines 330–342, equations eq:bivariant-pull-naturality and eq:bivariant-push-naturality | The first square compares pullbacks with pullbacks; the second compares adjoints with structural pushforwards. Cross-variance compatibility is expressly excluded. | Exact agreement with independent equations (18)–(20). Taking adjoints proves the second square. |
| Lines 315–316 and 349–351, together with lines 149–154, prop:trace-adjoint | Trace dimension is allowed to vary with the object. The adjoint degree is \(D_B-D_A\). | On \(n\) factors the degree is \(n(D_B-D_A)\). This need not be zero, but is even. The printed tensor formula therefore remains valid for variable trace dimension. |
| Lines 113–125 and 412–417 | Homogeneous cohomological kernels use the later kernel on the left. The older cycle formula at lines 68–71 has the opposite written product order only for even cycle classes. | Consistent: the two orders agree for cycle classes. The independent odd-kernel control confirms that the later-left instruction is necessary outside the even case. |
| Lines 50–58 and 359–360 | The earlier geometric section requires smooth projective pure-dimensional varieties; the theorem uses the term smooth projective variety and \(D=2\dim X\). | Correct for the usual notion of variety. A local repetition of purity would clarify the scope if the book permits disconnected schemes of mixed dimension under that term. |

The displayed Hom-set assertion at lines 353–355 is therefore about all degree-zero unital graded-algebra maps in the indicated reverse direction. It does not silently replace those maps by trace-preserving maps or by maps preserving both multiplication and comultiplication.

## 4. Proof comparison, step by step

### 4.1 Construction of a system

**Printed lines 370–381; independent Sections 2–3. Confirmed.**

The printed proof uses the tensor-power algebra, product trace, and multiplication along fibers, with unit insertion for empty fibers. Formula (11) in the independent proof spells out the Koszul sign for the grouping permutation. It confirms the printed assertion that the result does not depend on the ordering within a fiber.

The printed use of prop:trace-adjoint at lines 375–376 correctly obtains contravariant functoriality and the projection formula. Equation eq:ordinary-tensor-trace, printed at lines 201–204, has no sign in this application because all relative trace degrees are even. The product-square exchange at lines 378–380 is integration in an omitted tensor factor commuting with a map on retained factors. This is precisely independent equation (13), restricted to the product squares required by the definition.

No self-intersection identity is used. In particular, the proof does not infer multiplication followed by its adjoint to be the identity. Independent Section 10 gives a valid Frobenius algebra for which that additional identity fails.

### 4.2 Uniqueness of the reconstructed object

**Printed lines 383–393; independent Section 4. Confirmed.**

The proof properly derives the singleton inclusions from the external-product compatibility and the empty-set map. It then identifies fold pullback with the given algebra multiplication by using
\[
(a\otimes1)(1\otimes b)=a\otimes b.
\]
This step genuinely needs the algebra-isomorphism condition at lines 317–319; that condition is present.

The statement that every finite-set map factors through folds, inclusions, and permutations suffices. Alternatively, independent equations (15)–(16) recover any map directly from the singleton factor inclusions. Both arguments force exactly the same fiberwise product.

Coherence and product traces make the reconstructed identifications trace-preserving, so uniqueness of adjoints forces the structural pushforwards. No extra choice of coalgebra maps or diagonal remains.

### 4.3 Morphisms, extension, and full faithfulness

**Printed lines 395–410; independent Section 5. Confirmed.**

The printed proof establishes the substantive extension assertion, rather than assuming it: a singleton algebra map extends by tensor powers; multiplication, unit preservation, and degree zero give structural pullback naturality and symmetry compatibility.

The tensor adjoint is correctly computed at lines 399–404. With the printed left-test convention, both pairing calculations have sign
\[
(-1)^{\sum_{i>j}|b_i||a_j|}.
\]
Since \(D_B-D_A\) is even, applying the adjoint does not change \(|a_j|\) modulo two. Hence the displayed signs agree even when \(D_A\ne D_B\). There is no missing constant or degree-dependent sign in this even-trace category.

Taking adjoints gives exactly the printed pushforward-naturality equation, not an excluded cross-variance equation. Tensor compatibility determines all pullbacks from the singleton map, and perfectness determines all adjoints. The composition order at line 410, namely that the adjoint of \(f^*g^*\) is \(g_!f_!\), is correct.

### 4.4 Diagonal, action, and composition

**Printed lines 412–417; independent Sections 6–7. Confirmed, with compressed signs expanded in the independent record.**

For the kernel-left action, the assertion that \(\Delta=\mu_!(1)\) acts identically is correct. If \(\kappa(e_i e^j)=\delta_i^j\), the actual tensor is
\[
\Delta=\sum_i(-1)^{|e_i|}e_i\otimes e^i.
\]
The independent proof checks that this satisfies both the adjunction equation and the kernel identity, and gives the equivalent expression \(\sum_i e^i\otimes e_i\).

The printed triple-integral argument is valid because the kernels remain in the same later-to-earlier order in both parenthesizations. Projection formula and product-square exchange move the integrations without swapping the odd kernels. Thus no unrecorded sign appears.

The independent proof additionally identifies kernels with graded linear operators, with the necessary degree shift and the signed inverse \(T\mapsto(\mathrm{id}\otimes T)\Delta\). This supplies a second proof of associativity and the unit. That argument is legitimate for the finite-dimensional Frobenius algebras here. It would not by itself prove equality of Chow kernels, a distinction the chapter already makes explicitly at lines 84–88.

The absence of a full basis expansion in the short printed paragraph is proof compression, not a discovered mathematical gap. The reproducible controls below verify the nontrivial signs.

### 4.5 Gauge example and noninvertible maps

**Printed lines 423–437; independent Section 8. Confirmed.**

The printed example uses \(\kappa_B=\kappa_A/c\), while the independent proof uses \(\kappa_B=c\kappa_A\). These are the same family with reciprocal parameter. The printed conclusions are correct:
\[
f_!=c\,\mathrm{id},\qquad \mu_{B!}=c\mu_{A!},
\]
and the valid same-variance fold equation has coefficient \(c^2\) on both sides. For \(c\ne1\), the pullback fails to preserve the chosen trace and diagonal, and the adjoint fails to preserve the unit.

The map \(t\mapsto0\) is a degree-zero unital noninvertible algebra map on \(R[t]/(t^2)\), so it is admitted by the theorem. It is not mistakenly required to preserve the coalgebra maps. The independent gauge computation also directly checks the two excluded cross-variance squares.

### 4.6 Geometric realization

**Printed lines 359–360 and 418–420; independent Section 12. Confirmed at the stated geometric scope.**

For pure-dimensional smooth projective \(X\), Künneth, Poincaré duality, the product trace, and coordinate pullbacks give the tensor-power system. A finite-set map \(\alpha:I\to J\) induces \(X^J\to X^I\), so the indexing covariance and the degree \(2\dim(X)(|I|-|J|)\) of the adjoint are correct.

The earlier chapter convention at lines 50–51 says “in this section,” whereas the theorem occurs in a later section. With the standard meaning of variety this creates no mathematical problem. If the surrounding volume admits mixed-dimensional disconnected schemes as varieties, the later theorem should explicitly retain pure dimension. A single homogeneous trace degree cannot cover components of different dimensions.

Likewise, the scalar-valued trace is part of the chosen Frobenius data. A realization formulated with untrivialized Tate lines would require that version of the target category or a compatible trivialization. This is a convention qualification already identified in the independent derivation, not an observed contradiction in the printed scalar-trace convention.

## 5. Comparison with the root's pre-comparison derivation

The root record candidly reports its prior statement and object-reconstruction exposure at line 5. It is not misrepresented as wholly statement-only; the fresh agent's separate record supplies that stricter chronology.

| Root lines | Comparison result |
|---|---|
| 7 | Its recovery from singleton insertions agrees with independent equations (15)–(16) and the printed fold argument. |
| 9 | Tensor reconstruction, adjoints, and the restriction to product-square exchange agree. |
| 11 | The extension and same-variance naturality arguments are identical in mathematical content to the independent proof, including the even relative trace degree. |
| 13 | The kernel–Hom argument is valid in this Frobenius category. The independent proof supplies its explicit graded inverse and composition signs. |
| 15 | The gauge control uses the same reciprocal-parameter convention as the printed chapter. The map to the empty **geometric** power corresponds to the indexing map from the empty set to a singleton, so the variance is correct. |
| 17 | The noninvertible map \(t\mapsto0\) correctly distinguishes this category from a structure-preserving Frobenius groupoid. |

No conflicting mathematical conclusion was found between the two pre-comparison derivations.

## 6. Comparison with the canonical chow_relations source

Canonical labels are **def-chow-bivariant-def** and **thm-chow-bivariant-equivalence**, at source lines 1236–1266.

| Source location | Printed treatment and finding |
|---|---|
| Lines 1238–1248 | The source describes exterior-product “isomorphisms” and a parameter \(D\); the printed definition specifies **algebra** isomorphisms and an object-specific **even** integer. These explicit conditions are the ones used by the independent proof. |
| Line 1250 | The source says maps on powers are tensor powers with corresponding compatibilities. The printed definition permits coherent families and proves they are tensor powers, making full faithfulness substantive and explicit. |
| Line 1255 | The source says “even top degree.” The printed theorem says “even trace degree,” the invariant actually used in the proof. In a connected nonnegatively graded cohomology algebra these coincide; for a general integer-graded algebra they need not. The independent proof validates the printed trace-degree formulation. |
| Lines 1259–1261 | Tensor reconstruction and forced fold/inclusion/permutation maps agree. The printed proof expands why the fold is the existing algebra multiplication and why the adjoints are tensor powers. |
| Line 1261 | The source expressly excludes preservation of diagonal coevaluation. The printed gauge example demonstrates the same point. |
| Line 1263 | The geometric variance and restriction on self-intersection base change agree with the printed definition and independent proof. The source says connected smooth projective variety, which in particular avoids mixed-dimensional components. |
| Line 1265 | The source's tensor-contraction associativity is valid with the Koszul convention. The printed paragraph makes the later-left kernel order explicit; the independent calculation verifies it. |

The source's short wording should therefore be read through the explicit printed category. The comparison does not interpret its phrase “isomorphisms” as permission to discard multiplicativity, nor its “corresponding compatibilities” as an unstated cross-variance requirement.

## 7. Reproducible checks and observed outcomes

The script is **code/bivariant_independent_checks.py**. Its observed output is **records/BIVARIANT_INDEPENDENT_CHECKS.json**. It uses only Python's standard library, integer arithmetic, and exact rational fractions.

Run from the bundle root with:

~~~sh
python code/bivariant_independent_checks.py
~~~

The output includes the script hash, execution time, exact matrices, kernel coefficients, gauge powers, and explicitly named positive checks and negative controls. A negative control succeeds only when its deliberately false identity fails.

| Check | Observed outcome |
|---|---|
| Correct diagonal on \(\Lambda(x,y)\), both generators of degree one | Identity matrix. |
| Correct later-left convolution of \(1\otimes x\), then \(y\otimes1\) | Kernel \(-1\otimes1\). |
| Action of that convolution | Equals the product of the two operator matrices; sends \(xy\) to \(-1\). |
| Gauge same-variance naturality for four arity pairs | Exact rational equality in every case. |
| Unsigned-diagonal control | Identity fails; observed matrix is \(\operatorname{diag}(1,-1,-1,1)\). |
| Earlier-left convolution control | Operator-composition equality fails; the kernel is \(+1\otimes1\). |
| Gauge cross-push naturality control | Fails as \(2\ne1\). |
| Gauge cross-pull naturality control | Fails as \(1/2\ne1\). |
| Gauge diagonal-preservation control | Fails as \(1/2\ne1\). |

All **four positive checks** passed, and all **five required control failures** were observed. These reproduce the pre-comparison computations. The general proof, rather than finite testing, establishes the theorem.

## 8. Final comparison assessment

* **Substantive proof gaps found:** none at the printed scope.
* **Confirmed hypotheses:** finite-dimensional graded algebras; algebraic external products; perfect chosen traces; even, object-specific trace dimensions; same-variance naturality only; product-square exchange; later-left homogeneous kernel composition.
* **Compressed steps independently supplied:** explicit fiber-permutation sign, diagonal dual-basis sign, kernel–Hom isomorphism with its graded inverse, and the full simple-tensor composition sign.
* **Optional local wording clarification:** retain “pure dimension” explicitly in the geometric sentence if the volume uses “variety” more broadly than its standard meaning.
* **Chapter edits by this agent:** none.
* **Original independent record after source exposure:** unchanged, with the same SHA-256 as its pre-comparison receipt.
* **Further diagnostics pursued during comparison:** none beyond reproducing the already recorded exact checks and evaluating the explicitly requested categorical and geometric scope.
