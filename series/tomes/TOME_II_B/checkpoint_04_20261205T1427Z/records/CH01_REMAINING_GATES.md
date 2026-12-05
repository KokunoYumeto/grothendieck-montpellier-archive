# Chapter 1: final placement decisions and remaining gates

Date: 2026-12-05. Reviewer: /root/proof_structure. This is an exposed source-to-proof reconciliation, not an independent proof of the whole chapter.

The accompanying CH01_FINAL_PLACEMENT_DECISIONS.tsv contains exactly the 138 rows from CH01_INDEX_PLACEMENT_CANDIDATES.tsv. Every full retained statement was read. The 54 explicit decisions in code/admit_ch01.py are preserved with their actual current master-inventory labels and statuses, including the same-result alias for IDX-07923. No master-inventory or chapter edits were made by this worker.

The review incorporates the abstract worker's 39-row mapping by exact row ID, after reading its full statements and scope qualifications. It does not interpret a statement as proved merely because it shares a subject word with a theorem. The abstract mapping's specific boundaries on odd shifts, scalar retention, selected pushes, the larger source-object scope and original manuscript uncertainty remain visible.

## Snapshot and decision totals

The frozen reviewed mathematical snapshot is chapters/01_correspondences.tex, 2,835 lines, SHA256:

c6bc2f07c70c0874ae6d9b6649d859c5f7efb89137fcffd88e40ea73df0c33c5.

The root editor subsequently announced layout-only reflow. The validation receipt records the later observed hash separately; it does not pretend that rerunning the builder creates a new mathematical read. Referee Sections12–13 identify the exact chronology.

The table currently has:

| Disposition action | Rows |
|---|---:|
| Preserve the existing explicit admission | 54 |
| Propose admission of the exact reviewed scope | 49 |
| Admit a qualified result while retaining its explicit missing formulation | 10 |
| Admit the mathematical indexing choice while retaining documentary uncertainty | 2 |
| Admit the actually recovered exact-ID editorial scope, with its weaker witness strength explicit | 8 |
| Require an unreviewed concrete insertion | 0 |
| Retain an explicitly unspecified universal-construction proposal | 3 |
| Relocate to the appropriate later chapter | 12 |
| **Total** | **138** |

These are proposals, not changes to the master. All concrete insertion requests have now been read and closed at the stated scopes. Every current target label exists; no PENDING target remains. The remaining F-, D- and L-markers distinguish an unspecified source formulation, a documentary limitation, or an obligation belonging to a later chapter. None is silently promoted to an unrestricted theorem.

## A. Final insertion decisions

### Degreewise sign operations: concrete sufficient formulation admitted

Rows: IDX-02188, IDX-02653, IDX-02909.

Definition def:epsilon-graded-bivariant-monoid and Proposition prop:epsilon-monoid-kernel-calculus now give the addition-free theorem with odd homogeneous components and even pushforward shifts. A central terminal epsilon supplies coherent commutation. The projection formula forces epsilon-equivariance, and the global grading involution is multiplicative across degrees. The proof checks convolution, units, action, signed interchange and transpose. The typed-zero exterior model checks the exact product and graph exchanges, and its negative controls distinguish the global epsilon action from the grading involution.

The source does not say that an individual odd graded component is a monoid, and the chapter does not assert that. The supplied theorem is a coherent sufficient replacement for incomplete axioms, not a recovery of a unique historical formulation. The odd-pushforward convention residual remains F-ODD-PUSH. It does not block the proved even-shift scope.

The final counterexample ex:odd-trace-kernel-obstruction further resolves the naive unchanged extension. For H=Lambda(x) with odd trace dimension, ordinary scalar product traces, left-test adjoints, kernel-left action and unchanged later-left convolution give parity as diagonal action and a nonzero associator. The unsigned product square fails as well. The separate trace-symmetry obstruction is correctly restricted to a field of characteristic different from two. All six F-ODD-PUSH rows now record this explicit negative result; their residual concerns genuinely different conventions.

