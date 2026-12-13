#!/usr/bin/env python3
"""Prepare no review on import; perform actual review05 only after its UTC gate.

Run at the due time with a current root assessment. Source-aware checks and
provenance counts are never themselves strict mathematical movement.
"""
from pathlib import Path
from datetime import datetime, timedelta, timezone
import argparse
import collections
import csv
import hashlib
import io
import json
import os

R = Path(__file__).resolve().parents[1]
D = R / 'records'
START = datetime(2026, 12, 10, 0, 49, 12, tzinfo=timezone.utc)
NOT_BEFORE = datetime(2026, 12, 10, 7, 49, 12, tzinfo=timezone.utc)
PREFIX = 'PROGRESS_REVIEW_05'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root'
PRIOR = {
    'records/PROGRESS_REVIEW_04.json': '71c225eebd94a745d1e585960dc1d084b1a420b01a47d661600d2c57da2a1110',
    'records/PROGRESS_REVIEW_04_ROWS.tsv': 'ec2afc620582a574358a8c3d5716c5dc106071a3f03300c894753455b8ccf36c',
    'records/PROGRESS_REVIEW_04_QUESTION_GROUPS.tsv': '8b3a9aa2b8b4099c39fed97d53b601d69e9dcc797eeba88211fc895f3f808603',
}
NEW_INHERITED_APPROVALS = {
    'records/APPROVED_DELIGNE_FIELDS_ISOLATED.json': '25203a1964adf92bc4b339644ae2200644b886410512d55e9c161719b5807c72',
    'records/APPROVED_DELIGNE_FORMAL_PROJECTIVITY_ISOLATED.json': 'db7ee6cae5acc02252e05acb65cf9f31abfbf228650f2fcbf6f4850de55c0806',
    'records/APPROVED_FORMAL_SMOOTH_DESCENT_ISOLATED.json': '97a098f763ed632c16119e85898beeaa681a2945360ef827bce483e0fb064643',
}
EVENT_RECEIPT = 'records/CURRENT_RUN_CHECK_EVENTS_FORMAL_SUPPLEMENT.receipt.json'
EVENT_RECEIPT_SHA = 'ad7d7c57542ab273a651d102961e0f22ec9148e650f28c0e5a7a3bcc853502a6'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def utc(value):
    answer = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if answer.tzinfo is None:
        raise ValueError('An explicit timezone is required')
    return answer.astimezone(timezone.utc)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


class Inputs:
    def __init__(self):
        self.cache = {}

    def path(self, name):
        path = (R / name).resolve()
        require(path.is_relative_to(R), 'Review evidence must stay inside Tome A: ' + str(name))
        return path

    def raw(self, name, expected=None):
        path = self.path(name)
        if path not in self.cache:
            self.cache[path] = path.read_bytes()
        data = self.cache[path]
        if expected:
            require(digest(data) == expected, 'Evidence hash mismatch: ' + str(name))
        return data

    def obj(self, name, expected=None):
        return json.loads(self.raw(name, expected))

    def table(self, name):
        return list(csv.DictReader(io.StringIO(self.raw(name).decode()), delimiter='\t'))

    def unchanged(self):
        for path, data in self.cache.items():
            require(path.read_bytes() == data, 'Input changed during review; retry before writing: ' + str(path))


def tsv_bytes(rows):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode()


