# Independent audit of the ten early forms sections — working record

This audit follows the completed six-section categorical audit. It checks the revised prose against the five records and the primary pages; it does not count a record label or source-search hit as a proof reading.

## Prose read completely so far

- root_figures-and-strata.tex, including the added strict dimension growth and distinct two-/three-stratum shadow counterexamples.
- root_forms-order.tex, including the newly added local configuration-admission mechanism.
- root_forms-lattices.tex.
- root_forms-refinement.tex, including all five converse-representation clauses, both directions, the omitted-member counterexample, the primitive subdivision proof, and the six-figure carrier counterexample.
- root_forms-loci.tex.
- root_forms-compatibility.tex, before the forthcoming added four-figure test of formula (1.24b).

## Primary reading actually completed in this audit

All listed pages were read completely in French and corresponding English, including diagrams and amendments, in bounded nontruncated batches.

- 156-4: 002–005,009–013,054–066,088–089.
- 156-6: 002–036,046–047,051,055,062,065–067,072–073,093–094.

This is independent-audit reading, additional to the assigned authors’ Part A reading. Other primary ranges and source proofs remain to be checked as the corresponding sections settle.

## Corrections found and current disposition

1. The geometric definition omitted strict dimension growth along proper incidences (156-4/003). The author added it and explained the equal-dimensional oscillating-curve frontier and the resulting incidence-chain bound. Reread: pass.
2. The two-element chain has duplicate small shadows and refutes objectwise faithfulness, but its deduplicated family is admissible. A three-stratum poset a,b<x gives distinct small shadows {a},{b},{a,b} with empty top residual, refuting literal family admissibility. Both examples are now explicitly distinguished and pass. The independent discovery/root verification is logged in new_findings/early_shadow_admissibility.md.
3. The local finite-configuration admission rules on 156-4/009–011 needed explicit treatment. The added paragraph records singleton admission, hereditary closure, incidence lower closure, finite compatible unions, and reconstruction. Reread: pass.
4. Large and small multishadows were described as automatically retaining one distinct member per stratum. The small family can have repetitions before the internal-locus axiom; correction requested.
5. The tentative refinement-supremum/infimum criterion on 156-6/013 is false even under At1–At10. The full four-figure model is saved in new_findings/1566_013_refinement_lattice_countermodel.md. The author independently checked it and is incorporating it in compatibility.
6. The distinction between deployment multishadows and large shadows on 156-6/016 can be made concrete by the midpoint: m belongs to the new deployment and not the old deployment, so underlying-support inclusion already fails for the incidence multishadows. An explicit sentence is being added.
7. Several READING destinations referred to figures-and-strata although the completed argument is in forms-order/refinement/loci/compatibility. Record-only corrections are authorized; 23 old/new changes are individually logged in PART_E_v3_reading_destination_changes.tsv. All substantive descriptions are preserved.
8. The Hua FIELD destination forms-lattices is stale for the polar counterexample, which belongs to forms-supports. Its 156-6 inverse-image, spaciousness, and trivial-refinement results belong to forms-morphisms and forms-loci. Refresh requested; the main proof/source check will accompany the relevant sections.

## Mathematical checks completed

The prime-versus-irreducible distinction is correct; generation alone gives an order embedding, while primality is equivalent to bounded unions of deployments. The lower-set proof, finite distributive-lattice comparison, infinite initial-segment example, disjoint product, and component graph argument all pass. The point-to-least-set converse requires separation, correctly supplied.

The large-shadow representation’s five clauses match the primary page sequence, with canonical-member admission retained from scan032 despite its omission in scan034. The forward proof recovers a point as the unique global residual point; inclusion gives refinement, canonical elementary membership gives incidence, and least carriers recover the set-figure structure. The reverse proof uses principal refinement ideals and carrier composition. The family {empty,U} with U={{a},{a,b}} validates the omitted-membership warning.

The locus proof gives local, not global, faithfulness. An internal locus distinguishes a missing incident stratum, and the fixed principal lattice is recovered. Trivial refinement makes internal refinement equality and therefore forces a discrete stratum order under At8. Thickness and quasi-density have distinct strengths, and neither alone retains omitted compatible unions. The source’s upward inheritance sentence in scan094 is not promoted to a theorem.

The compatibility section correctly separates point detection from open-cell separation. Its five-figure heredity counterexample satisfies the prime carrier core and fails point detection at exactly the needed implication. The relative disjointness argument is valid: equal old carriers would lie in the common old subfigure, while unequal carriers are separated by At10. Absolute overlap-shape criteria require their extra shape hypothesis and do not supply relative gluing automatically.

## Still outstanding

Complete primary checks for 156-4 refinement/compatibility/support ranges, 156-6 morphism/compatibility/gluing/support/subdivision ranges; full prose checks for the remaining four forms sections as they become available; exact recovered-source and Hua comparisons; final IDEA/result refresh; authored row-level certification of all five records and final hashes.


## Superseded by final closure

All outstanding items above are closed in PART_E_v3_root_forms.md and its224-row ledger. The final audit read all181 bilingual source pages, all ten complete sections, the named operative SA21/Hua proof ranges and all late corrections. The historical working entries above record the earlier state, not the final verdict.
