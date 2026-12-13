#!/usr/bin/env python3
"""Record review 03 only when actually due, with one exact inherited question moved."""
from pathlib import Path
import csv, datetime, hashlib, json, collections
R = Path(__file__).resolve().parents[1]
D = R / 'records'
START = datetime.datetime(2026, 12, 10, 0, 49, 12, tzinfo=datetime.timezone.utc)
NOW = datetime.datetime.now(datetime.timezone.utc)
assert NOW >= START + datetime.timedelta(hours=5), 'Actual review is not yet due'
out = D / 'PROGRESS_REVIEW_03.json'
assert not out.exists(), 'Never overwrite a dated review'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))
def write(p, rs):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rs[0]), delimiter='\t')
        w.writeheader()
        w.writerows(rs)
prior = json.loads((D / 'PROGRESS_REVIEW_02.json').read_text())
old = {x['row_id']: x for x in rows(D / 'PROGRESS_REVIEW_02_ROWS.tsv')}
inv = rows(R / 'INVENTORY.tsv')
adj = rows(D / 'ADJUDICATIONS.tsv')
ad = {x['row_id']: x for x in adj}
human = {x['row_id']: x for x in rows(D / 'HUMAN_ENTRY_CENSUS.tsv')}
eid = 'E:DOSSIER_EGA_SGA:C-SA13-227'
assert 'remains unverified as written' in old[eid]['inherited_status_metadata']
assert old[eid]['current_math_status'] == 'not yet individually adjudicated'
a = ad[eid]
assert a['mathematical_status'] == 'false as stated, with the counterexample and the corrected statement'
assert prior['actual_review_at'] < a['recorded_at'] <= NOW.isoformat()
for field, digest in [('proof_record', 'proof_sha256'), ('comparison_record', 'comparison_sha256')]:
    assert sha(R / a[field]) == a[digest]
approval_path = D / 'APPROVED_VALUATION_INERTIA_01.json'
approval = json.loads(approval_path.read_text())
assert approval['strict_progress_review_movement'] is True
snap = []
for i in inv:
    key = i['row_id']
    aa = ad.get(key)
    h = human[key]
    excluded = 'MELLIN' in key.upper() or '17_mellin_quotients' in (i.get('source', '') + ' ' + i.get('source_id', '')).lower()
    gate = ('Permanently excluded by the controlling prompt. Preserve the traceable input row; do not open, use, print or transfer its results.' if excluded else aa['remaining_admission_work'] if aa else 'Exact human placement and mathematical admission remain pending; no mathematical openness verdict inferred from work not yet done.')
    snap.append({'row_id': key,
                 'current_math_status': i['status'] or ('excluded from admission' if excluded else 'not yet individually adjudicated'),
                 'checked_scope': aa['checked_scope'] if aa else '',
                 'human_tier': h['whole_entry_tier'] or ('excluded' if excluded else 'pending'),
                 'remaining_gate': gate,
                 'inherited_status_metadata': old[key]['inherited_status_metadata'],
                 'printed_label': i['printed_label'],
                 'evidence': aa['proof_record'] + '; ' + aa['comparison_record'] if aa else 'records/SOURCE_RECORDS.jsonl; records/INPUT_CHECKS.tsv',
                 'inherited_metadata_origin': 'Unchanged inherited assertions from review02; no new mathematical conclusion inferred from metadata.',
                 'source_placement_evidence': h['evidence']})
write(D / 'PROGRESS_REVIEW_03_ROWS.tsv', snap)
groups = rows(D / 'PROGRESS_REVIEW_02_QUESTION_GROUPS.tsv')
for g in groups:
    ids = g['associated_rows'].split('; ')
    g['rows_with_current_mathematical_checks'] = '; '.join(x for x in ids if x in ad)
    g['current_gate'] = 'No complete-question conclusion inferred from this broad inherited grouping. Exact current scopes and remaining gates are in PROGRESS_REVIEW_03_ROWS.tsv.'
    if eid in ids:
        g['current_gate'] += ' The arbitrary dominating-valuation subclaim C-SA13-227 is false as stated and the controlled Gauss choice is proved; generic-curve/model compatibility and the whole inherited question remain separate.'
write(D / 'PROGRESS_REVIEW_03_QUESTION_GROUPS.tsv', groups)
hc = json.loads((D / 'HUMAN_ENTRY_CENSUS.json').read_text())
strict_names = {
 'HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
 'HENSELIAN_B_CLEAN_ROOT_COMPARISON_RECEIPT.json',
 'MEROMORPHIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
 'UNIFORM_PRESENTATIONS_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
 'POWER_SERIES_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
 'POSITIVE_CHARACTERISTIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
 'NETWORK_MAIN_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
 'NETWORK_SOURCE_ISOLATED_ROOT_COMPARISON_RECEIPT.json'}
strict = sorted(p for p in (D / 'independent').glob('*ROOT_COMPARISON_RECEIPT.json') if p.name in strict_names)
movement = {'row_id': eid, 'before': 'Inherited arbitrary dominating-valuation assertion explicitly unverified as written; no current mathematical adjudication at review02.',
 'after': a['mathematical_status'], 'exact_checked_scope': a['checked_scope'],
 'adjudicated_at': a['recorded_at'], 'event_id': a['event_id'],
 'proof': a['proof_record'], 'proof_sha256': a['proof_sha256'],
 'comparison': a['comparison_record'], 'comparison_sha256': a['comparison_sha256'],
 'approval': str(approval_path.relative_to(R)), 'approval_sha256': sha(approval_path),
 'limitation': 'One valuation assertion is decided. No broad monodromy group, geometric model compatibility or whole chapter is claimed settled.'}
