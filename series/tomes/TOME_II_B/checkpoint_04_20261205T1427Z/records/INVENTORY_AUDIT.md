# Initial inventory and source reconciliation

Date: 5 December 2026. Worker: `/root/inventory`, GPT-6 Astra (OpenAI), ChatGPT Pro mode; the numerical effort setting is not exposed to this worker. This is a documentary census and routing audit. It is not a mathematical re-proof, an originality determination, or a completeness certificate.

## Inventory coverage

The generated inventory contains **8,954 rows**:

- 8,436 rows preserve every `eid` and the complete original `text` of `index/ENTRIES_TOME.tsv`.
- 337 rows retain every occurrence in the 50 supplied `IDEAS.tsv` files. There are 162 distinct exact records; historical snapshots and altered versions remain distinguishable. The first draft directory has no `IDEAS.tsv`; the second draft's root file contains 147 rows.
- 48 rows retain distinct current-paper statement candidates not joined to an index entry by a canonical crosswalk or exact normalized statement text.
- 116 rows retain distinct mathematical finding, correction, or dependency-qualification **blocks** from the 29 `NEW_FINDINGS*.md` documents. These are obligation blocks, not a count of new theorems. Some blocks contain several statements; their atomic decomposition and identity relative to the index remain pending.
- 17 rows retain the explicit `B-COR:*` results from the correspondences unit's `RESULTS_CITED.tsv`, including assertions presented in prose rather than theorem environments.

Every index text is preserved exactly, not replaced by a later cleaned statement. The joined reconciliation record retains the later Library and Stacks statement variants alongside their source identifiers, checks, fault notes, recorded comparisons, and proof hashes. Editorial decisions must select the statement that survives the mathematical review; this program selects none.

The 3,476 indexed result rows comprise 990 theorems, 1,150 propositions, 936 lemmas, 398 corollaries, and 2 counterexamples. The remaining 4,960 rows comprise 4,958 claims and 2 conjectures. These are the source index's classifications, not new judgments about their truth.

## Paper statement census

The canonical paper set is the 31 current TeX files under the two `volumes/*/papers/` directories and the 10 current `ours/*/src/paper.tex` files. It contains 1,214 recognized theorem-style statement occurrences, of which 1,164 have an exact canonical-crosswalk or normalized-text join to the index. The unmatched occurrences give 48 exact-distinct additional candidates; two additional occurrences repeat exact candidate text.

The wider scan includes all 96 TeX files under `volumes/` and `ours/`, including earlier versions and auxiliary sources, and records 2,805 statement occurrences. This is a syntactic census. It does not assert that every mathematical assertion appears in a theorem environment. The 17 correspondence result records were added separately for precisely that reason. Other prose assertions and other draft-unit result tables still require chapter-by-chapter reconciliation.

For normalization, only comments, surrounding theorem-environment delimiters, labels, and whitespace are removed. A canonical crosswalk joins the exact paper stem and label. No semantic similarity score is used. A label-only match appears only as a **candidate source route**, never as a mathematical identity or a completed merge.

## Historical checks

The audit retains 27,830 historical check occurrences from the Library-unit objects, the Stacks-integration objects, and 100 supplied `CHECK_EVENTS.tsv` files. Exact duplicate raw records are represented once with all occurrences, giving 16,799 distinct documentary event records. Certain documentary joins exist for 4,125 index entries. There are 10,356 historical check occurrences not joined by a certain index key; they remain in the audit records.

Each raw check record is retained without rewriting the model, effort, date, scope, outcome, or exposure limitations. A missing effort setting is not filled from another record. The Stacks-integration objects generally do not supply a model and date in their `check` field; this absence is stated explicitly. A failed join is not a finding that a statement has never been checked.

The current inventory's pending status means that the present run's required mathematical reconstruction has not yet been recorded. It does not erase or downgrade inherited checks. The program performs **zero mathematical proof checks**.

## Cleanup and merge reconciliation

The Library objects confirm 2,508 preserved pre-cleanup statements, 428 fault notes, 629 nonempty `same_as` relations, and one dropped record. The `clean.action` values are 2,738 `keep`, 579 `merge`, one `drop`, and 150 absent. Thus `clean.action=merge` alone does not count all the supplied merge relations.

The 629 `same_as` targets are all present among the supplied Library objects and contain no directed cycle. However, the separate `LIBRARY.tsv` table fills its `survivor` column for only 150 rows. The remaining 479 `same_as` relations have a blank `survivor` field in that table. `INVENTORY_MERGES.tsv` records both values, each complete chain, and the terminal Library number. The blank field must not silently override the explicit `same_as` record, and the inherited merge still needs the required statement comparison before final editorial adoption.

