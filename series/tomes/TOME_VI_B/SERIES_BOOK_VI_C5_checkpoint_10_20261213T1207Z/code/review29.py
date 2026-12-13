from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-11T07:46:07.261901+00:00')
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
prior=get(R/'PROGRESS_REVIEW_28.json')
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
target=R/'PROGRESS_REVIEW_29.json'
snap=R/'PROGRESS_REVIEW_29_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_29.md'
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
assert a+b+len(op)-10-1814+sum(bool(m["old_status"]) for m in moves)==len(scope)

tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_29_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 29

## Cardinal bounds and changing the base

The two-sphere question in the intermediate uncountable interval has been reduced to a test on perfect groups and a maximal family of countable systems. All finite portions of a system may be unobstructed even when the family is not soluble. In each fixed positive rank Theorem 17.23 gives a two-way criterion. E.2 is settled and the chapter records exactly which cardinal ranges in E.3 and E.4 still lack either a uniform construction or an obstruction. The two-sphere bound at and above the continuum is known. For realization over compact Hausdorff bases the ordered square answers the unrestricted question negatively. The positive case over a locally completely metrizable base includes the real line. The proofs for ordinary sheaves and their hypercompletion have different detection arguments.

## Linear adjoints, stable recovery and power tests

Theorem 22.5 answers D.2.4 by a nonzero stable part containing no nonzero finite objects. The zero stable case remains fixed. Theorem 22.7 detects membership from a positive smash power under the stable hypothesis. Neither theorem settles whether consecutive localizers generated from stabilized suspensions agree. D.2.12, D.2.13 and D.2.16–36 are now placed in Chapter 27. The two coefficient degrees of the unstable extension have to be distinguished. The common normalization gives the obstructions for particular maps. In Chapter 28, D.2.38 and D.2.40–61 give an order-four restriction, show that the Moore composite is zero and retain a sphere class of order two. The proposed simultaneous odd-square detector does not hold. A correction on a small suspended cofiber is being tested. This last investigation counts for no row and does not suffice for an extension over the full source. Chapter 26 disproves A4.equality and A8 and gives bounds on the connected polyGEM part of A4.size. The size of the full interval is still open. For descent by ordinary linear adjoints the dependence on the resolution is tested with a contractible summand. See the individual admission records before counting these cases. Telegrams 010 and 011 supply historical context beside Montpellier 157-1, scan 002. The lecture is cited in Chapter 2 with the reading from the slide distinguished from the oral attribution. No change counted for the citation.

## All current questions with explicit gates

"""+'\n\n'.join(r['source_id']+' — '+r['status']+' '+r['reason'] for r in op)+"""

## Earlier dated reductions

"""+(R/'MAIN_QUESTION_GATES_REVIEW_28.md').read_text().split('\n',1)[1].replace('PROGRESS_REVIEW_28_AWAITING.tsv','PROGRESS_REVIEW_29_AWAITING.tsv'))
supplement={'telegram_003':True,'telegram_007':True,'review25_recount':'records/telegram007/recount25.json','four_ground_result':{'a':len(moves),'b':parts,'c_additional_counted':0,'d_additional_counted':0},'prior_review':28,'prior_changes':len(prior['qualifying_changes']),'entry_changes':len(moves),'admitted_sections':parts,'movement':True,'review28_movement':True,'source_rule':'Original rule controls. The broader tally also shows movement through actual admissions. Checks outside the printed inventory are not counted.'}
assert len(prior['qualifying_changes'])==136
res=dict(supplemental_movement=supplement,review_number=29,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=28,prior_rows=4729,receipts=parts,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=a,idea_decisions=b,original_open=len(op),open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=indexleft,idea_awaiting_decision=idealeft,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_29_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-11T08:46:07+00:00',decision='Continue B. Only changes of original status count.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write(f'\n## Formal review 29 — {q.isoformat()}\n\n{len(moves)} original rows changed status against the review 28 baseline. These include {a-1781} index decisions, {len(op)-10} net additional open index rows and {b-33} draft ideas. See TOME_VI_B/records/PROGRESS_REVIEW_29.json, the complete snapshot and pending list in that directory and MAIN_QUESTION_GATES_REVIEW_29.md. There are {a} decided index rows, {len(op)} open and {indexleft} awaiting decision. Of the 106 ideas, {b} are placed and {idealeft} remain. The four grounds in telegram 007 give movement at both reviews 28 and 29. Changed entries suffice, with integrated sections also documented. No separate credit for builds or receipts. No consecutive review without movement. Continue B. The next review falls about 08:46 UTC on 11 December.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))











