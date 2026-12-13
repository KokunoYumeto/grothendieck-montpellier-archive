from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-10T23:46:07+00:00')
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
prior=get(R/'PROGRESS_REVIEW_20.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4729
moves=[]
parts=['coefficients28/COEFFICIENTS','hierarchy29/HIERARCHY','paths29/PATHS']
for part in ['galois29/GALOIS','fibrations30/FIBRATIONS']:
 if (R/(part+'_RECEIPT.json')).exists():parts.append(part)
scope={k:v for name in parts for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)>0
target=R/'PROGRESS_REVIEW_21.json'
snap=R/'PROGRESS_REVIEW_21_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_21.md'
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
assert a+b+len(op)-3-1195==len(scope)

tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_21_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 21

## Size, localization and the scope of the manuscript

The classes defined using locally constant diagrams, full faithfulness on them and constant coefficients have different tests. For the size questions of GALOIS B.13, Theorem 8.5 gives a common positive answer under relative Vopěnka and a single derivator answering all five negatively in the absence of a measurable cardinal in the chosen universe. This is a conditional determination. No conclusion is claimed in intermediate regimes. For the six classes of group tests the failure of reverse excision is uniform. Containment of integral homology equivalences has four positive and two negative answers. At the hierarchy entry the strict implication assumes nonempty connected indexing categories. The ten comparisons of the manuscript are located by their constituent labels. The unrestricted inclusion of paths with marked ladders is now known for any wide subcategory, with the explicit one-arrow calculation and the fixed-type limitation given separately. The unresolved gates of B-00208, B-00452 and B-01735 are unchanged.

The new Theorem 8.29 answers the enhanced-coefficient question for the intermediate classes as well. All five comparisons are accessible as arrow subcategories. The theorem on the original size question retains its conditional scope. The actual row receipt for the three sections is galois29/GALOIS. Telegram 002 requires integration as each checked part becomes ready. The 16 original rows have been entered with their check events. Under the additional tally requested in telegram 003, reviews 20 and 21 also show movement by original entries alone.

We have counted only transitions of the underlying inventory, once per original row. In particular 59 page and label correspondences of the manuscript table are not 59 changed rows. Calculations, new variations and repeated proofs do not separately count.

The full current list of rows awaiting placement or left open is in PROGRESS_REVIEW_21_AWAITING.tsv. The change of the idea census was recorded at review 17. All comparisons here use that same census.

"""+(R/'MAIN_QUESTION_GATES_REVIEW_20.md').read_text().split('\n',1)[1].replace('PROGRESS_REVIEW_20_AWAITING.tsv','PROGRESS_REVIEW_21_AWAITING.tsv'))
supplement={'telegram_003':True,'prior_review':20,'prior_changes':len(prior['qualifying_changes']),'entry_changes':len(moves),'admitted_sections':['Chapter 8, group and size comparisons','Chapter 4, arbitrary vertical arrows','Chapter 8, five comparisons, fibres and loop tests, and presentable coefficients'],'movement':True,'review20_movement':True,'source_rule':'Original rule controls. The broader tally also shows movement through actual admissions. Checks outside the printed inventory are not counted.'}
assert len(prior['qualifying_changes'])==121
res=dict(supplemental_movement=supplement,review_number=21,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=20,prior_rows=4729,receipts=parts,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=a,idea_decisions=b,original_open=len(op),open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=indexleft,idea_awaiting_decision=idealeft,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_21_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-11T00:46:07+00:00',decision='Continue B. Only changes of original status count.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write(f'\n## Formal review 21 — {q.isoformat()}\n\n{len(moves)} original rows changed status against the review 20 baseline. These include {a-1176} index decisions, {len(op)-3} newly explicit open index rows and {b-19} draft ideas. See TOME_VI_B/records/PROGRESS_REVIEW_21.json, the complete snapshot and pending list in that directory and MAIN_QUESTION_GATES_REVIEW_21.md. There are {a} decided index rows, {len(op)} open and {indexleft} awaiting decision. Of the 106 ideas, {b} are placed and {idealeft} remain. The supplemental calculation from telegram 003 also gives movement at both reviews 20 and 21. The three new coefficient sections are in place. No consecutive review without movement. Continue B. The next review falls about 00:46 UTC on 11 December.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))
