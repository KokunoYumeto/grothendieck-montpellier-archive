"""Thirteenth scheduled review, preserving every inventory row and precise proof gates."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json
root=Path(__file__).resolve().parents[1]
now=datetime.now(timezone.utc)
assert now>=datetime(2026,12,6,2,15,tzinfo=timezone.utc)
out=root/'records/PROGRESS_REVIEW_13.json';assert not out.exists()
csv.field_size_limit(10**8)
rows=list(csv.DictReader((root/'INVENTORY.tsv').open(),delimiter='\t'))
old={r['row_id']:r for r in csv.DictReader((root/'records/PROGRESS_REVIEW_12_ALL_ROWS.tsv').open(),delimiter='\t')}
fields=['row_id','source','source_id','kind','status','place','printed_label','reason']
changed=[r['row_id'] for r in rows if r['row_id'] in old and any(r[k]!=old[r['row_id']][k] for k in fields)]
math_changed=[r['row_id'] for r in rows if r['row_id'] in old and any(r[k]!=old[r['row_id']][k] for k in ['status','place','printed_label'])]
new=[r['row_id'] for r in rows if r['row_id'] not in old]
snapshot=root/'records/PROGRESS_REVIEW_13_ALL_ROWS.tsv'
with snapshot.open('x',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader()
 w.writerows({k:r[k] for k in fields} for r in rows)
paths=[
 'records/derivations/ch04_surface_primaryonly_complete_derivation_v2.md',
 'records/derivations/ch04_surface_primaryonly_source_ledger_v3.json',
 'code/ch04_surface_primaryonly_section_candidate.tex',
 'records/derivations/ch04_root_surface_core_audit_2026-12-06.md',
 'chapters/04_axes_geometry.tex','chapters/04_axes_monodromy.tex','chapters/04_axes_transfer.tex',
 'records/derivations/ch04_root_axes_geometry_full_review_2026-12-06.md',
 'records/derivations/ch04_root_axes_transfer_full_review_2026-12-06.md',
 'records/derivations/ch04_root_strict_boundary_full_audit_2026-12-06.md',
 'records/layout/ch04_incidence/final/VISUAL_REVIEW.json',
 'records/CH04_STAGED_MEMORY_IMPORT_2026-12-06.json']
evidence={p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths}
review={
 'review':13,'at_utc':now.isoformat(),'scheduled_for_utc':'2026-12-06T02:15:00Z',
 'kind':'scheduled hourly substantive review','all_rows':len(rows),
 'existing_row_changes':len(changed),'mathematical_status_or_placement_changes':len(math_changed),
 'new_individually_scoped_rows':len(new),'movement':True,'consecutive_reviews_without_movement':0,
 'movement_evidence':[
  'The unexposed separate surface worker completed the arbitrary-surface reduction after opening direct primary sources, with a retained pre-source freeze and explicit post-derivation root clarifications. The original-field cover, prime-to-p isogeny/rebuilt-model step and fixed-field Weil-restriction descent now have full arguments. A complete production candidate and exact source ledger are written. Root reviewed the complete core argument and resolved the imperfect-field group-law descent explicitly; the remaining gate is full-file/source reconciliation and production integration, rather than an unproved arbitrary-surface bridge.',
  'All three prescribed-axis production fragments are complete. Root read the entire corrected geometry and entire transfer draft, including both positivity arguments, rational coefficient extraction, separate Hodge/Tate hypotheses, field-specific numerical rank and pole order. Their mathematical reviews passed at the precise stated scope. The remaining production gate is the full monodromy read, bibliography/occurrence integration and layout.',
  'Root completed the detailed source-informed strict and boundary quaternionic proof audit, including induction order, shared-input rank, first regularized quotient, parity, index telescoping and radical removal. The separate unrestricted statement-only reproof remains open.',
  'The completed incidence production now has final two-edition build and actual visual acceptance at 360/365 pages. This closes its previously open typesetting gate; precise occurrence/event binding remains.'
 ],
 'not_counted_as_movement':['Checkpoint packaging','Environment or source-cache repair','Finite numerical tests alone','The restricted quaternionic prefix cases as a substitute for the full theorem','Drafts relabelled as admitted or compiled'],
 'chapter4_S1_gate':'Read complete frozen proof v2 and ledger in full, compare all retained source methods, integrate the production and exact occurrences, build and inspect both editions.',
 'chapter4_S2_gate':'Complete the unrestricted independent admissible-prefix reproof. The source-informed full proof audit passes; the fresh strict length<=4 route and exact length-five method obstruction do not close this gate.',
 'chapter4_S6_gate':'Precise occurrence, inventory, check-event, notation and findings integration; production and both-edition layout are accepted.',
 'chapter4_S7_gate':'Full root monodromy production read, classical-credit/repetition check, source/occurrence integration and both-edition layout.',
 'current_main_gate':'Complete Chapter4, including every canonical target and occurrence beyond the seven active headline targets, then all later chapters. Chapters1-3 remain admitted.',
 'chapter3_open_globals':4,'accepted_telegram':'003','all_rows_snapshot':str(snapshot.relative_to(root)),
 'evidence':evidence,'inventory_sha256':hashlib.sha256((root/'INVENTORY.tsv').read_bytes()).hexdigest(),
 'next_review_utc':'2026-12-06T03:15:00Z',
 'decision':'Continue. Required proof and integration gates became strictly smaller. No unresolved global assertion is promoted.'}
with out.open('x') as f:json.dump(review,f,indent=2);f.write('\n')
with (root/'PROGRESS_LEDGER.md').open('a') as f:
 f.write(f'\n## {now.isoformat()} - Thirteenth scheduled substantive review\n\nMovement: yes. The separate surface reduction now has a complete argument, a complete source ledger and production candidate, with post-derivation root clarifications disclosed. The complete prescribed-axis geometry and transfer drafts have passed full root mathematical reads. Root has completed the source-informed quaternionic strict/boundary audit; its unrestricted independent gate remains open. Incidence typesetting is accepted in both editions. These close required gates; no checkpoint activity, environment repair or finite numerical test is counted as movement.\n\nEvery one of the {len(rows)} row states is retained in records/PROGRESS_REVIEW_13_ALL_ROWS.tsv. Status/placement changes since review12: {len(math_changed)}; new rows: {len(new)}. Evidence and exact residual gates are recorded in records/PROGRESS_REVIEW_13.json. Consecutive reviews without movement: 0. Next review: 03:15 UTC (04:15 Berlin), 6 December 2026. Chapter 4 remains the sole active chapter; the full remaining tome is still required.\n')
print(json.dumps({k:review[k] for k in ['at_utc','all_rows','movement','next_review_utc']},indent=2))
