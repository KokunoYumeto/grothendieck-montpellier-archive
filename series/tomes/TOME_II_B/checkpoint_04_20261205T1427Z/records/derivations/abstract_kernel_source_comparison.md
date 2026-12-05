# Abstract kernels — inherited-source comparison and exact index mapping

## Assessment

The saved abstract derivation supplies the missing abstract theorem at the stated scope: ungraded commutative monoids, and graded-commutative rings with coherent even pushforward shifts. It proves kernel identities without Künneth, perfectness, or faithfulness of an action. Its stable-family theorem includes unital subsets and subrings, and explicitly recovers every Hom set from the terminal-object Hom sets.

The inherited source comparison revealed no defect in that saved theorem. It did reveal a missing hypothesis in a possible literal reading of the source's minimal-generator parenthesis: forward graphs and transposed diagonals alone need not supply unit point kernels. The root proposed an explicit counterexample after receiving the comparison agent's margin summary. Its verification and the repaired statement are saved separately. This does not adjudicate the manuscript's uncertain wording.

The work does **not** settle arbitrary odd pushforward shifts, the proposed odd graded-monoid sign structure, or the unspecified universal constructions outside the Poincaré category. It also does not establish a formal additive envelope or biproducts merely by proving preadditivity.

## 1. Chronology and source provenance

This is the authorized comparison after the derivation was saved. It does not repeat the earlier derivation as a new independent reproof.

* The abstract derivation was saved at **2026-12-05 12:32:02 UTC**, with SHA-256 **1683a757362c4f107f4d346ced6d149f8fd81a9fcc3980807b689755063c2b47**.
* The proposed TeX fragment was saved and checked at **2026-12-05 12:34:17 UTC**, with SHA-256 **dbd22f97a14ea841e3f8390188b61680b0dd767a08be6965290eea15b7bef479**.
* The new comparison began at **2026-12-05 12:38:08 UTC**, after the root authorized source exposure.
* The comparison read the primary draft's correspondence proof, graph discussion, monoid boundary, and stable-family paragraphs. It also read exact indexed statement fields, the supplied French transcriptions of scans 11:019 and 11:021, and the English transcription of 11:021.
* A new rational exterior-algebra check ran at **2026-12-05T12:41:39.308283+00:00**. It is explicitly a comparison-stage check, not a pre-source certificate.
* The root subsequently supplied the FinSet-op minimal-generator counterexample and reported deriving it from the agent's margin summary before reading the inherited proof. The separate exposure note reports that assertion and records verification after receipt of the proposed example.

The earlier proof exposure is already listed in abstract_kernel_before_source.md. It is not described here as wholly blind. No external publication was opened in this comparison, and no literature-priority claim is made.

The canonical DOSSIER JSON files named by the index were not supplied under those exact original paths. The index's complete first statement fields, its source locators, the primary draft, and the supplied transcriptions were read. Inherited computation, Lean, and literature-verification claims appearing inside the index are retained as inherited provenance; they were not silently re-certified.

The complete machine-readable source hashes and chronology are in **records/ABSTRACT_KERNEL_COMPARISON_PROVENANCE.json**. The exact obligation map is **records/ABSTRACT_KERNEL_INDEX_MAPPING.tsv**, containing **39 rows**.

## 2. Primary draft comparison

The primary draft is:

source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_correspondences.tex

Its SHA-256 is **f26ef080ccd4b6085186ff5cd4d764ebd58d6cdcfa693e35768da71752b565ec**.

