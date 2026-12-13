"""Seventh scheduled review; count the actual canonical algebraic integration.

Run only when due. Later unintegrated full-IV drafts never count as movement.
"""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import csv
import collections
import hashlib
import json

A = Path(__file__).resolve().parents[1]
S = A.parent
R = A / 'records/C5_progress_reviews/review_07'
IDENTITY = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
csv.field_size_limit(10**9)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def table(path):
    with path.open(newline='') as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        return reader.fieldnames, list(reader)


def output(path, fields, rows):
    with path.open('x', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows({key: row[key] for key in fields} for row in rows)


statepath = S / 'C5_SESSION_STATE.json'
old = statepath.read_bytes()
state = json.loads(old)
now = datetime.now(timezone.utc)
due = datetime.fromisoformat(state['next_progress_review_due'])
assert now >= due and state['active_tome'] == 'TOME_III_A'
assert state['last_progress_review'] == 6
assert state['consecutive_no_movement_reviews'] == 1
assert due.isoformat() == '2026-12-12T20:23:18.167396+00:00'
assert not R.exists()

integration_path = A / 'records/C5_root/h17_algebraic_integration_20261212/INTEGRATION.json'
assert sha(integration_path) == '4ed1c05bda9a3bd488a3224fa74c8edb068c8ffa767af100a947eb95c75f6b0e'
integration = json.loads(integration_path.read_text())
start = due - timedelta(hours=1)
assert start <= datetime.fromisoformat(integration['applied_at_utc']) <= now
assert all(integration['after_hashes_verified'].values())

ih, inventory = table(A / 'INVENTORY.tsv')
eh, events = table(A / 'CHECK_EVENTS.tsv')
assert len({row['row_id'] for row in inventory}) == len(inventory)
assert len({row['check_id'] for row in events}) == len(events)
by_id = {row['row_id']: row for row in inventory}
expected = {
    'A-e030cec9f35a6858d91c': ('prop:h17-frame-normalization', 'known, cited'),
    'A-0e85c40d5f7f0a3bd0e2': ('thm:h17-IV-outer-equivalence', 'proved'),
    'A-4a02f3ad0ddaa45f659d': ('cor:h17-schreier-frame-under-IV', 'proved'),
}
for row_id, (label, status) in expected.items():
    assert by_id[row_id]['printed_label'] == label
    assert by_id[row_id]['status'] == status
assert {f'C5-A-H17-ALGEBRA-ROOT-ACCEPT-0{i}' for i in range(1, 4)} <= {row['check_id'] for row in events}

previous_dir = A / 'records/C5_progress_reviews/review_06'
previous = json.loads((previous_dir / 'REVIEW.json').read_text())
_, previous_rows = table(previous_dir / 'PER_ROW_CURRENT_STATUS.tsv')
previous_ids = {row['row_id'] for row in previous_rows}
assert not (set(expected) & previous_ids)
parsed = [(row, datetime.fromisoformat(row['date'])) for row in events]
untimed = [row for row, stamp in parsed if stamp.tzinfo is None]
period = [row for row, stamp in parsed if stamp.tzinfo is not None and start <= stamp <= now]
before = {name: sha(A / name) for name in ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'TOME_BODY.tex']}

gates = previous['current_main_gates'].copy()
native = by_id['A-9a06c2c51b1a43ec5655']
if native['status'] == 'proved':
    assert native['printed_label'] == 'thm:iv-full'
    assert any(row['statement_id'] == 'thm:iv-full' and row['type'] == 'independent re-proof' for row in events)
    gates['H17'] = 'The exact native full relation IV is now canonically proved with its printed main theorem and recorded one continuing independent procedure. The original source aggregates and other native assertions retain their separate statuses.'
else:
    assert native['status'] == ''
    gates['H17'] = 'The algebraic equivalence, frame comparison and coefficient implication are canonically integrated. The complete full-IV candidate has been mathematically and textually reviewed outside the canonical source, but its final source/metadata integration has not occurred at this snapshot; the native full-IV row remains undecided. Its unintegrated preparation does not count as movement.'
gates['arithmetic_section'] = 'The earlier arithmetic, cubic, dihedral and joint results remain integrated. Any later source-integrated consequence is represented by the actual current rows and events; isolated follow-on proposals, PDF builds and pagination are excluded.'

