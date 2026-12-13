from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-10T22:46:07+00:00')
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
prior=get(R/'PROGRESS_REVIEW_19.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4729
moves=[]
parts=['endpoint27/ENDPOINT','acts27/ACTS','weak27/WEAK']
for part in ['coefficients28/COEFFICIENTS']:
 if (R/(part+'_RECEIPT.json')).exists():parts.append(part)
scope={k:v for name in parts for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)>0
target=R/'PROGRESS_REVIEW_20.json'
snap=R/'PROGRESS_REVIEW_20_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_20.md'
assert not target.exists() and not snap.exists() and not gates.exists()
d=[r for r in o if r['source']=='index']
op=[r for r in o if r['status'].startswith('open')]
pending=[r for r in o if not r['status'] or r['status'].startswith('open')]
ideas=[r for r in o if r['source']=='idea']
indexleft=sum(not r['status'] for r in d)
idealeft=sum(not r['status'] for r in ideas)
assert (len(d),len(op),len(ideas))==(4623,3,106)
assert len(pending)==len(op)+indexleft+idealeft
a=len(d)-len(op)-indexleft
b=len(ideas)-idealeft
assert a+b+len(op)-2-1075==len(scope)

tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_20_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 20

## Intrinsic factorization, absolute slices and filtered colimits

In Chapter 7 the literal absolute condition does not entail relative comparison. The examples on four alternating groups and on simply connected spaces show that even filtered closure and accessibility with separated summands need not give strong saturation. The benchmark for the isolated implication at B-01735 is now Proposition 7.32 and Corollary 7.33. One can restrict to two weak legs. Their source must admit no finite dimensional CW model in any counterexample. Factoring the map to a point suffices for the aspherical cofiber condition. The restriction to each union of components, the simultaneous cone test and the comparison under sequential closure appear in the proof. A possible counterexample under bare intrinsic factorization would still be strongly saturated. It suffices to decide whether the relative fold B ∐ᵸ_A B → B is universally weak for a split intrinsic weak cofibration A → B. The positive-degree ideal in cohomology rules out any proof which would obtain every fold by retracts of bounded towers of simultaneous cone attachments. This obstruction concerns the method, not the conclusion. The original manuscript at scan 343 uses relative comparison. This row is explicitly open, counted separately from decisions. B-00208 and B-00452 retain their reasons and earlier reductions below.

Section 1.36 places the ordinal actions, their equivariant factorization test and the finite obstruction to a proposed converse. The new material of Chapter 4 supplies the two endpoint tests, separating strict and homotopy comparisons. Receipts identify which entries these sections changed. Additional constructions, variants, rediscovered draft proofs and layout refinements are excluded from the movement count.

The full current list of rows awaiting placement or left open is in PROGRESS_REVIEW_20_AWAITING.tsv. The change of the idea census was recorded at review 17. All comparisons here use that same census.

"""+(R/'MAIN_QUESTION_GATES_REVIEW_19.md').read_text().split('\n',1)[1].replace('PROGRESS_REVIEW_19_AWAITING.tsv','PROGRESS_REVIEW_20_AWAITING.tsv'))
res=dict(review_number=20,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=19,prior_rows=4729,receipts=parts,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=a,idea_decisions=b,original_open=len(op),open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=indexleft,idea_awaiting_decision=idealeft,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_20_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-10T23:46:07+00:00',decision='Continue B. Only changes of original status count.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write(f'\n## Formal review 20 — {q.isoformat()}\n\n{len(moves)} original rows changed status against the review 19 baseline. These include {a-1056} index decisions, {len(op)-2} newly explicit open index rows and {b-19} draft ideas. See TOME_VI_B/records/PROGRESS_REVIEW_20.json, the complete snapshot and pending list in that directory and MAIN_QUESTION_GATES_REVIEW_20.md. There are {a} decided index rows, {len(op)} open and {indexleft} awaiting decision. Of the 106 ideas, {b} are placed and {idealeft} remain. No consecutive review without movement. Continue B. The next review falls about 23:46 UTC.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))