| Draft location | What the inherited proof establishes | What the new abstract fragment supplies |
|---|---|---|
| Lines 18–24 | Smooth projective pure-dimensional geometric setting; Künneth and Poincaré duality are realization hypotheses, not assertions about Chow groups. | A category with finite products and explicitly stated push–pull axioms, without any geometric realization hypothesis. |
| Lines 44–57, eq:b-cor-compose | Later-left homogeneous kernel composition and its geometric degree. | The same ordered formula for arbitrary abstract kernel sets; the monoid and graded hypotheses are separated. |
| Lines 62–93, prop:b-cor-category | Fourfold-integral associativity, literal diagonal kernel identities, and action compatibility. | Full abstract statements and proofs using only the listed product squares and projection formula. It preserves the draft's warning that equality of actions alone is insufficient. |
| Lines 95–117, ex:b-cor-graphs | Forward graphs act by pushforward, transpose graphs by pullback, and graph composition is covariant. | Canonical graph kernels for every pullback map, actual-graph agreement for the selected pushforward class, and explicit graph functoriality. |
| Lines 119–134, eq:b-cor-transpose | Signed transpose reversal and the trace-adjunction sign for geometric even shifts. | Abstract transpose and tensor-interchange formulas for all homogeneous kernel parities with even shifts. A terminal-trace corollary is written in Section 7 below. |
| Lines 250–265 | Cartesianity in the variable-gauge category does not force exchange. | A precise product/graph exact-square list. The weighted-gauge counterexample is not newly re-run or re-credited here. |
| Lines 267–280 | Addition-free monoids and degreewise sign involutions are proposed, with their compatibilities left incomplete. | A complete sufficient ungraded commutative-monoid formulation. Arbitrary odd graded monoids remain explicitly outside its scope. |
| Lines 393–421 | Stable subalgebras on finite powers, elementary-coordinate operations, and a kernel criterion. | Arbitrary product-category stable subsets/subrings and the terminal-object subcategory reconstruction; no reduction to finite powers is needed. |
| Lines 425–441 | For unital coefficient-submodule families, graph actions and exterior products characterize geometric stability. | The addition-free version, exact wide-subcategory hypotheses, diagonal bending, and the distinction between subrings and full-coefficient subalgebras. |
| Lines 443–452 | Intersections give a smallest stable family; an additional resolution hypothesis identifies algebraic classes. | The general intersection construction is proved. The resolution and algebraic-cycle spanning assertion is not part of this abstract task. |

The draft's family-level argument already includes units and can use graph actions to transport a class under a factor swap. The new theorem makes the corresponding category-level closure conditions explicit rather than calling an arbitrary same-object subcategory sufficient.

## 3. Exact index obligations covered

The mapping file contains the exact EID, source-index line, candidate-sheet line, full indexed statement, proposed labels, disposition, and remaining obligation. The following grouping summarizes its positive coverage; it is not a replacement for the individual rows.

