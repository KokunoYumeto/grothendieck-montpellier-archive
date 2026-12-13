from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-11T04:46:07.161103+00:00')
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
prior=get(R/'PROGRESS_REVIEW_25.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4729
moves=[]
parts=[]
scope={}
for file in sorted(R.glob('*/*_RECEIPT.json')):
 z=get(file)
 if not isinstance(z,dict):continue
 if 'original_changes' not in z or z.get('at','')<=prior['at_utc']:continue
 parts.append(str(file.relative_to(R))[:-len('_RECEIPT.json')])
 scope.update(z['original_changes'])
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert (not b['status'] or b['status'].startswith('open')) and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)>0
target=R/'PROGRESS_REVIEW_26.json'
snap=R/'PROGRESS_REVIEW_26_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_26.md'
assert not target.exists() and not snap.exists() and not gates.exists()
d=[r for r in o if r['source']=='index']
op=[r for r in o if r['status'].startswith('open')]
pending=[r for r in o if not r['status'] or r['status'].startswith('open')]
ideas=[r for r in o if r['source']=='idea']
indexleft=sum(not r['status'] for r in d)
idealeft=sum(not r['status'] for r in ideas)
assert (len(d),len(ideas))==(4623,106) and len(op)>=5
assert len(pending)==len(op)+indexleft+idealeft
a=len(d)-len(op)-indexleft
b=len(ideas)-idealeft
assert a+b+len(op)-6-1468+sum(bool(m["old_status"]) for m in moves)==len(scope)

tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_26_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 26

## Recognition and the cardinality of the quotient

The former final question on PATHS D.22 has been answered at all three bounds by a marked presentation and the conjugation correction in the skeletal tower. No other result elsewhere in that same row was counted again. The former countable case of the two-dimensional problem is positive, and at the continuum and above the universal assertion is false. For the two-sphere the uncountable cardinals strictly below the continuum remain the issue. A controlled construction has least nontrivial image cardinal exactly aleph one. The full threshold has its own inventory entry.

## All current questions with explicit gates

"""+'\n\n'.join(r['source_id']+' — '+r['status']+' '+r['reason'] for r in op)+"""

## Earlier dated reductions

"""+(R/'MAIN_QUESTION_GATES_REVIEW_25.md').read_text().split('\n',1)[1].replace('PROGRESS_REVIEW_25_AWAITING.tsv','PROGRESS_REVIEW_26_AWAITING.tsv'))
supplement={'telegram_003':True,'telegram_007':True,'review25_recount':'records/telegram007/recount25.json','four_ground_result':{'a':len(moves),'b':parts,'c_additional_counted':0,'d_additional_counted':0},'prior_review':25,'prior_changes':len(prior['qualifying_changes']),'entry_changes':len(moves),'admitted_sections':parts,'movement':True,'review25_movement':True,'source_rule':'Original rule controls. The broader tally also shows movement through actual admissions. Checks outside the printed inventory are not counted.'}
assert len(prior['qualifying_changes'])==93
res=dict(supplemental_movement=supplement,review_number=26,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=25,prior_rows=4729,receipts=parts,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=a,idea_decisions=b,original_open=len(op),open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=indexleft,idea_awaiting_decision=idealeft,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_26_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-11T05:46:07+00:00',decision='Continue B. Only changes of original status count.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write(f'\n## Formal review 26 — {q.isoformat()}\n\n{len(moves)} original rows changed status against the review 25 baseline. These include {a-1449} index decisions, {len(op)-6} net additional open index rows and {b-19} draft ideas. See TOME_VI_B/records/PROGRESS_REVIEW_26.json, the complete snapshot and pending list in that directory and MAIN_QUESTION_GATES_REVIEW_26.md. There are {a} decided index rows, {len(op)} open and {indexleft} awaiting decision. Of the 106 ideas, {b} are placed and {idealeft} remain. The four grounds in telegram 007 give movement at both reviews 25 and 26. Changed entries suffice, with integrated sections also documented. No separate credit for builds or receipts. No consecutive review without movement. Continue B. The next review falls about 05:46 UTC on 11 December.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))





