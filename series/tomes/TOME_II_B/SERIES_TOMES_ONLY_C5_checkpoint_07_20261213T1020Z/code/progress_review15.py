"""Fifteenth substantive review; take an actual, dated snapshot of every row."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

root = Path(__file__).resolve().parents[1]
now = datetime.now(timezone.utc)
assert now >= datetime(2026, 12, 6, 4, 15, tzinfo=timezone.utc)
out = root / 'records/PROGRESS_REVIEW_15.json'
assert not out.exists()
csv.field_size_limit(10**8)
fields = ['row_id', 'source', 'source_id', 'kind', 'status', 'place', 'printed_label', 'reason']
rows = list(csv.DictReader((root/'INVENTORY.tsv').open(), delimiter='\t'))
old = {r['row_id']: r for r in csv.DictReader((root/'records/PROGRESS_REVIEW_14_ALL_ROWS.tsv').open(), delimiter='\t')}
changed = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in fields)]
math_changed = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in ['status', 'place', 'printed_label'])]
new = [r['row_id'] for r in rows if r['row_id'] not in old]
snapshot = root/'records/PROGRESS_REVIEW_15_ALL_ROWS.tsv'
with snapshot.open('x', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
    w.writeheader()
    w.writerows({k:r[k] for k in fields} for r in rows)
paths = [
    'records/reproofs/ch04_root_codim2_second_full_review_2026-12-06.md',
    'records/CH04_ROOT_CODIM2_SECOND_FULL_REVIEW_RECEIPT_2026-12-06.json',
    'records/derivations/ch04_surface_primaryonly_codim2_trace_complete_derivation_v2.md',
    'records/derivations/ch04_surface_primaryonly_codim2_packet_manifest_v1.json',
    'records/derivations/CH04_AUXILIARY_PRODUCTION_REVIEW01_2026-12-06.json',
    'records/derivations/ch04_integral_universal_action_production_candidate_2026-12-06.tex',
    'records/derivations/ch04_integral_tate_production_candidate_v2_2026-12-06.tex',
    'records/BUILD_REPORT.json',
    'records/layout/ch04_axes_final_20261206/RENDER_RECEIPT.json',
]
evidence = {p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths}
review = {
    'review':15, 'at_utc':now.isoformat(), 'scheduled_for_utc':'2026-12-06T04:15:00Z',
    'all_rows':len(rows), 'existing_row_changes':len(changed),
    'mathematical_status_or_placement_changes':len(math_changed),
    'new_individually_scoped_rows':len(new),
    'movement':True, 'consecutive_reviews_without_movement':0,
    'movement_evidence':[
        'The separate statement-only codimension-two trace derivation has become a complete source-assisted proof over the actual field k(t). Root read all ten sections and recorded a fourteen-step PASS at 04:12:25 UTC. The independent reproof gate left open in review 14 is closed. Source exactness, the full parameter-family blowup inverse, absorption through the Picard isogeny, and surjectivity of the trace map are explicitly checked. Production integration and decisive controls remain.',
        'The separate worker has now read both full production candidates for the previously unfilled general-ring operator-action and integral Tate-index/ordinary-example clauses. It records mathematical PASS at 04:12:44 UTC. Root has also read both entire candidates. The remaining precision edits and primary-source citation are explicit; the full-production proof-review gate left open in review 14 is closed.',
    ],
    'other_actual_progress':[
        'The corrected prescribed-axis sections compile in stable 400-page and 405-page editions, with no overflow above 2pt, missing character or unresolved reference. Root has actually inspected all main-edition contact sheets and reader contact sheets 1-11. The remaining reader sheets and a contents-page spacing correction are pending; no finished visual acceptance is claimed here.',
    ],
    'not_counted_as_movement':[
        'Checkpoint packaging and runtime repair',
        'New bounded quaternionic cases as a substitute for the unrestricted reproof',
        'Optional numerical tests and source-display counterexamples',
        'A manifest or candidate being relabelled as admitted',
    ],
    'chapter4_S1_gate':'Integrate the accepted core and two retained methods; settle public bibliography mapping; bind exact occurrences; build and visually inspect both editions.',
    'chapter4_S2_gate':'Unrestricted statement-only admissible-prefix reproof remains open. New semidefinite and terminal-boundary arguments have bounded scope and await full root reading; they do not discharge the unrestricted gate.',
    'chapter4_S3_S4_S5_gate':'Finish the complete-inventory exact census, apply the accepted precision edits and primary citation, integrate the broader clauses and bind only full proven statements. Curve-correspondence dual orientation and field descent remain separate.',
    'chapter4_S6_gate':'The scoped incidence theorem is placed. The broader actual codimension-two trace theorem has now passed the separate full reproof gate; controls, public integration, exact occurrence binding and layout remain.',
    'chapter4_S7_gate':'Finish the actual reader visual inspection, fix contents spacing, bind exact whole occurrences and refresh compiled result links. No broad transfer/all-polarization clause is included by implication.',
    'current_main_gate':'Complete Chapter 4 including all canonical targets beyond the seven headline tasks, then all later chapters. Chapters 1-3 remain admitted; four global Chapter 3 questions remain open.',
    'accepted_telegram':'003', 'all_rows_snapshot':str(snapshot.relative_to(root)),
    'evidence':evidence, 'inventory_sha256':hashlib.sha256((root/'INVENTORY.tsv').read_bytes()).hexdigest(),
    'next_review_utc':'2026-12-06T05:15:00Z',
    'decision':'Continue. Two required proof-review gates have become strictly smaller. No unresolved global assertion is promoted.'
}
with out.open('x') as f:
    json.dump(review, f, indent=2); f.write('\n')
with (root/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'\n## {now.isoformat()} - Fifteenth substantive review (scheduled 04:15 UTC)\n\n')
    f.write(f'Movement: yes. All {len(rows)} row states were actually snapshotted. There are {len(math_changed)} changed mathematical status/placement rows and {len(new)} new rows since review 14; the substantive movement is instead closure of the separate full codimension-two reproof gate and closure of the full-production proof-review gate for the general-ring action and integral Tate clauses. Their exact remaining controls, citation, integration and placement gates are retained. The stable dual build is recorded separately; visual inspection is still finishing. Packaging and bounded quaternionic extensions are not counted as completing the unrestricted question.\n\n')
    f.write('Every current row is retained in records/PROGRESS_REVIEW_15_ALL_ROWS.tsv. Exact evidence and residual gates are in records/PROGRESS_REVIEW_15.json. Consecutive reviews without movement: 0. Next scheduled review: 05:15 UTC (06:15 Berlin), 6 December 2026. Chapter 4 remains the sole active chapter and is not admitted.\n')
with (root/'REPORT.md').open('a') as f:
    f.write(f'\n## {now.isoformat()} - Review 15: separate full proof gates\n\nThe full inventory snapshot records substantive proof-review progress, with the tome still INCOMPLETE. The separate codimension-two trace proof over the original function field has passed the full root reading, including parameter-family functoriality and the actual exceptional Picard isogeny. Both broader integral algebra/Tate production candidates have passed separate full mathematical review, with small precision and citation edits recorded. The prescribed-axis dual build now has 400/405 pages and no mechanical typesetting failure; actual visual review is finishing, with contents-page spacing to be improved before acceptance. The unrestricted quaternionic independent reproof remains open.\n')
print(json.dumps({k:review[k] for k in ['at_utc','all_rows','mathematical_status_or_placement_changes','new_individually_scoped_rows','movement','next_review_utc']}, indent=2))
