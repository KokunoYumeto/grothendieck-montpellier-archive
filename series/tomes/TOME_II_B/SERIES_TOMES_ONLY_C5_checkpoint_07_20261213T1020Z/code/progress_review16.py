"""Persist review 16's timed observation and take its delayed actual all-row snapshot."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json
R=Path(__file__).resolve().parents[1]
csv.field_size_limit(10**8)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
out=R/'records/PROGRESS_REVIEW_16.json'
assert not out.exists()
memory=json.loads((R/'records/memory_observations/root_review16_memory_20261206.json').read_text())
assert sha(R/'INVENTORY.tsv') == memory['last_physically_verified_inventory']['sha256']
assert sha(R/'CHECK_EVENTS.tsv') == memory['last_physically_verified_inventory']['check_events_sha256']
fields=['row_id','source','source_id','kind','status','place','printed_label','reason']
with (R/'records/PROGRESS_REVIEW_15_ALL_ROWS.tsv').open() as f:
    old={r['row_id']:r for r in csv.DictReader(f,delimiter='\t')}
snapshot=R/'records/PROGRESS_REVIEW_16_ALL_ROWS.tsv'
changed=[];math_changed=[];new=[];count=0
with (R/'INVENTORY.tsv').open() as f, snapshot.open('x',newline='') as g:
    writer=csv.DictWriter(g,fieldnames=fields,delimiter='\t');writer.writeheader()
    for row in csv.DictReader(f,delimiter='\t'):
        count+=1;r={k:row[k] for k in fields};writer.writerow(r)
        prev=old.get(r['row_id'])
        if prev is None:new.append(r['row_id'])
        else:
            if any(r[k]!=prev[k] for k in fields):changed.append(r['row_id'])
            if any(r[k]!=prev[k] for k in ['status','place','printed_label']):math_changed.append(r['row_id'])
now=datetime.now(timezone.utc).isoformat()
review={
 'review':16,'at_utc':memory['observed_review_time_utc'],'scheduled_for_utc':memory['scheduled_time_utc'],
 'physical_record_and_all_rows_read_utc':now,'all_rows':count,
 'existing_row_changes':len(changed),'mathematical_status_or_placement_changes':len(math_changed),
 'new_individually_scoped_rows':len(new),'changed_row_ids':changed,'new_row_ids':new,
 'movement':True,'consecutive_reviews_without_movement':0,
 'movement_evidence':memory['qualifying_movement'],'not_counted_as_movement':memory['nonqualifying_activity_not_counted'],
 'remaining_gates_at_timed_observation':memory['still_open'],
 'all_rows_snapshot':str(snapshot.relative_to(R)),
 'snapshot_sha256':sha(snapshot),'inventory_sha256':sha(R/'INVENTORY.tsv'),
 'check_events_sha256':sha(R/'CHECK_EVENTS.tsv'),
 'late_snapshot_note':'The scheduled review observation was retained at 05:15:39 UTC during an executor transport failure. This fresh all-row read occurred only at the separately stated physical time. The inventory and event hashes exactly match the last verified S7 placement; no later row state has been backdated.',
 'accepted_telegram':'003','next_review_utc':'2026-12-06T06:15:00Z',
 'decision':'Continue; two consecutive reviews without substantive movement have not occurred.'}
out.write_text(json.dumps(review,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'\n## Review 16 — observed 2026-12-06 05:15:39 UTC; physically recorded {now}\n\nMovement: yes. The completed S7 placement bound 15 original occurrences and added 18 individually scoped printed auxiliary rows with 89 check events; the independent ordinary-power order reproof also passed full analytical review. The delayed all-row snapshot has {count} rows, {len(math_changed)} changed mathematical status/placement rows and {len(new)} new rows relative to review 15. Its inventory and event hashes match the verified 04:58 placement exactly. No fresh all-row read is claimed for 05:15. Full retained observations and residual gates are in records/PROGRESS_REVIEW_16.json and its all-row table. Consecutive reviews without movement: 0. Next scheduled review: 06:15 UTC. Chapter 4 remains the sole active chapter.\n')
print(json.dumps({k:review[k] for k in ['physical_record_and_all_rows_read_utc','all_rows','mathematical_status_or_placement_changes','new_individually_scoped_rows','movement','next_review_utc']},indent=2))