### Wider degenerate diagonal axioms: formulation boundary explicitly placed

Rows with an actual retained wider formulation clause: IDX-02195, IDX-02934, IDX-02935. The precise special Frobenius item IDX-02663 is separately admitted without an invented additional obligation. IDX-05403 is reconciled to the exact known special-target theorem and its fullness correction.

Corollary cor:diagonal-coproduct expressly covers a finite projective graded-commutative algebra over any commutative coefficient ring with a perfect even trace. Its diagonal, multiplication adjoint, counit, coassociativity and symmetry are proved.

The new sec:degenerate-diagonal-formulation expressly names the broader cote11/042 request separately from the page036 universal-construction sentence. Corollary cor:partition-diagonal-not-tensor proves that a fold pushforward need not even have a singleton-tensor-valued lift. The two usual finite contraction identities imply a finite dual basis and an isomorphism to the dual, so that choice of axioms returns the perfect case. A genuinely degenerate extension must still specify its ambient diagonal object, replacement/contraction axioms and morphisms. This is F-DEGENERATE-DELTA, an unspecified formulation rather than an unproved fully stated theorem.

The opened Hua primary text has the same boundary at the end of the pinned subsection, source lines128–133, printed p.23. It gives no completed unrestricted diagonal category.

### Arbitrary-source/special-target result: placed and checked

Rows: IDX-02931 and IDX-05403.

Proposition known:hua-special-target places Hua's Theorem1.2(1) at its exact scope: ungraded commutative gauged systems on nonempty finite sets over an arbitrary field. If the **target** is special, every singleton bivariant morphism extends uniquely from an arbitrary source. Its pullback is explicitly a unital algebra homomorphism in direction \(B(I)\to A(I)\). Target Künneth provides the required inverse, the source supplies external multiplication, and target perfectness represents the adjoint.

The immediately following paragraph separately places part(2), the ungraded tensor-power equivalence over an arbitrary field. The graded even-trace special-to-special theorem keeps its own proof. Counterexample1.4 obstructs extension of a singleton morphism and therefore refutes unrestricted **fullness**, not faithfulness alone. The indexed overstatement is retained verbatim and corrected in the proposed disposition. No Lean certificate is claimed.

### Local effacement: the additional SA06-206 clause checked

Row: IDX-03314.

The exact-ID editorial lead recovered below contains a further clause beyond the comparison range: local effacement kills \(\check{\mathcal H}^{0}(\mathcal H^q(F))\) for \(q>0\). The paragraph known:cech-comparison now displays this precise consequence.

SGA4, V, Proposition3.1 gives \(a\mathcal H^q(F)=0\), and the proof of Corollary3.4 observes that the Čech-H0 presheaf is separated with zero associated sheaf, hence itself zero. The current precise printed citation is pp.26–27. The text correctly distinguishes this from vanishing of the original higher-derived presheaf, which is the stronger site-acyclicity condition. The only remaining marker is D-ORIGINAL-BODY for the unrecovered original SA06 item.

Fresh primary locator: https://grothendiecksga.com/read/sga4/fr/V-3.html , Proposition 3.1 and the proof of Corollary 3.4, online lines 31–32. The French online text was read; no new facsimile inspection is claimed.

### Dual functor: the additional SA06-297 clause checked

Row: IDX-03401.

The exact-ID editorial lead includes duality reversing arrows, in addition to the already proved abelian additivity, faithful \(H^1\) and exterior cohomology. The cited paragraph immediately following prop:abelian-additivity now defines
\[
 f^\vee:B^\vee\longrightarrow A^\vee
\]
by pullback of algebraically trivial line bundles for \(f:A\to B\), and states \((gf)^\vee=f^\vee g^\vee\), identity preservation and natural biduality. Pullback functoriality and the Picard universal property supply the proof, with its Milne locator. This does not require surjectivity of a Tate Hom map. The original source body remains absent; the admission concerns the actual recovered editorial lead.

## B. Scope bridges now closed by read insertions

