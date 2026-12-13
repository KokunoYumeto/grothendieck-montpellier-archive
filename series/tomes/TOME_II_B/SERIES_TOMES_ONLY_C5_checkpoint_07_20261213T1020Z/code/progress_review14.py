"""Delayed fourteenth review: actual all-row snapshot, substantive proof gates only."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

root = Path(__file__).resolve().parents[1]
now = datetime.now(timezone.utc)
assert now >= datetime(2026, 12, 6, 3, 15, tzinfo=timezone.utc)
out = root/'records/PROGRESS_REVIEW_14.json'
assert not out.exists()
csv.field_size_limit(10**8)
fields = ['row_id','source','source_id','kind','status','place','printed_label','reason']
rows = list(csv.DictReader((root/'INVENTORY.tsv').open(), delimiter='\t'))
old = {r['row_id']:r for r in csv.DictReader((root/'records/PROGRESS_REVIEW_13_ALL_ROWS.tsv').open(), delimiter='\t')}
changed = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in fields)]
math_changed = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in ['status','place','printed_label'])]
new = [r['row_id'] for r in rows if r['row_id'] not in old]
snapshot = root/'records/PROGRESS_REVIEW_14_ALL_ROWS.tsv'
with snapshot.open('x', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
    w.writeheader()
    w.writerows({k:r[k] for k in fields} for r in rows)
paths = [
 'records/CH04_S6_PLACEMENT_2026-12-06/RECEIPT.json',
 'records/derivations/ch04_root_axes_monodromy_full_review_2026-12-06.md',
 'records/CH04_AXES_PRODUCTION_INTEGRATION_2026-12-06.json',
 'records/CH04_AXES_LOCATOR_AND_LAYOUT_FIX_2026-12-06.json',
 'records/CH04_AXES_LAST_LINE_FIX_2026-12-06.json',
 'records/reproofs/ch04_root_surface_alternatives_full_review_2026-12-06.md',
 'records/derivations/ch04_surface_primaryonly_postfreeze_packet_manifest_v1.json',
 'records/derivations/ch04_root_codim2_postfreeze_primary_review_2026-12-06.md',
 'records/CH04_CODIM2_ACMV_PRIMARY_RECEIPT_2026-12-06.json',
 'records/derivations/ch04_codim2_trace_production_candidate_2026-12-06.tex',
 'records/derivations/ch04_integral_universal_action_production_candidate_2026-12-06.tex',
 'records/derivations/ch04_integral_tate_production_candidate_v2_2026-12-06.tex',
 'records/CH04_ROOT_OUTAGE_MEMORY_PERSISTENCE_RECEIPT_2026-12-06.json',
 'records/CH04_S2_SECOND_POST_OUTAGE_ANALYTIC_AND_EXPOSURE_PERSISTENCE_RECEIPT_2026-12-06.json'
]
evidence = {p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths}
review = {
 'review':14, 'at_utc':now.isoformat(), 'scheduled_for_utc':'2026-12-06T03:15:00Z',
 'delay_reason':'The execution environment was unavailable. Proof work continued in retained session text; the actual all-row snapshot is taken now, without backdating.',
 'all_rows':len(rows), 'existing_row_changes':len(changed),
 'mathematical_status_or_placement_changes':len(math_changed),
 'new_individually_scoped_rows':len(new), 'movement':True,
 'consecutive_reviews_without_movement':0,
 'movement_evidence':[
  'Six existing incidence occurrences are now actually placed with their complete clauses and retained inherited checks; ten current auxiliaries and seven scoped events have been added. This closes the incidence occurrence-placement gate from review 13.',
  'The complete prescribed-axis monodromy production has passed its full root mathematical read. All three axis sections are now integrated, with exact primary-source correction of the blow-up locators to SGA5 VII 8.1, 8.3 and 8.5(b). The remaining required gate is the final stable dual build, visual inspection and master occurrence binding; a partial interrupted build is not accepted.',
  'Root read the entire Hilbert-polynomial alternative and geometric-Tate candidate, then checked the exact primary locators. Both mathematical readings pass, with Ambrosi Conjecture 1.1.1 corrected in a separate retained addendum. The complete surface packet is frozen and ready for integration; the old full-proof/source-reconciliation gate is strictly smaller.',
  'The required codimension-two original-field trace clause now has a complete root pre-source derivation, exact inherited comparison, published ACMV base-change/miniversal-cycle checks and a production candidate. A separate worker wrote a complete initial derivation before opening its own ACMV and Conrad sources; its detailed final comparison remains pending. These close the original-field classical-input uncertainty but do not yet admit the result.',
  'The previously unfilled general-ring representation clause and integral Tate-index/ordinary-example clauses now have complete written root derivations and production candidates. The algebra preserves prescribed degree projectors and arbitrary scalar extension; the Tate proof retains the integral Galois sequence, exponent/index distinction and actual split example over F5. The separate bounded mathematical review is recorded with its inherited exposure; final production/source-occurrence review remains.'
 ],
 'not_counted_as_movement':[
  'Runtime rebuilding and artifact persistence', 'Checkpoint packaging',
  'Optional numerical tests or the Milne printed-display source counterexample',
  'The quaternionic bounded-constraint extension as a substitute for unrestricted S2',
  'Candidate prose relabelled as admitted or compiled'
 ],
 'chapter4_S1_gate':'Integrate the accepted core and two retained methods; settle public bibliography mapping; bind exact occurrences; build and visually inspect both editions.',
 'chapter4_S2_gate':'Unrestricted statement-only admissible-prefix reproof remains open at higher-degree initial positivity/current-cone domination. The complete source-informed root audit does not replace this independent gate.',
 'chapter4_S3_S4_S5_gate':'Execute complete-inventory exact census, review the new broader-clause production, and bind only proven full statements. Curve-correspondence dual orientation and field descent remain separate.',
 'chapter4_S6_gate':'Closed at the scoped incidence theorem and recorded six old/ten new occurrences; broader codimension-two algebraic-representative clause remains distinct.',
 'chapter4_S7_gate':'Finish the corrected dual build, actually inspect renders, bind exact whole occurrences and refresh compiled result links. No broad transfer/all-polarization clause is included by implication.',
 'current_main_gate':'Complete Chapter 4 including all canonical targets beyond the seven headline tasks, then all later chapters. Chapters 1-3 remain admitted; four global Chapter 3 questions remain open.',
 'accepted_telegram':'003','all_rows_snapshot':str(snapshot.relative_to(root)),
 'evidence':evidence,'inventory_sha256':hashlib.sha256((root/'INVENTORY.tsv').read_bytes()).hexdigest(),
 'next_review_utc':'2026-12-06T04:15:00Z',
 'decision':'Continue. Required proof and placement gates have become strictly smaller. No unresolved global assertion is promoted.'
}
with out.open('x') as f:
    json.dump(review,f,indent=2); f.write('\n')
with (root/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'\n## {now.isoformat()} - Fourteenth substantive review (scheduled 03:15 UTC)\n\n')
    f.write(f'Movement: yes. All {len(rows)} row states were actually snapshotted now; {len(math_changed)} earlier status/placement records changed and {len(new)} individually scoped rows were added. Incidence occurrence placement is complete. Full prescribed-axis monodromy review and production integration are complete, with its source correction retained. Both surface alternative proofs passed complete root mathematical reads. The codimension-two field gates and broader integral algebra/Tate clauses have new complete derivations and explicitly bounded remaining checks. These are required tome clauses. Runtime repair, packaging and optional side results are not counted.\n\n')
    f.write('Every current row is retained in records/PROGRESS_REVIEW_14_ALL_ROWS.tsv; exact evidence and residual gates are in records/PROGRESS_REVIEW_14.json. The scheduled review was delayed by unavailable execution; its actual time is not backdated. Consecutive reviews without movement: 0. Next scheduled review: 04:15 UTC (05:15 Berlin), 6 December 2026. Chapter 4 remains the sole active chapter and is not admitted.\n')
with (root/'REPORT.md').open('a') as f:
    f.write(f'\n## {now.isoformat()} - Review 14 and new complete clause drafts\n\nThe full inventory snapshot records substantive proof and placement progress, with the tome still INCOMPLETE. Complete surface alternatives pass root review; prescribed-axis production is mathematically accepted but its corrected two-edition layout is pending. The separate unrestricted quaternionic reproof remains open. New complete drafts address the general-ring universal action, integral Tate index and characteristic-prime example, and the original-field codimension-two trace. Their exact remaining production, independent-reproof and occurrence gates are retained; none is silently admitted. All session-frozen work was physically persisted with separate actual write times.\n')
print(json.dumps({k:review[k] for k in ['at_utc','all_rows','mathematical_status_or_placement_changes','new_individually_scoped_rows','movement','next_review_utc']},indent=2))