assert statepath.read_bytes() == old
R.mkdir(parents=True)
(R / 'SESSION_STATE_BEFORE.json').write_bytes(old)
columns = ['row_id', 'source', 'source_id', 'status', 'processing_state', 'printed_label', 'place', 'reason']
output(R / 'PER_ROW_CURRENT_STATUS.tsv', columns, inventory)
output(R / 'UNASSESSED_CURRENT_ROWS.tsv', columns, [row for row in inventory if not row['status']])
output(R / 'DECIDED_CURRENT_ROWS.tsv', ih, [row for row in inventory if row['status']])
output(R / 'DATED_EVENTS_IN_PERIOD.tsv', eh, period)
output(R / 'EVENTS_WITHOUT_EXPLICIT_TIMEZONE.tsv', eh, untimed)

movement = {
    'kind': 'Entries decided and a complete bounded section integrated',
    'actual_integration_utc': integration['applied_at_utc'],
    'receipt': str(integration_path.relative_to(A)),
    'receipt_sha256': sha(integration_path),
    'rows': [{'row_id': key, 'printed_label': label, 'status': status} for key, (label, status) in expected.items()],
    'scope': 'Known frame normalization, both directions of the algebraic outer-compatibility equivalence with its distinct frame arguments, and the coefficient implication. The integration itself did not admit the full relation IV.',
}
record = dict(
    review=7, identity=IDENTITY, scheduled_utc=due.isoformat(), actual_utc=now.isoformat(),
    delay_seconds=(now-due).total_seconds(), scheduled_interval_start_utc=start.isoformat(),
    census=dict(rows=len(inventory), status_counts=dict(collections.Counter(row['status'] for row in inventory)), check_events=len(events)),
    qualifying_movement=True, accepted_movements=[movement],
    consecutive_no_movement_reviews_before=1, consecutive_no_movement_reviews=0,
    exclusions=['Unintegrated full-IV, weighted-correction and arithmetic follow-on proposals', 'Source searches, metadata preparation, PDF compilation, page views and pagination', 'Checkpoint16 transport, receipts and this review'],
    dated_events_in_period=len(period), events_without_explicit_timezone=len(untimed),
    untimed_events_policy='Preserved as received; no invented midnight or timezone.',
    current_main_gates=gates, native_full_IV_status_at_snapshot=native['status'],
    decision='continue Tome III.A', next_review_due_utc=(due+timedelta(hours=1)).isoformat(),
    input_hashes=before, original_completion_checker_weakened=False,
    new_procedure_credit=0, chapter_admission=False, tome_complete=False, progress_stop=False,
)
(R / 'REVIEW.json').write_text(json.dumps(record, indent=2) + '\n')
state.update(last_progress_review=7, tome_a_progress_review_number=7,
             last_progress_review_at=now.isoformat(), consecutive_no_movement_reviews=0,
             next_progress_review_due=record['next_review_due_utc'])
assert all(state[key] == json.loads(old)[key] for key in state if key.startswith('tome_b_'))
assert statepath.read_bytes() == old
assert before == {name: sha(A / name) for name in before}
statepath.write_text(json.dumps(state, indent=2) + '\n')
message = '\n## ' + now.isoformat() + ' — Seventh scheduled Tome A progress review\n\n'
message += 'Qualifying movement occurred: the bounded relation-IV algebraic section was canonically integrated at ' + integration['applied_at_utc'] + ', with three individually decided rows and their actual checks. Unintegrated complete-proof proposals, searches, builds, views, pagination and save transport are excluded. Every current inventory row is frozen in records/C5_progress_reviews/review_07. Consecutive no-movement reviews: 0. Decision: continue Tome III.A; next review due ' + record['next_review_due_utc'] + '.\n'
for path, value in [(A / 'PROGRESS_LEDGER.md', message),
                    (S / 'PROGRESS_LEDGER.md', message.replace('records/C5_progress_reviews/review_07', 'TOME_III_A/records/C5_progress_reviews/review_07'))]:
    with path.open('a') as stream:
        stream.write(value)
receipt = dict(actual_utc=now.isoformat(), review_sha256=sha(R / 'REVIEW.json'),
               state_after_sha256=sha(statepath), movement=True, streak=0,
               next_review_due=record['next_review_due_utc'], progress_stop=False)
(R / 'COMMITTED.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
