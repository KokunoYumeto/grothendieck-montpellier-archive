"""Sixth scheduled review; unintegrated H17 proposals do not count as movement."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import csv, collections, hashlib, json

A=Path(__file__).resolve().parents[1]
S=A.parent
R=A/'records/C5_progress_reviews/review_06'
IDENTITY='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
csv.field_size_limit(10**9)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def table(p):
    with p.open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t'); rows=list(r); return r.fieldnames,rows
def out(p,fields,rows):
    with p.open('x',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader()
        w.writerows({k:r[k] for k in fields} for r in rows)

statepath=S/'C5_SESSION_STATE.json'
old=statepath.read_bytes();state=json.loads(old)
now=datetime.now(timezone.utc);due=datetime.fromisoformat(state['next_progress_review_due'])
assert now>=due and state['active_tome']=='TOME_III_A'
assert state['last_progress_review']==5 and state['consecutive_no_movement_reviews']==0
assert not R.exists()
assert not (A/'records/C5_root/h17_algebraic_integration_20261212/INTEGRATION.json').exists()
assert sha(A/'INVENTORY.tsv')=='d36d84061b5f1ae771242a56bbd0fe221abd03ab2711738e9988b631393bc85b'
ih,inventory=table(A/'INVENTORY.tsv');eh,events=table(A/'CHECK_EVENTS.tsv')
assert len(inventory)==10446 and len(events)==132
assert len({r['row_id'] for r in inventory})==len(inventory)
assert len({r['check_id'] for r in events})==len(events)
start=due-timedelta(hours=1)
parsed=[(r,datetime.fromisoformat(r['date'])) for r in events]
untimed=[r for r,t in parsed if t.tzinfo is None]
period=[r for r,t in parsed if t.tzinfo is not None and start<=t<=now]
assert not period, 'A newly canonical event requires substantive review instead of the no-movement branch.'
before={n:sha(A/n) for n in ['INVENTORY.tsv','CHECK_EVENTS.tsv','TOME_BODY.tex']}
previous=json.loads((A/'records/C5_progress_reviews/review_05/REVIEW.json').read_text())
gates=previous['current_main_gates'].copy()
gates['H17']='The algebraic equivalence, frame comparison and coefficient implication have been separately derived and source-aware checked, but their final guarded canonical integration has not yet occurred. The full-group outer-action compatibility still lacks a completed separately checked main reconstruction. No full relation IV is admitted.'
gates['arithmetic_section']='The prior O1, cubic, dihedral and joint results remain integrated. Their completed attempt15 pagination and every-page views add no new mathematical movement.'
assert statepath.read_bytes()==old
R.mkdir(parents=True);(R/'SESSION_STATE_BEFORE.json').write_bytes(old)
cols=['row_id','source','source_id','status','processing_state','printed_label','place','reason']
out(R/'PER_ROW_CURRENT_STATUS.tsv',cols,inventory)
out(R/'UNASSESSED_CURRENT_ROWS.tsv',cols,[r for r in inventory if not r['status']])
out(R/'DECIDED_CURRENT_ROWS.tsv',ih,[r for r in inventory if r['status']])
out(R/'DATED_EVENTS_IN_PERIOD.tsv',eh,period)
out(R/'EVENTS_WITHOUT_EXPLICIT_TIMEZONE.tsv',eh,untimed)
record=dict(review=6,identity=IDENTITY,scheduled_utc=due.isoformat(),actual_utc=now.isoformat(),delay_seconds=(now-due).total_seconds(),scheduled_interval_start_utc=start.isoformat(),
    census=dict(rows=len(inventory),status_counts=dict(collections.Counter(r['status'] for r in inventory)),check_events=len(events)),
    qualifying_movement=False,accepted_movements=[],consecutive_no_movement_reviews_before=0,consecutive_no_movement_reviews=1,
    exclusions=['Completed but not yet canonically integrated H17 proposals and source-aware reviews','PDF compilation, actual views and pagination refresh','Checkpoint15 transport, receipts and this review'],
    dated_events_in_period=0,events_without_explicit_timezone=len(untimed),untimed_events_policy='Preserved as received; no invented midnight or timezone.',
    current_main_gates=gates,decision='continue Tome III.A',next_review_due_utc=(due+timedelta(hours=1)).isoformat(),input_hashes=before,
    original_completion_checker_weakened=False,new_procedure_credit=0,chapter_admission=False,tome_complete=False,progress_stop=False)
(R/'REVIEW.json').write_text(json.dumps(record,indent=2)+'\n')
state.update(last_progress_review=6,tome_a_progress_review_number=6,last_progress_review_at=now.isoformat(),consecutive_no_movement_reviews=1,next_progress_review_due=record['next_review_due_utc'])
assert all(state[k]==json.loads(old)[k] for k in state if k.startswith('tome_b_'))
assert statepath.read_bytes()==old and before=={n:sha(A/n) for n in before}
statepath.write_text(json.dumps(state,indent=2)+'\n')
message='\n## '+now.isoformat()+' — Sixth scheduled Tome A progress review\n\n'
message+='No qualifying canonical movement occurred in this interval. The checked H17 algebraic proposal is not yet applied and is excluded, as are builds, page views, pagination and checkpoint transport. Every current inventory row is frozen in records/C5_progress_reviews/review_06. Consecutive no-movement reviews: 1. Decision: continue Tome III.A; next review due '+record['next_review_due_utc']+'.\n'
for p,t in [(A/'PROGRESS_LEDGER.md',message),(S/'PROGRESS_LEDGER.md',message.replace('records/C5_progress_reviews/review_06','TOME_III_A/records/C5_progress_reviews/review_06'))]:
    with p.open('a') as f:f.write(t)
receipt=dict(actual_utc=now.isoformat(),review_sha256=sha(R/'REVIEW.json'),state_after_sha256=sha(statepath),movement=False,streak=1,next_review_due=record['next_review_due_utc'],progress_stop=False)
(R/'COMMITTED.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2))
