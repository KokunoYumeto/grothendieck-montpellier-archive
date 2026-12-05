# Chapter 1 acceptance proposals and remaining scope

## Decision boundary

This is a documentary, row-specific handoff to the root coordinator and the full-chapter referee. **No Chapter 1 mathematical status has been promoted.** The current inventory has 9,215 unique rows, including all 6,897 assigned index eids. The 74 previously settled Chapter 12 rows and all 36,756 retained historical check/judgment objects remain in place. The six new rows have pending current statuses.

The reproducible generator is `records/INVENTORY_prepare_chapter01_proposals.py`. It produces `INVENTORY_CHAPTER01_ACCEPTANCE_PROPOSALS.tsv` and `.jsonl`, the explicit pending-row register `INVENTORY_CHAPTER01_ACCEPTANCE_GAPS.tsv`, the exact proposed library links, and the proof/packet hash manifest. Its proposals are **not loaded by the main builder**. Only its 51 documentary routing corrections and new pending rows are applied. Root-owned decisions continue to take precedence.

The proposal table has 232 rows: 224 retained source/packet comparisons, two current public-source corrections, four precise new current derivation statements, and two all-prime detector rows with only a partial binary match. Of these, 136 have a settled-status candidate conditional on root/referee/build acceptance: 60 `known, cited`, 72 `proved`, and four `false as stated; corrected statement proved`. The remaining 96 have no settled status proposed. These counts are not a chapter-completion claim.

## Exact library matches

| Indexed source | Library number | Current printed label | Scope |
|---|---:|---|---|
| E:RESEARCH_SA15:thm:DE-PD-pi | 229.66 | prop:pd-single-operation | Same ideal-level p-operation criterion for every Z_(p)-algebra, including p=2 and torsion. The old proof's integrality slip is repaired. The theorem is classical and receives `known, cited`. |
| E:RESEARCH_SA17:B:PD-bounds | 699.224 | thm:pd-canonical-weight | Exact strengthened same-eid integration form, with arbitrary Z_(p)-algebras, exact weights and least cutoff. It includes the earlier complete-ring statement. Original and integrated versions remain distinct. |

The exact URLs and source locators are in `INVENTORY_CHAPTER01_LIBRARY_LINKS_PROPOSED.tsv`. Printed theorem numbers and pages are deliberately blank until the accepted final aux files are read. The manifest includes both proposal records and their scope restrictions.

Library 699.233 (`E:RESEARCH_SA17:B:finite-PD`) and 252.2 (`E:VOL_III_B_CRYSTALS:lem-dieu-finite-detector`) quantify over every prime. The current `prop:pd-binary-detector` proves only p=2. They are retained as partial matches and excluded from the exact-link manifest; neither their full assertions nor their Dieudonne applications are settled by this chapter.

The additional numbered candidates found by principal-parts/canonical-PD/gamma_p searches concern Laurent principal parts in weak formal geometry, PD-torsion-free Dieudonne classes, or graded/cochain operations. No further exact numbered-library match was established.

## New current rows

The version-specific public-source corrections are:

- `CURRENT_CORRECTION:Stacks07LJ:characteristic-two-detector`, linked to `prop:pd-binary-detector`. The actual opened Example 60.22.1 formula omits the binary mixed term. The retained corrected operations include gamma_3 and gamma_4, with higher operations zero. Its exact source receipt and finite negative control are in `EXTERNAL_STACKS_07LJ_SOURCE_NOTE.md` and the companion check JSON.
- `CURRENT_CORRECTION:KKM2502.05956v2:universal-presentation-sign`, linked to `ex:pd-presentation-sign`. The actual arXiv v2 HTML §5 display `S5.Ex33`, immediately before Theorem 5.4, prints a plus sign before the mixed sum in the universal-module relation. The correct relation has a minus sign. This is separate from the assigned missing specialized derivation term and Remark 6.4 indecomposable diagnostic. The fetched v2 hash and exact locator are retained; no assertion about another version is made.

Four statements newly present in the frozen fresh-worker proof are also registered, with exact source locators in `PD_EXTRA_STATEMENT_ONLY_REPROOF.md`:

- `CURRENT_DERIVATION:CH01:weaker-p-typical-relations`: the explicit square-zero counterexample to a specified weaker operation list. It does not refute an unidentified manuscript list.
- `CURRENT_DERIVATION:CH01:bounded-shift-formalization`: the faithful shifted principal-parts functor and its chain-map extension, retaining the R-module rather than common left A-module qualification.
- `CURRENT_DERIVATION:CH01:zero-limit-not-ar-zero`: the multiplication-by-p sequence of copies of Z.
- `CURRENT_DERIVATION:CH01:inverse-limit-not-exact`: the levelwise exact sequence built from p^n Z, Z and Z/p^n.

