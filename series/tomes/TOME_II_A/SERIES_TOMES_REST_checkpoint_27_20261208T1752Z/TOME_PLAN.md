## Correction 024 completed in this continuation — 2026-12-08T16:05:31.853378+00:00

We reviewed 996 inherited printed rows individually against their original source scope and the reachable current LaTeX. We repaired 508 existing rows and added 74 exact current-result rows. The resulting 576 printed rows are literal current statements. Historical status, checks, credit and provenance fields remain unchanged; new current rows preserve the actual historical proof-coverage limits. No proof event or mathematical progress is counted. The transaction and complete before/after cells are in work/correction024_iia/transaction.

We next work on RES-HUMAN-1 as required by message 028, then resume Tome II.B. This is not a progress-rule stop of either tome.

# TOME_II_A mathematical plan

Version: 5 December 2026. This is the working plan and row route, not a completion certificate. All index entries are retained. Individual theorem/proof checks, source comparisons and exact duplicate judgments are distinct gates.

## Mathematical chapter sequence

| Key | Chapter | Provisional index rows |
| --- | --- | ---: |
| 01 | Divided powers, principal parts and infinitesimal transport | 80 |
| 02 | Infinitesimal sites, stratifications and crystalline comparison | 117 |
| 03 | Frobenius, Cartier descent and crystalline realizations | 87 |
| 04 | Finite group schemes, Barsotti–Tate groups and Dieudonné crystals | 84 |
| 05 | Universal extensions, deformation and integral reconstruction | 240 |
| 06 | Finite torsion and special inertia | 472 |
| 07 | Integral and Frobenius-stable Lefschetz theorems | 82 |
| 08 | Ordinary hypersurfaces and finite monodromy | 111 |
| 09 | Theta systems and Frobenius ranks | 1350 |
| 10 | Nonordinary theta monodromy | 246 |
| 11 | Gauss–Manin connections, Picard–Fuchs equations and projective connections | 39 |
| 12 | Cartier trace, exact-form duality and curve Frobenius | 9 |
| 13 | Weak-formal cohomology and rigid comparison | 127 |
| 14 | Witt groups, polynomial laws and representation operations | 94 |
| 15 | Simplicial models, universal cochains and reconstruction | 958 |
| 16 | Divided-power forms, integral repairs and numerical obstructions | 88 |
| 17 | Coalgebras, shadows and automorphisms of operations | 146 |
| 18 | The current crystalline and prismatic comparison landscape | 0 |
| A | Ancillary assigned results: descent, coefficients and mathematical crosslinks | 91 |
| B | Assigned-source reconciliation and documentary records | 2476 |

The opening is followed immediately by **New findings**, with checked status and proof-page references. Chapter numbers in this plan describe mathematical placement and do not certify that a chapter has been written. The full row assignment is `records/ARCHITECTURE_ROW_ROUTES.tsv`: every one of the 6,897 eids has its own row and evidence locator. All current routes are provisional. Claims spanning topics require placement by their exact statement, not by a keyword hit.

## Order and dependency gates

1. Establish divided powers, ordinary principal parts and their distinct differential modules. Cite known foundations with exact opened locators; prove only the additional forms and corrections actually needed.
2. Distinguish the ordinary infinitesimal site, the crystalline site, weak-formal tests and their coefficient categories before any comparison statement.
3. Fix relative Frobenius, Cartier, covariance and signs. Introduce finite group schemes, co-Lie complexes and Barsotti–Tate groups before reconstruction, deformation and inertia.
4. Treat integral Lefschetz and stable restriction before their hypersurface/abelian-surface applications. Preserve the differences between stable ranks and groups, geometric generic and fixed-surface assertions, geometric and arithmetic images.
5. Build connections and their affine cohomology before Gauss–Manin, Picard–Fuchs, Cartier duality and projective connections.
6. Develop polynomial laws and finite-set operations before universal cochains, integral divided-power forms, repairs, shadows and reconstruction.
7. State newer prismatic comparisons only after their hypotheses and exact relationship to the crystalline results have been verified.

## Canonical earlier units

The 110 TeX files contain 40 top-level mathematical bodies, 28 within Tome A and 12 devoted to excluded cycle/Fourier subjects. The remaining files are edition wrappers, build copies, preambles or historical revisions. `records/ARCHITECTURE_UNIT_MAP.tsv` identifies every source path and its canonical status; no wrapper is a distinct proof obligation. Word counts are whitespace-token counts, not a claim about typeset length.

