"""Twelfth scheduled review: actual proof gates and all inventory row states."""
from datetime import datetime, timezone
from pathlib import Path
import csv, hashlib, json

root = Path(__file__).resolve().parents[1]
now = datetime.now(timezone.utc)
assert now >= datetime(2026, 12, 6, 1, 15, tzinfo=timezone.utc)
out = root / 'records/PROGRESS_REVIEW_12.json'
assert not out.exists()
csv.field_size_limit(10**8)
rows = list(csv.DictReader((root/'INVENTORY.tsv').open(), delimiter='\t'))
old = {r['row_id']:r for r in csv.DictReader((root/'records/PROGRESS_REVIEW_11_ALL_ROWS.tsv').open(), delimiter='\t')}
fields = ['row_id','source','source_id','kind','status','place','printed_label','reason']
changed = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in fields)]
math_changed = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in ['status','place','printed_label'])]
new = [r['row_id'] for r in rows if r['row_id'] not in old]
snapshot = root/'records/PROGRESS_REVIEW_12_ALL_ROWS.tsv'
with snapshot.open('x',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader()
    w.writerows({k:r[k] for k in fields} for r in rows)
paths = [
 'records/CH04_S6_ROOT_PRODUCTION_AND_CREDIT_REVIEW_2026-12-06.md',
 'records/CH04_S6_REFERENCE_INTEGRATION.json',
 'records/CH04_S6_ROOT_PRODUCTION_FREEZE_2026-12-06.json',
 'chapters/04_incidence_picard.tex',
 'records/derivations/ch04_root_incidence_two_corollaries_2026-12-06.md',
 'records/derivations/CH04_S7_axes_clean_attempt03_2026-12-06.md',
 'records/derivations/ch04_root_axes_after_independent_comparison_2026-12-06.md',
 'records/derivations/CH04_S7_axes_inherited_comparison_sourcechecked06_2026-12-06.md',
 'records/CH04_ROOT_S2_RANK_CONTROLS_COMPARISON.json']
evidence={p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths}
review={
 'review':12,'at_utc':now.isoformat(),'scheduled_for_utc':'2026-12-06T01:15:00Z',
 'kind':'scheduled hourly substantive review','all_rows':len(rows),
 'existing_row_changes':len(changed),'mathematical_status_or_placement_changes':len(math_changed),
 'new_individually_scoped_rows':len(new),'movement':True,'consecutive_reviews_without_movement':0,
 'movement_evidence':[
  'The required incidence proof is now written in full, root-read throughout, and has its precise Saito, SGA, FGA, EGA and trace-source comparison completed. Integral incidence descent, norm and closure, scheme kernels, and the smooth-axis constant part are included. Explicit parameter-component and abelian-ambient corollaries cover the formerly implicit clauses. Its remaining gates are final typesetting acceptance and precise occurrence/event integration; these were not already complete at review11.',
  'The prescribed-axis main theorem has a completed separate statement-only reproof, followed by a disclosed source comparison. Root read the entire frozen reproof/comparison and independently wrote its comparison. Both source methods for monodromy and both positivity methods have been recovered. The alternative common lift was repaired by finite-type spreading instead of an unsupported trait cut, and a false printed nonzero-weight exponent was isolated by a rank-one counterexample. The proof gate is reduced to production and exact occurrence/source completion; the whole chapter is not admitted.'
 ],
 'not_counted_as_movement':['Checkpoint packaging and compression','Environment and build repair','Numerical tests alone','An incomplete fresh reproof relabelled as complete','Restating the same S1 or S2 gate'],
 'current_main_gate':'Complete Chapter4, including genuine independent S1/S2 reproofs, the remaining canonical targets, exact occurrence adjudication, source credit and production integration; then all later chapters remain required.',
 'chapter4_S1_gate':'Complete the arbitrary-surface reduction in an unexposed separate derivation. Two partial fresh approaches encountered project snippets; their exposure and limitations are retained. The next worker uses direct primary repositories only.',
 'chapter4_S2_gate':'Complete root audit of the all-degree strict and boundary argument and the wholly unexposed general-prefix reproof. The fresh one-positive-prefix theorem and numerical controls do not establish the whole result.',
 'chapter4_S6_gate':'Final build/layout acceptance, precise occurrence placement and check events for the complete production proof.',
 'chapter4_S7_gate':'Finish production of the fully compared theorem and its distinct methods, then source/occurrence and layout closure.',
 'chapter3_open_globals':4,'accepted_telegram':'003','all_rows_snapshot':str(snapshot.relative_to(root)),
 'evidence':evidence,'inventory_sha256':hashlib.sha256((root/'INVENTORY.tsv').read_bytes()).hexdigest(),
 'next_review_utc':'2026-12-06T02:15:00Z',
 'decision':'Continue. Required proof and integration gates became strictly smaller. No unresolved global assertion is promoted.'}
with out.open('x') as f:json.dump(review,f,indent=2);f.write('\n')
with (root/'PROGRESS_LEDGER.md').open('a') as f:
 f.write(f'\n## {now.isoformat()} — Twelfth scheduled substantive review\n\nMovement: yes. The incidence argument has its complete production proof and precise source-credit closure, including all clauses of the indexed theorem. The prescribed-axis theorem has a complete separate statement-only derivation and a fully read subsequent source comparison retaining both monodromy and both positivity methods; its common-lift gap has been repaired. These reduce required mathematical and integration gates. S1 and the full S2 independent gates remain open, and numerical controls, packaging and build repair do not count as movement.\n\nEvery one of the {len(rows)} row states is retained in records/PROGRESS_REVIEW_12_ALL_ROWS.tsv. Status/placement changes since review11: {len(math_changed)}; new rows: {len(new)}. Evidence and exact residual gates are recorded in records/PROGRESS_REVIEW_12.json. Consecutive reviews without movement: 0. Next review: 02:15 UTC (03:15 Berlin), 6 December 2026. Chapters 1–3 remain admitted; Chapter 4 remains the sole active chapter; later chapters remain required.\n')
print(json.dumps({k:review[k] for k in ['at_utc','all_rows','movement','next_review_utc']},indent=2))
