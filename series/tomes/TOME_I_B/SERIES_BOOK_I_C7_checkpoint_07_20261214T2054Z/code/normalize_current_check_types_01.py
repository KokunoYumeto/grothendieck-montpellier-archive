#!/usr/bin/env python3
"""Use the prompt's six event types; retain exact coverage in scope fields."""
from pathlib import Path
import csv, datetime, hashlib, json
B=Path(__file__).resolve().parents[1]; R=B/'records'
p=R/'CURRENT_RUN_CHECK_EVENTS.tsv'; out=R/'CURRENT_CHECK_TYPE_NORMALIZATION_01.json'
if out.exists():raise SystemExit('Normalization receipt exists.')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
before=sha(p)
with p.open(newline='') as f:
 r=csv.DictReader(f,delimiter='\t'); fields=r.fieldnames; rows=list(r)
mapping={'independent re-proof of a named constituent only':'independent re-proof',
 'main question strictly smaller proved gate':'targeted proof check'}
changes=[]
for x in rows:
 if x['type'] in mapping:
  changes.append({'event_id':x['event_id'],'old_type':x['type'],'new_type':mapping[x['type']],
   'scope_unchanged':x['scope']})
  x['type']=mapping[x['type']]
allowed={'targeted proof check','independent re-proof','computation or formal certificate',
 'used and rechecked in this run','carried as background without fault found',
 "refuted, with the refined statement's id"}
assert all(x['type'] in allowed for x in rows)
with p.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
receipt={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'reason':'The controlling prompt allows exactly six check-event types; constituent scope and movement category belong in their separate fields.',
 'changes':changes,'before_sha256':before,'after_sha256':sha(p),
 'mathematical_decisions_changed':False,'strict_movement_changed':False,
 'historical_or_frozen_payloads_changed':False}
out.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'changed_event_type_labels':len(changes),'events':len(rows),'after_sha256':sha(p)},indent=2))
