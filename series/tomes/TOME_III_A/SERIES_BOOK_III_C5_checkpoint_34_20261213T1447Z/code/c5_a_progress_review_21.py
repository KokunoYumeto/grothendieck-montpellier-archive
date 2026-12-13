"""Twenty-first review: execution-time, root-reviewed evidence; never infer future movement."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import argparse, collections, csv, hashlib, json

A = Path(__file__).resolve().parents[1]
S = A.parent
R = A / 'records/C5_progress_reviews/review_21'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
DUE = datetime.fromisoformat('2026-12-13T10:23:18.167396+00:00')
csv.field_size_limit(10**9)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def table(p):
    with p.open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)


def output(p, fields, rows):
    with p.open('x', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows({k: r[k] for k in fields} for r in rows)


def at(value):
    t = datetime.fromisoformat(value.replace('Z', '+00:00'))
    assert t.tzinfo is not None, 'Actual evidence time must include its timezone'
    return t


def inside_a(value):
    p = (A / value).resolve()
    assert p.is_relative_to(A.resolve()) and p.is_file(), value
    return p


def field(obj, dotted):
    for key in dotted.split('.'):
        obj = obj[key]
    return obj


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root-evidence', type=Path, required=True)
    ap.add_argument('--root-evidence-sha256', required=True)
    args = ap.parse_args()
    statepath = S / 'C5_SESSION_STATE.json'
    old = statepath.read_bytes(); state = json.loads(old)
    now = datetime.now(timezone.utc); start = DUE - timedelta(hours=1)
    assert now >= DUE, 'Review is not yet due'
    assert at(state['next_progress_review_due']) == DUE
    assert state['active_tome'] == 'TOME_III_A' and state['active_chapter'] == 'arithmetic_quotient'
    assert state['last_progress_review'] == 20 and state['consecutive_no_movement_reviews'] == 0
    assert not R.exists()
    assert sha(args.root_evidence) == args.root_evidence_sha256
    evidence_bytes = args.root_evidence.read_bytes(); evidence = json.loads(evidence_bytes)
    assert evidence['review'] == 21 and evidence['root_reviewed'] is True
    assert evidence['execution_status'] == 'READY_FROM_ACTUAL_CANONICAL_STATE'
    assert at(evidence['root_reviewed_at_utc']) <= now
    assert evidence['session_state_sha256'] == sha(statepath)
    ih, inventory = table(A / 'INVENTORY.tsv'); eh, events = table(A / 'CHECK_EVENTS.tsv')
    assert evidence['inventory_sha256'] == sha(A / 'INVENTORY.tsv')
    assert evidence['check_events_sha256'] == sha(A / 'CHECK_EVENTS.tsv')
    assert len({r['row_id'] for r in inventory}) == len(inventory)
    assert len({r['check_id'] for r in events}) == len(events)
    current = {r['row_id']: r for r in inventory}; event_map = {r['check_id']: r for r in events}
    previous_dir = A / 'records/C5_progress_reviews/review_20'
    previous = json.loads((previous_dir / 'REVIEW.json').read_text())
    # The complete actual previous review snapshot is available.
    _, previous_rows = table(previous_dir / 'PER_ROW_CURRENT_STATUS.tsv')
    prior = {r['row_id']: r for r in previous_rows}
    parsed = [(r, datetime.fromisoformat(r['date'])) for r in events]
    untimed = [r for r, t in parsed if t.tzinfo is None]
    period = [r for r, t in parsed if t.tzinfo is not None and start <= t <= now]
    period_ids = {r['check_id'] for r in period}
    already_counted = set()
    for p in (A / 'records/C5_progress_reviews').glob('review_*/REVIEW.json'):
        for movement in json.loads(p.read_text()).get('accepted_movements', []):
            if movement.get('receipt_sha256'):
                already_counted.add(movement['receipt_sha256'])
    movements = evidence['accepted_movements']
    assert isinstance(movements, list)
    for movement in movements:
        assert movement['criterion'] in ['a_entry_decided', 'b_section_integrated',
                                         'c_proof_checked_undecided_entry', 'd_strictly_smaller_proved_gate']
        receipt_path = inside_a(movement['receipt'])
        assert sha(receipt_path) == movement['receipt_sha256']
        assert movement['receipt_sha256'] not in already_counted, 'No repeated movement credit'
        receipt = json.loads(receipt_path.read_text())
        actual = at(field(receipt, movement['receipt_timestamp_field']))
        assert actual == at(movement['actual_at_utc']) and start <= actual <= now
        assert movement['receipt_assertions'], 'Actual completed receipt predicates are required'
        for key, value in movement['receipt_assertions'].items():
            assert field(receipt, key) == value
        assert movement['target_row_ids'] and movement['check_ids']
        assert set(movement['target_row_ids']) <= current.keys()
        assert set(movement['check_ids']) <= event_map.keys()
        attached = [e for rid in movement['target_row_ids']
                    for e in json.loads(current[rid]['checks']).get('this_run', [])]
        assert all(event_map[cid] in attached for cid in movement['check_ids'])
        assert all(any(e['check_id'] in movement['check_ids']
                       for e in json.loads(current[rid]['checks']).get('this_run', []))
                   for rid in movement['target_row_ids'])
        # A new decision or section may use previously completed checks. Its actual
        # current-period receipt is guarded above. Only a newly checked proof
        # requires the check event itself to belong to this period.
        if movement['criterion'] == 'c_proof_checked_undecided_entry':
            assert set(movement['check_ids']) <= period_ids
        assert movement['scope'] and movement['canonical_sources']
        for source in movement['canonical_sources']:
            p = inside_a(source['path']); assert sha(p) == source['sha256']
            assert source['required_markers']
            text = p.read_text()
            assert all(marker in text for marker in source['required_markers'])
        if movement['criterion'] in ['a_entry_decided', 'c_proof_checked_undecided_entry']:
            assert any(rid in prior and not prior[rid]['status'] for rid in movement['target_row_ids'])
        if movement['criterion'] == 'a_entry_decided':
            assert any(rid in prior and not prior[rid]['status'] and current[rid]['status'] for rid in movement['target_row_ids'])
        if movement['criterion'] == 'd_strictly_smaller_proved_gate':
            assert movement['previous_gate'] and movement['new_gate']
            assert movement['previous_gate'] != movement['new_gate']
    protected = ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'PROVENANCE.tsv', 'LITERATURE.tsv',
                 'HUMAN_ACCESS_TIERS.tsv', 'LIBRARY_LINKS.tsv', 'TOME_BODY.tex']
    before = {name: sha(A / name) for name in protected}
    movement = bool(movements); streak = 0 if movement else state['consecutive_no_movement_reviews'] + 1
    assert streak < 2, 'A separate progress-stop closure is required; do not silently continue'
    gates = previous['current_main_gates'].copy()
    gates.update(evidence.get('current_main_gate_updates', {}))
    record = dict(review=21, identity=WHO, scheduled_utc=DUE.isoformat(), actual_utc=now.isoformat(),
        delay_seconds=(now-DUE).total_seconds(), scheduled_interval_start_utc=start.isoformat(),
        census=dict(rows=len(inventory), status_counts=dict(collections.Counter(r['status'] for r in inventory)), check_events=len(events)),
        qualifying_movement=movement, accepted_movements=movements,
        consecutive_no_movement_reviews_before=state['consecutive_no_movement_reviews'],
        consecutive_no_movement_reviews=streak, exclusions=evidence['exclusions'],
        dated_events_in_period=len(period), events_without_explicit_timezone=len(untimed),
        untimed_events_policy='Preserved as received; no invented midnight or timezone.',
        current_main_gates=gates, root_evidence_sha256=sha(args.root_evidence),
        decision='continue Tome III.A', next_review_due_utc=(DUE+timedelta(hours=1)).isoformat(),
        input_hashes=before, original_completion_checker_weakened=False,
        new_procedure_credit=0, chapter_admission=False, tome_complete=False, progress_stop=False)
    assert statepath.read_bytes() == old
    assert before == {name: sha(A / name) for name in protected}
    assert args.root_evidence.read_bytes() == evidence_bytes
    R.mkdir(parents=True); (R / 'SESSION_STATE_BEFORE.json').write_bytes(old)
    (R / 'ROOT_EXECUTION_EVIDENCE.json').write_bytes(evidence_bytes)
    columns = ['row_id', 'source', 'source_id', 'status', 'processing_state', 'printed_label', 'place', 'reason']
    output(R / 'PER_ROW_CURRENT_STATUS.tsv', columns, inventory)
    output(R / 'UNASSESSED_CURRENT_ROWS.tsv', columns, [r for r in inventory if not r['status']])
    output(R / 'DECIDED_CURRENT_ROWS.tsv', ih, [r for r in inventory if r['status']])
    output(R / 'DATED_EVENTS_IN_PERIOD.tsv', eh, period)
    output(R / 'EVENTS_WITHOUT_EXPLICIT_TIMEZONE.tsv', eh, untimed)
    (R / 'REVIEW.json').write_text(json.dumps(record, indent=2) + '\n')
    changes = dict(last_progress_review=21, tome_a_progress_review_number=21,
                   last_progress_review_at=now.isoformat(), consecutive_no_movement_reviews=streak,
                   next_progress_review_due=record['next_review_due_utc'])
    state.update(changes)
    assert all(state[k] == json.loads(old)[k] for k in state if k not in changes)
    assert statepath.read_bytes() == old and before == {name: sha(A / name) for name in protected}
    tmp = statepath.with_suffix('.review21.tmp'); assert not tmp.exists()
    tmp.write_text(json.dumps(state, indent=2) + '\n'); tmp.replace(statepath)
    message = '\n## ' + now.isoformat() + ' — Twenty-first scheduled Tome A progress review\n\n'
    message += 'Qualifying movement: ' + ('yes' if movement else 'none') + '. '
    for item in movements:
        message += item['criterion'] + ': ' + item['scope'] + ' Actual recorded time: ' + item['actual_at_utc'] + '. '
    message += 'Only actual, root-reviewed canonical evidence is counted; no proposed integration is inferred. '
    message += 'Every current inventory row is frozen in records/C5_progress_reviews/review_21. '
    message += 'Streak: ' + str(streak) + '. Continue Tome III.A; next review due ' + record['next_review_due_utc'] + '.\n'
    for path, value in [(A / 'PROGRESS_LEDGER.md', message),
                        (S / 'PROGRESS_LEDGER.md', message.replace('records/C5_progress_reviews/review_21', 'TOME_III_A/records/C5_progress_reviews/review_21'))]:
        with path.open('a') as f: f.write(value)
    receipt = dict(actual_utc=now.isoformat(), review_sha256=sha(R / 'REVIEW.json'),
        state_after_sha256=sha(statepath), movement=movement, streak=streak,
        next_review_due=record['next_review_due_utc'], progress_stop=False)
    (R / 'COMMITTED.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