All entries in this table were read and passed the exposed referee checks in CH01_REVISED_REFEREE.md, Sections11–13. Earlier snapshots are identified there; Sections12–13 supply the final scope, source-alarm reconciliation and odd-trace obstruction.

| Closed gate | Exact printed location | Rows whose earlier gap is closed |
|---|---|---|
| Terminal trace and the traced-commutator obstruction, without perfectness | cor:abstract-terminal-trace-adjunction; eq:abstract-terminal-scalars | IDX-02187, 02651, 02652, 02906 |
| Converse beginning with symmetric linear submodules, not already graded algebras | prop:coordinate-kernel-converse | IDX-02194, 02662, 02933 |
| Target typing \(\phi_B(f_!a)\), with the old phi_A alarm reconciled to already-correct current transcriptions | cor:target-trace-identification; lem:homogeneous-trace-adjoint | IDX-02667, 02927 |
| Finite-projective commutative coefficient-ring scope for the even-trace diagonal/coproduct | cor:diagonal-coproduct | Finite-projective clauses of IDX-02195, 02663, 02934, 02935 |
| Conditional descent to operation-compatible cycle quotients | prop:stable-quotient-kernel-descent | IDX-03052, 03054, 03057 |
| Missing terminal units in a proposed smaller graph-generator list | ex:abstract-diagonal-transposes-insufficient; prop:abstract-minimal-generators-with-units | Strengthens the exact scope reconciliation for IDX-02912; linked supplement handled by the abstract worker |
| Formal additive sums and the matrix-corner identification | known:additive-envelope-corners | IDX-02643, discovered outside this 138-row candidate sheet and assigned separately by root |
| Smooth-proper realization under the actual stipulated cohomological axioms | thm:special-bivariant-equivalence | IDX-02664, 02936; projective Weil theories are a particular case |

For the quotient bridge, the conclusion is conditional on the relations being stable under the stated operations. It does not prove that the separately named numerical, homological, algebraic, Picard and Albanese relations meet that condition. Those geometric obligations remain with their actual later chapter.

For the target-pairing row, the source-index alarm must not be attributed to the currently supplied leaf. IDX-02667 and IDX-02927 preserve an older phi_A witness, also recorded in the supplied MPL reading note at lines671–677, RQ02. Both source/his_french/11/11_scan036.tex:12–16 and source/his_english/11/11_scan036.tex:12–16 already print phi_B at line16. The chapter now states the correct typing without alleging a present-source error. No new reading flag or facsimile inspection is justified. Exact witness hashes and old origin locators are in the referee report, Section12.

## C. Formulation and documentary residuals

These are not missing proofs of already precise, asserted theorems.

| Residual | Affected rows | Exact disposition |
|---|---|---|
| Differently specified odd-pushforward theories | IDX-02183, 02188, 02653, 02898, 02902, 02909 | The printed ring and epsilon-monoid theorems prove the even-shift scope with all homogeneous kernel parities. The unchanged ordinary-trace extension is now explicitly refuted by ex:odd-trace-kernel-obstruction. A different theory must coordinate its projection, tensor, symmetry and exchange conventions; no impossibility of every alternative is claimed. |
| Wider genuinely degenerate diagonal axioms | IDX-02195, 02934, 02935 | The finite-projective Frobenius case and partition obstruction are proved. The ambient diagonal object, replacement/contraction axioms and morphisms of a wider class are not specified by the source. |
| Unnamed universal construction | IDX-02192, 02659, 02928 | The source provides neither a diagram nor a universal property. The tensor-product question has its own proved answer. Keep the remaining request explicitly unspecified. |
| Unspecified mixed-H1 algebraicity criterion | IDX-02285; also already-qualified admissions IDX-00463/03309 | Normalized divisor classes and the Poincaré universal property are settled. The missing general condition and quantifiers are not recovered by that result. |
| Empty-index versus gauge glyph | IDX-02196, 02669 | The modern category expressly includes the empty set and its coefficient object. This fixes the mathematical formulation without adjudicating the historical glyph. |
| Historical stability or sign punctuation | Several corrected rows, especially IDX-02912 and terminal-trace rows | Prove the typed mathematical assertion; preserve inherited reading checks as historical evidence and avoid inventing a new facsimile examination. |
| Original item bodies absent | The nine SA06 IDs below and SA05-54 | Exact-ID editorial leads have been recovered, but the original JSON item bodies have not. Admit at most the actually recovered lead's scope, with witness strength visible. |

