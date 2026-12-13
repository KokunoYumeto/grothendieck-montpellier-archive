from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-10T21:46:07+00:00')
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
prior=get(R/'PROGRESS_REVIEW_18.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4729
moves=[]
parts=['companion26/COMPANION','hulls26/HULLS','orders26/ORDERS']
for part in ['words26/WORDS','weights26/WEIGHTS']:
 if (R/(part+'_RECEIPT.json')).exists():parts.append(part)
scope={k:v for name in parts for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)>0
target=R/'PROGRESS_REVIEW_19.json'
snap=R/'PROGRESS_REVIEW_19_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_19.md'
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
assert a+b-1035==len(scope)

tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_19_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 19

## Intervals, countable witnesses and finite trees

Sections 1.30–1.33 give the interval presentation, separate the historical audit from the strict implications, and place the countable-hull idea and the order comparisons. The reduction to finite incoming slices preserves the coefficient profile and componentwise totality. It does not infer rational exactness from the finite prime fields. The transfer through a change of object sets includes arbitrary set diagrams and the special case of a universal monoid. Both assertions about singleton orders are placed with their separate records. B-00208 and B-00452 keep the reductions below. Further refinements of the finite alphabet bounds count only through the placement of the original statements. Section 1.34 treats the remaining twenty FREX G entries and five adjacent DER_FOLLOWUP D statements. Its 27 numbered results include six without additional original credit. In particular, the finite example at both optimal bounds does not extend by any argument given here to every strong object. Section 1.35 places VI-col-weights. The action test in finite degrees, subterminality on a poset, and the two-label test under termination are proved. The existing five statements from the earlier draft were checked against those records, with the missing research-volume chapter identified as a limitation. The receipts and the printed labels determine the admitted scope.

The full current list of rows awaiting placement or left open is in PROGRESS_REVIEW_19_AWAITING.tsv. The change of the idea census was recorded at review 17. All comparisons here use that same census.

"""+(R/'MAIN_QUESTION_GATES_REVIEW_18.md').read_text().split('\n',1)[1].replace('PROGRESS_REVIEW_18_AWAITING.tsv','PROGRESS_REVIEW_19_AWAITING.tsv'))
res=dict(review_number=19,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=18,prior_rows=4729,receipts=parts,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=a,idea_decisions=b,original_open=2,open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=indexleft,idea_awaiting_decision=idealeft,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_19_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-10T22:46:07+00:00',decision='Continue B. Only changes of original status count.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write(f'\n## Formal review 19 — {q.isoformat()}\n\n{len(moves)} original rows changed status against the review 18 baseline. These include {a-1018} index rows and {b-17} draft ideas. See TOME_VI_B/records/PROGRESS_REVIEW_19.json, the complete snapshot and pending list in that directory and MAIN_QUESTION_GATES_REVIEW_19.md. There are {a} decided index rows, two open and {indexleft} awaiting decision. Of the 106 ideas, {b} are placed and {idealeft} remain. No consecutive review without movement. Continue B. The next review falls about 22:46 UTC.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))

