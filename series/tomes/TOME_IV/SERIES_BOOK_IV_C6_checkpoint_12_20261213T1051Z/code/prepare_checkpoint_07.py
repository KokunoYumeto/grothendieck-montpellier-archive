"""Prepare the seventh scheduled complete checkpoint from admitted evidence."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import csv,hashlib,json
R=Path(__file__).resolve().parents[1]
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.now(timezone.utc).isoformat()
a=json.loads((R/'records/CONVOLUTION_ADMISSION_RECEIPT.json').read_text())
changes=json.loads((R/'records/CONVOLUTION_ADMISSION_CHANGES.json').read_text())
states=Counter(v['status'] for v in rows(R/'INVENTORY.tsv'))
formal=rows(R/'records/STATEMENT_STATUS.tsv');tiers=Counter(v['access_tier'] for v in formal)
check=json.loads((R/'records/STRUCTURAL_CHECK_AFTER_CHAPTER_06.json').read_text())
assert len(changes)==190 and len(formal)==230
note=R/'SERIES_BOOK_IV_checkpoint_07_out.md';assert not note.exists()
body=rf'''# SERIES_BOOK_IV checkpoint 07 — outgoing note

Prepared {now}. Messages 001–005 are incorporated. Message 005 arrived at 03:26 UTC and was read in full. Its four-part movement definition now governs both prompt passages. The immutable review at 03:19:06 UTC was recounted in records/progress/REVIEW_03_TELEGRAM005_RECOUNT.json: 93 exact decisions and the complete Chapter 5 admission still establish movement; no extra category-(c) or category-(d) credit is invented. There are zero consecutive reviews without movement. The next formal review remains due 04:19:03 UTC.

## Chapter 6 admitted

The complete convolution chapter was admitted at {a['admitted_at']}. It contains 45 formal blocks and decides 190 complete inventory rows: 163 proved and 27 known, cited. Its exact source review retains 554 occurrences and 147 historical checking events. There are 71 new library links and 65 new integration-label pairs. All selected source assertions and all 45 necessary contexts were read and individually compared. The 36 integration bookkeeping strings remain beside the recovered underlying mathematical assertions, with separate valid hashes. The actual writer check dates are preserved; root's reconstruction and later targeted comparisons retain their exposure boundaries.

Newly decided IDs:

{', '.join(v['row_id'] for v in changes)}.

records/CONVOLUTION_ADMISSION_CHANGES.json gives their full statements, before/after records, printed labels, occurrences and individual reasons. The audit SHA256 is {a['independent_audit_sha256']}. No prepared candidate outside this admitted scope is counted as decided.

All 7034 rows remain present. The current states are {json.dumps(dict(states),ensure_ascii=False)}. Six admitted chapters contain {len(formal)} formal statements. Current totals: {len(rows(R/'LIBRARY_LINKS.tsv'))} library links; {len(rows(R/'records/INTEGRATION_LINKS.tsv'))} integration-label pairs; {len(rows(R/'PROVENANCE.tsv'))} provenance rows; {len(rows(R/'CHECK_EVENTS.tsv'))} actual current check events.

## Mathematical corrections and controls since checkpoint 06

The original Horn–Johnson page images, printed pages 164–168, were read in full. The padding instruction in the proof of Theorem 3.2.10 on page 167 chooses the smallest positive entry of the initial vector. The explicit test is \(x=(1,0,0)\), \(y=(1,1/10,1/10)\): the proposed padding yields a largest-two sum \(6/5>11/10\). The corrected proof bounds each new padding entry by the smallest positive entry of the target vector. For the largest \(k\) entries, split off the \(\ell\) selected original entries and use
\[
M_k(\xi)\le M_\ell(y)+(k-\ell)\epsilon\le M_k(y).
\]
For \(k\) beyond the target support, the equal-total-mass bound finishes the proof. The page-168 shifted substochastic comparison is completed explicitly: for row and column deficits \(r,c\) of total \(d>0\), put \(S=Q+rc^\mathsf{{T}}/d\), and use \(Q(y+\kappa e)\le S(y+\kappa e)\). The classical theorems retain their valid conclusions. The full repaired proofs, actual image hashes and distinct readers' access scopes are preserved in records/convolution/ and the independent packet.

The full nonnegative integrable function domain in Welch is now compared to its bounded restriction by the exact inclusion and to the finite-group model by counting measure. The three-by-five manuscript example is located at cote 68, manuscript folio 14, physical page 15. Its two proof methods are retained. The Madiman–Wang–Woo entrywise proof step has its explicit counterexample and correct largest-value partial-sum argument. The Horn–Johnson DOI was checked against the publisher and already agreed; no nonexistent DOI correction is recorded.

Three classical whole statements and 18 further whole-row instances retain known/cited status rather than being credited as new refinements. The independent sources, source occurrence maps and current proofs remain separately credited. The direct integer-path proof remains beside the prime-embedding proof. All finite and infinite group, empty-support, zero-weight, coset-parity, actual torsion-lift, noncommutative order and overlap-equality scopes have their explicit controls.

The profinite packet's separate reviewer corrected its own frozen displayed commutator: the stated convention gives \(1+E_{{24}}+E_{{25}}+tE_{{15}}\). The independently computed matrix code already included the \(E_{{25}}\) entry. The original reconstruction and dated correction are both retained. The chapter writer is preserving the two tetrahedral proof methods and the precise free-subgroup and affine-action wording.

The arithmetic statement handoff now makes the degree bound \(d^3(d!)^2\) explicitly a bound for the coefficient field of each individual normalized rational map. Root's reconstruction and the writer's separate frozen proof packet preserve this individual-map scope; no bound for a compositum of all such fields is inferred. All 41 accepted Alpöge files have been read by the arithmetic worker, with the actual namespace and variety scopes recorded.

## Ongoing mathematical work

The profinite/cartographic packet has 26 formal assertions and 90 selected whole rows. Its separate audit approves 68 proved, 15 known/cited and one false original with its corrected maps; six broader rows retain their precise held scopes. Chapter 7 assembly is in progress, with no premature authoritative admission.

The arithmetic root reconstruction of A01–A15 was frozen at 03:18:36 UTC before opening the current writer's proofs. The writer's separate core proof froze at 03:21:04 UTC. Its source routes include the exact prescribed-fibre Belyi statement, Elkies' radical comparison and the integral-closure algorithm. A further seven-item spherical statement-only supplement has been supplied; it has not been silently counted as checked. The cyclic degree-five cover \(y^5=x(1-x)\) has its own exact arithmetic landing in that supplement.

The conformal packet remains under independent review. Root has frozen the finite-cap jet reconstruction and the radius-map reconstruction. The collar reviewer completed its nonlinear bounds with its prior authorship explicitly disclosed; a fresh worker has now begun a separate statement-only reconstruction. The earlier review found a sign discrepancy in Rupflin's Lemma 2.9(ii) functional relative to equation (2.22); its source image and exact parameter/sign repair are recorded in that worker's source review, without claiming a new root image inspection. The broader conformal theorem dependencies remain under examination, including the exact Korevaar–Schoen/Dumas energy normalizations and compact-core scopes. None is admitted by this status note.

## Provenance, PDF checks and remaining gates

For the 230 admitted formal blocks, access tiers are (a) {tiers.get('a',0)}, (b) {tiers.get('b',0)}, (c) {tiers.get('c',0)}, (d) {tiers.get('d',0)}, with {tiers.get('definition',0)} definitions separately designated. No admitted human-source provenance rests on AI material. Earlier AI contributions and actual current checking events remain separately recorded. No human expert review is claimed.

The final CC0 and reader editions have 227 and 230 physical pages. The first Chapter 6 build had four boxes above two points in the CC0 edition and three in the reader; exact source repairs removed all of them. The final logs have no undefined citations/references, missing characters, or overfull box above two points. The inherited 1.36009-point line was inspected and remains readable. All-page edge measurements have no violation. Every page has actual visual coverage: the complete earlier inspections are bound by exact pixel identity, with all changed chapter and bibliography pages actually viewed. Seven new bibliography entries now have explicit Verified notes at the exact recorded access scope. All 44 quotation candidates retain their decisions.

The unchanged checker still reports {check['result']}: {check['empty_or_placeholder_statements']} empty or placeholder statement fields, 23 missing per-EID library links, and {check['cc0_url_heuristic_matches']} URL-heuristic matches. The concrete link defect is a join on a short packet identifier instead of the admitted inventory EID. All 23 exact additions have been prepared and read with their source library numbers, approved complete assertion maps and final labels/pages. Their table and printed-annotation repair is pending the next build; the admitted mathematics is unchanged. Required results-library URLs remain present, and the conflict with the URL heuristic remains explicit. Work on the remaining inventory continues.

This complete checkpoint contains current own deliverables and mathematical working evidence. Earlier manuscript/candidate/build copies, earlier checkpoint ZIPs, original attachments and downloaded human papers/scans are excluded; their necessary identity and change receipts remain. Full current page renders are included. A source for the exact unresolved Hinson GE2 function-ring statement and a clearer original field qualifier at cote 67 physical page 86 would still move those held scopes. Neither request suspends the work.
'''
note.write_text(body)
p=R/'records/CHECKPOINT_07_PREPARATION.json';assert not p.exists()
d={'prepared_at':now,'due_at':'2026-12-11T03:34:03+00:00','note_sha256':sha(note),
 'inventory_sha256':sha(R/'INVENTORY.tsv'),'states':dict(states),'tiers':dict(tiers),
 'admitted_chapters':6,'new_admitted_rows_since_checkpoint_06':190,
 'last_incoming_message':'005','next_formal_review_due':'2026-12-11T04:19:03+00:00'}
p.write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d,indent=2))
