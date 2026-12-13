from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-11T03:46:07.135456+00:00')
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
prior=get(R/'PROGRESS_REVIEW_24.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4729
moves=[]
parts=['bisite34/BISITE','rectify34/RECTIFY']
for part in ['spheres35/SPHERES','indlocal35/INDLOCAL','poles35/POLES']:
 if (R/(part+'_RECEIPT.json')).exists():parts.append(part)
scope={k:v for name in parts for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)>0
target=R/'PROGRESS_REVIEW_25.json'
snap=R/'PROGRESS_REVIEW_25_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_25.md'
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
assert a+b+len(op)-5-1376==len(scope)

tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_25_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 25

## Slices over a base

The distinction between an adjoint and ordinary pointwise extensions is resolved for the inclusions in XIII. In the general case the finite action examples show exactly why the supply of limits cannot be dropped without further argument. The double test and the localizer comparison include the corrected join, saturation and variance statements. See bisite34 and its 44 placements.

## Rectification

The single entry PATHS D.22 contains six questions. Five are decided. The first is settled with an explicit presentation under diagram categories. The remaining issue is whether one can recognize the comparison from the family with transformations up to pseudonatural equivalence alone. On finite categories with cycles one needs a proof that also works for nonvanishing derived inverse limits. A finite marked poset, a tower calculation with a correction in the abelian kernel, and an argument at larger bounds are under separate check. They are not counted as an extra change here. The additional proof using face diagrams for the componentwise initial criterion also changes no row.

## Other pending rows

The five previously outstanding rows retain the dated statements below. No provisional result on group presentations, finite sphere tests or covers from a separate working directory is counted without admission. PROGRESS_REVIEW_25_AWAITING.tsv lists all unresolved rows.

## Earlier dated reductions

"""+(R/'MAIN_QUESTION_GATES_REVIEW_24.md').read_text().split('\n',1)[1].replace('PROGRESS_REVIEW_24_AWAITING.tsv','PROGRESS_REVIEW_25_AWAITING.tsv'))
supplement={'telegram_003':True,'prior_review':24,'prior_changes':len(prior['qualifying_changes']),'entry_changes':len(moves),'admitted_sections':['Universal tests over a base','When strict diagrams compute coherent diagrams'] + parts[2:],'movement':True,'review24_movement':True,'source_rule':'Original rule controls. The broader tally also shows movement through actual admissions. Checks outside the printed inventory are not counted.'}
assert len(prior['qualifying_changes'])==25
res=dict(supplemental_movement=supplement,review_number=25,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=24,prior_rows=4729,receipts=parts,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=a,idea_decisions=b,original_open=len(op),open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=indexleft,idea_awaiting_decision=idealeft,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_25_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-11T04:46:07+00:00',decision='Continue B. Only changes of original status count.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write(f'\n## Formal review 25 — {q.isoformat()}\n\n{len(moves)} original rows changed status against the review 24 baseline. These include {a-1357} index decisions, {len(op)-5} newly explicit open index rows and {b-19} draft ideas. See TOME_VI_B/records/PROGRESS_REVIEW_25.json, the complete snapshot and pending list in that directory and MAIN_QUESTION_GATES_REVIEW_25.md. There are {a} decided index rows, {len(op)} open and {indexleft} awaiting decision. Of the 106 ideas, {b} are placed and {idealeft} remain. The supplemental calculation from telegram 003 also gives movement at both reviews 24 and 25. Only original rows with a changed status count. No consecutive review without movement. Continue B. The next review falls about 04:46 UTC on 11 December.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))



