#!/usr/bin/env python3
"""Record the actual four-hour review, only when due; never manufacture movement."""
from pathlib import Path
import csv,datetime,hashlib,json,collections
R=Path(__file__).resolve().parents[1];D=R/'records'
START=datetime.datetime(2026,12,10,0,49,12,tzinfo=datetime.timezone.utc)
NOW=datetime.datetime.now(datetime.timezone.utc)
assert NOW>=START+datetime.timedelta(hours=4), 'The actual hourly review is not yet due'
out=D/'PROGRESS_REVIEW_02.json';assert not out.exists(), 'Never overwrite a dated review'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rs):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rs[0]),delimiter='\t');w.writeheader();w.writerows(rs)
prior=json.loads((D/'PROGRESS_REVIEW_01.json').read_text())
old={r['row_id']:r for r in rows(D/'PROGRESS_REVIEW_01_ROWS.tsv')}
inv=rows(R/'INVENTORY.tsv');adj=rows(D/'ADJUDICATIONS.tsv');ad={r['row_id']:r for r in adj}
human={r['row_id']:r for r in rows(D/'HUMAN_ENTRY_CENSUS.tsv')}
snap=[]
for i in inv:
    eid=i['row_id'];a=ad.get(eid);h=human[eid];o=old[eid]
    excluded='MELLIN' in eid.upper() or '17_mellin_quotients' in (i.get('source','')+' '+i.get('source_id','')).lower()
    gate=('Permanently excluded by the controlling prompt. Preserve the traceable input row; do not open, use, print or transfer its results.' if excluded else a['remaining_admission_work'] if a else 'Exact human placement and mathematical admission remain pending; no mathematical openness verdict inferred from work not yet done.')
    snap.append({'row_id':eid,'current_math_status':i['status'] or ('excluded from admission' if excluded else 'not yet individually adjudicated'),
     'checked_scope':a['checked_scope'] if a else '',
     'human_tier':h['whole_entry_tier'] or ('excluded' if excluded else 'pending'),
     'remaining_gate':gate,'inherited_status_metadata':o['inherited_status_metadata'],
     'printed_label':i['printed_label'],'evidence':a['proof_record']+'; '+a['comparison_record'] if a else 'records/SOURCE_RECORDS.jsonl; records/INPUT_CHECKS.tsv',
     'inherited_metadata_origin':'Unchanged inherited assertions from records/PROGRESS_REVIEW_01_ROWS.tsv; not reread as newly proved mathematics.',
     'source_placement_evidence':h['evidence']})
write(D/'PROGRESS_REVIEW_02_ROWS.tsv',snap)
groups=rows(D/'PROGRESS_REVIEW_01_QUESTION_GROUPS.tsv')
for g in groups:
    ids=g['associated_rows'].split('; ')
    g['rows_with_current_mathematical_checks']='; '.join(eid for eid in ids if eid in ad)
    g['current_gate']='No stronger complete-question conclusion inferred from this inherited grouping. Each current exact row scope, source placement and remaining admission gate is in PROGRESS_REVIEW_02_ROWS.tsv.'
write(D/'PROGRESS_REVIEW_02_QUESTION_GROUPS.tsv',groups)
counts=collections.Counter(a['mathematical_status'] for a in adj);hc=json.loads((D/'HUMAN_ENTRY_CENSUS.json').read_text())
strict_receipts=[p for p in (D/'independent').glob('*ROOT_COMPARISON_RECEIPT.json') if p.name in {
 'HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json','HENSELIAN_B_CLEAN_ROOT_COMPARISON_RECEIPT.json',
 'MEROMORPHIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json','UNIFORM_PRESENTATIONS_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
 'POWER_SERIES_ISOLATED_ROOT_COMPARISON_RECEIPT.json','POSITIVE_CHARACTERISTIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json'}]