| Canonical source body | Placement |
| --- | --- |
| `01_infinitesimal_transport.tex` | 01: Divided powers, principal parts and infinitesimal transport |
| `02_infinitesimal_sites.tex` | 02: Infinitesimal sites, stratifications and crystalline comparison |
| `03_divided_power_algebra.tex` | 01: Divided powers, principal parts and infinitesimal transport |
| `04_crystalline_realization.tex` | 03: Frobenius, Cartier descent and crystalline realizations |
| `05_frobenius_cartier.tex` | 03: Frobenius, Cartier descent and crystalline realizations |
| `06_universal_extensions.tex` | 05: Universal extensions, deformation and integral reconstruction |
| `07_integral_lefschetz.tex` | 07: Integral and Frobenius-stable Lefschetz theorems |
| `08_hypersurface_monodromy.tex` | 08: Ordinary hypersurfaces and finite monodromy |
| `09_weak_formal.tex` | 13: Weak-formal cohomology and rigid comparison |
| `a_01_operations_witt.tex` | 14: Witt groups, polynomial laws and representation operations |
| `a_02_operations_finite_sets.tex` | 14: Witt groups, polynomial laws and representation operations |
| `a_03_operations_simplicial_models.tex` | 15: Simplicial models, universal cochains and reconstruction |
| `a_04_operations_universal_cochains.tex` | 15: Simplicial models, universal cochains and reconstruction |
| `a_05_operations_polynomial_laws.tex` | 14: Witt groups, polynomial laws and representation operations |
| `a_06_operations_pd_forms.tex` | 16: Divided-power forms, integral repairs and numerical obstructions |
| `a_06b_operations_integral_repair.tex` | 16: Divided-power forms, integral repairs and numerical obstructions |
| `a_07_operations_shadows.tex` | 17: Coalgebras, shadows and automorphisms of operations |
| `a_08_operations_coalgebras.tex` | 17: Coalgebras, shadows and automorphisms of operations |
| `a_09_operations_automorphisms.tex` | 17: Coalgebras, shadows and automorphisms of operations |
| `b_chow_geometric_cases.tex` | TOME_B: TOME_B |
| `b_chow_relations.tex` | TOME_B: TOME_B |
| `b_chow_surfaces_k3.tex` | TOME_B: TOME_B |
| `b_correspondences.tex` | TOME_B: TOME_B |
| `b_cycle_equivalence.tex` | TOME_B: TOME_B |
| `b_jacobian_projectors.tex` | TOME_B: TOME_B |
| `b_lefschetz_algebras.tex` | TOME_B: TOME_B |
| `b_picard_albanese.tex` | TOME_B: TOME_B |
| `c_cartier_connections.tex` | 03: Frobenius, Cartier descent and crystalline realizations |
| `c_cartier_trace_pairing.tex` | 12: Cartier trace, exact-form duality and curve Frobenius |
| `c_connection_torsors.tex` | 11: Gauss–Manin connections, Picard–Fuchs equations and projective connections |
| `c_fourier_chow.tex` | TOME_B: TOME_B |
| `c_fourier_inversion.tex` | TOME_B: TOME_B |
| `c_fourier_kernels.tex` | TOME_B: TOME_B |
| `c_fourier_polarizations.tex` | TOME_B: TOME_B |
| `c_gauss_manin_filtration.tex` | 11: Gauss–Manin connections, Picard–Fuchs equations and projective connections |
| `c_pcurvature_triviality.tex` | 11: Gauss–Manin connections, Picard–Fuchs equations and projective connections |
| `c_period_derived_torsors.tex` | 11: Gauss–Manin connections, Picard–Fuchs equations and projective connections |
| `c_picard_connections.tex` | 11: Gauss–Manin connections, Picard–Fuchs equations and projective connections |
| `c_picard_fuchs.tex` | 11: Gauss–Manin connections, Picard–Fuchs equations and projective connections |
| `c_projective_connections.tex` | 11: Gauss–Manin connections, Picard–Fuchs equations and projective connections |

## Mandatory expanded volume proof corpus

| Manuscript | Placement | Theorem-like environments | Proof environments |
| --- | --- | ---: | ---: |
| `01_hypersurface` | 08 | 42 | 39 |
| `02_inertia` | 06 | 104 | 103 |
| `02b_small_primes` | 06 | 45 | 44 |
| `03a_theta_monodromy` | 09 | 107 | 107 |
| `03b_frobenius_ranks` | 09 | 134 | 134 |
| `03c_nonordinary_monodromy` | 10 | 214 | 212 |
| `04_lefschetz` | 07 | 52 | 52 |
| `05a_ordinary_crystals` | 02 | 14 | 16 |
| `05b_weak_formal` | 13 | 53 | 49 |

A theorem-environment count is a locating aid. Definitions, examples with claims, prose constructions, alternate proofs and introduction/body duplicates still need judgment. These nine manuscripts are not replaced by the shorter survey units. The ten standalone papers in `ours/PAPERS.tsv` bring additional obligations, especially formal-group lattices, invariant derivatives, Poincaré radii and divided-power cochain obstructions.

