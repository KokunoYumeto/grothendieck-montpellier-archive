# Chapter 1 inventory handoff

## Present state

The rebuilt inventory has **9,209 rows**, with **6,897 exact assigned index eids** and all **745** uniquely matched later-final dossier recoveries retained. It now includes **32 explicit inline assertion groups** from the two canonical Chapter 1 source bodies and their diagnostics. These groups account for the 35 previously blank physical rows in the packet map: three diagnostic passages refer to the same packet subjects as source-body passages. All **77** original packet rows now point to an existing inventory row.

No Chapter 1 row has been assigned a current proved status by this reconciliation. The 74 settled statuses from Chapter 12 remain unchanged: 43 `proved`, 29 `known, cited`, and two `false as stated; corrected statement proved`. The main inventory retains all original source statuses and competing cleanup/integration statements.

The physical source checks for unit1 and unit3 remain attributed to their historical authors. In addition to their 28 and 93 check-event records, the 79 and 77 individual audit-row judgments have now been attached to the historical registry with exact row locations and source-report attribution. The global registry therefore contains **36,756** event/judgment objects. Its source reports identify GPT-6 Astra Pro, `/root/read_136_a`, inherited effort; they do not expose a numerical effort value. None is represented as a new independent check in this run.

## Files to use

| File in records/ | Purpose |
|---|---|
| `INVENTORY_CHAPTER01_PACKET_ROWS.tsv` | Complete join of the original 77 physical packet/source rows to inventory IDs. The architecture-owned map and frozen packet were not modified. |
| `INVENTORY_CHAPTER01_SOURCE_MAP.tsv` | 224 statement-specific comparisons: 131 assigned index entries, 14 physical IDEA occurrences, five unit3 findings, 39 retained ledger statement versions, 32 inline assertion groups, and three formal body statements. |
| `INVENTORY_CHAPTER01_VERSIONS.tsv` | Nine rows with distinct cleanup/integration or revised-ledger forms. Their original statements and historical statuses remain visible. |
| `INVENTORY_CHAPTER01_EXTRA_STATEMENTS.md` | Proof-free handoff of nine additional assertions/specializations and three source-scope questions. This can be sent to a fresh worker before source proofs. |
| `INVENTORY_CHAPTER01_EXTRA_MAP.tsv` | Exact inventory eids and source locators for the extra packet, including its explicitly labelled adic specialization. |
| `INVENTORY_CHAPTER01_REMAINING_SCOPE.tsv` | 46 bounded index items needing additional placement, broader-scope checking, a source-scope decision, or an explicit adjacent statement. |
| `INVENTORY_CHAPTER01_ORIGINAL_ROUTE_REVIEW.tsv` | All 80 original provisional Chapter 1 index routes. Fifty-one have no counterpart in the selected packet. |
| `INVENTORY_CHAPTER01_HISTORY.json` | Unit-scoped old events and individual judgments, with their actual scopes and source locations. |
| `INVENTORY_CHAPTER01_BODY_ROWS.jsonl` | The 32 documentary source-body additions consumed by the builder. Each explicitly says its statement is an editorial extraction, not a verbatim source quotation. |
| `INVENTORY_CHAPTER01_RECONCILIATION_UPDATES.jsonl` | Documentary routing and complete-statement exposure updates only. No current proved statuses. |
| `INVENTORY_CHAPTER01_VALIDATION.json` | Identity/count checks, not a mathematical completion certificate. |
| `INVENTORY_CARTIER_LIBRARY_ABSENCE.tsv` | Reasons attached to the 45 real accepted Cartier source rows for not inventing an indexed library link. |

## Exact indexed results and materially different versions

**E:RESEARCH_SA15:thm:DE-PD-pi**, results library **229.66**, matches the p-operation criterion DP-6. Its cleanup preserves the theorem and records a proof slip: the coefficient `(r^p-r)/p!` was called an integer, although p=5,r=2 gives 1/4. The recorded repair is p-local integrality, with the selected coefficient still a unit. The cleanup identifies Stacks Tag 07GS as the same theorem. This is a genuine statement match; its current source opening, proof treatment, printed label and library backlink still depend on the writer/referee's final decision.

**E:RESEARCH_SA17:B:PD-bounds**, results library **699.224**, has a genuinely stronger integrated form. The original source assumes a p-adically complete ring and supplies sufficient nilpotence bounds. The integration removes completeness and gives the optimal exponent `tm-v_p(m!)` at exact total weight m over arbitrary Z_(p)-algebras, plus the least uniform cutoff when finite. The exceptional unbounded case is p=2,t=1,N>=2. Architecture has frozen this as DP-23 in `BLIND_STATEMENTS_CHAPTER_01_SUPPLEMENT_01.md`, hash `b47714010689c0001f1d770a928b9e3da27346e703551fe6f23667129bf89b4f`. Exact source: `source/index/STACKS_INTEGRATION.jsonl:675`; cleanup: `source/index/LIBRARY_UNITS.jsonl:2073`. The inventory worker has read that integrated proof and is not blind to it.