review={'review_number':2,'actual_review_at':NOW.isoformat(),'started_at':START.isoformat(),
 'elapsed_seconds':(NOW-START).total_seconds(),'previous_review_at':prior['actual_review_at'],
 'strict_movement':False,'mathematical_questions_moved':0,'movement':[],
 'consecutive_reviews_without_movement':1,'decision':'Continue Tome A. This is the first consecutive review without strict movement, so the two-review stopping condition has not been reached.',
 'next_review_due_utc':(START+datetime.timedelta(hours=5)).isoformat(),
 'main_question':'Tome A complete under all controlling conditions.',
 'current_main_gate':'Whole-volume human provenance, exact proof admission and chapter writing remain incomplete. No complete chapter and no strictly smaller whole-volume mathematical obstruction is established in this review interval.',
 'general_proper_fixed_boundary_gate':'The exact general statement has the accepted source-aware proof recorded before review01. The separate isolated reconstruction reaches projective and specified fibration cases but still does not reconstruct the full general positive-characteristic nonprojective case. This is not an additional movement beyond review01.',
 'work_since_previous_review':'Additional exact source placements, strict independent reconstructions of inherited proved statements, source-aware vertical-fibration checks and correction of a numerical bound, finite controls and evidence registration. These are preserved work, but not counted as settlement of a new inherited open question.',
 'not_counted_as_movement':['new provenance placements','fresh proofs of already asserted proved main statements','numerical counterexample to an inherited proved formulation rather than an inherited open row','computational controls','metadata and evidence bookkeeping','checkpoint packaging'],
 'mathematical_rows':len(adj),'mathematical_counts':dict(counts),
 'human_tiers':hc['tiers'],'human_pending':hc['pending'],
 'accepted_strict_main_groups':len(strict_receipts),
 'accepted_strict_receipts':[{'path':str(p.relative_to(R)),'sha256':sha(p)} for p in sorted(strict_receipts)],
 'all_row_snapshot':'records/PROGRESS_REVIEW_02_ROWS.tsv','row_count':len(snap),
 'inherited_question_group_snapshot':'records/PROGRESS_REVIEW_02_QUESTION_GROUPS.tsv','group_count':len(groups),
 'inherited_row_snapshot_sha256':sha(D/'PROGRESS_REVIEW_01_ROWS.tsv'),
 'current_adjudications_sha256':sha(D/'ADJUDICATIONS.tsv'),'current_human_census_sha256':sha(D/'HUMAN_ENTRY_CENSUS.tsv'),
 'printed_statements':0,'chapters':0,'tome_b_opened':False}
out.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'''\n## Second actual progress review — {NOW.isoformat()}\n\nElapsed actual time: {(NOW-START).total_seconds()/3600:.4f} hours. **Strict movement since the previous review: no.** No further inherited open mathematical question has changed status, no chapter is complete, and no strictly smaller whole-tome mathematical gate is claimed. The interval's independent reconstructions, human placements, source-aware checks and numerical correction are retained as actual work, without counting already proved material again. The general proper fixed-boundary source-aware proof and the remaining independent-main limitation are unchanged.\n\nThere are {len(adj)} exact mathematical occurrences and {sum(hc['tiers'].values())} approved human placements; the full current states of all {len(snap)} reconciliation rows and {len(groups)} inherited question groups are recorded in `records/PROGRESS_REVIEW_02_ROWS.tsv` and its question-group companion. These administrative counts do not constitute movement. Permanently excluded Mellin rows remain excluded. No printed statements or chapters.\n\nConsecutive reviews without strict movement: **1**. The stopping condition has **not** been reached. Continue Tome A; Tome B remains unopened. The next actual review is due at **05:49:12 UTC**.\n''')
with (R/'REPORT.md').open('a') as f:
    f.write(f'''\n## Actual hourly review after checkpoint 05\n\nAt {NOW.isoformat()}, review 02 found no additional strict movement since review 01. This is the first consecutive no-movement review; continue Tome A. Every current row and inherited question grouping has a dated state snapshot. The next review is due at 05:49:12 UTC. Current counts at review time: {len(adj)} mathematical occurrences; human tiers {json.dumps(hc['tiers'])}, with {hc['pending']} pending. Zero chapters and printed statements; Tome B unopened.\n''')
print(json.dumps({'reviewed_at':NOW.isoformat(),'movement':False,'consecutive_without_movement':1,'decision':'continue Tome A','rows':len(snap),'mathematical_rows':len(adj),'human_tiers':hc['tiers'],'next_review':review['next_review_due_utc']},indent=2))