The Stacks integration has 379 rows: 269 `known`, 103 `refines`, and 7 `ours`. There are 104 `gap` fields and 23 `hypotheses_removed` fields. These source classifications and stated repairs are retained rather than independently certified here. In particular, `origin=ours` does not justify a novelty claim without the required source comparison.

## Proof-location routing

Exact matching against `MANIFEST.tsv` resolves neither 5,759 original statement paths nor 1,275 nonempty original proof paths. This does **not** show that their statements or proofs are missing from the package: the package often supplies a consolidated paper or a Library proof in place of an earlier path. All index statements remain available in the index itself.

The conservative proof-routing audit partitions the 3,476 indexed result rows as follows:

| Documentary route | Rows |
| --- | ---: |
| Direct proof path or proof object keyed by the exact eid | 3,250 |
| Exact canonical-paper statement route; proof location still to inspect | 105 |
| Label-only source candidates; equivalence not inferred | 29 |
| Inherited merge survivor has proof text; scope comparison required | 8 |
| No route found by these methods; source investigation remains pending | 84 |

These are source-routing categories, not proof-status categories. The 84 unresolved routes include records of classical results, introductory theorem restatements, and source versions that may have another supplied representative. They must be investigated individually. No result has been declared false, open, or unproved from this routing test.

## Scope decisions still required

The unified earlier drafts contain material assigned to Tome A, including crystals, divided powers, connections, and weak-formal cohomology. Every supplied idea and mathematical finding block is retained in the census so that exclusion can be explicit and justified. The main tome should not acquire a Tome A chapter merely because its source record was included here.

Some `NEW_FINDINGS` records expressly disclaim novelty or record an unresolved dependency rather than a new result. Their exact limits remain in their inventory statements. The 135-section discovery table distinguishes 19 status or provenance sections from the 116 mathematical obligation blocks; composite blocks still need atomic result extraction. For example, the first draft's correction summary groups several distinct normalization and scope corrections.

## Safe regeneration

Run `python code/build_inventory.py SOURCE_DIRECTORY OUTPUT_DIRECTORY` from any working directory. The script retains the generated baseline in `records/INVENTORY_GENERATED.tsv`. On regeneration it compares the existing edited inventory with that baseline, preserves edited fields, retains manually added rows, then applies explicit amendments from `records/INVENTORY_AMENDMENTS.jsonl`.

An amendment has the form:

```json
{"source_id":"B-COR:category","set":{"printed_label":"prop-correspondence-category","status":"known, cited"}}
```

This example documents the syntax only; it is not an applied editorial decision. `row_id` may replace `source_id`. An amendment with no unique matching row raises an error. The initial generated inventory always retains pending mathematical status; the current edited inventory may contain subsequent, documented decisions.

Integrity assertions verify unique row identifiers, exact index-eid coverage, exact original index text, nonempty required fields, and row-specific reasons. A separate temporary-directory rebuild test verifies both preservation of a manual field edit and application of a `source_id` amendment without changing the production inventory. These checks test record integrity, not mathematics.

## Files and continuation

- `INVENTORY.tsv`: current editable inventory.
- `records/INVENTORY_GENERATED.tsv`: generated baseline used to preserve edits.
- `records/INVENTORY_SUMMARY.json`: exact documentary counts.
- `records/INVENTORY_LOCATORS.tsv`: original and resolved source paths.
- `records/INVENTORY_PROOF_ROUTES.tsv`: conservative proof-source routes for every eid.
- `records/INVENTORY_MERGES.tsv`: 629 inherited merge relations and terminal-number routing.
- `records/INVENTORY_FAULTS.tsv`: all 428 inherited fault notes, with settlement pending.
- `records/INVENTORY_STATEMENT_CANDIDATES.tsv`: all 2,805 paper statement occurrences.
- `records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv`: all 135 discovery sections and their inventory destinations.
- `records/INVENTORY_UNMAPPED_CHECKS.tsv`: historical checks awaiting a certain join.
- `records/SOURCE_RECORDS/`: exact source variants and documentary provenance joined by stable identifiers.

Main inventory ownership returned to the root writer after the 8,954-row build. Subsequent mathematical adjudication, printed labels, page references, citations, and exclusion reasons are the root writer's decisions and must be supported by their own records. No completion gate has been passed by this initial inventory work.
