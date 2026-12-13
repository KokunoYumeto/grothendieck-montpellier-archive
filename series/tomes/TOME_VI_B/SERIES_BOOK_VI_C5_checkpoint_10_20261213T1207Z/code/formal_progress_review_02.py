"""The scheduled second review; this creates no checkpoint archive."""
from pathlib import Path
import csv,datetime,json,re
b=Path(__file__).resolve().parents[1];now=datetime.datetime.now(datetime.timezone.utc)
assert now>=datetime.datetime.fromisoformat('2026-12-10T04:46:00+00:00')
p=b/'records/PROGRESS_REVIEW_02.json';assert not p.exists()
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rs):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rs[0]),delimiter='\t');w.writeheader();w.writerows(rs)
rows=tab(b/'INVENTORY.tsv');old=tab(b/'records/PROGRESS_REVIEW_01_ROW_STATES.tsv')
prior={r['source_id']:r for r in old if r['source']=='index'}
source={r['eid']:r for r in tab(Path('/tmp/SERIES_BOOK_VI/source_b/index/ENTRIES_TOME.tsv'))}
snapshot=[]
for r in rows:
    m=re.search(r'\\begin\{[^}]+\}\{[^}]+\}\{([^}]+)\}',source.get(r['source_id'],{}).get('text',''))
    snapshot.append(dict(row_id=r['row_id'],source=r['source'],source_id=r['source_id'],source_title=r['source_title'],inherited_status_token=m[1] if m else '',current_adjudication=r['status'] or 'unadjudicated',processing_state=r['processing_state'],printed_label=r['printed_label'],reason_or_current_gate=r['reason'],review_at_utc=now.isoformat()))
write(b/'records/PROGRESS_REVIEW_02_ROW_STATES.tsv',snapshot)
resolved=[r for r in rows if r['source']=='index' and r['status']]
open_rows=[r for r in resolved if r['status'].startswith('open')]
changed=[dict(eid=r['source_id'],previous=prior[r['source_id']]['current_adjudication'],current=r['status'],reason=r['reason'],printed_components=r['printed_components']) for r in resolved if r['status']!=prior[r['source_id']]['current_adjudication']]
assert len(rows)==4807 and len(resolved)==83 and len(changed)==32 and len(open_rows)==1
gates=[
 {'question':'Full Tome B consolidation','gate':'4540 original indexed entries and 75 draft ideas remain without a current exact adjudication. The unchanged completion checker has not returned complete.'},
 {'question':'Proper-class interval inclusion','gate':r'The unrestricted five-hypothesis assertion \(l(r(H))\subseteq C\cap W\) is precisely recorded as open in this run. Set, accessible and Kan-detector cases are proved. The conditional obstruction to any set of lifting generators does not refute this inclusion.'},
 {'question':'Unrestricted strict-bifibration existence','gate':'The fundamental-groupoid comparison and the natural-cone criterion are proved. All-degree reduced integral acyclicity for the actual free bifibration over the full rectangular-band base remains unresolved. Finite truncations and conjectural higher-completion comparisons are not counted as a solution.'},
 {'question':'Strict primary intermediate reversible localizer','gate':'The finite primary additions still force the homology endpoint. The common-stable-class infinite-loop chain is proved, but strict descent or collapse is not. Its exact suspended nullification test is retained.'},
 {'question':'Non-fixed stable closure with zero finite part','gate':r'An accessible localizer with nonzero stable class and no nonzero finite spectra is now proved at the complete A31 and D.2.6 scopes. Whether such a localizer is not fixed by \(RT\), as required in A3.decision, remains open. No inference from the finite-part assertion to that stronger conclusion is made.'},
 {'question':'Bounded and countable enlargement','gate':'The bounded-enlargement theorem and the exact A7 scope are proved and admitted. Countable enlargement for the primary sphere-null intersection is proved. Accessibility of the whole sphere-null class has not been inferred.'},
 {'question':'Older REVLOC sphere-null convention','gate':r'The older macro definition remains unrecovered. The explicitly defined current \(\mathcal N_2\) is not silently substituted for it.'},
]
review=dict(review_number=2,at_utc=now.isoformat(),scheduled_at_utc='2026-12-10T04:46:00+00:00',elapsed_work='about four hours',active_tome='TOME_VI_B',row_state_snapshot='records/PROGRESS_REVIEW_02_ROW_STATES.tsv',all_current_rows_recorded=len(rows),original_index_rows=4623,original_draft_ideas=75,current_exact_index_decisions=82,current_exact_index_open=1,original_status_changes_since_review01=changed,printed_statements=109,current_written_chapter_counts=[18,15,27,13,36],production_boundary='The 100-statement checkpoint05 scope is admitted. Nine additional statements have complete distinct mathematical/source reviews and exact original-row decisions; their final build and visual admission are pending. A TikZ delimiter adaptation is a production correction, not mathematical movement.',movement=True,basis='Thirty-two exact original-row status changes since review01: thirty-one decisions and one precisely delimited open inclusion. Source reads, provenance corrections, status metadata, abstracts, builds and saves are excluded. No additional chapter or strict-gate reduction is needed or claimed for this movement finding.',consecutive_reviews_without_movement=0,stop_current_tome=False,next_formal_review_utc='2026-12-10T05:46:00+00:00',main_question_gates=gates,tome_a='Retrieved and hashed only; not opened or unpacked.',checkpoint_schedule='No ZIP created at this review. Next checkpoint is due 45 minutes after the checkpoint05 save receipt.')
p.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
report='\n## Formal progress review 02 — '+now.isoformat()+'\n\n'
report+='All 4,807 current rows are recorded in the dated snapshot. The 4,623 original index rows have 82 exact decisions, one current-run open inclusion, and 4,540 unadjudicated entries. The 75 draft ideas remain separate. Since review 01, 32 original statuses changed: 31 decisions and one exact open gate. This is mathematical movement under the corrected rule. The no-movement streak remains zero. Continue Tome B; next formal review at 05:46 UTC.\n\n'
report+='The five written chapter counts are 18, 15, 27, 13 and 36. The 100-statement checkpoint05 scope is admitted; the nine newest statements await the final production gate. No whole-volume completion or human expert review is claimed. No checkpoint archive is created by this review.\n\n'
report+='\n'.join('- '+g['question']+': '+g['gate'] for g in gates)+'\n'
for path in [b/'PROGRESS_LEDGER.md',b.parent/'PROGRESS_LEDGER.md']:
    with path.open('a') as f:f.write(report)
print(json.dumps({k:review[k] for k in ['review_number','at_utc','current_exact_index_decisions','current_exact_index_open','movement','consecutive_reviews_without_movement','next_formal_review_utc']},indent=2))
