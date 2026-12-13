from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-10T14:46:07+00:00')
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
prior=get(R/'PROGRESS_REVIEW_11.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4698
moves=[]
scope={**get(R/'diagrams/DIAGRAMS_RECEIPT.json')['original_changes'],**get(R/'paths/PATHS_RECEIPT.json')['original_changes']}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)==161
target=R/'PROGRESS_REVIEW_12.json'
snap=R/'PROGRESS_REVIEW_12_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_12.md'
assert not target.exists() and not snap.exists() and not gates.exists()
d=[r for r in o if r['source']=='index']
op=[r for r in o if r['status'].startswith('open')]
pending=[r for r in o if not r['status'] or r['status'].startswith('open')]
assert (len(d),len(op),len(pending))==(4623,1,4251)
tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_12_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text(r"""# Tome B — current questions at review 12

## Proper classes of intervals

E:DER_LOCALIZERS:B1, B-00452, is open for the inclusion with the lifting definition. This is its exact current test. Enlarge the intervals by the Lawvere endpoints, and adjoin the fixed comparisons of 3.30. The least five-axiom class is the union of those accessible localizers, by 3.31. For each left map one must put it in one of these localizers, equivalently obtain an equivalence between appropriate fibrant replacements at a small stage. It is not necessary to exhibit a uniform family of generators. For a counterexample at least one terminal replacement type would escape every eventual bound (3.29). It cannot have a base admitting ordinal degrees (3.37) and restriction to a full sieve with ordinal complement still gives a counterexample for the induced class (3.38). These restrictions are not counted as extra index decisions.

Working refinement recorded in stage_tests/ordinal_root.tex and solution_root.tex: for one fixed left map test for a small weakly terminal family of factorizations with first arrow a weak monomorphism of the least class. Amalgamation and a single-stage fibrant replacement upgrade this to a factorization against the whole weak class. Failure yields strictly one-way ordinal comparisons, every small family mapping to one later term, with no return. These drafts await the remaining proof and production checks; no movement is counted for B1. The external endomorphism and definability approaches are recorded separately.

## Ordinary and ind-representability

The single-group construction of 4.123–125 detects each prescribed nonzero higher class in a specified component; the special obstruction is 4.127. For general connected spaces Theorem 4.129 controls the kernel of a Kan–Thurston map and proves 4.117 independently. Its proof uses preservation of injections under filtered colimits. For arbitrary shapes use 4.118, not a cancellation for general colimits. The additional variants of 4.87–111 have no independent status movement. Under the stated rectification assumption 4.135 identifies the external Hom. The large and two-generator tests of 4.136–137 restrict the possible spaces. A strictly represented functor is still a separate matter (4.132); no inference to arbitrary homotopy-colimit diagrams is used.

## Paths and restrictions

The specified comparisons and operations of CATHOT E.26 and E.27 are proved in 4.148–151, with 4.152–155 giving the all-arrows path comparison and the localization on components. The remaining coherent question concerns the actual map to the localization for marked arrows with arbitrary internal components and the inclusion of restricted ladders. It is not enough to build one model having an equivalent endomorphism object. Further claims in the cofinal and separation packets are under review.

## Other questions carried forward

"""+(R/'MAIN_QUESTION_GATES_REVIEW_11.md').read_text().split('## Other questions carried forward')[1].split('I15 and I16')[0]+"""
I15 and I16 remain at their previously recorded questions. The coherent comparison of 4.82–86 still separates invertibility from equality. See PROGRESS_REVIEW_12_AWAITING.tsv for every original row awaiting a decision, including the idea rows. No result proposed only in a separate worker packet is counted.
""")
res=dict(review_number=12,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=11,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=447,original_open=1,open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=4175,idea_awaiting_decision=75,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_12_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-10T15:46:07+00:00',decision='Continue B. 161 original rows changed state; no count for secondary proofs or supplements.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write('\n## Formal review 12 — '+q.isoformat()+'\n\n161 original items changed status against review 11: 38 in §4.28 and 123 in §4.29, including separate readings and restatements. Their actual source IDs, reasons and labels are in TOME_VI_B/records/PROGRESS_REVIEW_12.json (relative to the run root). The matching full snapshot and pending list are in the same directory with MAIN_QUESTION_GATES_REVIEW_12.md. No additional decisions for alternative lifting criteria, corrected registers or supplementary proofs. 447 decided, one open, 4,175 awaiting adjudication plus 75 ideas. No consecutive review without movement. Continue B; next review about 15:46 UTC.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))

