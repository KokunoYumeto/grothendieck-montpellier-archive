"""Prepare the sixth scheduled checkpoint note from actual admitted records."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import csv,json,hashlib

R=Path(__file__).resolve().parents[1]
def rows(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.now(timezone.utc).isoformat()
inventory=rows(R/'INVENTORY.tsv');states=Counter(v['status'] for v in inventory)
status=rows(R/'records/STATEMENT_STATUS.tsv');tiers=Counter(v['access_tier'] for v in status)
admission=json.loads((R/'records/INCIDENCE_ADMISSION_RECEIPT.json').read_text())
changes=json.loads((R/'records/INCIDENCE_ADMISSION_CHANGES.json').read_text())
check=json.loads((R/'records/STRUCTURAL_CHECK_AFTER_CHAPTER_05.json').read_text())
assert len(changes)==93 and len(status)==185
note=R/'SERIES_BOOK_IV_checkpoint_06_out.md';assert not note.exists()
body=rf"""# SERIES_BOOK_IV checkpoint 06 — outgoing note

Prepared {now}. Messages 001–004 are incorporated. The latest numbered-message listing is retained in the records; there is no newly numbered instruction. The date-only revisions to messages 002 and 003 remain preserved. Message 002 controls the formal movement review.

## Chapter 5 admitted

Chapter 5, *Incidence, order, and reconstruction*, was admitted at {admission['admitted_at']}. It contains 51 formal statements and decides 93 whole inventory rows: 74 proved and 19 known, cited. The independent source review covered 163 candidate rows and 231 occurrences. Fifteen earlier admissions remain unchanged; 20 broader partial rows and 35 unprinted scopes retain their individual reasons and undecided status.

The newly decided rows are:

{', '.join(v['row_id'] for v in changes)}.

Their exact statements, before/after records, source occurrences, statuses, proof labels and individual reasons are in records/INCIDENCE_ADMISSION_CHANGES.json. The final mathematical audit and source/context hashes are in records/INCIDENCE_AUDIT_RECEIPT.json. No prepared candidate is counted as decided.

All 7034 inventory rows remain present. Current states: {json.dumps(dict(states),ensure_ascii=False)}. Five chapters are admitted, with {len(status)} formal statements, {len(rows(R/'LIBRARY_LINKS.tsv'))} results-library links, {len(rows(R/'records/INTEGRATION_LINKS.tsv'))} integration-label pairs, {len(rows(R/'PROVENANCE.tsv'))} provenance rows and {len(rows(R/'CHECK_EVENTS.tsv'))} actual check events. The post-admission records append 68 exact manuscript-page reading scopes, at the actual original readers' access boundaries.

## Corrections, completed scopes and tests

The quotient-action proposition had a substantive scope defect: string intersection alone did not make the final faithful coset-section conclusion valid for the arbitrary action under discussion. The repaired sentence explicitly specializes to the regular action. The printed comparison is the equivariant map \(g\mapsto g(3)\) from the regular \(S_4\)-set to its natural four-point set. With adjacent transpositions, quotienting by the last change gives the class \(\{{3,4\}}\), fixed by the descended first change although that generator has order two. The fresh exact calculation checked 24 group elements, 64 parabolic intersections and 72 equivariance identities. Its source, program and output are in records/INCIDENCE_REGULAR_ACTION_CONTROL.json. This was a later targeted correction, never backdated into a blind reconstruction.

The chapter includes the complete arbitrary-convex-set assertion
\[
F_x=\{{y\in C:\exists\epsilon>0,\ x+\epsilon(x-y)\in C\}},\qquad
[x]=\operatorname{{relint}}F_x.
\]
The proof establishes convexity, the face property, minimality and the relative-interior neighborhood from a finite basis of opposite rays. The exact predecessors were located and read: Rockafellar's Theorem 18.2 and the following segment-equivalence paragraph, page 164, and Alfsen's minimal-face formula as proved in Weis's Proposition 4.1, page 905, with the interior identification in Theorem 4.5, page 907. No direct reading of Alfsen's original page is claimed.

The arbitrary typed-incidence rigidity and the arbitrary oriented-contour/permutation equivalence now retain their full scopes and all morphisms. The latter keeps one actual edge per origin, including both edges of a two-cycle. The general quotient statement, prescribed graph placement, global vertex-order map and rank-three meet clauses were each rechecked with their full necessary context. The complete one-maximum, two-maximum and opposite-order Poincaré controls from the previous note are now printed and admitted, together with the separate triangular-circle dimension-index test.

The independent source review also found two index slips in Schulte's supplied 2017 coset proof. The chapter proves the corrected factor and common-representative identities; the known reconstruction theorem retains its status. The exact source displays, corrected products and effect on the proof are in records/GATES_INCIDENCE.md and the source-comparison packet.

## Convolution and the resolved documentary credit