## D. Exact-ID recovery of the nine SA06 stubs

A bounded exact-ID search of the supplied text tree found matches only in source/index/ENTRIES_TOME.tsv and source/volumes/VOL_III_A_MOTIVES/INVENTORY.tsv. The upload contains 8,998 ZIP members. No member has the original DOSSIER_MOTIFS_checkpoint_01 path or the specified cotes12_14/items.json path. This is evidence about the supplied archive, not a claim that the original file no longer exists elsewhere.

The main index contains only an identifier for each item. The older volume inventory contains an exact matching item ID and a nontrivial statement_or_lead. These are **inherited editorial leads**, not the original bodies. Their actual scopes differ in places from the atomic-item links in the initial candidate sheet.

| Row / exact ID | Alternate witness line | Actually recovered editorial scope | Chapter disposition |
|---|---:|---|---|
| IDX-03296 / SA06-103 | 1163 | A one-cycle on \(X\times Y\) induces a map \(\operatorname{Pic}^0_{\mathrm{red}}(X)\to\operatorname{Alb}(Y)\); normalized divisorial correspondences recover related homomorphisms. The old credit identifies cote14/058–061. | Relocate to the Picard–Albanese correspondence material. The atomic mixed-divisor link does not establish this item's scope. |
| IDX-03313 / SA06-205 | 1172 | Intrinsic vanishing over every object of a ringed topos is equivalent to the epimorphic-family Čech criterion; site-relative acyclicity restricts the objects tested. | Reconcile to the cited intrinsic/site-relative results and counterexample. |
| IDX-03314 / SA06-206 | 1173 | Čech-to-derived comparison range and local effacement of Čech H0 of the positive derived presheaves. | Both the comparison range and the explicit H0 clause are covered. |
| IDX-03401 / SA06-297 | 1187 | Abelian varieties are additive, duality reverses arrows, \(H^1\) is additive and faithful, and cohomology is its exterior algebra. | Every listed clause, including the dual-functor paragraph, is covered. The linked zero-cycle quotient is not part of this recovered lead. |
| IDX-03402 / SA06-298 | 1188 | Documentary sign/variance commentary on divisors, self-dual maps, alternating pairings and the pullback/cup/Pontryagin distinctions. | Reconcile as commentary to the explicit conventions, not as a new independent theorem. |
| IDX-03403 / SA06-299 | 1189 | Pushforward degree shift, complementary-degree duality and the degree-times-image formula. | Covered by the two abelian pushforward/image propositions. |
| IDX-03405 / SA06-300 | 1190 | The decomposable wedge determines rational image/determinant information but not the integral image lattice. | Covered by the rational-image proof and integral negative controls. |
| IDX-03406 / SA06-301 | 1191 | Site-relative acyclicity and continuous-functor preservation with the stated cofinality and fibre-product compatibility. | Covered by the exact source-cover/nerve theorem; do not infer target-cover cofinality. |
| IDX-03407 / SA06-302 | 1192 | Module cohomology equals underlying abelian-sheaf cohomology, by effacement. | Covered by the cited SGA comparison, with no forgetful-injectivity claim. |

SA05-54, row IDX-02846, also has an exact-ID editorial lead at volume-inventory line 1069: compare the mathematical content of conjectures before identifying manuscript and printed letters. It remains a later standard-conjecture source-comparison task. Its original body is absent as well.

