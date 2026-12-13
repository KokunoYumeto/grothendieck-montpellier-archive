#!/usr/bin/env python3
"""Review02 at its scheduled time. Preparing this program is not movement.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C4; TOME_VI_B.
The immutable Review01 snapshot is the sole mathematical comparison baseline.
This program has no import-time effects; root owns its execution at the due time.
"""
import collections
import csv
import datetime as dt
import hashlib
import json
import re
from pathlib import Path

B = Path(__file__).resolve().parents[1]
ROOT = B.parent
OLD = B / 'records/C4_REVIEW_01'
OUT = B / 'records/C4_REVIEW_02'
PREP = B / 'records/C4_REVIEW_02_PREPARATION'
ATTR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C4; TOME_VI_B'
EXPECTED_DUE = '2026-12-12T23:47:55+00:00'
BASELINE_HASHES = {
    'REVIEW.json': 'f4ef39d70f6c6cbb91548405e5d9ce984a7db52ed71da5687d0aa3a529a4eaa0',
    'ALL_ROW_STATES.tsv': '4ef79c6d286550443f2db3d402091b35b260919e47e24210a42073417a221bda',
    'GATES.tsv': '311ce184be8852c61a85f9d541e273bbbe1ccb4b6d0a2d5d650c15285c8dc6b8',
    'NEW_PROOF_EVENTS.tsv': '3283fae7d681f14fa79c35d92862f915a95b772fe59e80ecce18c1c242831fef',
}
PROOF_KINDS = ('proof check', 'proof and source status check', 'reproof',
               're proof', 'formal certificate', 'computation',
               'used and rechecked', 'refuted')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_tsv(path):
    with path.open(newline='') as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        return reader.fieldnames, list(reader)


def write_tsv(path, fields, rows):
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t')
        writer.writeheader()
        writer.writerows(rows)


def parse_time(value):
    try:
        result = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
        return result if result.tzinfo else None
    except (ValueError, TypeError, AttributeError):
        return None


def state(row):
    status = row.get('status', '').strip().lower()
    return ('pending' if not status else 'open_or_partial'
            if any(word in status for word in ('open', 'partial')) else 'determinate')


def row_keys(row):
    return {value.strip() for field in ('row_id', 'source_id', 'printed_label', 'printed_components')
            for value in re.split('[;,]', row.get(field, '')) if value.strip()}


def event_keys(event):
    return {value.strip() for field in ('statement_id', 'original_statement_id')
            for value in re.split('[;,]', event.get(field, '')) if value.strip()}


def fingerprint(event, fields):
    return hashlib.sha256(json.dumps([event.get(k, '') for k in fields],
                                    ensure_ascii=False).encode()).hexdigest()


def qualifying_proof(event):
    kind = event.get('type', '').lower().replace('-', ' ')
    return bool(event.get('outcome', '').strip()) and 'background' not in kind and any(k in kind for k in PROOF_KINDS)


def reachable_labels():
    seen, texts = {}, []
    def visit(path):
        path = path.resolve()
        if path in seen:
            return
        if not path.is_file():
            raise RuntimeError('Missing reachable source: ' + str(path))
        raw = path.read_text()
        seen[path] = sha(path)
        text = re.sub(r'(?<!\\)%[^\n]*', '', raw)
        texts.append(text)
        for value in re.findall(r'\\(?:input|include)\{([^}]+)\}', text):
            child = B / value
            if not child.suffix:
                child = child.with_suffix('.tex')
            visit(child)
    visit(B / 'TOME.tex')
    return set(re.findall(r'\\label\{([^}]+)\}', '\n'.join(texts))), seen


