"""Actual fourth scheduled A review; restoration is explicitly excluded from movement."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import collections,csv,hashlib,json
A=Path(__file__).resolve().parents[1]; S=A.parent
R=A/'records/C5_progress_reviews/review_04'
sha=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
csv.field_size_limit(10**9)
def table(p):
 with p.open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def out(p,h,rows):
 with p.open('x',newline='') as f:
  w=csv.DictWriter(f,fieldnames=h,delimiter='\t',lineterminator='\n');w.writeheader()
  for row in rows:w.writerow({k:row[k] for k in h})
statep=S/'C5_SESSION_STATE.json'; old=statep.read_bytes();state=json.loads(old)
now=datetime.now(timezone.utc);due=datetime.fromisoformat(state['next_progress_review_due'])
assert now>=due and state['active_tome']=='TOME_III_A'
assert state['last_progress_review']==3 and state['consecutive_no_movement_reviews']==0
assert not R.exists()
names=['INVENTORY.tsv','CHECK_EVENTS.tsv','TOME_BODY.tex']
before={n:sha(A/n) for n in names}
ih,inv=table(A/'INVENTORY.tsv');eh,events=table(A/'CHECK_EVENTS.tsv')
assert len(inv)==len({r['row_id'] for r in inv})
assert len(events)==len({r['check_id'] for r in events})
# The only authorised canonical work in this interval was recovery of O1;
# new cubic/dihedral additions have not been integrated at this actual review.
assert not (A/'chapters/01f_dihedral_joint_quotients.tex').exists()
assert not (A/'records/C5_root/dihedral_joint_integration_01/INTEGRATION.json').exists()
period_start=due-timedelta(hours=1)
period=[r for r in events if period_start<=datetime.fromisoformat(r['date'])<=now]
assert statep.read_bytes()==old and before=={n:sha(A/n) for n in names}
R.mkdir(parents=True)
(R/'SESSION_STATE_BEFORE.json').write_bytes(old)
cols=['row_id','source','source_id','status','processing_state','printed_label','place','reason']
out(R/'PER_ROW_CURRENT_RESTORED_STATUS.tsv',cols,inv)
out(R/'UNASSESSED_CURRENT_RESTORED_ROWS.tsv',cols,[r for r in inv if not r['status']])
out(R/'DECIDED_CURRENT_RESTORED_ROWS.tsv',ih,[r for r in inv if r['status']])
out(R/'DATED_EVENTS_IN_PERIOD.tsv',eh,period)
gates={
 'relative_abelian_quotient':r'The marked quotient remains \(B_{\mathrm{rel}}=N_{\mathrm{ar}}/\overline{\langle[G,N_{\mathrm{ar}}],K_{\mathrm{ar}}\rangle}\). The dihedral/joint residual reduction is fully checked in recovered proposals but remains unintegrated; it is not counted.',
 'arithmetic_section':'Low-central results are restored from CP13. O1 and cubic integrations were genuine previous-period movement; their recovery and repetition do not constitute new movement.',
 'H17':'The independent initial attempt is incomplete at U1 (marked outer-action compatibility) and U2 (exact frame exponent calibration). Source-aware reviews and this unintegrated attempt do not decide the original entry.',
 'later_chapters':'Unassessed; blank processing states do not assert that every mathematical question is open.',
 'whole_tome':'Incomplete. No chapter admission, full source/method census, complete readings or final PDF review claimed.'
}
rec={'review':4,'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root',
 'scheduled_utc':due.isoformat(),'actual_utc':now.isoformat(),'delay_seconds':(now-due).total_seconds(),
 'scheduled_interval_start_utc':period_start.isoformat(),
 'census_current_restored':{'rows':len(inv),'status_counts':dict(collections.Counter(r['status'] for r in inv)),'check_events':len(events)},
 'predeletion_last_observed_census':{'at_utc':'2026-12-12T15:43:00.816005+00:00','rows':10440,'proved':19,'known_cited':6,'blank':10415,'events':103},
 'census_distinction':'The exhaustive per-row snapshot is the actual restored current tree. Deleted post-CP13 changes are in recovery; their earlier mathematical decisions are preserved historically, not revoked or invented anew.',
 'qualifying_movement':False,'accepted_movements':[],
 'exclusions':['Checkpoint restoration and recovered records','Reapplication of O1 and previously counted cubic integrations','Remote source reading and unintegrated H17 initial attempt','Pending dihedral proposal and its unintegrated smaller gate','PDF builds, page views, archive preparation and this review'],
 'dated_events_in_period':len(period),'event_interpretation':'Any dated O1 recovery check records restored prior-period work; no new entry or new proof/gate is decided by it.',
 'current_main_gates':gates,'consecutive_no_movement_reviews_before':0,'consecutive_no_movement_reviews':1,
 'decision':'continue Tome III.A; a single no-movement review does not trigger the two-review stop rule',
 'next_review_due_utc':(due+timedelta(hours=1)).isoformat(),'input_hashes':before,
 'original_completion_checker_weakened':False,'new_procedure_credit':0,'chapter_admission':False,'tome_complete':False}
(R/'REVIEW.json').write_text(json.dumps(rec,indent=2)+'\n')
state.update(last_progress_review=4,tome_a_progress_review_number=4,last_progress_review_at=now.isoformat(),
 consecutive_no_movement_reviews=1,next_progress_review_due=rec['next_review_due_utc'])
assert all(state[k]==json.loads(old)[k] for k in state if k.startswith('tome_b_'))
assert statep.read_bytes()==old
statep.write_text(json.dumps(state,indent=2)+'\n')
msg='\n## '+now.isoformat()+' — Fourth scheduled Tome A progress review\n\n'
msg+='The actual current restored inventory is frozen row by row in records/C5_progress_reviews/review_04. Its counts are '+json.dumps(rec['census_current_restored'])+'. These differ from the last predeletion census because post-checkpoint changes are still being recovered; historical decisions are not revoked. No new qualifying mathematical movement occurred in the scheduled interval. Restoring already counted O1/cubic work, recovering exact proofs, reading sources, and preserving the incomplete H17 attempt do not add movement. The residual dihedral reduction remains outside canonical integration. Consecutive no-movement reviews: 1. Continue Tome A. Next scheduled review: '+rec['next_review_due_utc']+'.\n'
with (A/'PROGRESS_LEDGER.md').open('a') as f:f.write(msg)
with (S/'PROGRESS_LEDGER.md').open('a') as f:f.write(msg.replace('records/C5_progress_reviews/review_04','TOME_III_A/records/C5_progress_reviews/review_04'))
receipt={'actual_utc':now.isoformat(),'review_sha256':sha(R/'REVIEW.json'),'state_after_sha256':sha(statep),'movement':False,'streak':1,'next_review_due':rec['next_review_due_utc']}
(R/'COMMITTED.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))