The decision table retains the original ID-only text, the **full** alternate editorial lead, both source locators, and an evidence-grade column. It does not replace the original fragment or infer a missing scope by copying a related atomic claim.

Source witness hashes:

- source/index/ENTRIES_TOME.tsv: a4c18b91dca2fb53c33f30d7f3103df39e55bf2f1d6f237456e7cdaf7c0072e8.
- source/volumes/VOL_III_A_MOTIVES/INVENTORY.tsv: 1f7f066179e8f60a33dad1caaf019b918bf5369cd642af1a0a92ceab8fa1857f.

## E. Later-chapter rows

| Destination | Rows | Clause that must remain visible |
|---|---|---|
| Algebraic and other cycle equivalences | IDX-00550, 02707 | Degree classification of zero-cycles modulo algebraic equivalence; relation-specific operation descent for the named quotients. |
| Motives, sums, idempotents and twists | IDX-02646, 02989 | The category of triples and its full embedding require additional completion; the formal sum paragraph alone is insufficient. |
| Derived kernels and K-class comparison | IDX-02671 | The actual relative/perfectness hypotheses and cote47 endpoint; no equivalence of derived and cycle categories is asserted. |
| Lefschetz operators and standard conjectures | IDX-02720, 02846, 02986 | Actual projector/operator claims, twist-bearing naturality and the normalized-versus-classical lowering convention. |
| Numerical motives and radicals | IDX-02721, 03065 | Jannsen's exact semisimplicity theorem and the algebraic-Künneth hypothesis on the homological radical statement. |
| de Rham/Dieudonné realization | IDX-02991 | Oda's perfect-field characteristic-p convention and Hodge subspace; no deduction from prime-to-p étale exterior cohomology. |
| Picard–Albanese cycle correspondences | IDX-03296 | The one-cycle-induced map and its actual regularity/universal-property hypotheses, recovered only as an editorial lead. |

## F. Verified primary Hua bibliographic receipt

Hua, M. (2026, November). *Annexe. Énoncés des lectures modernisées démontrés* [Repository manuscript, commit b59e1c7dd680e01764435b4a917c73f4bb98e3d1]. Theorem 1.2(1), printed/PDF p.21; proof pp.21–22; Corollary 1.3 and Counterexample 1.4 p.22; special-target and wider-diagonal remarks p.23.

Primary PDF:
https://raw.githubusercontent.com/Commutator-IO/grothendieck-project/b59e1c7dd680e01764435b4a917c73f4bb98e3d1/docs/lean/article.pdf .

The adjacent article.tex explicitly gives the author, title and month. GitHub commit metadata gives 2026-11-15 as the author and committer date; that is a snapshot date, not an established first-circulation date. No journal or DOI was established. This receipt corrects the less precise supplied catalogue title for the **specific pinned source actually opened**, without adjudicating other versions.

| Local primary file | SHA256 |
|---|---|
| tmp_sources/hua11_b59e1c7.tex | 367c0822428db37f99fb7338669135fdda45bb7c27d08070d8ddb573aea86401 |
| tmp_sources/hua_b59e1c7_article.tex | fd88d890bc47e2eb099775d9f61bab365e6b71e51ae51114b48c1e0852ff094f |
| tmp_sources/hua_b59e1c7_article.pdf | 38088cb40d1ec05a93e41cfefd428585b2c1f54949f8e4e450ba2be5e0242a6c |

Read exposure: subsection source lines 76–133; complete theorem and proof at lines 81–102; supporting tensor corollary and constant-system control at lines 106–126; adjacent title/author/date metadata; corresponding PDF text on printed pp.20–23. The nearby graded-diagonal paragraph at lines 135–141 was also visible, but is not used to certify a general graded finite-set equivalence. No Lean file was opened, compiled or certified. The primary-source comparison occurred after the chapter's proofs, so it is an exposed known-result check.

## G. Reproducibility and update rule

The final builder is code/build_ch01_final_placements.py. Its membership lists and later updates are explicit row-ID decisions. The data file code/ch01_final_placement_updates.json contains the reviewed changes; code/reconcile_ch01_final_clauses.py reproduces the final insertion updates. No rule promotes a row because of a subject word.

