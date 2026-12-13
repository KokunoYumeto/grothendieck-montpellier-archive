from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-11T00:46:07+00:00')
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
prior=get(R/'PROGRESS_REVIEW_21.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4729
moves=[]
parts=['stable30/STABLE','fibrations30/FIBRATIONS','spectral30/SPECTRAL','hot30/HOT']
for part in ['tower31/TOWER','reconstruct31/RECONSTRUCT']:
 if (R/(part+'_RECEIPT.json')).exists():parts.append(part)
scope={k:v for name in parts for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)>0
target=R/'PROGRESS_REVIEW_22.json'
snap=R/'PROGRESS_REVIEW_22_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_22.md'
assert not target.exists() and not snap.exists() and not gates.exists()
d=[r for r in o if r['source']=='index']
op=[r for r in o if r['status'].startswith('open')]
pending=[r for r in o if not r['status'] or r['status'].startswith('open')]
ideas=[r for r in o if r['source']=='idea']
indexleft=sum(not r['status'] for r in d)
idealeft=sum(not r['status'] for r in ideas)
assert (len(d),len(ideas))==(4623,106) and len(op)>=4
assert len(pending)==len(op)+indexleft+idealeft
a=len(d)-len(op)-indexleft
b=len(ideas)-idealeft
assert a+b+len(op)-3-1245==len(scope)

tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_22_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 22

## Chapter 9, higher and ordinary tests

GALOIS E.1–11, G.3–6 and REVLOC G.2 are placed in the first seventeen statements. The realization on all ordinary derivators uses retracts by modifications. The higher linear realization works with the stated fixed bound and morphisms. The literal demand on whole collages is refuted for a nontrivial base, and strict comparison differs from essential surjectivity. The question of reconstruction is taken up separately. The present audit counts only recorded original movements. The message 005 comparison of section 22 and the band computation, still under examination, do not enter as new movements.

## Chapter 8, full faithfulness and properness

GALOIS B.14 now has both bare full-faithfulness clauses proved under Der 1–4. The three tests using all local coefficients or pairs of systems agree. The two directed Kan comparisons use actual homotopy fibres. The remaining spectral problem has a fixed source independent of all coefficient sizes. The criterion in Theorem 8.57 leaves only the nonvanishing of an ordinary cohomology group in a single degree at a prime of finite transition, in the presence of rational detection and nontrivial reductions at all primes. Height one with the specified residue equivalences is excluded, including the prime two. We have not inferred failure from finite transition alone.

Restricted tests on contractible categories coincide with universal preservation for full faithfulness. They need not have that consequence for constants or for equivalence. GALOIS D and BISITE A.20 are placed in 8.61–8.75. The twenty-one associated manuscript comparisons do not add inventory movements. For earlier unresolved items consult the dated records below. The four explicit remaining items from checkpoint 30 are recorded individually in this review. The cited earlier counts and schedules belong to their own reviews.

See PROGRESS_REVIEW_22_AWAITING.tsv for all entries with no decision, including all explicit open questions. Repeated methods and typography are excluded from the tally.

## Earlier dated reductions

"""+(R/'MAIN_QUESTION_GATES_REVIEW_21.md').read_text().split('\n',1)[1].replace('PROGRESS_REVIEW_21_AWAITING.tsv','PROGRESS_REVIEW_22_AWAITING.tsv'))
supplement={'telegram_003':True,'prior_review':21,'prior_changes':len(prior['qualifying_changes']),'entry_changes':len(moves),'admitted_sections':['Chapter 8, stable coefficients, full faithfulness, the primewise criterion and the two pullback tests','Chapter 9, ordinary and linear realization and comparison axioms'],'movement':True,'review21_movement':True,'source_rule':'Original rule controls. The broader tally also shows movement through actual admissions. Checks outside the printed inventory are not counted.'}
assert len(prior['qualifying_changes'])==50
res=dict(supplemental_movement=supplement,review_number=22,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=21,prior_rows=4729,receipts=parts,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=a,idea_decisions=b,original_open=len(op),open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=indexleft,idea_awaiting_decision=idealeft,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_22_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-11T01:46:07+00:00',decision='Continue B. Only changes of original status count.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write(f'\n## Formal review 22 — {q.isoformat()}\n\n{len(moves)} original rows changed status against the review 21 baseline. These include {a-1226} index decisions, {len(op)-3} newly explicit open index rows and {b-19} draft ideas. See TOME_VI_B/records/PROGRESS_REVIEW_22.json, the complete snapshot and pending list in that directory and MAIN_QUESTION_GATES_REVIEW_22.md. There are {a} decided index rows, {len(op)} open and {indexleft} awaiting decision. Of the 106 ideas, {b} are placed and {idealeft} remain. The supplemental calculation from telegram 003 also gives movement at both reviews 21 and 22. The stable, fibration, spectral and pullback comparisons and the sixteen higher-coefficient entries are in place. No consecutive review without movement. Continue B. The next review falls about 01:46 UTC on 11 December.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))
