#!/usr/bin/env python3
"""First three-hour mathematical progress review; preparation is not movement."""
import csv,datetime,hashlib,json,re
from pathlib import Path
B=Path(__file__).resolve().parents[1];ROOT=B.parent
R=B/'records/C4_REVIEW_01';OLD=B/'records/C3_REVIEW_07'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C4; Tome VI.B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(name,fields,rows):
 with (R/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
def state(r):return 'pending' if not r['status'].strip() else 'open_or_partial' if any(s in r['status'].lower() for s in ['open','partial']) else 'determinate'
def keys(r):return {s.strip() for k in ['row_id','source_id','printed_label','printed_components'] for s in re.split('[;,]',r.get(k,'')) if s.strip()}
now=datetime.datetime.now(datetime.timezone.utc)
clock_path=ROOT/'records/C4_ACTIVE_WORK/CLOCK.json';clock=json.loads(clock_path.read_text())
due=datetime.datetime.fromisoformat(clock['first_progress_review_due_utc'])
assert now>=due and clock['review_count']==0 and not R.exists()
fields,rows=read(B/'INVENTORY.tsv');_,old=read(OLD/'ALL_ROW_STATES.tsv');old={r['row_id']:r for r in old};byid={r['row_id']:r for r in rows}
ef,events=read(B/'CHECK_EVENTS.tsv');start=datetime.datetime.fromisoformat(clock['active_work_started_at_utc'])
proofs=[]
for e in events:
 try:t=datetime.datetime.fromisoformat(e['date'].replace('Z','+00:00'))
 except (ValueError,TypeError):continue
 kind=e['type'].lower().replace('-',' ')
 if t.tzinfo and start<=t<=now and any(s in kind for s in ['proof check','proof and source status check','reproof','re proof','formal certificate','computation','used and rechecked','refuted']) and e['outcome'].strip() and 'background' not in kind:proofs.append(e)
eventkeys={s.strip() for e in proofs for k in ['statement_id','original_statement_id'] for s in re.split('[;,]',e.get(k,'')) if s.strip()}
# Reachability is checked recursively from the actual ordinary-edition master.
seen=set();texts=[]
def visit(p):
 p=p.resolve()
 if p in seen or not p.exists():return
 seen.add(p);s=p.read_text();texts.append(s)
 for x in re.findall(r'\\(?:input|include)\{([^}]+)\}',s):
  q=B/x
  if not q.suffix:q=q.with_suffix('.tex')
  visit(q)
visit(B/'TOME.tex');labels=set(re.findall(r'\\label\{([^}]+)\}','\n'.join(texts)))
admissions=[];decisions=[]
for p in sorted(B.glob('records/C4_*/ADMISSION.json')):
 d=json.loads(p.read_text());verified=[]
 for rid in d['original_rows_decided']:
  row=byid[rid];assert state(old[rid])=='pending' and state(row)=='determinate',rid
  assert keys(row)&eventkeys,rid
  ls=keys(row)&labels;assert ls,rid
  verified.append({'row_id':rid,'reachable_labels':sorted(ls),'central_proof_event_present':True});decisions.append(row)
 admissions.append({'path':str(p.relative_to(B)),'sha256':sha(p),'verified':verified})
assert len(decisions)==len({r['row_id'] for r in decisions})==20
newprinted=[r for r in rows if r['row_id'] not in old and r['source']=='printed statement']
assert len(newprinted)==29 and all(keys(r)&labels and keys(r)&eventkeys for r in newprinted)
original=[r for r in rows if r['source']=='index'];pending=[r for r in rows if state(r)=='pending'];openrows=[r for r in rows if state(r)=='open_or_partial']
gf,gates=read(OLD/'GATES.tsv');assert {r['row_id'] for r in gates}=={r['row_id'] for r in openrows}
for g in gates:
 row=byid[g['row_id']];assert row['status']==g['status'];g['gate_record_changed']='False';g['strict_reduction_counted']='False'
sf,status=read(B/'STATEMENT_STATUS.tsv')
counts={'all_inventory_rows':len(rows),'original':len(original),'determinate':sum(state(r)=='determinate' for r in original),'open_or_partial':sum(state(r)=='open_or_partial' for r in original),'pending':sum(state(r)=='pending' for r in original),'all_undecided_rows':len(pending),'all_open_or_partial_rows':len(openrows),'checked_original_decisions':len(decisions),'new_checked_printed_rows':len(newprinted),'integrated_admission_receipts':len(admissions),'statement_status_rows':len(status),'new_dated_proof_events':len(proofs)}
assert counts['determinate']==3019 and counts['pending']==1576 and len(openrows)==29
R.mkdir()
write('ALL_ROW_STATES.tsv',fields+['review_state'],[dict(r,review_state=state(r)) for r in rows])
write('ALL_OPEN_ROWS.tsv',fields+['review_state'],[dict(r,review_state=state(r)) for r in pending+openrows])
write('OPEN_OR_PARTIAL_ROWS.tsv',fields,openrows);write('GATES.tsv',gf,gates);write('DECISIONS.tsv',fields,decisions);write('NEW_PROOF_EVENTS.tsv',ef,proofs)
report={'attribution':ATTR,'at_utc':now.isoformat(),'scheduled_at_utc':due.isoformat(),'active_start_utc':start.isoformat(),'review':1,'current_tome':'TOME_VI_B','tome_a_opened':False,'baseline':{'path':str((OLD/'ALL_ROW_STATES.tsv').relative_to(B)),'sha256':sha(OLD/'ALL_ROW_STATES.tsv')},'inventory_sha256':sha(B/'INVENTORY.tsv'),'movement':{'a':True,'b':True,'c':False,'d':False},'counts':counts,'admissions':admissions,'main_gates':{'rows':len(gates),'source_sha256':sha(OLD/'GATES.tsv'),'scope':'All29 open/partial row gates carried exactly; no new strict gate reduction claimed.'},'no_movement_streak_before':0,'no_movement_streak_after':0,'next_review_due_utc':(due+datetime.timedelta(hours=1)).isoformat(),'decision':'Continue mathematical work in Tome VI.B. Tome VI.A remains unopened until the original checker prints complete.','excluded_from_movement':['Restoration, preparation and inventory work','Builds, page review, packaging and transfers','Unadmitted six-rings candidate','Merely restated open gates'],'qualifications':['The first review compares the fresh session with the retained C3 final mathematical state.','Admission receipts identify candidates; current determinate status, reachable printed labels and fresh central proof events were required separately.','Criterion(c) is conservatively not counted: no separately identified proof event for an entry still undecided is asserted.','Criterion(d) is not counted. Proved subcases do not settle unrestricted classification.','Movement categories overlap; do not sum them as distinct theorems.']}
(R/'REVIEW.json').write_text(json.dumps(report,indent=2)+'\n')
with (B/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## C4 Review01 — '+now.isoformat()+'\n\nScheduled '+due.isoformat()+'.20 original assertions now have checked proofs and integrated statements;29 new formal rows are verified by reachable labels and central proof events. Movement(a) and(b) true; (c) and(d) not counted. All '+str(len(pending))+' pending rows and29 open/partial rows with their unchanged strongest gates are retained in records/C4_REVIEW_01. Original inventory:3019 determinate,28 open/partial,1576 pending. Consecutive no-movement reviews:0. Continue Tome VI.B; Tome VI.A unopened. Next review '+report['next_review_due_utc']+'. Restoration, builds, review images, packaging and the unadmitted six-rings candidate do not count as movement.\n')
clock.update(review_count=1,consecutive_no_movement_reviews=0,last_progress_review_at_utc=now.isoformat(),next_progress_review_due_utc=report['next_review_due_utc']);clock_path.write_text(json.dumps(clock,indent=2)+'\n')
sp=ROOT/'CONTINUATION_STATE.json';s=json.loads(sp.read_text());s.update(new_session_review_count=1,new_session_no_movement_review_streak=0,latest_mathematical_review='TOME_VI_B/records/C4_REVIEW_01/REVIEW.json');sp.write_text(json.dumps(s,indent=2)+'\n')
print(json.dumps({'at_utc':now.isoformat(),'movement':report['movement'],'counts':counts,'next_review_due_utc':report['next_review_due_utc']}))