The frozen derivative packet records/CH01_PLACEMENT_INPUTS.json retains the initial 54 admission groups and their inventory labels/statuses, the candidate/source hashes, abstract mapping IDs and the ten exact-ID editorial leads. Thus a later edit to the master's admissions cannot silently alter this historical baseline. The packet was created by code/prepare_ch01_placement_inputs.py, which parsed the admission script's literal GROUPS list without executing it. Rerunning the final builder requires the retained packet and chapter, not the original paper files. The read mathematical hash and 105 labels are fixed in records/CH01_PLACEMENT_REVIEW_SNAPSHOT.json by code/capture_ch01_review_snapshot.py; a later typesetting hash is observed separately and is not automatically certified.

For the earlier preparatory artifacts, code/build_ch01_candidates.py and code/build_ch01_remaining_statements.py now use records/CH01_PREPARATORY_INPUTS.json, a derivative packet of the selected statement fields and locators. The packet generator code/prepare_ch01_preparatory_inputs.py is also retained. Rebuilding the two earlier TSVs reproduced their original hashes exactly:

| Earlier output | Reproduced SHA256 |
|---|---|
| records/CH01_INDEX_PLACEMENT_CANDIDATES.tsv | c041afd6947369b0696ae337484240871279c90502837c3b983ef58b0a93db4f |
| records/CH01_REMAINING_STATEMENTS_ONLY.tsv | c17207d5f19b51045b1cee546a2576c40498c7ea7f842c3f12233dbe17c18c71 |

The final structural receipt is records/CH01_FINAL_PLACEMENT_VALIDATION.json. It verifies 138 unique rows, exact coverage, 54 preserved admissions, all current target labels, ten retained alternate leads, and zero pending concrete insertion rows. The final table at the snapshot above has SHA256 4980dfa619b38f4517691f6bc498188f212b440983c7e70d2ed43ff1c0c16324.

The original fetched Hua TEX/PDF and other original papers remain outside the deliverable. Only derived opened-source receipts, hashes, pinned URLs and the review's quoted statement-level metadata are retained. The checks are structural safeguards, not a new verification history for the mathematics. The chapter and master inventory are not modified by these programs. Any later odd-shift extension or substantive chapter change needs its own read review before changing the affected row qualification.

## H. Post-snapshot finite-perfect repair: exposed review completed

The optional finite-perfect repair in records/derivations/odd_shift_operator_transport_addendum.md and odd_shift_operator_transport_proposed.tex was subsequently read and recalculated. Referee Section14 records a pass for the normalized action U, composition diamond, identity and ordinary operator-adjoint formula. The checked proposed fragment has SHA256 cb2c6b203abf0327f3c6eab549ab1c073cbd6ac385d7d796ea2800c20c1b0c33. It is post-comparison work, not a blinded proof or a new primary-source claim.

Once this checked statement is integrated, rows IDX-02183, 02188, 02653, 02898, 02902 and 02909 may additionally target prop:odd-trace-operator-normalization. The resulting exact distinction is:

1. The original even-shift ring and epsilon-monoid theories are proved, including odd kernel degrees.
2. The unchanged odd ordinary-trace convention package is refuted.
3. A changed action/composition and normalized operator adjoint give a category for finite-dimensional perfect Frobenius algebras with exact tensor products and arbitrary trace dimensions.
4. The general nonperfect/addition-free odd-shift formulation, and any raw graph/tensor/symmetry package beyond the explicit finite-perfect formulas, remain separately unspecified.

Thus the qualified row count need not change merely because this additional positive theorem is inserted. What changes is the precise description of the remaining F-ODD-PUSH scope. The current 138-row table is still tied to its recorded mathematical snapshot; this proposed insertion and later reflow do not automatically change that hash or create a fresh all-chapter read. The final placement update should name the actually printed label after integration and retain the exposure chronology.