The writer has been sent all four keys and is assigning exact labels. Their current inventory rows remain pending until placement and root acceptance are recorded. They are not fabricated original eids and carry no novelty-priority claim.

## Whole-row gates that must survive acceptance of the chapter

**Historical Q2 remains a source-identification gate.** The overwritten cote 5/035 list has unresolved exponent, factorial, index and inequality alternatives. The valid single-operation criterion, a clean principal presentation, and the fresh counterexample to an explicitly weaker list do not identify that literal historical list. Rows CL-SA15-033 and SA15-48 remain separate. The later principal criterion in SA15-76 is different: the source referee has matched its full identities at cote 5/045:21–56, and it has an exact acceptance proposal at `prop:pd-principal-sequence`.

**Historical Q3 remains broader than the components proved.** CL-SA15-182 and SA15-205 contain cartesian/stratified pro-category assertions whose whole scope is not matched. Liu's December 2, 2025 Definition 5.1 and Remark 5.3 p.16 exactly support the bounded-shift quotient statement; Definitions 5.9 and Lemmas 5.11–5.13 support additional formalization components. The opened Fiorot version uses ordinary Pro(Coh), on a smooth separated finite-type scheme over C. These categories and hypotheses remain explicit.

**The completion match is an adic specialization.** The current EX-9 statement is supported by Stacks Tag 05GG for arbitrary rings and modules with a finitely generated ideal, stronger than the old Noetherian specialization. That does not reconstruct every sheaf/pro-object assertion recorded in SA15-203. The proposal retains partial whole-row coverage there while crediting the exact current classical theorem.

**Other retained source gates include** the original Artinian/residue-field initial category in CL-SA15-005/SA15-6; the length hypothesis in CL-SA15-009; valuation settings broader than the DVR packet; the full multinomial and coefficient-refinement assertions beyond the exact printed components; source reading/proposed-computation records; and the formalization/version claims. These rows have individual explanations in the gap table. A proof of a related result is not used to erase their extra content.

**CI-1–CI-6 remain Chapter 2 handoffs.** In particular no broad cohomology/base-change theorem, ordinary abelian scheme statement over an Artin base, or general infinitesimal/coherent comparison is accepted from the Chapter 1 coefficient-calculus proofs. Physical CR02 idea rows therefore remain partially covered.

## Proof exposure and receipts

`PD_STATEMENT_ONLY_REPROOF.md` covers DP-1–23 and TR-1–6 from statement-only packets. Its unchanged SHA-256 is `ad9e9c66fcc52d3fe6874cc80f9d7e2a8a7f921f28fcc5d248e96b516517c6b5`.

`PD_EXTRA_STATEMENT_ONLY_REPROOF.md` covers EX-1–9, the precise EX-Q statements, and the appended TR-7 arbitrary-module proof. Its current frozen SHA-256 is `728f29fb20b0a2ddf86131625021d1b07560e7d39a066b4907d9e239d6b6b28f`.

Root's main and extra derivations remain separately retained and hashed in the manifest. The root main record expressly does not itself supply all of the free algebra, p-operation sufficiency and full Beck-formalism proofs; the fresh-worker and actual known-source coverage must be used for those. The root's earlier finite-PD statement exposure and binary correction exposure remain disclosed. The root extra record changed by an append-only TR-7 proof; the manifest records its current hash rather than incorrectly calling the earlier hash unchanged.

The four proof-record links in a row identify the available check record set; they do not assert that every listed proof independently establishes every component of that row. The fresh worker is a same-model statement-only reproof, not an independent-model review or a formal certificate. The inventory agent's work is identity, scope, status and provenance comparison. Final source/referee/build acceptance belongs to the coordinator.

## Routing and reproduction

`INVENTORY_CHAPTER01_ROUTE_CORRECTIONS.tsv/.jsonl` gives all 51 corrected routes with statement-specific reasons and original source locations. Restricted PD sites move to Chapter 2; graded cochain mathematics to Chapters 15–16; automorphisms, convolution and completed operation groups to Chapter 17; weak-formal Laurent principal parts to Chapter 13; and genuinely different source/check-event material to its appropriate chapter or ancillary/documentary appendix. No row or historical status is removed.

Run the proposal generator to refresh label-presence snapshots after writer changes. Then run `python deliverables/code/build_inventory.py source deliverables` to rebuild only the pending additions and documentary routes. Do not copy proposal statuses into accepted decisions until root/referee/build acceptance. The clean principal-envelope supplements PE-1–3 were added after this bounded packet reconciliation; their current proof/placement acceptance remains a separate coordinator step.
