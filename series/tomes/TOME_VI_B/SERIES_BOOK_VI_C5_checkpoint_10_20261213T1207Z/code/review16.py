from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-10T18:46:07+00:00')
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
prior=get(R/'PROGRESS_REVIEW_15.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4698
moves=[]
scope={k:v for name in ["exactness22/EXACTNESS","kan22/TOWER","kstar22/KSTAR","interval22/ENDPOINT","frex23/PREDIMENSION","asph23/ASPHERICITY","convex23/CONVEX","coefficient23/COLUMN"] for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)==136
target=R/'PROGRESS_REVIEW_16.json'
snap=R/'PROGRESS_REVIEW_16_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_16.md'
assert not target.exists() and not snap.exists() and not gates.exists()
d=[r for r in o if r['source']=='index']
op=[r for r in o if r['status'].startswith('open')]
pending=[r for r in o if not r['status'] or r['status'].startswith('open')]
assert (len(d),len(op),len(pending))==(4623,2,3843)
tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_16_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 16

## Action tests, sieve conditions and exactness

Sections 1.12–19 and 2.15. The ordered full category of triples gives totality without exactness. In the stage construction one protected cycle survives and the category is not total. The lower-copy criterion with the action tower settles B-00343, and the endpoint product resolves the outstanding part of B-04513. No original TOTAL_ASPHERICITY record remains undecided. Composition under a two-sphere hypothesis is separated from the general criterion. For fixed points the implication from exactness remains valid. The 1981 counterexample refutes the converse, also stated in 1976. The original hyperedge-cost idea is placed at 1.148. Nonempty compact convex values need not give a compatible family. The two independent proofs for uniformly bounded coefficients give only degree one under quasi-filteredness and all positive degrees under totality. The universal replacement in the specified permutation class fails by comparison with the ordered example. No extra movements for improvements of constants, alternative proofs or other consequences.

## Results on two earlier questions"""+(R/'MAIN_QUESTION_GATES_REVIEW_15.md').read_text().split('## Results on two earlier questions',1)[1].replace('PROGRESS_REVIEW_15_AWAITING.tsv','PROGRESS_REVIEW_16_AWAITING.tsv').replace('A strictly represented functor is still a separate matter (4.132);','Strict representations are addressed further in 4.183–192;'))
res=dict(review_number=16,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=15,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=854,idea_decisions=1,original_open=2,open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=3767,idea_awaiting_decision=74,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_16_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-10T19:46:07+00:00',decision='Continue B. 136 original rows changed state; no count for secondary proofs or supplements.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write('\n## Formal review 16 — '+q.isoformat()+'\n\n136 original items changed status against review 15: 18 on ordered triples, 14 on the tower, 36 on the stage construction, 18 on endpoints, 11 on hyperedge costs, one placement of the predimension idea, 13 on asphericity tests, two on convex limits and 23 on coefficients. Their actual source IDs, reasons and labels are in TOME_VI_B/records/PROGRESS_REVIEW_16.json (relative to the run root). The matching full snapshot and pending list are in the same directory with MAIN_QUESTION_GATES_REVIEW_16.md. No additional decisions for alternative lifting criteria, corrected registers or supplementary proofs. 854 decided index rows, two explicitly open and 3,767 awaiting adjudication; one idea placed and 74 awaiting placement. No consecutive review without movement. Continue B; next review about 19:46 UTC.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))

