"""Scheduled third mathematical progress review; creates no checkpoint ZIP."""
from pathlib import Path
import csv, datetime, json, re
B=Path(__file__).resolve().parents[1]
NOW=datetime.datetime.now(datetime.timezone.utc)
assert NOW>=datetime.datetime.fromisoformat('2026-12-10T05:46:00+00:00')
P=B/'records/PROGRESS_REVIEW_03.json';assert not P.exists()
def tab(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows):
    with p.open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');z.writeheader();z.writerows(rows)
rows=tab(B/'INVENTORY.tsv')
old=tab(B/'records/PROGRESS_REVIEW_02_ROW_STATES.tsv')
prior={r['source_id']:r for r in old if r['source']=='index'}
source={r['eid']:r for r in tab(Path('/tmp/SERIES_BOOK_VI/source_b/index/ENTRIES_TOME.tsv'))}
snapshot=[]
for row in rows:
    m=re.search(r'\\begin\{[^}]+\}\{[^}]+\}\{([^}]+)\}',source.get(row['source_id'],{}).get('text',''))
    snapshot.append(dict(row_id=row['row_id'],source=row['source'],source_id=row['source_id'],source_title=row['source_title'],
        inherited_status_token=m[1] if m else '',current_adjudication=row['status'] or 'unadjudicated',processing_state=row['processing_state'],
        printed_label=row['printed_label'],reason_or_current_gate=row['reason'],review_at_utc=NOW.isoformat()))
write(B/'records/PROGRESS_REVIEW_03_ROW_STATES.tsv',snapshot)
indexed=[r for r in rows if r['source']=='index'];resolved=[r for r in indexed if r['status']]
open_rows=[r for r in resolved if r['status'].startswith('open')]
changed=[dict(eid=r['source_id'],previous=prior[r['source_id']]['current_adjudication'],current=r['status'],
    reason=r['reason'],printed_components=r['printed_components']) for r in resolved
    if r['status']!=prior[r['source_id']]['current_adjudication']]
assert len(rows)==4822 and len(indexed)==4623 and len(resolved)==88 and len(open_rows)==1
assert {r['eid'] for r in changed}=={'E:DER_EDITORS_ANSWERS:I.'+str(i) for i in range(1,6)}
gates=[
 dict(question='Full Tome B consolidation',gate='4535 original indexed entries and 75 draft ideas remain without current exact adjudication. The unchanged completion checker has not returned complete.'),
 dict(question='Proper-class interval inclusion',gate=r'The unrestricted five-hypothesis assertion \(l(r(H))\subseteq C\cap W\) remains the exact original open row. The set, accessible and Kan-detector cases do not settle it.'),
 dict(question='Unrestricted strict-bifibration existence',gate=r'The ordinary free candidate is now identified as the homotopy fibre of \(BC\to B_2\Pi_2(C)\), compatibly under the base. Over the rectangular band, weak equivalence of that map, equivalently acyclicity of the free total, remains open. The categorical-equivalence transport subclass is excluded, and the actual free candidate lies outside that subclass. A possible new degree-two calculation is WIP only.'),
 dict(question='Strict primary intermediate reversible localizer',gate='Exact finite-loop nullification tests and a continuum cell bound are proved. No value is shown nonzero, so strict descent or collapse remains undecided. Equivalent tests alone are not counted as a strictly smaller existence gate.'),
 dict(question='Non-fixed stable closure with zero finite part',gate=r'The accessible nonzero stable class with zero finite part is proved. Nonfixedness under \(RT\) remains open. Infinite-loop null witnesses at the stated threshold are excluded. The full universal arithmetic reduction and its single-generator continuation are still work in progress at this review, not counted as new admitted reductions.'),
 dict(question='Bounded and countable enlargement',gate='The bounded theorem and exact A7 scope are admitted; countable enlargement of the stipulated primary intersection is proved. No accessibility of the unrestricted sphere-null class is inferred.'),
 dict(question='Older REVLOC sphere-null convention',gate=r'The older macro definition remains unrecovered; the current explicitly defined \(\mathcal N_2\) is not substituted silently.')]
review=dict(review_number=3,at_utc=NOW.isoformat(),scheduled_at_utc='2026-12-10T05:46:00+00:00',
    active_tome='TOME_VI_B',row_state_snapshot='records/PROGRESS_REVIEW_03_ROW_STATES.tsv',all_current_rows_recorded=len(rows),
    original_index_rows=len(indexed),original_draft_ideas=75,current_exact_index_decisions=87,current_exact_index_open=1,
    original_status_changes_since_review02=changed,printed_statements=124,current_written_chapter_counts=[18,20,27,18,41],
    production_boundary='The checkpoint06 scope of 116 statements is admitted. Eight additions are mathematically and source reviewed and compiled in both editions, with no overflow above two points and no missing characters or undefined references; their complete visual production admission is still pending.',
    movement=True,basis='Five exact original statuses changed: I.1 proved, I.2 corrected after a counterexample, I.3 corrected after a counterexample, and I.4–I.5 known and cited at their exact scope. No source reading, provenance, equivalent gate reformulation, build, save, or side result is counted.',
    consecutive_reviews_without_movement=0,stop_current_tome=False,next_formal_review_utc='2026-12-10T06:46:00+00:00',
    main_question_gates=gates,tome_a='Retrieved and hashed only; not opened or unpacked.',
    checkpoint_schedule='No ZIP created at this review. Checkpoint07 is due at 06:05:57.404235 UTC, forty-five minutes after checkpoint06 was saved.')
P.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
text='\n## Formal progress review 03 — '+NOW.isoformat()+'\n\n'
text+='All 4,822 current rows are included in the dated snapshot. The 4,623 original index rows have 87 exact decisions, one current-run open inclusion, and 4,535 unadjudicated entries. The 75 draft ideas remain separate. Five original statuses changed since review 02, all by individually reviewed mathematical decisions on I.1–I.5. The no-movement streak remains zero. Continue Tome B; next formal review at 06:46 UTC. No checkpoint ZIP is made by this review.\n\n'
text+='The 124 numbered statements have chapter counts 18, 20, 27, 18, and 41. The previous 116-statement scope is admitted; the eight additions have passed compilation and log inspection but await their actual final visual admission. No whole-tome completion or human expert review is claimed.\n\n'
text+='\n'.join('- '+g['question']+': '+g['gate'] for g in gates)+'\n'
for path in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
    with path.open('a') as f:f.write(text)
print(json.dumps({k:review[k] for k in ['review_number','at_utc','current_exact_index_decisions','current_exact_index_open','movement','consecutive_reviews_without_movement','next_formal_review_utc']},indent=2))