review = {'review_number': 3, 'actual_review_at': NOW.isoformat(), 'started_at': START.isoformat(),
 'elapsed_seconds': (NOW - START).total_seconds(), 'previous_review_at': prior['actual_review_at'],
 'strict_movement': True, 'mathematical_questions_moved': 1, 'movement': [movement],
 'consecutive_reviews_without_movement': 0,
 'decision': 'Continue Tome A. One exact inherited unresolved row changed mathematical status; the consecutive no-movement count resets to zero.',
 'next_review_due_utc': (START + datetime.timedelta(hours=6)).isoformat(),
 'main_question': 'Tome A complete under all controlling conditions.',
 'current_main_gate': 'Whole-volume human provenance, exact proof admission and chapter writing remain incomplete. Zero complete chapters and printed statements. One exact valuation question has now been decided.',
 'general_proper_fixed_boundary_gate': 'The complete source-aware proof accepted before review01 remains separate from the incomplete isolated reconstruction of the unrestricted positive-characteristic nonprojective case. No additional movement claimed for it.',
 'work_since_previous_review': 'One exact unresolved valuation statement refuted and repaired; further source placements, independent reconstructions of inherited proved network and power-series statements, finite controls, source recovery and evidence registration.',
 'not_counted_as_movement': ['human placements', 'fresh proofs of inherited proved statements', 'source recovery or failure to recover missing input', 'finite controls', 'evidence bookkeeping', 'checkpoint packaging'],
 'mathematical_rows': len(adj), 'mathematical_counts': dict(collections.Counter(x['mathematical_status'] for x in adj)),
 'human_tiers': hc['tiers'], 'human_pending': hc['pending'],
 'accepted_strict_main_groups': len(strict), 'accepted_strict_main_occurrences': 19,
 'accepted_isolated_question_groups': 1, 'accepted_isolated_question_occurrences': 1,
 'accepted_strict_receipts': [{'path': str(p.relative_to(R)), 'sha256': sha(p)} for p in strict],
 'all_row_snapshot': 'records/PROGRESS_REVIEW_03_ROWS.tsv', 'row_count': len(snap),
 'inherited_question_group_snapshot': 'records/PROGRESS_REVIEW_03_QUESTION_GROUPS.tsv', 'group_count': len(groups),
 'previous_row_snapshot_sha256': sha(D / 'PROGRESS_REVIEW_02_ROWS.tsv'),
 'current_adjudications_sha256': sha(D / 'ADJUDICATIONS.tsv'), 'current_human_census_sha256': sha(D / 'HUMAN_ENTRY_CENSUS.tsv'),
 'printed_statements': 0, 'chapters': 0, 'tome_b_opened': False}
out.write_text(json.dumps(review, ensure_ascii=False, indent=2) + '\n')
with (R / 'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'''\n## Third actual progress review — {NOW.isoformat()}\n\nElapsed actual time: {(NOW-START).total_seconds()/3600:.4f} hours. **Strict movement since review02: one exact inherited unresolved question.** The arbitrary dominating-valuation assertion in `E:DOSSIER_EGA_SGA:C-SA13-227`, explicitly unverified in its inherited record, is false as stated. A fully checked counterexample has infinite-index inertia image, and the controlled Gauss valuation gives the corrected surjective assertion. Its exact scope excludes generic-curve/model compatibility. This movement is counted once, with adjudication at {a['recorded_at']}; it does not close either broad inherited question group.\n\nAll {len(snap)} reconciliation rows and {len(groups)} inherited question groups have dated state snapshots. Current mathematical occurrences: {len(adj)}. Approved human placements: {sum(hc['tiers'].values())}. These counts, fresh proofs of already proved material, source recovery and packaging are not further movement. No complete chapter or printed statement; Tome B remains unopened.\n\nConsecutive reviews without strict movement: **0**. Continue Tome A. Next actual review: **06:49:12 UTC**.\n''')
with (R / 'REPORT.md').open('a') as f:
    f.write(f'''\n## Third actual hourly review — {NOW.isoformat()}\n\nThe exact unresolved valuation row changed status to false as stated with a proved corrected choice. It is the one strict movement since review02; the consecutive no-movement count resets to zero. Broad monodromy questions remain separate. Full dated states cover {len(snap)} rows and {len(groups)} inherited groups. Continue Tome A; next review at06:49:12UTC. Current mathematical rows: {len(adj)}; human tiers: {json.dumps(hc['tiers'])}; pending: {hc['pending']}. No chapters or printed statements.\n''')
print(json.dumps({'actual_review_at': NOW.isoformat(), 'strict_movement': True, 'questions_moved': 1, 'consecutive_without_movement': 0, 'rows': len(snap), 'groups': len(groups), 'mathematical_rows': len(adj), 'human_tiers': hc['tiers'], 'strict_main_groups': len(strict), 'decision': 'continue Tome A', 'next_review': review['next_review_due_utc']}, indent=2))