## First current verification unit

The bounded Cartier pairing corrections form the first statement-only verification packet in `records/BLIND_STATEMENTS_FIRST.md`: CT9-1 through CT9-5, with a separate finite PD coefficient theorem for source checking. The Cartier unit belongs mathematically to Chapter 12. It must not be relabelled a completed Chapter 1 merely because it is verified first. The authored first unit is chapters/01_cartier_pairing.tex. All 34 earlier Cartier result-ledger rows have explicit placements in records/CARTIER_COVERAGE.tsv. Statement-only CT9 and higher-boundary reproofs are preserved in records/ROOT_CARTIER_BLIND.md and records/BOUNDARY_BLIND_SOURCES.md; their limits and source-exposed checks are distinguished in records/CARTIER_SOURCE_CHECKS.md. Whole-chapter referee, final builds and visual review remain separate gates; drafting and bounded checks alone do not declare the chapter complete. The initial proof packet contains no source proof or approach hints.

## Scope conflicts and ancillary routing

The supplied index contains statements from cotes outside the 18 supplied Tome A cotes, including graph-embedding and profinite-group statements. Every such eid remains in the inventory. Appendix A is an ancillary mathematical destination for a statement whose proof is needed here; Appendix B is a reconciliation destination, not a licence to omit it. A known result used only as a boundary or an excluded Tome B subject is stated only at its required scope and cited by its exact source. A genuinely duplicated or nonmathematical record receives its own reason identifying its content and survivor. No generic out-of-scope deletion is permitted.

The later recovery of 745 truncated index excerpts from the final dossier preserves the earlier checkpoint and the new record identities separately. Their provisional routes require reassessment from the recovered mathematical statements; no route or proof status is upgraded automatically. In particular documentary titles, reading questions and withdrawn assertions are not treated as missing theorem proofs.

Examples requiring individual decisions include `E:DOSSIER_CRISTAUX_DESCENTES:D12-1218` (graph embeddings in surfaces) and `E:DOSSIER_DE_RHAM:CL-SA09-138E-013` (central profinite extension sections). Their source pages are not supplied among the 18 cotes; inherited reading must retain its attribution, and no new page inspection may be claimed.

## Completion gate for each chapter

Each chapter requires: every assigned statement reconciled; strongest checked hypotheses fixed; required proofs derived and compared; all main theorems independently re-proved from statements by a worker not shown their proofs; decisive tests including a failing control; exact opened-source attributions; separate explicitly incomplete statements; notation reconciliation; both LuaLaTeX builds; log repair and page-image inspection. The complete tome then requires separate refereeing and expert/newcomer readings. The supplied checker is a necessary syntactic gate and cannot replace these judgments.

## Next current verification unit

The isolated Chapter 1 statement packet is records/BLIND_STATEMENTS_CHAPTER_01.md, with its source-version and inventory map in records/CHAPTER_01_STATEMENT_MAP.tsv. It covers the two canonical bodies 03_divided_power_algebra.tex and 01_infinitesimal_transport.tex, while explicitly handing the latter's cohomology and site statements to Chapter 2. Chapter 1 writing is authorized as chapters/02_divided_powers_transport.tex. The isolated packet does not renew blindness for a worker who already saw a source argument. Additional indexed Chapter 1 material beyond these two bodies remains a separate reconciliation obligation.

## Current Chapter 1 reconciliation

The authored Chapter 1 now contains DP-1–DP-23, TR-1–TR-7, EX-1–EX-9, the exact principal-ideal criterion, and PE-1–PE-3. The three PE statements resolve the clean universal-envelope ring presentation with its full scalar and prime-power addition families. They do not reconstruct the overwritten final box on cote 5/035. The fixed-ideal operations counterexample is stated in its different category and is not used to refute the universal ring presentation.

Source coverage is recorded in records/CHAPTER_01_COVERAGE.tsv, with exact printed labels in records/CHAPTER_01_PRINTED_LABELS.tsv. Primary openings, separate statement-only reproofs and source comparisons are identified in records/CHAPTER_01_SOURCE_CHECKS.md and records/CHAPTER_01_OPENED_IDENTITIES.json. All-r coefficient normal forms and the additional envelope arguments have complete current proofs. Known foundations retain exact opened classical locators. The binary detector does not stand for an all-prime Dieudonné comparison.

The original table of 80 Chapter 1 routes above is an initial routing baseline. The inventory's statement-by-statement reconciliation reassigns 51 unrelated original routes to their appropriate later chapters, retaining every identity and reason. Actual current routes are in the main inventory and its original-route review, not inferred from a packet's coverage. Full historical cartesian claims, coefficient realizations, simplicial operations and the Chapter 2 handoffs retain their own proof obligations.