def freeze_new(path, data):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    with os.fdopen(fd, 'wb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


def read_assessment(args, inputs, old, current, inherited_ids):
    if args.confirm_no_new_chapter_or_strict_gate:
        return [], {
            'assessed_by': WHO,
            'assessment_at_utc': datetime.now(timezone.utc).isoformat(),
            'basis': 'Root execution-time attestation: no whole chapter newly written/admitted and no strictly smaller main mathematical gate. Row transitions independently checked against review04.',
            'tome_b_opened': False,
        }
    assessment = inputs.obj(args.movement_assessment)
    require(assessment['review_number'] == 5, 'Wrong assessment review number')
    require(assessment['baseline_review_sha256'] == PRIOR['records/PROGRESS_REVIEW_04.json'], 'Wrong assessment baseline')
    require(utc(assessment['assessed_at_utc']) >= NOT_BEFORE, 'A pre-due assessment cannot decide review05')
    require(utc(assessment['assessed_at_utc']) <= datetime.now(timezone.utc), 'Future assessment clock')
    require(assessment['root_review_completed'] is True and assessment['tome_b_opened'] is False, 'Completed root assessment with Tome B unopened required')
    require(assessment['no_other_strict_movement'] is True, 'The current movement assessment must be exhaustive')
    movements = assessment['movement']
    for item in movements:
        require(item['kind'] in {'inventory_row_status_change', 'whole_chapter_written_or_admitted', 'main_gate_strictly_reduced'}, 'Ineligible movement kind')
        require(item.get('reason') and item.get('evidence'), 'A movement needs its precise reason and evidence')
        for evidence in item['evidence']:
            inputs.raw(evidence['path'], evidence['sha256'])
        if item['kind'] == 'inventory_row_status_change':
            rid = item['row_id']
            require(rid in old and rid in current and rid not in inherited_ids, 'Invalid or inherited-check movement row')
            require(item['previous_status'] == old[rid]['current_math_status'], 'Movement old status mismatch')
            require(item['current_status'] == current[rid], 'Movement new status mismatch')
            require(item['prior_mathematical_state'] in {'undecided', 'open'}, 'An administrative blank is not a mathematical obstruction')
            require(item['outcome'] in {'decided at stated scope', 'open with exact obstruction'}, 'Ineligible mathematical outcome')
            require(item.get('checked_scope'), 'Exact mathematical scope required')
        elif item['kind'] == 'whole_chapter_written_or_admitted':
            require(item.get('whole_chapter') is True and item.get('chapter_id'), 'A complete chapter is required')
        else:
            require(item.get('previous_gate') and item.get('current_gate') and item['previous_gate'] != item['current_gate'], 'A strictly smaller proved gate is required')
            require(item.get('strictly_smaller_proved') is True, 'A restatement is not a proved reduction')
    return movements, assessment


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument('--confirm-no-new-chapter-or-strict-gate', action='store_true')
    choice.add_argument('--movement-assessment', metavar='ROOT_ASSESSMENT_JSON')
    args = parser.parse_args()
    begun = datetime.now(timezone.utc)
    # This guard precedes all review inputs, snapshots, decisions and mutations.
    require(begun >= NOT_BEFORE, 'Review05 is not due before 2026-12-10T07:49:12+00:00; no review or file written')
    require(R.name == 'TOME_I_A', 'This review is restricted to Tome A')
    outputs = [D / (PREFIX + suffix) for suffix in ('.json', '_ROWS.tsv', '_QUESTION_GROUPS.tsv')]
    require(not any(p.exists() for p in outputs), 'A dated review or partial output already exists; never overwrite it')
    inputs = Inputs()
    for path, expected in PRIOR.items():
        inputs.raw(path, expected)
    prior = inputs.obj('records/PROGRESS_REVIEW_04.json')
    require(prior['review_number'] == 4 and prior['strict_movement'] is False and prior['consecutive_reviews_without_movement'] == 1, 'Unexpected review04 baseline')
    require(utc(prior['next_review_due_utc']) == NOT_BEFORE, 'Review schedule mismatch')
    old_rows = inputs.table('records/PROGRESS_REVIEW_04_ROWS.tsv')
    old = {row['row_id']: row for row in old_rows}
    inventory = inputs.table('INVENTORY.tsv')
    source_bindings = collections.defaultdict(list)
    for line_number, line in enumerate(inputs.raw('records/SOURCE_RECORDS.jsonl').decode().splitlines(), 1):
        source = json.loads(line)
        assertion = source.get('imported_assertions', {})
        binding = {'source_record_line': line_number, 'source_kind': source['source_kind'],
                   'source_id': source['source_id'], 'locators': source['locators'],
                   'raw_text_sha256': source['raw_text_sha256']}
        require(len(binding['raw_text_sha256']) == 64 and binding['locators'], 'Each source occurrence needs an exact locator and hash')
        for key in ('whole_file_sha256', 'source_paths', 'statement_at', 'proof_at'):
            if assertion.get(key):
                binding[key] = assertion[key]
        source_bindings[source['row_id']].append(binding)
    adjudications = inputs.table('records/ADJUDICATIONS.tsv')
    ad = {row['row_id']: row for row in adjudications}
    human_rows = inputs.table('records/HUMAN_ENTRY_CENSUS.tsv')
    human = {row['row_id']: row for row in human_rows}
    census = inputs.obj('records/HUMAN_ENTRY_CENSUS.json')
    require(len(inventory) == len(old_rows) == len(old) == len(human_rows) == len(human) == 10440, 'Full inventory/census coverage required')
    require({i['row_id'] for i in inventory} == set(old) == set(human), 'Exact inventory row identity mismatch')
    require(set(source_bindings) == set(old), 'Every inventory row must retain all registered source locators and hashes')
    require(len(ad) == len(adjudications) and set(ad).issubset(old), 'Duplicate or unknown adjudication')
    tiers = {key: sum(h['whole_entry_tier'] == key for h in human_rows) for key in 'abcd'}
    pending = sum(not h['whole_entry_tier'] for h in human_rows)
    require(sum(tiers.values()) + pending == 10440, 'Unrecognized census tier')
    require(census['tiers'] == tiers and census['pending'] == pending and census['inventory_rows'] == 10440, 'Census JSON and TSV disagree; wait for a consistent actual snapshot')
    current = {}
    for item in inventory:
        rid = item['row_id']
        excluded = 'MELLIN' in rid.upper() or '17_mellin_quotients' in (item.get('source', '') + ' ' + item.get('source_id', '')).lower()
        current[rid] = item['status'] or ('excluded from admission' if excluded else 'not yet individually adjudicated')
        if rid in ad:
            require(item['status'] == ad[rid]['mathematical_status'], 'Inventory/adjudication status mismatch: ' + rid)
        else:
            require(not item['status'], 'A status without its individual adjudication requires reconciliation: ' + rid)
    inherited = {}
    strict = list(prior['accepted_strict_receipts'])
    for path, expected in NEW_INHERITED_APPROVALS.items():
        approval = inputs.obj(path, expected)
        require(approval['root_review_completed'] is True and approval['strict_progress_review_movement'] is False, 'Inherited-check approval no longer matches the task')
        root = inputs.obj(approval['root_receipt'], approval['root_receipt_sha256'])
        require(set(root['exact_rows']) == {a['row_id'] for a in approval['approved_rows']}, 'Exact accepted occurrence mismatch')
        strict.append({'path': approval['root_receipt'], 'sha256': approval['root_receipt_sha256'], 'exact_rows': root['exact_rows']})
        for a in approval['approved_rows']:
            require(a['row_id'] not in inherited, 'Duplicate inherited occurrence')
            inherited[a['row_id']] = (a, path)
    require(len(inherited) == 10, 'The three inherited checks must account for exactly ten occurrences')
    movements, assessment = read_assessment(args, inputs, old, current, set(inherited))
    moved_rows = {m['row_id'] for m in movements if m['kind'] == 'inventory_row_status_change'}
    changes = {rid for rid in old if old[rid]['current_math_status'] != current[rid]}
    require(changes == set(inherited) | moved_rows, 'Unexpected status transition: individual root movement assessment required before review publication')
    new_checks = []
    for rid, (approval_row, approval_path) in inherited.items():
        require(old[rid]['current_math_status'] == 'not yet individually adjudicated' and current[rid] == 'proved', 'Inherited-check baseline or current status changed')
        a = ad[rid]
        for kind in ('proof', 'comparison'):
            require(a[kind + '_sha256'] == approval_row[kind + '_sha256'], 'Inherited check no longer matches its approved record')
        new_checks.append({'row_id': rid, 'checked_scope': a['checked_scope'], 'approval_record': approval_path,
                           'reason_not_strict_movement': 'New complete check of an inherited theorem with supplied proof; no inherited undecided or open assertion is resolved by registration.',
                           'proof_record': a['proof_record'], 'proof_sha256': a['proof_sha256'],
                           'comparison_record': a['comparison_record'], 'comparison_sha256': a['comparison_sha256']})
    for a in adjudications:
        rid = a['row_id']
        if rid not in inherited and rid not in moved_rows:
            require(old[rid]['checked_scope'] == a['checked_scope'], 'Changed mathematical scope requires an individual assessment: ' + rid)
        for kind in ('proof', 'comparison'):
            inputs.raw(a[kind + '_record'], a[kind + '_sha256'])
    for item in strict:
        root = inputs.obj(item['path'], item['sha256'])
        require(root['exact_rows'] == item['exact_rows'], 'Strict receipt occurrence binding changed')
    require(len(strict) == 13 and sum(len(x['exact_rows']) for x in strict) == 34, 'Expected accepted reconstruction census must be reconciled before publication')
    event_receipt = inputs.obj(EVENT_RECEIPT, EVENT_RECEIPT_SHA)
    require(event_receipt['counts']['combined_accepted_strict_full_main_groups'] == 13 and event_receipt['counts']['combined_strict_full_main_occurrences'] == 34, 'Event-ledger strict census mismatch')
    require({rid for x in strict for rid in x['exact_rows']} == {rid for rr in event_receipt['strict_main_groups_recomputed'].values() for rid in rr}, 'Accepted exact occurrence sets disagree')
    third = inputs.obj('records/independent/SA12_THIRD_STATEMENT_ONLY_ROOT_REVIEW_RECEIPT.json', '03779e9eb6a7ee1033ce6b3d7353d1d02af041dc8b6c4df073d29d8521e82d16')
    require(third['strict_progress_review_movement'] is False and third['full_main_independent_reconstruction_accepted'] is False, 'Third-attempt receipt changed')
    printed = sum(i['printed_label'] != 'not printed' for i in inventory)
    require(printed == census['printed_rows'], 'Printed census mismatch')
    if args.confirm_no_new_chapter_or_strict_gate:
        require(printed == prior['printed_statements'] == 0 and all(i['statement'] == i['place'] == '' for i in inventory), 'New printed material needs an explicit root assessment')
    groups = inputs.table('records/PROGRESS_REVIEW_04_QUESTION_GROUPS.tsv')
    require(len(groups) == 856 and len({g['inherited_question_id'] for g in groups}) == 856, 'All inherited question groups required')
    snap = []
    for item in inventory:
        rid = item['row_id']; a = ad.get(rid); h = human[rid]
        excluded = current[rid] == 'excluded from admission'
        gate = ('Permanently excluded by the controlling prompt. Preserve only the traceable row; do not open, use, print or transfer its results.' if excluded else a['remaining_admission_work'] if a else 'Exact human placement and mathematical admission remain pending; no mathematical openness verdict inferred from unperformed work.')
        bindings = source_bindings[rid]
        snap.append({'row_id': rid, 'current_math_status': a['mathematical_status'] if a else 'review unfinished; no verdict',
                     'admission_state': 'permanently excluded by controlling prompt' if excluded else 'individual mathematical verdict recorded; printed admission pending' if a else 'individual review unfinished',
                     'checked_scope': a['checked_scope'] if a else '',
                     'human_tier': h['whole_entry_tier'] or ('excluded' if excluded else 'pending'), 'remaining_gate': gate,
                     'inherited_status_metadata': old[rid]['inherited_status_metadata'], 'printed_label': item['printed_label'],
                     'source_locators': json.dumps(sorted({locator for binding in bindings for locator in binding['locators']}), ensure_ascii=False),
                     'source_text_sha256s': '; '.join(sorted({binding['raw_text_sha256'] for binding in bindings})),
                     'source_bindings_json': json.dumps(bindings, ensure_ascii=False, separators=(',', ':')),
                     'evidence': a['proof_record'] + '; ' + a['comparison_record'] if a else old[rid]['evidence'],
                     'inherited_metadata_origin': 'Inherited assertions preserved from review04; no new mathematical conclusion inferred from metadata.',
                     'source_placement_evidence': h['evidence']})
    group_movements = {m.get('inherited_question_id'): m for m in movements if m.get('inherited_question_id')}
    for group in groups:
        ids = group['associated_rows'].split('; ')
        require(set(ids).issubset(old), 'Unknown row in inherited question group')
        group['rows_with_current_mathematical_checks'] = '; '.join(rid for rid in ids if rid in ad)
        group['current_gate'] = 'No whole-question conclusion inferred from this broad inherited grouping. Exact current scopes and remaining gates are in PROGRESS_REVIEW_05_ROWS.tsv.'
        if 'E:DOSSIER_EGA_SGA:C-SA13-227' in ids:
            group['current_gate'] += ' The valuation assertion and Gauss repair retain the decision already counted at review03; model compatibility and the whole inherited group remain separate.'
        if group['inherited_question_id'] in group_movements:
            group['current_gate'] = group_movements[group['inherited_question_id']]['current_gate']
    ledger_before = inputs.raw('PROGRESS_LEDGER.md')
    inputs.unchanged()
    actual = datetime.now(timezone.utc)
    strict_movement = bool(movements)
    count = 0 if strict_movement else prior['consecutive_reviews_without_movement'] + 1
    stop = count >= 2
    decision = ('Stop active work on Tome A under the timed progress rule. Finish its dossier with every row state and both editions from what is actually written; keep Tome B unopened until that dossier is finished.' if stop else 'Continue Tome A: qualifying strict movement interrupts the no-movement sequence.')
    next_review = None if stop else (START + timedelta(hours=8)).isoformat()
    for row in snap:
        row['snapshot_at_utc'] = actual.isoformat()
    for group in groups:
        group['snapshot_at_utc'] = actual.isoformat()
    rows_data, groups_data = tsv_bytes(snap), tsv_bytes(groups)
    chapter_movements = [m for m in movements if m['kind'] == 'whole_chapter_written_or_admitted']
    require(len({m['chapter_id'] for m in chapter_movements}) == len(chapter_movements), 'Count each whole chapter only once')
    if strict_movement:
        require(assessment.get('current_main_gate'), 'Actual main gate required when strict movement occurred')
    main_gate = assessment.get('current_main_gate', 'Whole-volume human provenance, exact proof admission and complete chapter writing remain incomplete. No complete chapter or printed statement; no strictly smaller whole-tome mathematical gate proved since review04.')
    review = {'review_number': 5, 'review_started_at': begun.isoformat(), 'actual_review_at': actual.isoformat(),
              'not_before_utc': NOT_BEFORE.isoformat(), 'started_at': START.isoformat(), 'elapsed_seconds': (actual - START).total_seconds(),
              'previous_review_at': prior['actual_review_at'], 'previous_review_sha256': PRIOR['records/PROGRESS_REVIEW_04.json'],
              'strict_movement': strict_movement, 'mathematical_questions_moved': len(moved_rows), 'movement': movements,
              'consecutive_reviews_without_movement': count, 'stop_tome_a': stop, 'decision': decision, 'next_review_due_utc': next_review,
              'main_question': prior['main_question'], 'current_main_gate': main_gate,
              'general_proper_fixed_boundary_gate': 'Previously accepted source-aware proof retained. Third statement-only attempt remains incomplete at full scope after its disclosed exposures; no new full-main independent acceptance or strict movement is inferred.',
              'root_runtime_assessment': assessment, 'new_checks_of_inherited_theorems': new_checks,
              'not_counted_as_movement': prior['not_counted_as_movement'],
              'mathematical_rows': len(adjudications), 'mathematical_counts': dict(collections.Counter(a['mathematical_status'] for a in adjudications)),
              'human_tiers': tiers, 'human_placed': sum(tiers.values()), 'human_pending': pending, 'human_census_recorded_at': census['recorded_at'],
              'accepted_strict_main_groups': len(strict), 'accepted_strict_main_occurrences': sum(len(x['exact_rows']) for x in strict),
              'accepted_isolated_question_groups': 1, 'accepted_isolated_question_occurrences': 1, 'accepted_strict_receipts': strict,
              'strict_event_register_receipt': EVENT_RECEIPT, 'strict_event_register_receipt_sha256': EVENT_RECEIPT_SHA,
              'all_row_snapshot': 'records/' + PREFIX + '_ROWS.tsv', 'row_count': len(snap),
              'all_rows_have_source_locators_and_hashes': True,
              'unreviewed_math_status': 'review unfinished; no verdict',
              'inherited_question_group_snapshot': 'records/' + PREFIX + '_QUESTION_GROUPS.tsv', 'group_count': len(groups),
              'previous_row_snapshot_sha256': PRIOR['records/PROGRESS_REVIEW_04_ROWS.tsv'],
              'current_adjudications_sha256': digest(inputs.raw('records/ADJUDICATIONS.tsv')),
              'current_human_census_sha256': digest(inputs.raw('records/HUMAN_ENTRY_CENSUS.tsv')),
              'current_human_census_json_sha256': digest(inputs.raw('records/HUMAN_ENTRY_CENSUS.json')),
              'current_inventory_sha256': digest(inputs.raw('INVENTORY.tsv')),
              'snapshot_sha256': {PREFIX + '_ROWS.tsv': digest(rows_data), PREFIX + '_QUESTION_GROUPS.tsv': digest(groups_data)},
              'printed_statements': printed, 'chapters': prior['chapters'] + len(chapter_movements), 'tome_b_opened': False,
              'tome_b_may_start_only_after_a_dossier_finished': True, 'tome_a_complete_claim': False,
              'inventory_adjudications_census_modified_by_review': False, 'source_proofs_modified': False,
              'code_sha256': digest(Path(__file__).read_bytes()),
              'input_sha256': {str(p.relative_to(R)): digest(data) for p, data in inputs.cache.items()}}
    wording = 'No strict movement since review04.' if not strict_movement else 'Qualifying strict movement is individually documented in the review.'
    ledger_addition = f'''\n## Fifth actual progress review — {actual.isoformat()}\n\nElapsed actual time: {(actual - START).total_seconds()/3600:.4f} hours. **{wording}** The ten newly registered occurrence checks concern inherited theorem formulations and do not count as strict movement. Human placements, isolated re-proofs of supplied theorems, source-aware audits, finite controls, builds and receipts likewise do not count. The valuation decision was already counted at review03.\n\nAll {len(snap)} inventory rows and {len(groups)} inherited question groups have actual current-state snapshots. Mathematical occurrences: {len(adjudications)}. Human placements: {sum(tiers.values())}; pending: {pending}. Accepted strict main reconstruction groups: {len(strict)}, covering {review['accepted_strict_main_occurrences']} occurrences; valuation remains separate at one group and one occurrence. Printed statements: {printed}; whole chapters: {review['chapters']}. Tome B remains unopened.\n\nConsecutive reviews without strict movement: **{count}**. {decision}\n'''.encode()
    require((R / 'PROGRESS_LEDGER.md').read_bytes() == ledger_before, 'Ledger changed before publication')
    freeze_new(D / (PREFIX + '_ROWS.tsv'), rows_data)
    freeze_new(D / (PREFIX + '_QUESTION_GROUPS.tsv'), groups_data)
    with (R / 'PROGRESS_LEDGER.md').open('ab') as handle:
        handle.write(ledger_addition)
        handle.flush()
        os.fsync(handle.fileno())
    review['progress_ledger_after_sha256'] = digest((R / 'PROGRESS_LEDGER.md').read_bytes())
    freeze_new(D / (PREFIX + '.json'), (json.dumps(review, ensure_ascii=False, indent=2) + '\n').encode())
    print(json.dumps({'actual_review_at': actual.isoformat(), 'strict_movement': strict_movement,
                      'consecutive_without_movement': count, 'stop_tome_a': stop, 'decision': decision,
                      'row_count': len(snap), 'question_group_count': len(groups), 'mathematical_rows': len(adjudications),
                      'human_tiers': tiers, 'human_placed': sum(tiers.values()), 'human_pending': pending,
                      'strict_main_groups': len(strict), 'strict_main_occurrences': review['accepted_strict_main_occurrences'],
                      'review_sha256': digest((D / (PREFIX + '.json')).read_bytes())}, indent=2))


if __name__ == '__main__':
    main()
