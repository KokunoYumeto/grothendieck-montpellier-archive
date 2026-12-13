"""Tenth hourly substantive review, with the exact current state of every row."""
from datetime import datetime, timezone
from pathlib import Path
import csv, hashlib, json

root = Path(__file__).resolve().parents[1]
now = datetime.now(timezone.utc)
assert now >= datetime(2026, 12, 5, 23, 15, tzinfo=timezone.utc)
target = root / 'records/PROGRESS_REVIEW_10.json'
assert not target.exists()
csv.field_size_limit(10**8)
rows = list(csv.DictReader((root / 'INVENTORY.tsv').open(), delimiter='\t'))
old = {r['row_id']: r for r in csv.DictReader((root / 'records/PROGRESS_REVIEW_09_ALL_ROWS.tsv').open(), delimiter='\t')}
fields = ['row_id', 'source', 'source_id', 'kind', 'status', 'place', 'printed_label', 'reason']
changed = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in fields)]
mathematical = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in ['status', 'place', 'printed_label'])]
new = [r['row_id'] for r in rows if r['row_id'] not in old]
snapshot = root / 'records/PROGRESS_REVIEW_10_ALL_ROWS.tsv'
with snapshot.open('x', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
    writer.writeheader(); writer.writerows({k: r[k] for k in fields} for r in rows)
paths = ['records/CH03_CHAPTER_ADMISSION.json', 'records/CH03_SCOPED_APPLICATION_APPLIED.json',
         'records/CH03_ROOT_SCOPED_APPLICATION_APPROVAL_V2.json',
         'records/CH04_ROOT_STATEMENT_FIRST_INITIAL_FREEZE.json',
         'records/CH04_ROOT_OPERATOR_ORDER_TWO_INITIAL_FREEZE.json',
         'records/derivations/ch04_integral_trace_clean_proof_frozen_2026-12-05.md',
         'records/derivations/ch04_integral_trace_clean_sources_and_verification_2026-12-05.md',
         'records/derivations/ch04_quaternionic_postfreeze_v2_2026-12-05.md']
evidence = {p: hashlib.sha256((root / p).read_bytes()).hexdigest() for p in paths}
review = {'review': 10, 'at_utc': now.isoformat(), 'kind': 'scheduled hourly substantive review',
          'all_rows': len(rows), 'existing_row_changes': len(changed),
          'mathematical_status_or_placement_changes': len(mathematical),
          'new_individually_scoped_rows': len(new),
          'movement': True, 'consecutive_reviews_without_movement': 0,
          'movement_evidence': [
              'The exact Chapter3 mathematical dispositions are applied:137 amended rows and275 added rows locate the accepted local/conditional proofs, known inputs, individual source variants and four OPEN global statements. Chapter3 is now admitted at those scopes. This closes the previous complete-tome chapter-admission gate without promoting the unresolved global assertions.',
              'The next chapter has root first derivations and a separate complete statement-only frozen reproof of the integral universal algebra, full-kernel isogeny denominator and actual-Gysin-kernel trace identity. Root has read the complete independent proof; its controls and exact primary inputs are separately recorded, with full integration/comparison still pending.',
              'Root froze the degree-projector, string-projector and order-two arguments before opening their corresponding proof environments, then compared the three actual proofs. The earlier unlabeled elementary-argument exposure remains explicit. Distinct integral longest-block and bottom-projector methods are preserved as separate obligations.'
          ],
          'not_counted_as_movement': ['Checkpoint construction or saving', 'Proof-anchor labels, event indexing and pixel comparison alone', 'Unadjudicated candidate counts', 'Numerical evidence as proof of the general quaternionic theorem', 'New mathematical extensions beyond the required corpus'],
          'current_main_gate': 'Complete Chapter4 source adjudication and proofs: incidence fixed part, original-field surface reduction, axes transfer and quaternionic exterior positivity; retain every version, idea and later transfer. All later chapters remain required.',
          'chapter3_open_globals': 4, 'strict_global_surface_failures_preserved': 3,
          'chapter4_S1_gate': 'A source-informed reconstruction exists, but clean full reproof and root complete comparison remain pending. A fresh worker has proved amplification and is testing the arbitrary-surface reduction independently.',
          'chapter4_S2_gate': 'Worker-frozen k<=2 proof and exact special cases await full root comparison; k>=3 remains unproved. Scalar hyperbolicity and a conditional Cattani route do not yet identify the full polarizing cone.',
          'accepted_telegram': '003', 'all_rows_snapshot': str(snapshot.relative_to(root)),
          'evidence': evidence, 'inventory_sha256': hashlib.sha256((root / 'INVENTORY.tsv').read_bytes()).hexdigest(),
          'next_review_utc': '2026-12-06T00:15:00Z',
          'decision': 'Continue. Required chapter admission and new source-proof reconstruction reduced the complete-tome gate. No global unresolved theorem is declared proved.'}
with target.open('x') as f: json.dump(review, f, indent=2); f.write('\n')
with (root / 'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'\n## {now.isoformat()} — Tenth scheduled substantive review\n\nMovement: yes. The approved Chapter3 mathematical placements are applied and the chapter is admitted at its exact proved, conditional, known and unresolved scopes. Four global surface assertions remain OPEN. The independent Chapter4 integral-algebra, isogeny-denominator and trace arguments are frozen and fully read by root; source/production comparison remains pending. Root has also compared the three operator/order-two proofs after its corresponding derivation, with the earlier unlabeled exposure explicitly retained.\n\nThe full state of all{len(rows)} rows is in records/PROGRESS_REVIEW_10_ALL_ROWS.tsv: {len(mathematical)} existing mathematical status/placement changes and {len(new)} new scoped rows since review09. Packaging, metadata repairs and finite tests alone are not movement. Consecutive reviews without movement:0. Next review00:15UTC on6December2026 (01:15Berlin). The complete Chapter4 main-proof and source census remains the current gate; all later chapters remain required.\n')
print(json.dumps({k: review[k] for k in ['at_utc', 'all_rows', 'mathematical_status_or_placement_changes', 'new_individually_scoped_rows', 'movement', 'next_review_utc']}, indent=2))