The first Chapter 1 snapshot has compiled in both editions. The PE successor is undergoing its separate full referee, rebuild and rendered-page gates; a successful source comparison alone is not final chapter acceptance.

## Chapter1 scope completion after checkpoint02

The successor at SHA25655f552483c5494e093c7e7402f42041fa882cbee655fc83ef2c1994fe00a309a resolves the exact ordinary-pro cartesian assertion of SA15-205, including arbitrary sheaves and a specific canonical AR non-isomorphism. CL-SA15-182 is the separate formalization/stationary component, without a cartesian clause. V1,D1, the full coefficient/refinement/reconstruction statements, finite W(k) local-Artinian consequence, digit bounds and small source-domain corrections are now printed. Exact maps are in CHAPTER_01_PRINTED_LABELS.tsv; the independent source-exposed referee and fresh build/render gates remain root-owned. The inventory's96 former scope gates have individual dispositions in INVENTORY_CHAPTER01_GAP_CLASSIFICATION.tsv; site/cohomology and differential-smoothness assertions remain explicit Chapter2 assignments, not discarded or accepted from a narrower theorem. Classical attribution of PE1/PE3 and pointwise Exp/Log is corrected using currently opened primary sources; prior complete rederivations are preserved in records.

## Chapter2 production acceptance — 2026-12-05T16:31:54.211960+00:00

Chapter2 is accepted at source16e21299a2a09b28d35f6131475f020241d9925d33980b454cb19676101e649c. The final CC0 edition has123pages and the reader edition131pages. Both builds passed; final changed-page visual reviews carry the preceding full inspections through the exact narrow deltas. The ineffective samepage attempt and successful local-height repair are preserved separately. The unmodified supplied diagnostic prints complete, but this does not establish mathematical or whole-tome completeness.

The192reviewed entries were applied through the guarded builder: master9492rows, with225proved,152known/cited,9false-as-stated with proved corrections,48documentary dispositions,98documented exact physical idea copies, and1proved under explicit hypotheses whose general criterion remains open. All6897original eids and38014historical events remain preserved. The remaining whole rows total8960, counting the qualified criterion; individual residual clauses are retained explicitly.

The actual-sheaf completed-cohomology counterexample, exact common-denominator kernel and positive comparison criteria are fully printed and reviewed. It refutes the proposed flatness-only sufficiency at the identified actual-sheaf scope; the historical conditional assertion and different pro/derived settings are preserved. The perfect-field integral Witt dimension bound is proved; the distinct Artin-base variant remains open. Chapter3 statement intake can now proceed to re-derivation. The full tome remains INCOMPLETE.


## Chapter3 acceptance, 5 December2026 at19:19UTC

The complete current Chapter3 exposition, proof/source checks and both-edition production gates are accepted. Its398-row intake has192 settled whole-row dispositions, six explicitly qualified proofs and200 retained later/residual obligations. Thirteen exact current result/input rows are added. The guarded receipt is records/INVENTORY_CHAPTER03_APPLICATION_RECEIPT.json; final sources and both reviewed PDF hashes are in records/INVENTORY_CHAPTER03_ROOT_GO.json. Chapter4 intake starts only after this acceptance. Current primary04 routing has116rows; the original provisional outline counts above are historical planning counts, not present coverage totals.


## Chapter4 admission and retained routing gate — 7 December 2026

The26 reviewed production fragments are included in both accepted master editions. The scoped492-row admission and both-edition gates are complete as recorded by the final16 root approval and transaction. This preserves the historical plan and all earlier version records. The whole Chapter4 closing gate remains the49 current-home04 rows that the broader inventory census found outside the admitted set. Their original routing matrix assigns23 to05,18 to06,5 documentary entries toB, and one each to07,09,16; each exact statement and route is being judged before those updates are applied. The next mathematical chapter remains05, Universal extensions, deformation and integral reconstruction. No construction of that chapter has begun.


## Chapter4 accepted; Chapter5 active — 2026-12-07T18:18:00.931465+00:00

Chapter4 is accepted at its exact printed and explicitly qualified scopes. The49 separately reviewed routes are applied, leaving exactly400 current-home04 rows (170 admitted existing and230 new), all covered by the accepted text. All492 admitted scopes and370 accepted component labels remain bound to both editions. The source gaps, corrected historical variants and later-chapter obligations remain explicit; the all-base L6 construction and Hodge triangle are still Chapter5 obligations. Chapter5, Universal extensions, deformation and integral reconstruction, is now active. The exact acceptance is records/CONTINUATION_CH04_ROOT_CHAPTER_ACCEPTANCE.json. Telegram002 adds human provenance first for each next entry and the existingII.A provenance re-sort before final tome delivery; no completed census or human expert review is inferred.
