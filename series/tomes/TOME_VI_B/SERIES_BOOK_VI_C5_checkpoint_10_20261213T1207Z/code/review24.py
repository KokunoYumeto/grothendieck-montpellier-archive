from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-11T02:46:07.087756+00:00')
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
prior=get(R/'PROGRESS_REVIEW_23.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4729
moves=[]
parts=['moduli33/MODULI','linear33/LINEAR']
for part in ['bisite34/BISITE','rectify34/RECTIFY']:
 if (R/(part+'_RECEIPT.json')).exists():parts.append(part)
scope={k:v for name in parts for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)>0
target=R/'PROGRESS_REVIEW_24.json'
snap=R/'PROGRESS_REVIEW_24_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_24.md'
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
assert a+b+len(op)-5-1351==len(scope)

tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_24_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 24

## Paths and stable curves

The proof of linear composition uses matrices in the additive category before localization. It supplies no automatic linear enhancement of an ordinary homotopy category. The pointed comparison retains the actual zero arrows and identifies the convention in which unital categorical multiplication fails. The genus-zero outgoing-lift calculation now includes simultaneous filling with arbitrarily many labels. All three assertions have controls and independent arguments recorded with their respective assignments.

## Ordinary reconstruction

The bare ordinary category of space-valued local systems determines the base in GALOIS F.8. Both the point and the ordinary category over it are recognized. The proof of rigidity for ordinary spaces includes an independent cogroup argument and the separate recognition of the constant systems under a specified comparison. The general linear problem is still open. It now concerns the recovery of higher operations with the common choices of representatives that a single enhanced comparison would give. The graded algebra is recovered over a field for connective algebras with H0 equal to that field. Theorems 9.42 and 9.45 and Corollary 9.43 narrow this problem further. Positive scalar cohomology in [p+1,3p+2] suffices in the stated simply connected finite CW case. The one-degree increase in the counterexample concerns the truncated input alone. The two ordinary categories with their forgetful functors are distinguished there.

## Remaining items

The older four gates remain separate. The monoid calculations in the reply to message 005 are now incorporated, including the exact distinction between a single cyclic generator and a band. Consult the receipts of this review for the exact STRATA decisions already in the inventory by review time. Neither provisional arguments nor repeated mathematical checks count as new movements. See PROGRESS_REVIEW_24_AWAITING.tsv for every unresolved row.

## Earlier dated reductions

"""+(R/'MAIN_QUESTION_GATES_REVIEW_23.md').read_text().split('\n',1)[1].replace('PROGRESS_REVIEW_23_AWAITING.tsv','PROGRESS_REVIEW_24_AWAITING.tsv'))
supplement={'telegram_003':True,'prior_review':23,'prior_changes':len(prior['qualifying_changes']),'entry_changes':len(moves),'admitted_sections':['Forgetting markings on stable curves','Pointed and linear paths'] + parts[2:],'movement':True,'review23_movement':True,'source_rule':'Original rule controls. The broader tally also shows movement through actual admissions. Checks outside the printed inventory are not counted.'}
assert len(prior['qualifying_changes'])==62
res=dict(supplemental_movement=supplement,review_number=24,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=23,prior_rows=4729,receipts=parts,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=a,idea_decisions=b,original_open=len(op),open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=indexleft,idea_awaiting_decision=idealeft,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_24_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-11T03:46:07+00:00',decision='Continue B. Only changes of original status count.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write(f'\n## Formal review 24 — {q.isoformat()}\n\n{len(moves)} original rows changed status against the review 23 baseline. These include {a-1332} index decisions, {len(op)-5} newly explicit open index rows and {b-19} draft ideas. See TOME_VI_B/records/PROGRESS_REVIEW_24.json, the complete snapshot and pending list in that directory and MAIN_QUESTION_GATES_REVIEW_24.md. There are {a} decided index rows, {len(op)} open and {indexleft} awaiting decision. Of the 106 ideas, {b} are placed and {idealeft} remain. The supplemental calculation from telegram 003 also gives movement at both reviews 23 and 24. The simultaneous multi-mark comparison and the strictly based categorical obstruction extend the original statements. Only their assigned rows count. No consecutive review without movement. Continue B. The next review falls about 03:46 UTC on 11 December.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))


