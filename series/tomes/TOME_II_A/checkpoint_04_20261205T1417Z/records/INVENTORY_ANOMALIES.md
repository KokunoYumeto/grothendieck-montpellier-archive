# Inventory reconciliation and remaining judgment gates

## Coverage represented

The current inventory retains every one of the 6,897 assigned index eids exactly once. It also retains 307 additional distinct formal statement texts, every one of the 337 physical IDEA rows, 116 mathematical finding sections, and all 1,491 distinct statement texts in the prior draft result ledgers. The latter have 3,978 physical occurrences and 1,449 distinct source result IDs; 30 IDs have changed statement versions. Exact text matches do not establish mathematical equivalence of differently stated results.

The current additions are one checked published-source wording correction and 28 statement-level classical inputs used in the accepted Cartier chapter. The resulting 9,177 rows are coverage records, not 9,177 claimed new theorems. Finding sections can contain several assertions whose exact semantic joins remain to be judged. `SOURCE_COUNTS.json` records the generated counts and the current dispositions.

Every mathematical source status remains distinct from this run's status. The historical registry includes original, independent, bounded, provisional and proposed check tables with their actual fields and paths; inclusion does not promote a proposed check to an accepted proof. It also retains the library cleanup and integration judgments without automatically accepting them. There are 36,600 distinct preserved historical event/judgment objects at this checkpoint.

## The 745 truncated index excerpts

These records contained only an opening JSON brace or an ID field. This was a transport/extraction defect, not evidence that the underlying assertion was absent, nonmathematical or open. The first supplied secondary evidence was inadequate: 202 same-eid volume notes existed, but 180 merely reported that a JSON record had once been recovered; only 22 retained an actual mathematical assertion. Another 243 records had exact manuscript-page metadata, which did not uniquely reconstruct the lost claim.

The source identity gate is now resolved by a permitted smaller Drive supplement. The final dossier dated 27 November 2026, 07:07 UTC contains exactly one same-ID record in the corresponding part file for all 745 targets. Each recovered statement matches its consolidated final copy. All selected files match their available supplement and final-package manifests. The large source archive first attempted was rejected by the connector's 256 MiB size limit, an HTTP 413 response rather than an approval rejection; the successful supplement is 4,245,843 bytes.

The final dossier is later than the missing 05:21 checkpoint. No identity of their wording is asserted. The inventory leaves the original excerpt in `statement` and supplies the later statement, source kind, source status, reconstruction limits, manuscript locations and record hash in separate `recovered_*` columns. The exact mapping is in `INVENTORY_MISSING_STATEMENTS.tsv`, and the hashes and version limits are in `INVENTORY_RECOVERY_RECEIPT.json`. Original retrieved files remain outside this deliverable. Mathematical disposition and rederivation are separate from source recovery.

The final source distinguishes 197 claim records and 548 item records. The items include 136 reading questions, 103 unproved-claim records, 64 ideas of the earlier run, 62 other records, 56 self-flagged steps, 56 unpursued implications, 33 assertions withdrawn in the same text, 26 title/date records and 12 conjecture records. These are source classifications, not current decisions to omit or accept them. Directly keyed historical events were recovered for 673 targets; the complete final event register has 2,580 events.

## IDEA copies and versions

The 337 physical IDEA rows represent 162 exact records and 159 distinct IDs. There are 175 identical physical duplicates. The root ledger has 147 IDs; 12 additional IDs occur in the Lefschetz-algebra unit and require the Tome B scope comparison. Three IDs have older distinct text versions: C-GM-06, C-GM-07 and C-GM-08. Their later records add, respectively, radicial-localization scope; logarithmic-square/path/Fuchsian-variation material; and Azumaya/divided-square/Killing/jet material. `INVENTORY_IDEA_VERSIONS.tsv` gives a source-specific reason for every physical row. The differing versions are retained rather than declared equivalent.

## Library and integration judgments

The 3,314 library units retain both their proposed statements and, where supplied, their 2,458 pre-cleanup statements. The complete cleanup object is kept next to each row, including dependencies, reasons, removed hypotheses and check scope. Cleanup actions comprise 2,658 keeps, 554 merges and 21 drops; 81 units have no cleanup object. These actions are inherited judgments awaiting the required statement/proof comparison.

Of the 946 integration entries, 799 are labelled `known`. In 771 of those rows the cited exact-same-source reference is explicitly a result from the supplied research/archive corpus. The flag therefore does not justify treating these as external classical results or omitting proofs of our prior results. The largest such topic clusters are crystalline (385), fundamental-group/monodromy (`pione`, 176), and differential graded algebra (75). `INVENTORY_INTEGRATION_CREDIT.tsv` records each exact reference and its credit gate. The 17 integration merge targets use book-unit identifiers, not eids, so their identities must be resolved through their own scheme rather than an invalid direct eid comparison.

There is a separate identity mismatch at `E:DOSSIER_CRISTAUX_DESCENTES:SOURCE:Andre2023`: its excerpt is an ALPOGE20261120 check-event record, not an André theorem statement. It is retained with that anomaly, not silently replaced or interpreted as mathematical evidence about André's work.

## Bounded Cartier coverage decision

All nine provisional index routes to Chapter 12 were false topic matches. They concern ordinary-abelian unit stratifications, product-divisor cohomology, theta-tensor Pfaffians, birational radical maps, monodromy certificates or Frobenius-bundle endomorphisms. None is the same statement as a Chapter 12 result. Their separate mathematical obligations are preserved and their subject routes corrected in `INVENTORY_ROUTE_CORRECTIONS.jsonl`. No indexed library number has therefore been assigned to a Cartier result by conjectured equivalence. The empty `INVENTORY_CARTIER_LIBRARY_LINKS.tsv` is an explicit zero-established-match result, not a coverage certificate for the whole tome.

The nine formal prior Cartier statements TA-S00164 through TA-S00172 have matching current statements and hypotheses, with the normalization repairs documented by the separate referee. IDEA C-GM-05 and its identical physical copy are covered with their full example list. The overlapping C-GM-04 is only shared setup: its differential-operator and p-curvature claims remain for Chapter 3. All 34 C-TR ledger rows use the accepted writer coverage, preserving its actual statement-only versus source-exposed proof scopes. These decisions are recorded in `INVENTORY_CARTIER_ACCEPTED_DECISIONS.jsonl`; they do not claim a further proof by the inventory agent.

The inherited nonsmooth wording is kept alongside its correction: finite duality already induces the degree-minus-n cohomology-sheaf trace; concentration is required for identifying whole dualizing complexes with shifted sheaves. The distinct Tong 2010 correction restricts alternation of the quotient pairing to odd characteristic; its characteristic-two perfect rank-one pairing is symmetric and nonalternating. Neither correction is presented as a new pairing theorem.

## Reproduction order

The extraction scripts are original work of this run. A complete regeneration uses, in order, `INVENTORY_extract_findings.py`, `build_inventory.py`, `INVENTORY_recover_missing.py` (with the separately recovered source files), `INVENTORY_expand_draft_results.py`, `INVENTORY_reconcile_ideas.py`, `INVENTORY_cartier_known_results.py`, `build_inventory.py`, `INVENTORY_reconcile_cartier.py`, `INVENTORY_cartier_coverage_audit.py`, and `build_inventory.py` again. The recovery output files preserve the transformed statement evidence needed by the builder even when the transient original downloads are unavailable. Explicit coordinator decisions in `INVENTORY_DECISIONS.jsonl` are applied after the current accepted Cartier records and can refine them. Syntax/count checks cannot certify the thousands of remaining mathematical writing, proof, attribution and placement obligations.
