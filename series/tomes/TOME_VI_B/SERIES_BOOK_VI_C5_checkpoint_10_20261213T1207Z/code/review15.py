from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-10T17:46:07+00:00')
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
prior=get(R/'PROGRESS_REVIEW_14.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4698
moves=[]
scope={k:v for name in ['targets21/TARGETS','small_sieve21/WEIGHTS'] for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)==80
target=R/'PROGRESS_REVIEW_15.json'
snap=R/'PROGRESS_REVIEW_15_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_15.md'
assert not target.exists() and not snap.exists() and not gates.exists()
d=[r for r in o if r['source']=='index']
op=[r for r in o if r['status'].startswith('open')]
pending=[r for r in o if not r['status'] or r['status'].startswith('open')]
assert (len(d),len(op),len(pending))==(4623,2,3979)
tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_15_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 15

## Action tests, sieve conditions and exactness

Sections 1.8–11 and 2.14. Acyclic weights need not be weakly total. The earlier 52-element solution and the 16-label minimum on the ordered triangle carry one set of changes, with no extra count for the minimum. Fixed-level strict sieve composition already fails on finite examples; B-04513 is only partially assigned. B-00343 records the distinction for infinite total sieves and must be compared separately. The sparse ordered category argument for nonexact colimits of modules is under review. Neither case counts this hour.

"""+(R/'MAIN_QUESTION_GATES_REVIEW_14.md').read_text().split('\n',2)[2].replace('PROGRESS_REVIEW_14_AWAITING.tsv','PROGRESS_REVIEW_15_AWAITING.tsv').replace('A strictly represented functor is still a separate matter (4.132);','Strict representations are addressed further in 4.183–192;'))
res=dict(review_number=15,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=14,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=719,original_open=2,open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=3902,idea_awaiting_decision=75,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_15_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-10T18:46:07+00:00',decision='Continue B. 80 original rows changed state; no count for secondary proofs or supplements.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write('\n## Formal review 15 — '+q.isoformat()+'\n\n80 original items changed status against review 14: 66 on action tests, gluing, coefficients, and local constants, then 14 on weights and sieve conditions. The partially printed B-04513 was not counted. Their actual source IDs, reasons and labels are in TOME_VI_B/records/PROGRESS_REVIEW_15.json (relative to the run root). The matching full snapshot and pending list are in the same directory with MAIN_QUESTION_GATES_REVIEW_15.md. No additional decisions for alternative lifting criteria, corrected registers or supplementary proofs. 719 decided, two open, 3,902 awaiting adjudication plus 75 ideas. No consecutive review without movement. Continue B; next review about 18:46 UTC.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))