Chapter 6 is being assembled from its frozen proofs, the separate root reconstruction and the completed primary-source comparisons. The direct integer largest-sum proof by disjoint monotone paths is retained beside the finite-prime reduction. The exact finite examples, the Welch locally compact Haar-measure qualifications, and the repair of the sorted-sum step in Madiman–Wang–Woo retain their recorded scopes and calculations.

The previous request for Hua's four-point example now has an exact documentary citation: the public AI-produced paper at https://hexagonmath.org/pdf/2612.00472v3 explicitly credits Michel Hua in its introduction on page 6 and Example 8.4 on page 20. The preserved version-three PDF has the title *Sharp two-point concentration bounds for convolutions of finite sets in groups, with all equality cases*. The chapter keeps Hua's name and attributes the documentary citation to that AI paper. No locator in Hua's own three permitted publications has been invented; the actual bounded searches and the changing landing-page title are recorded in work_analysis/hua_convolution_source_resolution/.

The conformal working packet is frozen at 94 formal statements, 339 selected rows, 1199 occurrences and 282 historical checks. Its prepared dispositions are 310 proved, 28 known and one held whole-source scope. They remain candidates. Root is reconstructing the arguments from statements; the finite-cap jet and finite linear-system derivation has been written and frozen before supplied-proof comparison. A separate worker is reconstructing the profinite main statements before opening the writer's proofs. Arithmetic preparation continues with the remaining complete reads of the 41 accepted Alpöge inputs and exact Book IV landings. These preparations do not count as admissions or movement by themselves.

## Primary-source displays under examination

Root read Mondello's printed pages 659–667 and inspected the image of page 667. The final triangle display has a literal coefficient discrepancy: subtracting its right-hand expressions \(2S+4H\) and \(4H-P^2\varphi\) gives \(2S+P^2\varphi\), the expression needed before dividing by \(P^2\); the printed left side omits that factor. The preceding Hopf estimate prints the energy difference in the order opposite to the minimizing inequality on page 666. The precise underlying Dumas and Korevaar–Schoen estimates are being checked. The printed density-normalization factor is separately recorded as a convention question, with no correction asserted yet. These are bounded checks of those displays, with no claim that Mondello's theorem is false or that its whole dependency chain has been audited. The exact read boundary and page-image hash are in work_analysis/conformal_root_independent/PRIMARY_SOURCE_READS.json.

## Provenance census

For the 185 admitted formal statements, access tiers are: (a) {tiers.get('a',0)}, (b) {tiers.get('b',0)}, (c) {tiers.get('c',0)}, (d) {tiers.get('d',0)}; {tiers.get('definition',0)} definitions have their separate definition designation. There is no tier-(c) entry, so there is no tier-(c) search list and no held or openable human text whose statement has been filed in tier (c). No admitted statement's human provenance rests on AI material. Historical AI contributions and current checks remain separately credited. No human expert review is recorded.

## Builds, packaging and next review

The current complete PDFs contain the five admitted chapters: 188 physical pages in the CC0 edition and 191 in the reader edition. Both logs have no errors, undefined citations or references, missing characters or boxes above two points. Every-page text-edge measurements have no violation above four points. All pages have actual visual-review coverage: 59 pages newly viewed in each edition; 129 CC0 and 132 reader pages were reused only after exact RGB identity with the earlier actual-view receipt. Two cosmetic section-heading word breaks were observed and remain fully visible.

The unchanged structural checker still reports not complete: {check['empty_or_placeholder_statements']} empty or placeholder statement fields and {check['cc0_url_heuristic_matches']} URL-heuristic matches. The required linked results-library annotations trigger that heuristic; the conflict is recorded, and neither checker nor URLs were concealed. All 44 quotation candidates retain their decisions.

The packaging inspection found that previous checkpoints included some superseded candidate and isolated chapter-build/render copies. Beginning with this checkpoint, those earlier states are represented by their hashes and actual review/change receipts; current deliverables and mathematical working evidence remain included. The exact correction and earlier archive paths are recorded in records/PACKAGING_SCOPE_CORRECTION_06.json. No earlier checkpoint was overwritten or changed. Downloaded human sources and original input trees remain excluded.

Formal review 2 at 02:19:10.986184 UTC recorded movement and zero consecutive reviews without it. Chapter 5 admission adds actual movement after that review. The next formal review is due 03:19:03 UTC. The full inventory's current gates are retained in records/progress/, with subsequent admissions recorded separately until the next scheduled review.

The earlier requests for an accessible full Hinson GE2-function-ring source and a sharper original field qualifier at cote 67 physical page 86 remain useful. They do not suspend the work. Work continues through Chapter 6 and the remaining inventory.
"""
note.write_text(body)
receipt={'prepared_at':now,'note_sha256':sha(note),'inventory_sha256':sha(R/'INVENTORY.tsv'),
 'states':dict(states),'tiers':dict(tiers),'admitted_chapters':5,
 'new_admitted_rows_since_checkpoint_05':len(changes),
 'next_formal_review_due':'2026-12-11T03:19:03+00:00'}
p=R/'records/CHECKPOINT_06_PREPARATION.json';assert not p.exists()
p.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
