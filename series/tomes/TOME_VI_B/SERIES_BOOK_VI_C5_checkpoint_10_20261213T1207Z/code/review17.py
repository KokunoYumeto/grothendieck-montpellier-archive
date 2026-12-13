from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-10T19:46:07+00:00')
assert q>=due
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
def get(f):return json.loads(f.read_text())
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def rows(f):
 with f.open() as g:return list(csv.DictReader(g,delimiter='\t'))
def tab(f,data):
 with f.open('w') as g:
  w=csv.DictWriter(g,fieldnames=list(data[0]),delimiter='\t',lineterminator='\n')
  w.writeheader();w.writerows(data)
prior=get(R/'PROGRESS_REVIEW_16.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(old)==4698
scope_fix=get(R/'idea_scope24/CORRECTION.json')
add=R/'idea_scope24/ADDITIONAL_BASELINE.tsv'
assert sha(add)==scope_fix['added_baseline_sha256']
for x in rows(add):
 assert x['row_id'] not in old and x['source']=='idea' and not x['status']
 old[x['row_id']]=x
assert len(o)==len(old)==4729
moves=[]
parts=["frexB23/SUPPORT","limits23/LIMITS","vector23/VECTOR","ideas24/IDEAS"]
scope={k:v for name in parts for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)>0
target=R/'PROGRESS_REVIEW_17.json'
snap=R/'PROGRESS_REVIEW_17_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_17.md'
assert not target.exists() and not snap.exists() and not gates.exists()
d=[r for r in o if r['source']=='index']
op=[r for r in o if r['status'].startswith('open')]
pending=[r for r in o if not r['status'] or r['status'].startswith('open')]
ideas=[r for r in o if r['source']=='idea']
indexleft=sum(not r['status'] for r in d)
idealeft=sum(not r['status'] for r in ideas)
assert (len(d),len(op),len(ideas))==(4623,2,106)
assert len(pending)==len(op)+indexleft+idealeft
a=len(d)-len(op)-indexleft
b=len(ideas)-idealeft
assert a+b-855==len(scope)

tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_17_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 17

## Supports, compact limits, truncation and ordered spaces

The support and cofinality argument handles the existing group tests. The strict compact and uniformly bounded variants and their counterexamples are placed. The test of a single positive level uses the universal covering categories. The criterion for zero truncation remains componentwise total asphericity. Section 1.23 solves the assigned vector-space statements and places the binary draft. The independent finite bound and the lift of a natural-order measure give exact minima for the seven-plane problem. The reduction is for a fixed binary family. No individual value for every proper subfamily is asserted. The additional embedding minima receive no movement credit. The 157-4 statement attached to D30 is corrected at 1.2 and 1.4. The previous two open questions have the same gates as in review 16.

The full list of original rows still open or unplaced is in PROGRESS_REVIEW_17_AWAITING.tsv. The scope correction added 31 empty idea rows to the baseline, with no decision for adding a row. D30 received credit for its later mathematical placement.

"""+(R/'MAIN_QUESTION_GATES_REVIEW_16.md').read_text().split('\n',1)[1].replace('PROGRESS_REVIEW_16_AWAITING.tsv','PROGRESS_REVIEW_17_AWAITING.tsv'))
res=dict(review_number=17,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=16,prior_rows=4698,baseline_correction=scope_fix,receipts=parts,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=a,idea_decisions=b,original_open=2,open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=indexleft,idea_awaiting_decision=idealeft,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_17_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-10T20:46:07+00:00',decision='Continue B. Only changes of original status count.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write(f'\n## Formal review 17 — {q.isoformat()}\n\n{len(moves)} original rows changed status against the corrected review 16 baseline. These include {a-854} index rows and {b-1} draft ideas. The 31 added empty idea assignments receive no credit. See TOME_VI_B/records/PROGRESS_REVIEW_17.json, the complete snapshot and pending list in that directory and MAIN_QUESTION_GATES_REVIEW_17.md. There are {a} decided index rows, two open and {indexleft} awaiting decision. Of the 106 ideas, {b} are placed and {idealeft} remain. No consecutive review without movement. Continue B. The next review falls about 20:46 UTC.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))