def main():
    csv.field_size_limit(2**30)
    now = dt.datetime.now(dt.timezone.utc)
    clock_path = ROOT / 'records/C4_ACTIVE_WORK/CLOCK.json'
    continuation_path = ROOT / 'CONTINUATION_STATE.json'
    ledger_path = B / 'PROGRESS_LEDGER.md'
    central = [B/'INVENTORY.tsv', B/'CHECK_EVENTS.tsv', B/'STATEMENT_STATUS.tsv',
               clock_path, continuation_path, ledger_path]
    before_hashes = {str(p): sha(p) for p in central}
    clock = json.loads(clock_path.read_text())
    previous = json.loads((OLD/'REVIEW.json').read_text())
    due = parse_time(clock['next_progress_review_due_utc'])
    assert due == parse_time(EXPECTED_DUE) == parse_time(previous['next_review_due_utc'])
    assert now >= due, 'Review02 must not execute before its scheduled time'
    assert clock['review_count'] == previous['review'] == 1
    assert not OUT.exists(), 'Review02 already exists; preserve it rather than rerun'
    for name, digest in BASELINE_HASHES.items():
        assert sha(OLD/name) == digest, 'Review01 baseline changed: ' + name
    boundary = parse_time(previous['at_utc'])
    start = parse_time(clock['active_work_started_at_utc'])
    streak_before = clock['consecutive_no_movement_reviews']
    assert streak_before == previous['no_movement_streak_after']

    fields, rows = read_tsv(B/'INVENTORY.tsv')
    _, old_rows = read_tsv(OLD/'ALL_ROW_STATES.tsv')
    byid = {r['row_id']: r for r in rows}
    old = {r['row_id']: r for r in old_rows}
    assert len(byid) == len(rows) and len(old) == len(old_rows)
    assert set(old) <= set(byid), 'Previously reviewed inventory rows were deleted'
    event_fields, events = read_tsv(B/'CHECK_EVENTS.tsv')
    _, old_events = read_tsv(OLD/'NEW_PROOF_EVENTS.tsv')
    old_counter = collections.Counter(fingerprint(e, event_fields) for e in old_events)
    all_counter = collections.Counter(fingerprint(e, event_fields) for e in events)
    assert not (old_counter - all_counter), 'A previously snapshotted proof event was removed or rewritten'
    remaining = old_counter.copy()
    session_proofs, added_proofs = [], []
    for event in events:
        when = parse_time(event.get('date'))
        if not when or not start <= when <= now or not qualifying_proof(event):
            continue
        session_proofs.append(event)
        key = fingerprint(event, event_fields)
        if remaining[key]:
            remaining[key] -= 1
        else:
            added_proofs.append(event)
    proofs = [e for e in added_proofs if parse_time(e['date']) > boundary]
    backdated = [e for e in added_proofs if parse_time(e['date']) <= boundary]
    fresh_keys = set().union(*(event_keys(e) for e in proofs)) if proofs else set()
    all_keys = set().union(*(event_keys(e) for e in session_proofs)) if session_proofs else set()
    labels, source_hashes = reachable_labels()

    previous_decisions = {v['row_id'] for a in previous['admissions'] for v in a['verified']}
    admissions, all_decision_ids, new_decision_ids = [], set(), set()
    for path in sorted(B.glob('records/C4_*/ADMISSION.json')):
        data = json.loads(path.read_text())
        if not data.get('original_rows_decided'):
            continue
        verified = []
        for rid in data['original_rows_decided']:
            assert rid not in all_decision_ids, 'Duplicate original admission: ' + rid
            all_decision_ids.add(rid)
            row = byid[rid]
            assert row['source'] == 'index' and state(row) == 'determinate', rid
            assert row_keys(row) & labels and row_keys(row) & all_keys, rid
            is_new = state(old[rid]) != 'determinate'
            if is_new:
                assert row_keys(row) & fresh_keys, 'No fresh central proof event for ' + rid
                new_decision_ids.add(rid)
            else:
                assert rid in previous_decisions, 'Old determinate row is not a new decision: ' + rid
            verified.append({'row_id': rid, 'new_since_review01': is_new,
                             'reachable_labels': sorted(row_keys(row) & labels),
                             'fresh_central_proof_event': bool(row_keys(row) & fresh_keys)})
        admissions.append({'path': str(path.relative_to(B)), 'sha256': sha(path),
                           'at_utc': data.get('at_utc'), 'verified': verified})
    assert previous_decisions <= all_decision_ids
    changed_original_decisions = {r['row_id'] for r in rows if r['source'] == 'index'
                                 and state(old[r['row_id']]) != 'determinate' and state(r) == 'determinate'}
    assert changed_original_decisions == new_decision_ids
    decisions = [r for r in rows if r['row_id'] in new_decision_ids]
    new_rows = [r for r in rows if r['row_id'] not in old]
    new_printed = [r for r in new_rows if r['source'] == 'printed statement']
    for row in new_printed:
        assert state(row) == 'determinate' and row_keys(row) & labels and row_keys(row) & fresh_keys, row['row_id']

    changes, status_changes = [], []
    for row in rows:
        if row['row_id'] not in old:
            continue
        earlier = old[row['row_id']]
        for field in fields:
            if row.get(field, '') != earlier.get(field, ''):
                changes.append({'row_id': row['row_id'], 'field': field,
                                'before': earlier.get(field, ''), 'after': row.get(field, '')})
        if row['status'] != earlier['status']:
            status_changes.append({'row_id': row['row_id'], 'before_status': earlier['status'],
                                   'after_status': row['status'], 'before_state': state(earlier),
                                   'after_state': state(row), 'checked_new_decision': str(row['row_id'] in new_decision_ids)})
    pending = [r for r in rows if state(r) == 'pending']
    open_rows = [r for r in rows if state(r) == 'open_or_partial']
    unresolved = pending + open_rows
    pending_checks = []
    for event in proofs:
        matches = [r['row_id'] for r in unresolved if row_keys(r) & event_keys(event)]
        if matches:
            pending_checks.append(dict(event, matched_undecided_rows=';'.join(matches)))

    gate_fields, old_gates = read_tsv(OLD/'GATES.tsv')
    assert len(old_gates) == previous['main_gates']['rows'] == 29
    gates, closed, gate_comparison = [], [], []
    for gate in old_gates:
        rid = gate['row_id']; current = byid[rid]
        record = dict(gate)
        record['gate_record_changed'] = 'False'
        record['strict_reduction_counted'] = 'False'
        comparison = {'row_id': rid, 'previous_status': gate['status'], 'current_status': current['status'],
                      'previous_strongest_recorded_gate': gate['strongest_recorded_gate'],
                      'current_inventory_reason': current.get('reason', ''),
                      'gate_closed_by_checked_admission': str(rid in new_decision_ids)}
        if state(current) == 'determinate':
            assert rid in new_decision_ids, 'Gate lost without checked admission: ' + rid
            record.update(status=current['status'], gate_record_changed='True', strict_reduction_counted='True')
            closed.append(record)
        else:
            assert state(current) == 'open_or_partial', 'An established gate cannot become a blank pending row'
            record['status'] = current['status']
            record['gate_record_changed'] = str(current['status'] != gate['status'])
            gates.append(record)
        gate_comparison.append(comparison)
    old_gate_ids = {g['row_id'] for g in old_gates}
    new_open = [r for r in open_rows if r['row_id'] not in old_gate_ids]
    for row in new_open:
        gates.append({'row_id': row['row_id'], 'source': row['source'], 'status': row['status'],
                      'place': row['place'], 'printed_label': row['printed_label'],
                      'strongest_recorded_gate': row['reason'], 'components': row.get('printed_components', ''),
                      'gate_record_changed': 'True', 'strict_reduction_counted': 'False'})
    assert {g['row_id'] for g in gates} == {r['row_id'] for r in open_rows}
    # Text edits and proved subcases never automatically count as strict gate reductions.
    # Every old strongest gate is preserved verbatim in ALL_MAIN_GATE_COMPARISON.tsv.
    # A complete checked closure is the only automatically certified reduction here.
    status_fields, statuses = read_tsv(B/'STATEMENT_STATUS.tsv')
    originals = [r for r in rows if r['source'] == 'index']
    movement = {'a': bool(decisions), 'b': bool(new_printed), 'c': bool(pending_checks), 'd': bool(closed)}
    streak_after = 0 if any(movement.values()) else streak_before + 1
    counts = {'all_inventory_rows': len(rows), 'original': len(originals),
              'determinate': sum(state(r) == 'determinate' for r in originals),
              'open_or_partial': sum(state(r) == 'open_or_partial' for r in originals),
              'pending': sum(state(r) == 'pending' for r in originals),
              'all_undecided_rows': len(pending), 'all_open_or_partial_rows': len(open_rows),
              'checked_original_decisions_since_review01': len(decisions),
              'checked_original_decisions_this_session': len(all_decision_ids),
              'previously_reviewed_original_decisions': len(previous_decisions),
              'new_checked_printed_rows': len(new_printed), 'new_inventory_rows': len(new_rows),
              'changed_row_fields': len(changes), 'status_changed_rows': len(status_changes),
              'integrated_admission_receipts': len(admissions),
              'new_admission_receipts': sum(any(v['new_since_review01'] for v in a['verified']) for a in admissions),
              'statement_status_rows': len(statuses), 'new_dated_proof_events': len(proofs),
              'newly_recorded_backdated_proof_events': len(backdated),
              'new_proof_events_for_still_undecided_rows': len(pending_checks),
              'main_gates_carried': len(gates), 'main_gates_closed_by_checked_admission': len(closed)}
    next_due = due + dt.timedelta(hours=1)
    report = {'attribution': ATTR, 'at_utc': now.isoformat(), 'scheduled_at_utc': due.isoformat(),
              'review': 2, 'active_start_utc': start.isoformat(), 'current_tome': 'TOME_VI_B', 'tome_a_opened': False,
              'baseline': {'directory': str(OLD.relative_to(B)), 'reviewed_at_utc': boundary.isoformat(), 'hashes': BASELINE_HASHES},
              'inventory_sha256': before_hashes[str(B/'INVENTORY.tsv')], 'movement': movement, 'counts': counts,
              'admissions': admissions, 'no_movement_streak_before': streak_before, 'no_movement_streak_after': streak_after,
              'next_review_due_utc': next_due.isoformat(),
              'decision': ('Continue mathematical work in Tome VI.B; Tome VI.A remains unopened.' if any(movement.values())
                           else 'No qualifying movement; retain the recorded streak for the parent to apply the existing stopping rule. No tome change.'),
              'excluded_from_movement': ['Preparation, restoration and inventory metadata repairs', 'Production, page review, packaging and transfers',
                                         'Unadmitted candidates and unregistered working-proof files', 'Restated gates and unsupported partial gate reductions',
                                         'Backdated newly recorded proof events without a current checked admission'],
              'qualifications': ['The comparison is exactly Review01, never the older C3 baseline.',
                                 'Admission, current determinate status, reachable labels and fresh central proof events are checked separately.',
                                 'Movement categories overlap and must not be added as distinct theorem counts.',
                                 'All 29 previous strongest gates are retained verbatim; full checked closures are separately recorded.',
                                 'A status/reason edit alone is not certified as a strictly smaller mathematical gate.']}

    # Finish all validation before creating output or changing a central file.
    for path in central:
        assert sha(path) == before_hashes[str(path)], 'Concurrent central mutation: ' + str(path)
    for path, digest in source_hashes.items():
        assert sha(path) == digest, 'Reachable source changed during review: ' + str(path)
    OUT.mkdir()
    write_tsv(OUT/'ALL_ROW_STATES.tsv', fields+['review_state'], [dict(r, review_state=state(r)) for r in rows])
    write_tsv(OUT/'ALL_OPEN_ROWS.tsv', fields+['review_state'], [dict(r, review_state=state(r)) for r in unresolved])
    for name, data in [('OPEN_OR_PARTIAL_ROWS.tsv', open_rows), ('DECISIONS.tsv', decisions), ('NEW_PRINTED_ROWS.tsv', new_printed), ('NEW_INVENTORY_ROWS.tsv', new_rows)]:
        write_tsv(OUT/name, fields, data)
    write_tsv(OUT/'GATES.tsv', gate_fields, gates)
    write_tsv(OUT/'CLOSED_GATES.tsv', gate_fields, closed)
    write_tsv(OUT/'ALL_MAIN_GATE_COMPARISON.tsv', list(gate_comparison[0]), gate_comparison)
    write_tsv(OUT/'ROW_FIELD_CHANGES.tsv', ['row_id', 'field', 'before', 'after'], changes)
    write_tsv(OUT/'STATUS_CHANGES.tsv', ['row_id', 'before_status', 'after_status', 'before_state', 'after_state', 'checked_new_decision'], status_changes)
    for name, data in [('NEW_PROOF_EVENTS.tsv', proofs), ('NEWLY_RECORDED_BACKDATED_PROOF_EVENTS.tsv', backdated), ('ALL_CHECK_EVENTS.tsv', events)]:
        write_tsv(OUT/name, event_fields, data)
    write_tsv(OUT/'PENDING_PROOF_EVENTS.tsv', event_fields+['matched_undecided_rows'], pending_checks)
    write_tsv(OUT/'STATEMENT_STATUS.tsv', status_fields, statuses)
    (OUT/'REVIEW.json').write_text(json.dumps(report, indent=2)+'\n')
    ledger_text = ('\n## C4 Review02 — '+now.isoformat()+'\n\nScheduled '+due.isoformat()+'. '
                   +str(len(decisions))+' original assertions acquired checked integrated decisions since the exact C4 Review01 snapshot; '
                   +str(len(all_decision_ids))+' originals are decided in this session in total. '
                   +str(len(new_printed))+' new formal rows and '+str(len(proofs))+' new dated central proof events are recorded. '
                   +'Movement: '+json.dumps(movement)+'. '+str(len(gates))+' open/partial gates are retained; '
                   +str(len(closed))+' full checked gate closures. Every previous strongest gate is preserved verbatim in the comparison snapshot. '
                   +'Original inventory: '+str(counts['determinate'])+' determinate, '+str(counts['open_or_partial'])+' open/partial, '
                   +str(counts['pending'])+' pending. Consecutive no-movement reviews: '+str(streak_after)+'. '
                   +report['decision']+' Next review '+next_due.isoformat()+'. Preparation, source metadata, PDFs, reviews and saves do not count as movement.\n')
    (OUT/'LEDGER_APPEND.md').write_text(ledger_text)
    continuation = json.loads(continuation_path.read_text())
    continuation.update(new_session_review_count=2, new_session_no_movement_review_streak=streak_after,
                        latest_mathematical_review='TOME_VI_B/records/C4_REVIEW_02/REVIEW.json')
    clock.update(review_count=2, consecutive_no_movement_reviews=streak_after,
                 last_progress_review_at_utc=now.isoformat(), next_progress_review_due_utc=next_due.isoformat())
    ledger_path.write_text(ledger_path.read_text()+ledger_text)
    clock_path.write_text(json.dumps(clock, indent=2)+'\n')
    continuation_path.write_text(json.dumps(continuation, indent=2)+'\n')
    (OUT/'CENTRAL_UPDATE_RECEIPT.json').write_text(json.dumps({'attribution': ATTR, 'at_utc': now.isoformat(),
        'program_sha256': sha(Path(__file__)), 'before_hashes': before_hashes,
        'after_hashes': {str(p): sha(p) for p in central}, 'baseline_preserved': all(sha(OLD/n) == h for n,h in BASELINE_HASHES.items())}, indent=2)+'\n')
    print(json.dumps({'at_utc': now.isoformat(), 'movement': movement, 'counts': counts,
                      'no_movement_streak': streak_after, 'next_review_due_utc': next_due.isoformat()}))


if __name__ == '__main__':
    main()
