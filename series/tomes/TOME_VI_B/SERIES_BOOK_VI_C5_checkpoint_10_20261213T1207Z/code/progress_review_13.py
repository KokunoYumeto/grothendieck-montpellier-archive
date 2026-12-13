from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-10T15:46:07+00:00')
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
prior=get(R/'PROGRESS_REVIEW_12.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4698
moves=[]
scope={k:v for name in ['cofinal/COFINAL','separation/SEPARATION','endpoint_supplements/ENDPOINT','overlaps19/MATCH'] for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)==75
target=R/'PROGRESS_REVIEW_13.json'
snap=R/'PROGRESS_REVIEW_13_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_13.md'
assert not target.exists() and not snap.exists() and not gates.exists()
d=[r for r in o if r['source']=='index']
op=[r for r in o if r['status'].startswith('open')]
pending=[r for r in o if not r['status'] or r['status'].startswith('open')]
assert (len(d),len(op),len(pending))==(4623,1,4176)
tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_13_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text(r"""# Tome B — current questions at review 13

## Proper classes of intervals

E:DER_LOCALIZERS:B1, B-00452, is open for the inclusion with the lifting definition. This is its exact current test. Enlarge the intervals by the Lawvere endpoints, and adjoin the fixed comparisons of 3.30. The least five-axiom class is the union of those accessible localizers, by 3.31. For each left map one must put it in one of these localizers, equivalently obtain an equivalence between appropriate fibrant replacements at a small stage. It is not necessary to exhibit a uniform family of generators. For a counterexample at least one terminal replacement type would escape every eventual bound (3.29). It cannot have a base admitting ordinal degrees (3.37) and restriction to a full sieve with ordinal complement still gives a counterexample for the induced class (3.38). These restrictions are not counted as extra index decisions.

The arguments are now printed. Theorems 3.40–47 give the small-image, relative-extension, target smallness and single-arrow solution-set tests. A failure gives one-way ordinal comparisons without a small cofinal family. Propositions 3.48–51 allow delayed replacements but exhibit a single parameter where all size bounds fail. Theorem 3.52 closes the case of a definable intermediate class as specified there. The unrestricted implication is still open; no movement is counted for this work.

## Ordinary and ind-representability

The single-group construction of 4.123–125 detects each prescribed nonzero higher class in a specified component; the special obstruction is 4.127. For general connected spaces Theorem 4.129 controls the kernel of a Kan–Thurston map and proves 4.117 independently. Its proof uses preservation of injections under filtered colimits. For arbitrary shapes use 4.118, not a cancellation for general colimits. The additional variants of 4.87–111 have no independent status movement. Under the stated rectification assumption 4.135 identifies the external Hom. The large and two-generator tests of 4.136–137 restrict the possible spaces. A strictly represented functor is still a separate matter (4.132); no inference to arbitrary homotopy-colimit diagrams is used.

## Paths and restrictions

The specified comparisons and operations of CATHOT E.26 and E.27 are proved in 4.148–151, with 4.152–155 giving the all-arrows path comparison and the localization on components. The remaining coherent question concerns the actual map to the localization for marked arrows with arbitrary internal components and the inclusion of restricted ladders. It is not enough to build one model having an equivalent endomorphism object. The ordinary cofinality claims and the two single-sign changes are settled in 4.157–165. The actual endpoint and colimit tests follow in 4.166–175. For the marked coherent problem the strict comparison at the empty word cannot simply be declared an equivalence. Restrict the colimit calculation to nonempty words and check units on the original diagram. This analysis is in progress; no decision for it is included.

## Other questions carried forward

"""+(R/'MAIN_QUESTION_GATES_REVIEW_12.md').read_text().split('## Other questions carried forward')[1].split('I15 and I16')[0]+"""
I15 and I16 remain at their previously recorded questions. The coherent comparison of 4.82–86 still separates invertibility from equality. See PROGRESS_REVIEW_13_AWAITING.tsv for every original row awaiting a decision, including the idea rows. No result proposed only in a separate worker packet is counted.
""")
res=dict(review_number=13,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=12,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=522,original_open=1,open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=4100,idea_awaiting_decision=75,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_13_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-10T16:46:07+00:00',decision='Continue B. 75 original rows changed state; no count for secondary proofs or supplements.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write('\n## Formal review 13 — '+q.isoformat()+'\n\n75 original items changed status against review 12: 10 in §4.30, 4 in §4.31, 23 in §4.32 and 38 in the chapter comparisons, including separate readings and restatements. Their actual source IDs, reasons and labels are in TOME_VI_B/records/PROGRESS_REVIEW_13.json (relative to the run root). The matching full snapshot and pending list are in the same directory with MAIN_QUESTION_GATES_REVIEW_13.md. No additional decisions for alternative lifting criteria, corrected registers or supplementary proofs. 522 decided, one open, 4,100 awaiting adjudication plus 75 ideas. No consecutive review without movement. Continue B; next review about 16:46 UTC.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))

