"""Record review05 from exact status changes, admissions and actual proof events."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv, hashlib, json

csv.field_size_limit(10**9)
R=Path(__file__).resolve().parents[1]
O=R/'records/progress'
now=datetime.now(timezone.utc)
assert now>=datetime(2026,12,11,5,19,3,tzinfo=timezone.utc)
dest=O/'REVIEW_05.json'; assert not dest.exists()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open(newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
previous_path=O/'REVIEW_04.json'
previous=json.loads(previous_path.read_text())
gate=O/'CURRENT_ROW_GATES.tsv'
assert sha(gate)==previous['current_row_gates_sha256']
old={x['row_id']:x for x in rows(gate)}
inventory=rows(R/'INVENTORY.tsv')
assert set(old)=={x['row_id'] for x in inventory}
changes=[{'row_id':x['row_id'],'before':old[x['row_id']]['status'],'after':x['status'],'current_gate':x['reason']} for x in inventory if old[x['row_id']]['status']!=x['status']]
admissions=[]
for p in sorted((R/'records').glob('*_ADMISSION_RECEIPT.json')):
    x=json.loads(p.read_text())
    if 'admitted_at' in x:
        admissions.append({'receipt':str(p.relative_to(R)),'admitted_at':x['admitted_at'],'rows_changed':x['rows_changed'],'sha256':sha(p)})
new_admissions=[x for x in admissions if datetime.fromisoformat(previous['at'])<datetime.fromisoformat(x['admitted_at'])<=now]
events=rows(R/'CHECK_EVENTS.tsv')
assert len(events)>=previous['check_event_count']
new_events=events[previous['check_event_count']:]
proof_path=R/'records/CONFORMAL_CUSP_ROW_PROOF_CHECK.json'
proof=json.loads(proof_path.read_text())
assert datetime.fromisoformat(previous['at'])<datetime.fromisoformat(proof['checked_at_utc'])<=now
actual=[]
for x in proof['checks']:
    assert x['status_at_check']=='undecided' and x['proof_verdict']=='PASS'
    matches=[e for e in new_events if e['statement_id']==x['row_id'] and e['type']=='targeted proof check' and e['date']==proof['checked_at_utc'] and 'CONFORMAL_CUSP_ROW_PROOF_CHECK.json' in e['outcome']]
    assert len(matches)==1
    actual.append({'row_id':x['row_id'],'source_id':x['source_id'],'actual_check_event':matches[0],'complete_proof_check_receipt':str(proof_path.relative_to(R)),'receipt_sha256':sha(proof_path),'mathematical_scope':x['complete_assertion_scope']})
assert len(actual)==4
movement=bool(changes or new_admissions or actual)
empty=0 if movement else previous['consecutive_reviews_without_movement']+1
archive=O/'ROW_GATES_REVIEW_04.tsv';assert not archive.exists();archive.write_bytes(gate.read_bytes())
with gate.open('w',newline='') as f:
    v=csv.DictWriter(f,fieldnames=['row_id','source_id','status','printed_label','current_gate'],delimiter='\t');v.writeheader()
    v.writerows({k:x[k] for k in ['row_id','source_id','status','printed_label']}|{'current_gate':x['reason']} for x in inventory)
states=dict(Counter(x['status'] for x in inventory))
rec={'review':5,'at':now.isoformat(),'scheduled_due_at':'2026-12-11T05:19:03+00:00','epoch':previous['epoch'],'previous_review_sha256':sha(previous_path),'rule':previous['rule'],'states':states,'row_decisions_since_previous_review':len(changes),'row_changes':changes,'new_admissions':new_admissions,'all_admissions':admissions,'check_event_count':len(events),'new_event_count_reported_without_automatic_movement_credit':len(new_events),'actual_undecided_entry_proof_checks':actual,'scope_of_movement_credit':'The four individually identified actual complete-assertion proof checks recorded in CHECK_EVENTS, plus only any exact decisions/admissions separately listed. Sources, gate answers, bibliography/provenance repairs, compilation, visual preparation and checkpoint09 are not movement.','mathematical_movement':movement,'consecutive_reviews_without_movement':empty,'decision':'stop' if empty>=2 else 'continue','next_review_due':'2026-12-11T06:19:03+00:00','current_row_gates_sha256':sha(gate),'inventory_sha256':sha(R/'INVENTORY.tsv'),'check_events_sha256':sha(R/'CHECK_EVENTS.tsv')}
dest.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
body=f"\n\n## Fifth formal progress review, {now.isoformat()}\n\nSince review04, {len(changes)} exact inventory-status changes and {len(new_admissions)} whole chapter admissions were recorded. Four complete undecided-entry proof checks are identified individually in REVIEW_05.json and in CHECK_EVENTS.tsv: IV-I-05682, IV-P-00056, IV-P-00093, IV-P-00144. Root checked the direct two-cusp projective connection, the hypergeometric substitution, the nonzero Wronskian and the actual developing half-plane; the zero-parameter failure control is explicit. These are actual mathematical proof checks under telegram005, not an event-count proxy. Metadata/source corrections, gate preparation, the build and checkpoint09 receive no movement credit.\n\nCurrent states: {json.dumps(states)}. Consecutive reviews without movement: {empty}. The exact previous gate register is preserved as ROW_GATES_REVIEW_04.tsv and all7,034 current rows remain in CURRENT_ROW_GATES.tsv. Decision: {rec['decision']}. Next formal review: 06:19:03 UTC.\n"
p=R/'PROGRESS_LEDGER.md';p.write_text(p.read_text().rstrip()+body)
print(json.dumps({k:rec[k] for k in ['review','at','states','row_decisions_since_previous_review','check_event_count','mathematical_movement','consecutive_reviews_without_movement','decision','next_review_due']},indent=2))
