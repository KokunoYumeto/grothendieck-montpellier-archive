from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records'
q=datetime.now(timezone.utc);due=datetime.fromisoformat('2026-12-10T16:46:07+00:00')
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
prior=get(R/'PROGRESS_REVIEW_13.json')
s=B/prior['row_state_snapshot']
assert sha(s)==prior['snapshot_sha256']
old={r['row_id']:r for r in rows(s) if r['source'] in ('index','idea')}
allrows=rows(B/'INVENTORY.tsv')
o=[r for r in allrows if r['source'] in ('index','idea')]
assert len(o)==len(old)==4698
moves=[]
scope={k:v for name in ['kan19/KAN','categorical19/CAT','overlaps20/MATCH','finite20/FINITE','strict20/STRICT'] for k,v in get(R/(name+'_RECEIPT.json'))['original_changes'].items()}
for r in o:
 b=old[r['row_id']];assert r['source_id']==b['source_id']
 if b['status']!=r['status']:
  assert not b['status'] and r['status']
  assert r['status']==scope[r['source_id']]['status'] and r['printed_label']==scope[r['source_id']]['label']
  moves.append(dict(row_id=r['row_id'],source_id=r['source_id'],old_status=b['status'],status=r['status'],label=r['printed_label'],reason=r['reason']))
assert len(moves)==len(scope)==118
target=R/'PROGRESS_REVIEW_14.json'
snap=R/'PROGRESS_REVIEW_14_ROW_STATES.tsv'
gates=R/'MAIN_QUESTION_GATES_REVIEW_14.md'
assert not target.exists() and not snap.exists() and not gates.exists()
d=[r for r in o if r['source']=='index']
op=[r for r in o if r['status'].startswith('open')]
pending=[r for r in o if not r['status'] or r['status'].startswith('open')]
assert (len(d),len(op),len(pending))==(4623,2,4059)
tab(snap,[{k:r[k] for k in ('row_id','source','source_id','source_title','status','printed_label','reason')} for r in allrows])
tab(R/'PROGRESS_REVIEW_14_AWAITING.tsv',[{'row_id':r['row_id'],'source_id':r['source_id'],'title':r['source_title'],'review_state':r['status'] or 'awaiting row-specific adjudication','source':r['source'],'reason':r['reason']} for r in pending])
gates.write_text("""# Tome B — current questions at review 14

## Results on two earlier questions

Section 2.13: global existence of the adjoints along the sides is insufficient. The paired tests and the single-diagram test keep that assertion separate from the exact pointwise comparison. Section 4.33: the colimit comparison for ordinary category diagrams is characterized by componentwise filteredness. The earlier integration already proves necessity. Only the corresponding source rows are counted.

Sections 4.34–35 settle the strict ordinary-set-valued question for weak equivalences and for integral homology. One must still distinguish a homotopy colimit in spaces and the strict presentation in the quotient. No result about the former is inferred.

## Finite models

E:CATHOT:G.17. For finite posets with torsion in first homology, the 13-object and 49-arrow lower bounds are attained. The integral degree-two Eilenberg–Mac Lane space has no finite categorical model. Both answers were recorded in the later integration, and have been checked. The remaining question asks for an intrinsic criterion in unbounded degrees. Chapter 6 has necessary local-group cohomological bounds and settles the monoid question under bounded integral homology. A bounded torsion exponent does not imply this homology assumption. In particular the general realization question is still open. Historical questions and our present decisions have different counts (records/finite20/INDEX_COUNTS.json).

"""+(R/'MAIN_QUESTION_GATES_REVIEW_13.md').read_text().split('\n',2)[2].replace('PROGRESS_REVIEW_13_AWAITING.tsv','PROGRESS_REVIEW_14_AWAITING.tsv').replace('A strictly represented functor is still a separate matter (4.132);','Strict representations are addressed further in 4.183–192;'))
res=dict(review_number=14,scheduled_at_utc=due.isoformat(),at_utc=q.isoformat(),active_tome='TOME_VI_B',checked_by=who,previous_review=13,qualifying_changes=moves,movement=bool(moves),consecutive_no_movement=0,original_decisions=639,original_open=2,open_rows=[{k:r[k] for k in ('row_id','source_id','status','reason')} for r in op],indexed_awaiting_decision=3982,idea_awaiting_decision=75,all_current_rows=len(allrows),row_state_snapshot='records/'+snap.name,snapshot_sha256=sha(snap),unresolved_list='records/PROGRESS_REVIEW_14_AWAITING.tsv',main_gate_record='records/'+gates.name,next_review_scheduled_at_utc='2026-12-10T17:46:07+00:00',decision='Continue B. 118 original rows changed state; no count for secondary proofs or supplements.')
target.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
for book in [B,B.parent]:
 with (book/'PROGRESS_LEDGER.md').open('a') as f:
  f.write('\n## Formal review 14 — '+q.isoformat()+'\n\n118 original items changed status against review 13: two in §2.13, three in §4.33, 55 in the cross-comparisons of existing chapters, 50 in Chapter 6 and eight on strict categories in §§4.34–35. Among them G.17 has an explicit open remainder. Their actual source IDs, reasons and labels are in TOME_VI_B/records/PROGRESS_REVIEW_14.json (relative to the run root). The matching full snapshot and pending list are in the same directory with MAIN_QUESTION_GATES_REVIEW_14.md. No additional decisions for alternative lifting criteria, corrected registers or supplementary proofs. 639 decided, two open, 3,982 awaiting adjudication plus 75 ideas. No consecutive review without movement. Continue B; next review about 17:46 UTC.\n')
print(res['at_utc'],len(moves),len(pending),sha(snap))

