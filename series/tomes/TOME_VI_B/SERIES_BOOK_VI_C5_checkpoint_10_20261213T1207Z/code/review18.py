from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-10T20:46:07+00:00')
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
prior=get(R/'PROGRESS_REVIEW_17.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4729
moves=[]
parts=['uniform24/UNIFORM','averaging24/AVERAGING','reachability24/REACH','towers25/TOWERS','assembly25/ASSEMBLY','cuts25/CUTS']
scope={k:v for name in parts for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)>0
target=R/'PROGRESS_REVIEW_18.json'
snap=R/'PROGRESS_REVIEW_18_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_18.md'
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
assert a+b-901==len(scope)

tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_18_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 18

## Relations, reachability and inverse systems

The uniform witness test at the end of the preceding interval placed VI-col-akr. The averaging section now places the smooth coinvariants, group cocycles and prime profiles. Support bounds on the signed triangle sharpen C.14 and add no separate status. Reachability distinguishes ordinary homotopy of path types from categorical homotopy and gives a test for the second factor of the path construction. The fibrewise deformation in that construction uses terminal lifts. In §1.26 the canonical injection can fail to extend even for cyclic groups. The affine tower argument gives vanishing for complete metrizable sources with dense transitions on a countable cofinal chain. Uncountable cofinality requires a different hypothesis, as the finite support argument shows. All seven E statements have been placed. Sections 1.27–1.29 place the compact torsor criterion, the finite Kan transfer with its exact-base hypotheses and the two-row homology sequence. The translation comma is weakly contractible for arbitrary free word substitutions over a connected nonempty integrally exact index. The two unresolved inclusions for merely total indices and the negative full cosieve result at all finite levels at least two are recorded in records/independent_cutgroups24/OPEN_DECISIONS.md. The periodic example has injective nonzero transgression and thus leaves the kernel question open. The unchanged open decisions B-00208 and B-00452 retain the reductions recorded below.

The full current list of rows awaiting placement or left open is in PROGRESS_REVIEW_18_AWAITING.tsv. The change of the idea census was recorded at review 17. All comparisons here use that same census.

"""+(R/'MAIN_QUESTION_GATES_REVIEW_17.md').read_text().split('\n',1)[1].replace('PROGRESS_REVIEW_17_AWAITING.tsv','PROGRESS_REVIEW_18_AWAITING.tsv'))
res=dict(review_number=18,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=17,prior_rows=4729,receipts=parts,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=a,idea_decisions=b,original_open=2,open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=indexleft,idea_awaiting_decision=idealeft,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_18_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-10T21:46:07+00:00',decision='Continue B. Only changes of original status count.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write(f'\n## Formal review 18 — {q.isoformat()}\n\n{len(moves)} original rows changed status against the review 17 baseline. These include {a-897} index rows and {b-4} draft ideas. See TOME_VI_B/records/PROGRESS_REVIEW_18.json, the complete snapshot and pending list in that directory and MAIN_QUESTION_GATES_REVIEW_18.md. There are {a} decided index rows, two open and {indexleft} awaiting decision. Of the 106 ideas, {b} are placed and {idealeft} remain. No consecutive review without movement. Continue B. The next review falls about 21:46 UTC.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))
