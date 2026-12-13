"""Record review06 from exact row decisions, admissions and actual proof checks."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv, hashlib, json

csv.field_size_limit(10**9)
R=Path(__file__).resolve().parents[1]
O=R/'records/progress'
now=datetime.now(timezone.utc)
assert now>=datetime(2026,12,11,6,19,3,tzinfo=timezone.utc)
dest=O/'REVIEW_06.json'; assert not dest.exists()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open(newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
previous_path=O/'REVIEW_05.json'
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
proof_path=R/'records/QUADRATIC_FOUR_ROW_ROOT_PROOF_CHECK.json'
proof=json.loads(proof_path.read_text())
assert datetime.fromisoformat(previous['at'])<datetime.fromisoformat(proof['checked_at_utc'])<=now
actual=[]
for x in proof['checks']:
    assert x['status_at_check']=='undecided'
    event=x['actual_check_event']
    assert event['type']=='targeted proof check' and event['date']==proof['checked_at_utc']
    assert sum(e==event for e in new_events)==1
    actual.append({'row_id':x['row_id'],'source_id':x['source_id'],'actual_check_event':event,'complete_proof_check_receipt':str(proof_path.relative_to(R)),'receipt_sha256':sha(proof_path),'mathematical_scope':x['scope_and_outcome']})
assert len(actual)==4
assert len(changes)==338
assert [x['receipt'] for x in new_admissions]==['records/CONFORMAL_ADMISSION_RECEIPT.json']
movement=bool(changes or new_admissions or actual)
empty=0 if movement else previous['consecutive_reviews_without_movement']+1
archive=O/'ROW_GATES_REVIEW_05.tsv';assert not archive.exists();archive.write_bytes(gate.read_bytes())
with gate.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['row_id','source_id','status','printed_label','current_gate'],delimiter='\t');w.writeheader()
    w.writerows({k:x[k] for k in ['row_id','source_id','status','printed_label']}|{'current_gate':x['reason']} for x in inventory)
states=dict(Counter(x['status'] for x in inventory))
rec={'review':6,'at':now.isoformat(),'scheduled_due_at':'2026-12-11T06:19:03+00:00','epoch':previous['epoch'],'previous_review_sha256':sha(previous_path),'rule':previous['rule'],'states':states,'row_decisions_since_previous_review':len(changes),'row_changes':changes,'new_admissions':new_admissions,'all_admissions':admissions,'check_event_count':len(events),'new_event_count_reported_without_automatic_movement_credit':len(new_events),'actual_undecided_entry_proof_checks':actual,'scope_of_movement_credit':'The 338 exact whole-row decisions and historical whole Chapter 8 admission, plus the four individually identified complete-assertion checks on still-undecided quadratic rows. Subsequent quotation/source-credit editing, historical prose additions, gates, bibliography, compilation, visual preparation and packaging receive no movement credit.','mathematical_movement':movement,'consecutive_reviews_without_movement':empty,'decision':'stop' if empty>=2 else 'continue','next_review_due':'2026-12-11T07:19:03+00:00','current_row_gates_sha256':sha(gate),'inventory_sha256':sha(R/'INVENTORY.tsv'),'check_events_sha256':sha(R/'CHECK_EVENTS.tsv')}
dest.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
body=f"\n\n## Sixth formal progress review, {now.isoformat()}\n\nSince review05, {len(changes)} exact inventory-status changes and one whole-chapter admission were recorded. Chapter 8 admitted 317 proved rows and 21 known, cited rows at its checked whole-row scopes; its original admission receipt is unchanged. Four further complete undecided-entry proof checks are identified individually in REVIEW_06.json and CHECK_EVENTS.tsv: IV-I-00029, IV-I-00030, IV-I-00031, IV-I-00032. Root checked the semilinear action and actual conjugation isomorphism, the quadratic product and origin changes, the canonical-section coordinate map and sign, and the tensor-trace identity, against original manuscript images and the complete frozen proof packet. These are actual mathematical checks under telegram005; no total-event-count proxy is used. The source-history integration, quotation and credit amendments, gate preparation, compilation, visual work and checkpoint 10 receive no movement credit.\n\nCurrent states: {json.dumps(states)}. Consecutive reviews without movement: {empty}. The exact previous gate register is preserved as ROW_GATES_REVIEW_05.tsv and all 7,034 current rows remain in CURRENT_ROW_GATES.tsv. Decision: {rec['decision']}. Next formal review: 07:19:03 UTC.\n"
p=R/'PROGRESS_LEDGER.md';p.write_text(p.read_text().rstrip()+body)
print(json.dumps({k:rec[k] for k in ['review','at','states','row_decisions_since_previous_review','check_event_count','mathematical_movement','consecutive_reviews_without_movement','decision','next_review_due']},indent=2))
