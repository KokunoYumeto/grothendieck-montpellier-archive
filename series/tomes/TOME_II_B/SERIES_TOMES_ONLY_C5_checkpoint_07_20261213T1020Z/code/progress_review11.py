"""Eleventh scheduled substantive review; retain the exact state of every row."""
from datetime import datetime, timezone
from pathlib import Path
import csv, hashlib, json

root = Path(__file__).resolve().parents[1]
now = datetime.now(timezone.utc)
assert now >= datetime(2026, 12, 6, 0, 15, tzinfo=timezone.utc)
out = root / 'records/PROGRESS_REVIEW_11.json'
assert not out.exists()
csv.field_size_limit(10**8)
rows = list(csv.DictReader((root / 'INVENTORY.tsv').open(), delimiter='\t'))
old = {r['row_id']: r for r in csv.DictReader((root / 'records/PROGRESS_REVIEW_10_ALL_ROWS.tsv').open(), delimiter='\t')}
fields = ['row_id', 'source', 'source_id', 'kind', 'status', 'place', 'printed_label', 'reason']
changed = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in fields)]
math_changed = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in ['status', 'place', 'printed_label'])]
new = [r['row_id'] for r in rows if r['row_id'] not in old]
snapshot = root / 'records/PROGRESS_REVIEW_11_ALL_ROWS.tsv'
with snapshot.open('x', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
    w.writeheader(); w.writerows({k:r[k] for k in fields} for r in rows)
paths = [
 'records/CH04_FIRST_SECTION_CHECK_EVENTS.json',
 'records/CH04_INTEGRAL_TRACE_ROOT_RERUN.json',
 'records/CH04_S3_S4_S5_ROOT_COMPARISON.json',
 'records/CH04_INCIDENCE_ROOT_COMPARISON.json',
 'records/layout/ch04_initial_sections/VISUAL_REVIEW.json',
 'chapters/04_integral_operators.tex', 'chapters/04_isogeny_denominators.tex',
 'chapters/04_affine_trace.tex',
 'records/derivations/ch04_quaternionic_source_comparison_v6_attempt_2026-12-05.md',
 'records/derivations/ch04_quaternionic_source_comparison_v7_boundary_closure_2026-12-06.md']
evidence = {p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths}
review = {
 'review':11, 'at_utc':now.isoformat(), 'scheduled_for_utc':'2026-12-06T00:15:00Z',
 'kind':'scheduled hourly substantive review', 'all_rows':len(rows),
 'existing_row_changes':len(changed), 'mathematical_status_or_placement_changes':len(math_changed),
 'new_individually_scoped_rows':len(new),
 'movement':True, 'consecutive_reviews_without_movement':0,
 'movement_evidence':[
  'Three required Chapter4 proof/integration gates are closed: the integral unit-string algebra (both distinct methods), the exact full-kernel-scheme denominator, and the actual-kernel Gysin trace formula are written in full, compared against the root and separate frozen derivations, and checked by an exact rerun of the separate computation program. Their eight precise statements/examples have fourteen actual append-only check events. Their mixed source occurrence adjudication remains separate and incomplete.',
  'The required incidence fixed-part gate is reduced from a missing complete reconstruction to a full root/worker/inherited-proof comparison with no identified defect. The root and worker froze the family/norm/closure/axis-absorption argument before comparison; the finite-data descent appendix and disclosed post-freeze feedback are recorded. Production, exact credit comparison and the independent-read scope remain explicit remaining obligations.',
  'The quaternionic higher-degree source-informed route now has complete strict-prefix and boundary-filtration submissions, both fully read by root. The first boundary stage has an explicit regularized lower-weight module. The exact all-degree audit and a new wholly unexposed whole-theorem reproof remain pending; no full theorem is admitted. This submission is supporting progress, not the sole basis for the movement verdict.'
 ],
 'not_counted_as_movement':['Checkpoint construction, compression or saving','Environment recovery','Numerical controls alone','Documentary unit counts alone','New extensions beyond the required corpus','A source-informed proof relabelled as a blind success'],
 'current_main_gate':'Complete Chapter4: finish exact source adjudication; audit and integrate the incidence, surface, quaternionic and prescribed-axis results with their genuine independent reproof gates. Chapters after4 remain required and are not drafted.',
 'chapter4_S1_gate':'Root has read the complete source-informed route and its Yuan primary input; a complete strictly unexposed reduction from an arbitrary surface remains pending.',
 'chapter4_S2_gate':'Deep root audit of the full strict and boundary arguments, exact primary-module hypotheses, and the new clean whole-theorem reproof.',
 'chapter4_S6_gate':'Complete precise credit/source-end record and production placement for the compared proof.',
 'chapter4_S7_gate':'Full prescribed monodromy and density-half simultaneous spectral selection, plus all-power transfer. A new clean derivation is in progress; its announced post-freeze refinement is not yet root-reviewed.',
 'chapter3_open_globals':4, 'accepted_telegram':'003',
 'all_rows_snapshot':str(snapshot.relative_to(root)), 'evidence':evidence,
 'inventory_sha256':hashlib.sha256((root/'INVENTORY.tsv').read_bytes()).hexdigest(),
 'next_review_utc':'2026-12-06T01:15:00Z',
 'decision':'Continue. Required proof and integration gates became strictly smaller. No unresolved global statement is promoted.'}
with out.open('x') as f:json.dump(review,f,indent=2);f.write('\n')
with (root/'PROGRESS_LEDGER.md').open('a') as f:
 f.write(f'\n## {now.isoformat()} — Eleventh scheduled substantive review\n\nMovement: yes. Three required Chapter4 sections now contain their fully compared proofs and the fourteen actual check events; the separate computation program has been rerun with exact normalized output agreement. The incidence argument has a complete root/worker/source comparison and now awaits precise production and source-credit completion. These close or reduce required proof gates; packaging, recovery, documentary counts and isolated controls are not counted. The complete quaternionic submission remains under deep audit and a new clean reproof; its source-informed provenance is unchanged.\n\nAll {len(rows)} row states are retained in records/PROGRESS_REVIEW_11_ALL_ROWS.tsv. Existing inventory status/placement changes since review10: {len(math_changed)}; new rows: {len(new)}. The lack of inventory edits is not a claim that the proofs were already integrated at review10: the exact later proof and event evidence is in records/PROGRESS_REVIEW_11.json. Consecutive reviews without movement: 0. Next review: 01:15 UTC on 6 December 2026 (02:15 Berlin). Chapters1–3 remain admitted; Chapter4 remains active; all later chapters remain required.\n')
print(json.dumps({k:review[k] for k in ('at_utc','all_rows','movement','next_review_utc')},indent=2))
