"""Actual full-inventory hourly review; publication and packaging are not mathematics."""
from pathlib import Path
import csv,datetime,hashlib,io,json,shutil
R=Path(__file__).resolve().parents[1]
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def identity(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
started=now()
csv.field_size_limit(100000000)
with (R/'INVENTORY.tsv').open(newline='') as f:rows=list(csv.DictReader(f,delimiter='\t'))
with (R.parent/'source/index/ENTRIES_TOME.tsv').open(newline='') as f:
 reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;original=list(reader)
indexed=[x for x in rows if x['row_id'].startswith('IDX-')]
assert len(indexed)==len(original)==8436
assert [x['row_id'] for x in indexed]==[f'IDX-{i:05d}' for i in range(1,8437)]
matches=[key for key in fields if [x[key] for x in original]==[x['source_id'] for x in indexed]]
assert len(matches)==1
read_complete=now()
names=['row_id','source','source_id','printed_label','status']
snapshot=R/'records/PROGRESS_STATE_35.tsv';assert not snapshot.exists()
with snapshot.open('x',newline='') as f:
 w=csv.DictWriter(f,fieldnames=names,delimiter='\t',lineterminator='\n');w.writeheader()
 for row in rows:w.writerow({k:row[k] for k in names})
proof=R.parent/'offline_exact_20261206/root/pointed_surface_fibration_first_derivation_v1_20261207.json'
kept=R/'records/CH04_POINTED_FIBRATION_FIRST_ROOT_DERIVATION_V1_20261207.json'
assert not kept.exists();shutil.copy2(proof,kept);assert identity(proof)==identity(kept)
target=[{k:x[k] for k in ('row_id','source_id','printed_label','status')} for x in rows if x['row_id'] in ('IDX-07912','IDX-07309','IDX-07310','IDX-07311')]
review={'number':35,'actual_started_utc':started,'actual_full_inventory_read_utc':read_complete,
 'inventory':identity(R/'INVENTORY.tsv'),'rows_read':len(rows),
 'original_index_rows_checked_in_order':8436,'source_index_identifier_column':matches[0],
 'snapshot':{'path':str(snapshot.relative_to(R)),**identity(snapshot)},
 'target_current_states':target,
 'decision':'MOVEMENT: IDX07912 prime-to-degree surface-cover proof now has a complete separate statement-only reproof, a full corrected uniform-sieve supplement, full exposed coefficient/invariant/degree audits, and exact final-source delta review. This closes a previously open mathematical proof gate after review34.',
 'distinct_progress':[{'target':'IDX-07912','gate':'Independent main-proof and complete exposed comparison closed; literal public v3 ready; printing/publication pending.'},
  {'target':'IDX-07309','gate':'First complete root construction written at00:07:48 UTC before inherited pointed proof; separate bare-statement reproof now active. This is retained new work, not an accepted statement or completed independent gate.'}],
 'canonical_target_row_promotions':0,'consecutive_no_movement':0,
 'next_nominal_review_utc':'2026-12-07T01:15:00Z',
 'not_recounted':['IDX07311 core construction already counted in review34','geometric and Telegram004 closure counted in review33','source formatting or master placement','mechanical checker output','compression, package preparation and environment restoration'],
 'no_chapter_admission':True,'ledger_scope':'Every current inventory row and status was actually reread; all8436 original source IDs/order verified. No prospective printed-label events were added.'}
p=R/'records/PROGRESS_REVIEW_35.json';assert not p.exists();p.write_text(json.dumps(review,indent=2)+'\n')
note=f'\n\n## Actual progress review35 — {read_complete}\n\nWe reread all {len(rows)} current inventory rows and verified all8436 original source identifiers in order. Mathematical movement is the completed independent cover-theorem proof and its full exposed comparison after review34. The prescribed-zeta core already counted in review34 is not counted again. The pointed-fibration construction has a new first root derivation, with a separate reproof active; it is not admitted. No canonical target row was promoted by this review. Consecutive no-movement count:0. Chapter4 remains active and unadmitted; REPORT remains INCOMPLETE. Next nominal review:2026-12-07T01:15:00Z. Packaging and mechanical completion do not count as mathematical movement.\n'
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
for name in ['REPORT.md','TOME_PLAN.md','PROGRESS_LEDGER.md','OPEN_DECISIONS.md','TOME_II_B_checkpoint_27_out.md']:
 with (R/name).open('a') as f:f.write(note)
print(json.dumps({'actual_completed_utc':now(),'review':str(p),'rows':len(rows),'decision':'MOVEMENT','consecutive_no_movement':0,'canonical_target_promotions':0}))
