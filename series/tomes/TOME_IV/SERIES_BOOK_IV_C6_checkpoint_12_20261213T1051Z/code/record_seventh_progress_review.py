"""Record review 07 from exact decisions, admissions and actual row checks."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv
import hashlib
import json

csv.field_size_limit(10**9)
R=Path(__file__).resolve().parents[1]
O=R/'records/progress'
now=datetime.now(timezone.utc)
due=datetime(2026,12,11,7,19,3,tzinfo=timezone.utc)
assert now>=due, 'The scheduled review is not due yet.'
dest=O/'REVIEW_07.json'
assert not dest.exists()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

previous_path=O/'REVIEW_06.json'
previous=json.loads(previous_path.read_text())
gate=O/'CURRENT_ROW_GATES.tsv'
assert sha(gate)==previous['current_row_gates_sha256']
old={x['row_id']:x for x in rows(gate)}
inventory=rows(R/'INVENTORY.tsv')
assert len(inventory)==7034 and set(old)=={x['row_id'] for x in inventory}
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
actual=[]
for name in ['TORSORS_EXTENSIONS_FOUR_ROW_ROOT_PROOF_CHECK.json','RESTRICTION_SCALARS_FOUR_ROW_ROOT_PROOF_CHECK.json']:
    p=R/'records'/name
    proof=json.loads(p.read_text())
    assert datetime.fromisoformat(previous['at'])<datetime.fromisoformat(proof['checked_at_utc'])<=now
    for x in proof['checks']:
        event=x['actual_check_event']
        assert x['status_at_check']=='undecided'
        assert event['type']=='targeted proof check' and event['date']==proof['checked_at_utc']
        assert sum(e==event for e in new_events)==1
        actual.append({'row_id':x['row_id'],'source_id':x['source_id'],'actual_check_event':event,'actual_proof_check_receipt':str(p.relative_to(R)),'receipt_sha256':sha(p),'mathematical_scope':x['scope_and_outcome']})
assert len(actual)==8 and len({x['row_id'] for x in actual})==8
movement=bool(changes or new_admissions or actual)
empty=0 if movement else previous['consecutive_reviews_without_movement']+1
archive=O/'ROW_GATES_REVIEW_06.tsv'
assert not archive.exists()
archive.write_bytes(gate.read_bytes())
with gate.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['row_id','source_id','status','printed_label','current_gate'],delimiter='\t')
    w.writeheader()
    w.writerows({k:x[k] for k in ['row_id','source_id','status','printed_label']}|{'current_gate':x['reason']} for x in inventory)
states=dict(Counter(x['status'] for x in inventory))
rec={
 'review':7,'at':now.isoformat(),'scheduled_due_at':due.isoformat(),
 'epoch':previous['epoch'],'previous_review_sha256':sha(previous_path),'rule':previous['rule'],
 'states':states,'row_decisions_since_previous_review':len(changes),'row_changes':changes,
 'new_admissions':new_admissions,'all_admissions':admissions,
 'check_event_count':len(events),'new_event_count_reported_without_automatic_movement_credit':len(new_events),
 'actual_undecided_entry_proof_checks':actual,
 'scope_of_movement_credit':'The exact row decisions and whole-chapter admissions listed here, plus eight individually identified actual proof checks of undecided rows. The four restriction-of-scalars checks retain the unresolved general scheme-representability gate of row 43 and unavailable prepared-body comparisons; they are credited as actual mathematical checks, not as full row decisions. Source recovery, source-credit wording, gate metadata, compilation, visual review and packaging receive no separate movement credit.',
 'mathematical_movement':movement,'consecutive_reviews_without_movement':empty,
 'decision':'stop' if empty>=2 else 'continue','next_review_due':'2026-12-11T08:19:03+00:00',
 'current_row_gates_sha256':sha(gate),'inventory_sha256':sha(R/'INVENTORY.tsv'),
 'check_events_sha256':sha(R/'CHECK_EVENTS.tsv')
}
dest.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
body=f'''\n\n## Seventh formal progress review, {now.isoformat()}

Since review 06, {len(changes)} exact inventory-status changes and {len(new_admissions)} whole-chapter admission transactions were recorded. Eight actual proof checks of still-undecided entries are bound individually to their full receipts and matching new events: IV-I-00033–IV-I-00036 and IV-I-00042–IV-I-00045. These are mathematical checks under telegram 005; the total number of new events is not used as a proxy.

The first four checks verify the quadratic torsor and its topology comparison, the complete closed-subscheme lemma, the product extension with its projection coefficient, and the induced bilinear map with its internal product. The next four verify the mixed-relation quotient, the separation counterexample and repaired diagonal, the exact weighted dimension formula, and the represented section-count controls with their repaired bound. Row 43's general scheme-representability step remains explicitly unresolved. Prepared SA03 proof bodies were unavailable; the record identifies the original-source and primary-input comparisons actually made.

Source recovery, source-credit and quotation changes, gate preparation, private assembly, compilation, visual checks and checkpoint preparation receive no separate movement credit. Current states: {json.dumps(states)}. Consecutive reviews without mathematical movement: {empty}. The previous complete gate register is preserved as ROW_GATES_REVIEW_06.tsv; all 7,034 current rows remain in CURRENT_ROW_GATES.tsv. Decision: {rec['decision']}. Next formal review: 08:19:03 UTC.
'''
p=R/'PROGRESS_LEDGER.md'
p.write_text(p.read_text().rstrip()+body)
print(json.dumps({k:rec[k] for k in ['review','at','states','row_decisions_since_previous_review','check_event_count','mathematical_movement','consecutive_reviews_without_movement','decision','next_review_due']},indent=2))