| Index row(s) | Canonical identifier(s) | Coverage |
|---|---|---|
| IDX-02641; IDX-02898 | SA05-1005; SA05-C1001 | Abstract convolution and associativity without Künneth or perfectness. |
| IDX-02649; IDX-02899 | SA05-1013; SA05-C1002 | The diagonal is a literal kernel identity, not merely an identity operator. |
| IDX-02900 | SA05-C1003 | Actual allowed graphs compose covariantly; canonical graph kernels and their agreement with graph pushforward are distinguished. |
| IDX-02901 | SA05-C1004 | Kernel actions respect composition, graph action is pushforward, and transpose-graph action is pullback with the correct target. |
| IDX-02902 | SA05-C1005 | External-product interchange as an equality of arbitrary abstract kernels, including the Koszul sign for all homogeneous kernels with even pushes. |
| IDX-02650; IDX-02903; IDX-02904 | SA05-1014; SA05-C1006; SA05-C1007 | Transpose reversal, the explicit homogeneous sign, and the typed graph/realization comparison. |
| IDX-02651; IDX-02905 | SA05-1015; SA05-C1008 | \(A(e)=\mathrm{End}(e)\), scalar action, ordinary ring linearity, and the graded-central qualification. |
| IDX-02908 | SA05-C1010 | A complete sufficient ungraded commutative-monoid kernel theorem with no additive arguments. |
| IDX-02642; IDX-02911 | SA05-1006; SA05-C1013 | Unital stable subsets and subrings restrict the ambient category, units, tensor products, and convolution. |
| IDX-02912 | SA05-C1014 | The mathematical converse \(A'(X)=\mathrm{Hom}(e,X)\), with tensor/graph/transpose closure and explicit bending. The documentary word dispute is not resolved. |
| IDX-02913 | SA05-C1015 | Smallest stable families by intersection, distinct from a constructive positive-span formula. |
| IDX-02654; IDX-02910 | SA05-1018; SA05-C1012 | A present sufficient selected-map formulation; unrestricted base-change stability is correctly identified as forcing all maps. The historical blank is not claimed to have been recovered. |

The proposed local labels are:

* def:abstract-push-pull-data;
* prop:abstract-kernel-category;
* prop:abstract-kernel-graphs-tensor;
* eq:abstract-terminal-scalars;
* prop:abstract-stable-kernel-families;
* eq:abstract-kernel-vectorization and eq:abstract-kernel-unvectorization;
* prop:abstract-graded-kernel-signs.

The new proof supports the already identified mathematical corrections IDX-00001 and IDX-00002 concerning graph variance. It adds no facsimile inspection or new ink-level correction.

### An obligation absent from the candidate sheet

**IDX-02643 / E:DOSSIER_MOTIFS:SA05-1007**, at source/index/ENTRIES_TOME.tsv line 2644, was not among the 138 candidate rows. Its statement concerns the formal additive enlargement and
\[
\operatorname{Hom}(X,Y)
 \simeq e_Y\operatorname{End}(X\oplus Y)e_X.
\]
The new fragment proves only preadditivity. It does not build the additive envelope or establish this block-matrix statement. The inventory agent was notified. All other 38 rows in the new mapping were present in the candidate sheet.

## 4. Wide subcategories are not full subcategories

The supplied French scan 11:021 has the relevant statements at:

* line 2: unital subsets, with an unresolved “sign/sum” stability reading;
* lines 4–10: pullback/pushforward/product stability versus kernel action, exterior product, and graph conditions;
* line 13: a deleted note containing the uncertain reading “pas pleines”;
* line 14: same objects, tensor closure, forward graphs and graph transposes;
* lines 43–45: pushforward and pullback recovered from graph actions, with factor-isomorphism stability invoked for transposition.

The new theorem asserts a **wide** subcategory: it has all the objects, with possibly smaller Hom sets. Its inclusion into the ambient kernel category is faithful as an inclusion of subsets, but generally is not full.

Indeed, if such an inclusion were full, then for every \(X\),
\[
\operatorname{Hom}_{\mathsf D}(e,X)
 =\operatorname{Hom}_{\mathsf K_A}(e,X)=A(X).
\]
The recovered family would be the whole ambient theory. Fullness would therefore trivialize the intended classification of proper stable families.

The equality
\[
\operatorname{Hom}_{\mathsf D}(X,Y)=A'(X\times Y)
\]
does not assert fullness in \(\mathsf K_A\); it says that the subcategory is precisely the kernel category of its smaller family. Diagonal bending proves this equality under the graph/transpose/tensor closure conditions.

This is also distinct from full faithfulness of singleton evaluation in the special Frobenius-system theorem. Those are different functors with different mathematical roles.

## 5. The minimal-generator parenthesis and its repair

The margin at supplied French scan 11:021, line 14, suggests that transposed diagonals suffice in place of all graph transposes. As a standalone statement about a wide tensor-closed subcategory containing all forward graphs, this omits the unit point arrows.

After being told this issue, the root supplied the following counterexample and reported deriving it from the margin summary before opening the inherited proof. The comparison agent then verified it from the definitions.

Let
\[
\mathcal C=\mathrm{FinSet}^{\mathrm{op}},\quad e=0,\quad
n\times m=n+m,\quad A(n)=\{1\}.
\]
All pullbacks and pushforwards are unique maps, so every axiom is automatic. The kernel category is indiscrete. Retain its unique arrow \(n\to m\) in \(\mathsf D\) exactly when \(n>0\), or \(n=m=0\).

This is a wide composition- and tensor-closed subcategory. Every forward graph is present because a map \(n\to m\) in \(\mathrm{FinSet}^{\mathrm{op}}\) is a function \([m]\to[n]\), and none exists from \(0\) to \(m>0\). Every transposed diagonal graph \(2n\to n\) is present. Nevertheless
\[
\operatorname{Hom}_{\mathsf D}(0,m)=\varnothing\quad(m>0),
\]
so the recovered family is not unital.

The exact repair is to add the unit point kernels
\[
u_X=1_X:e\rightsquigarrow X.
\]
Then forward graphs, transposed diagonal graphs, and tensor closure give
\[
\eta_X=G_{\Delta_X}\star u_X,\qquad
\varepsilon_X=G_{\pi_X}\star G_{\Delta_X}^t.
\]
Bending a kernel into a point kernel, applying the forward graph of the factor swap, and bending back yields its transpose. Thus the repaired package implies all graph transposes and in fact transpose closure for every kernel.

The counterexample does not refute a reading in which the initial unital-family assumption is carried into the categorical condition. It shows what must be explicit in the category formulation. The uncertainty of the manuscript's wording remains a separate documentary issue.

The print-ready correction is **records/derivations/abstract_kernel_minimal_generators_correction.tex**, with labels:

* ex:abstract-diagonal-transposes-insufficient;
* prop:abstract-minimal-generators-with-units.

The exact exposure and verification account is **records/derivations/abstract_kernel_minimal_generators_root_exposure.md**. Neither original pre-comparison proof file was rewritten to incorporate this post-source observation.

## 6. Genuine remaining differences

### 6.1 Odd graded monoids

IDX-02188 / MP-SA05-1006 and IDX-02653 / SA05-1017 combine the addition-free observation with the proposed degreewise involutions. The ungraded part is now formulated and proved, but the whole combined item should remain qualified.

IDX-02909 / SA05-C1011 remains an explicit formulation boundary. Supplied scan 11:019, line 6, proposes graded sets \(A^i\), products between distinct degrees, involutive bijections \(\sigma^i\), identity involutions in even degrees, and a degree difference for pushforward. It also notes the difficulty of retaining both projection formulas with signs.

An ordinary commutative monoid does not supply a negation operation. Nor should an odd-degree \(\sigma^i\) be called an individual monoid automorphism: the graded component does not in general carry the full multiplication internally. Cross-degree compatibility with products, symmetry, pullbacks and pushforwards is additional data. The saved abstract theorem does not invent these missing axioms.

### 6.2 Odd pushforward degrees

IDX-02183 / MP-SA05-1001 remains partial at its unrestricted scope. The new theorem handles **all homogeneous kernel parities**, but its pushforward shifts are even.

That hypothesis is used in three places: both projection-formula orders have their displayed unsigned form; separate-factor pushforwards contribute no additional parity sign; and diagonal bending maps have even degree. An arbitrary odd pushforward shift changes these issues. A tensor-adjoint formula for odd trace degrees elsewhere in the chapter is not by itself a complete odd-shift abstract kernel category.

Thus the new tensor-interchange and transpose checks settle the chosen even-shift convention, not every possible signed bivariant convention.

### 6.3 Selected pushforwards

The new exact-square list supplies a sufficient current formulation for IDX-02654 and IDX-02910. It does not recover the unnamed intended class in the manuscript blank.

The warning that all diagonals and projections plus unrestricted base-change stability force \(\mathcal P\) to contain every morphism is substantive. A nontrivial selected class must use a restricted exact-square list or object/map restriction. The graph-square identity is only needed to identify the canonical graph transfer with a specified pushforward.

### 6.4 Additivity, coefficients and unknown universal constructions

The ungraded monoid theorem does not provide additive spans. The ring version requires additive pushforwards and additive subgroup closure; the full \(A(e)\)-subalgebra version additionally requires all terminal scalars.

IDX-02643 remains separate because preadditivity does not construct an additive envelope. IDX-02192, IDX-02659 and IDX-02928 remain unspecified-universal-construction questions; no missing diagram or universal object is supplied by the kernel theorem.

IDX-02644 is covered only in its kernel-degree clause. The separate assertion about the adjoint of an arbitrary degree-\(i\) homogeneous linear map requires the corresponding trace-duality statement, not a degree-zero algebra pullback argument.

## 7. A terminal-trace corollary, derived during comparison

This paragraph is a **post-source comparison derivation**, not part of the original saved statement-before-source claim. It explains the relation of IDX-02652 / SA05-1016 and IDX-02906 / SA05-C1009 to the new axioms.

In the ring setting, put \(\kappa_X=(\pi_X)_*:A(X)\to A(e)\), and let \(a,b,K\) be homogeneous. With even pushforward shifts and the kernel-left action,
\[
\kappa_Y\bigl(b\,T_K(a)\bigr)
 =(-1)^{|K||b|}
   \kappa_X\bigl(T_{K^t}(b)\,a\bigr).
\tag{1}
\]
Indeed, the left side is
\[
\kappa_{X\times Y}\bigl(p_Y^*b\,K\,p_X^*a\bigr).
\]
Move \(p_Y^*b\) past \(K\), giving the sign in (1). After factor transposition, the remaining ordered product is exactly the right side by the projection formula and pushforward functoriality.

No perfect pairing is required for this identity of pairings. Perfectness would be needed to infer uniqueness of an adjoint operator from it. For an even or ordinary central kernel the sign is one. This reproduces the convention of primary draft lines 125–134, now at the abstract even-shift scope.

This paragraph does not settle a general noncommutative monoid extension or the source's “Car/Cas” punctuation question. The mapping accordingly marks these rows as a comparison-stage corollary with remaining scope qualifications.

## 8. SA05 and SA06 records are not interchangeable

The exact cote-11 abstract obligations read here have SA05 identifiers. A targeted scan of source/index/ENTRIES_TOME.tsv found **no SA06 identifier explicitly tagged cote 11**.

Four nearby Chapter 1 SA06 records were read and mapped expressly as not settled by this task:

| Row | Identifier | Separate claim |
|---|---|---|
| IDX-00462 | C-SA06-200 | Additivity on abelian \(H^1\), nonadditivity and faithfulness properties of graph formation. |
| IDX-00542 | C-SA06-276 | Abelian-variety Hom groups and biproducts; additive faithful Tate and \(H^1\) realizations. |
| IDX-00544 | C-SA06-278 | Abelian pushforward degrees and twists, complementary-degree adjunction, and isogeny degree formulas. |
| IDX-00549 | C-SA06-282 | Cycle-class compatibility, Pontryagin products, and the specified exterior-order convention. |

The abstract graph and sign calculus is background for these statements, but does not prove their abelian geometry or arithmetic assertions. No settlement or alias was inferred merely from the word “correspondence.”

## 9. New rational exterior-algebra checks

The new code is **code/abstract_kernel_sign_checks.py**. Its result and captured summary are:

* **records/ABSTRACT_KERNEL_SIGN_CHECKS.json**;
* **records/ABSTRACT_KERNEL_SIGN_CHECKS.stdout.txt**.

The code is self-contained and does not import or re-execute the earlier bivariant script. It implements exterior multiplication, Koszul tensor multiplication, coordinate insertion, middle-factor integration, kernel convolution, exterior kernel products, factor transpose, and actions, all with exact rational coefficients.

Use
\[
H=\Lambda_{\mathbb Q}(x,y),\quad |x|=|y|=1,\quad \kappa(xy)=1,
\]
\[
F=\tfrac23(1\otimes x),\qquad
G=\tfrac57(y\otimes1).
\]
Both kernels are odd. The diagonal is the previously derived signed tensor.

### 9.1 Interchange

For
\[
K_1=F,\quad K_2=\delta,\quad L_1=\delta,\quad L_2=G,
\]
the correct left side of the interchange identity is
\[
\frac{10}{21}(1\otimes y\otimes x\otimes1).
\]
The product of the two separate convolutions, with the required interchange sign omitted, is
\[
-\frac{10}{21}(1\otimes y\otimes x\otimes1).
\]
Thus the omitted-sign equality fails as a **kernel equality**, not merely as an operator comparison. On \(xy\boxtimes x\), the two actions give respectively \(+\frac{10}{21}x\boxtimes1\) and its negative.

### 9.2 Transpose

The correct \((G\star F)^t\) is
\[
-\frac{10}{21}(1\otimes1),
\]
whereas \(F^t\star G^t\), without its required minus sign, is
\[
+\frac{10}{21}(1\otimes1).
\]
The omitted-sign control therefore fails nontrivially.

The script also checks even-exponent cases, where no minus sign is permitted, and checks the signed diagonal on the four basis vectors. All **six positive checks** pass, and both **omitted-sign negative controls** fail as required. This guards against replacing the intended degree-dependent rule by a constant minus sign.

The code SHA-256 is **9efe7a0f78843f8ddfe362cd7ecf51a723b3c2af44e2032c2af6a9404ed10f75**.
The result SHA-256 is **64b467838a80ea0220bc93c924011aeb3f99874e8e500299696ddbcd7cdeabcd**.

These are falsifiable finite sign checks, not a replacement for the general abstract proof.

## 10. Preservation of the earlier check provenance

The earlier script **code/bivariant_independent_checks.py** remains unchanged, with SHA-256 **62b98a8b4c16106e4ca5588a866ab8e82b64cbfc7d5e2ef822fc32b5c5d9aea2**.

The current **records/BIVARIANT_INDEPENDENT_CHECKS.json** records a later execution time,
**2026-12-05T12:22:52.459954+00:00**, and has SHA-256
**56a5be8fb4227a78a8749369d324bb20d4c1b5669daa9b9f99606f8bc393f4fa**.
This comparison agent did not execute that run or modify that current file.

The first-run timestamp previously recorded was
**2026-12-05T12:16:17.920912+00:00**, with SHA-256
**b1e50c69deb077a4d22e4fd449681b065cf1af385c48f4d6a85e33a56f9e7b5f**.
Replacing only the later run_utc value by that already recorded first timestamp reproduces the exact previously recorded SHA-256. Thus the observed change is solely the execution timestamp; the check data and all other bytes agree with the first-run serialization.

The matching historical bytes were preserved separately as
**records/BIVARIANT_INDEPENDENT_CHECKS_first_run.json**.
This is a hash-verified preservation of the first output, not a new execution or a reassignment of the later run's provenance. The reconciliation is also recorded in the machine-readable provenance file.

## 11. Final disposition

The new fragment fills the abstract non-Künneth and ungraded-subset gaps identified by the index. It supplies explicit tensor and transpose signs for the even-shift graded theory and identifies the closure hypotheses that make the terminal-object reconstruction valid.

The corrected minimal-generator statement requires unit point kernels. A “full subcategory” reading would be mathematically different and would eliminate every proper stable family.

The genuinely unresolved boundaries remain named: arbitrary odd pushforward shifts; coherent odd graded-monoid sign axioms; documentary source-word disputes; the unspecified universal-construction diagrams; and the separate additive-envelope and SA06-specific theorems. No chapter or master file was edited in this comparison.