The source `E:DOSSIER_DE_RHAM:SA08-C206` supplies a related **tail ideal**, whose exponent is a minimum over all later weights. It is not the possibly nonmonotone exact-weight exponent. EX-4 preserves this additional statement. This particular row was already an intact final-source index statement; it is not one of the 745 recovered checkpoint excerpts.

The original unit ledgers contain 32 records. Seven further text versions occur elsewhere in the draft corpus, giving 39 retained versions of those result IDs in the comparison. The main changes are explicit arbitrary-module or arbitrary-base-change wording and differing audit/application histories. No row was deleted merely because two phrasings appear mathematically equivalent.

## Beyond-packet work that matters next

EX-1 separates ordinary finite-generator nilpotence from the PD-filtration bound. EX-2 states finite-DVR quotient PD nilpotence, beyond a topological-convergence statement. EX-3 preserves the source's rank-three torsion-free ring counterexample separately from the domain example used in DP-9. EX-5 through EX-7 expose generated PD ideals, the symmetric-algebra envelope identification, and the general Gamma direct-sum formula. EX-8 fixes the bounded-shift Artin–Rees category recorded in the source's later disposition. EX-9 is deliberately labelled a self-contained adic specialization of the completion claim, not a recovered verbatim full theorem.

Three remaining source-scope questions are not converted into ready theorem claims: the full normalized-sequence conditions for principal ideals with torsion; the overwritten selected p-typical relation presentation; and the full coherent stratified pro-formalization category and its cartesian identities. The corresponding records preserve their source uncertainties rather than calling a mathematical theorem open merely because its exact source scope is unresolved.

The main packet's finite locally free rational transport and proper field/elliptic cohomology statements also have narrower scopes than some historical general-module and Artin-base ordinary-abelian assertions. The map labels those as specializations or partial coverage. It does not silently merge them.

The 51 original provisional Chapter 1 routes without packet counterparts include graded and simplicial PD de Rham constructions, cochain operations, derived liftings, binomial models, and documentary source-check records. They are retained individually with their exact statements and locators. A completed DP/TR chapter would not, by itself, discharge that routed set.

## Source identity and finding-record limitations

Three reference-named eids have mismatched check-event text: `E:DOSSIER_CRISTAUX_DESCENTES:SOURCE:EGA0IV` actually records a Roby1963 source check; `E:DOSSIER_DE_RHAM:REF:Sullivan1977` records REF:Roby1963; and `E:DOSSIER_DE_RHAM:REF:deRham1931` records REF:SGA4XVII. Their exact eids are preserved. No mathematical statement or bibliography attribution is inferred from the misleading identifier alone.

The original five unit3 finding rows contained only the section's opening paragraph, sometimes stopping before a display. Their complete source sections were already retained in `INVENTORY_FINDINGS_COVERAGE.jsonl`. The inventory now also exposes complete statement-only forms in `current_proposed_statement`, joined to DP-9, DP-7, DP-13, DP-19 and DP-22. Original leads and source versions remain visible. Other finding sections still need their own statement-specific treatment; the generic finding extractor is not a proof or full-claim coverage certificate.

## Cartier library absence

The current 45 accepted Cartier source rows remain mapped to their actual printed labels. The bounded comparison of cote93/177–186 and the nine provisional Chapter 12 index routes established no same-scope indexed equivalent carrying a library number. `INVENTORY_CARTIER_LIBRARY_ABSENCE.tsv` records that reason against real inventory IDs. `INVENTORY_CARTIER_LIBRARY_LINKS.tsv` remains honestly header-only. No synthetic eid, number, or unrelated PD result was attached to Chapter 12 to satisfy a syntactic checker.

## Reproduction

Run `python deliverables/records/INVENTORY_reconcile_chapter01.py`, then `python deliverables/code/build_inventory.py source deliverables`. The first script does documentary joins and creates the source-body additions; the second retains all prior rows and accepted Chapter 12 decisions while applying the documentary Chapter 1 updates before root-owned decisions. The static extra packet/map and validation identify the handoff snapshot. The current main packet hash is `9f17f63b74d27e2dd6896aa3bdc310d6716f04203aed2b87fe24c5f696d5edec`.

This handoff completes the bounded inventory reconciliation requested for the selected packet. It does not certify the mathematics, all Chapter 1 source coverage, or the tome's completion gates.
