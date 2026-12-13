from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-10T13:46:07+00:00')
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
prior=get(R/'PROGRESS_REVIEW_10.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s)}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4698
moves=[]
scope=get(R/'large_groups/LARGE_GROUPS_RECEIPT.json')['original_changes']
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['historical_state10']!=r['status']:
  assert not b['historical_state10'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['historical_state10'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)==15
target=R/'PROGRESS_REVIEW_11.json'
snap=R/'PROGRESS_REVIEW_11_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_11.md'
assert not target.exists() and not snap.exists() and not gates.exists()
d=[r for r in o if r['source']=='index']
op=[r for r in o if r['status'].startswith('open')]
pending=[r for r in o if not r['status'] or r['status'].startswith('open')]
assert (len(d),len(op),len(pending))==(4623,1,4412)
tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_11_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text(r"""# Tome B — current questions at review 11

## Proper classes of intervals

E:DER_LOCALIZERS:B1, B-00452, is open for the inclusion with the lifting definition. This is its exact current test. Enlarge the intervals by the Lawvere endpoints, and adjoin the fixed comparisons of 3.30. The least five-axiom class is the union of those accessible localizers, by 3.31. For each left map one must put it in one of these localizers, equivalently obtain an equivalence between appropriate fibrant replacements at a small stage. It is not necessary to exhibit a uniform family of generators. For a counterexample at least one terminal replacement type would escape every eventual bound (3.29). It cannot have a base admitting ordinal degrees (3.37) and restriction to a full sieve with ordinal complement still gives a counterexample for the induced class (3.38). These restrictions are not counted as extra index decisions.

## Ordinary and ind-representability

The single-group construction of 4.123–125 detects each prescribed nonzero higher class in a specified component; the special obstruction is 4.127. For general connected spaces Theorem 4.129 controls the kernel of a Kan–Thurston map and proves 4.117 independently. Its proof uses preservation of injections under filtered colimits. For arbitrary shapes use 4.118, not a cancellation for general colimits. The additional variants of 4.87–111 have no independent status movement. The rectified external Hom, strict comparison and loop arguments remain separate cases under review.

## Other questions carried forward

"""+(R/'MAIN_QUESTION_GATES_REVIEW_10.md').read_text().split('## Representing diagrams')[0].split('## Strict representatives')[1].split('\n',1)[1]+'\n'+(R/'MAIN_QUESTION_GATES_REVIEW_10.md').read_text().split('## Primary nullification and the five axioms')[1].split('B-00452')[0]+"""
I15 and I16 remain at their previously recorded questions. The coherent comparison of 4.82–86 still separates invertibility from equality. See PROGRESS_REVIEW_11_AWAITING.tsv for every original row awaiting a decision, including the idea rows. No result proposed only in a separate worker packet is counted.
""")
res=dict(review_number=11,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=10,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=286,original_open=1,open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=4336,idea_awaiting_decision=75,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_11_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-10T14:46:07+00:00',decision='Continue B. Fifteen original rows changed state; no count for secondary proofs or supplements.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write('\n## Formal review 11 — '+q.isoformat()+'\n\nFifteen original items changed status against review 10: CATHOT B.1–11 and GALOIS B.9–12. Their actual source IDs, reasons and labels are in TOME_VI_B/records/PROGRESS_REVIEW_11.json (relative to the run root). The matching full snapshot and pending list are in the same directory with MAIN_QUESTION_GATES_REVIEW_11.md. No additional decisions for the eleven lifting results, corrected registers or supplementary proof variations. 286 decided, one open, 4,336 awaiting adjudication plus 75 ideas. No consecutive review without movement. Continue B; next review about 14:46 UTC.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))

