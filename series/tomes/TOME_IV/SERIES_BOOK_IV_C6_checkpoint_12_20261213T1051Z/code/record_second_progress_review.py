"""Record the second scheduled mathematical progress review, once only."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv
import hashlib
import json

R = Path(__file__).resolve().parents[1]
O = R / 'records/progress'
NOW = datetime.now(timezone.utc)
assert NOW >= datetime(2026, 12, 11, 2, 19, 3, tzinfo=timezone.utc)
DEST = O / 'REVIEW_02.json'
assert not DEST.exists(), 'The actual review date and evidence are immutable.'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def read(p):
    with p.open(newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))

previous = json.loads((O / 'REVIEW_01.json').read_text())
gate_path = O / 'CURRENT_ROW_GATES.tsv'
assert sha(gate_path) == previous['current_row_gates_sha256']
old_gates = read(gate_path)
old_by_id = {row['row_id']: row for row in old_gates}
archived = O / 'ROW_GATES_REVIEW_01.tsv'
assert not archived.exists()
archived.write_bytes(gate_path.read_bytes())
inventory = read(R / 'INVENTORY.tsv')
assert set(old_by_id) == {row['row_id'] for row in inventory}
changes = []
for row in inventory:
    old = old_by_id[row['row_id']]
    if row['status'] != old['status']:
        changes.append({'row_id': row['row_id'], 'before': old['status'],
                        'after': row['status'], 'current_gate': row['reason']})

admissions = []
for path in sorted((R / 'records').glob('*_ADMISSION_RECEIPT.json')):
    item = json.loads(path.read_text())
    if 'admitted_at' not in item:
        continue
    admissions.append({'receipt': str(path.relative_to(R)),
                       'admitted_at': item['admitted_at'],
                       'rows_changed': item['rows_changed'], 'sha256': sha(path)})
new_admissions = [item for item in admissions
                  if datetime.fromisoformat(item['admitted_at']) > datetime.fromisoformat(previous['at'])]
events = read(R / 'CHECK_EVENTS.tsv')
assert len(events) >= previous['check_event_count']
states = Counter(row['status'] for row in inventory)
scope_checks = json.loads((R / 'records/INCIDENCE_SCOPE_COMPLETIONS.json').read_text())
assert datetime.fromisoformat(previous['at']) < datetime.fromisoformat(scope_checks['checked_at']) <= NOW
assert all(value == 'undecided' for value in scope_checks['row_statuses_at_check'].values())
for row_id in scope_checks['checks']:
    assert any(event['statement_id'] == row_id and event['date'] == scope_checks['checked_at']
               and event['type'] == 'targeted proof check' for event in events)
movement = bool(changes or new_admissions or scope_checks['checks'])
assert movement, 'This review expects actual row decisions or admissions; an events-only review needs its own exact undecided-row evidence.'

with gate_path.open('w', newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=['row_id', 'source_id', 'status', 'printed_label', 'current_gate'], delimiter='\t')
    writer.writeheader()
    for row in inventory:
        writer.writerow({key: row[key] for key in ['row_id', 'source_id', 'status', 'printed_label']} |
                        {'current_gate': row['reason']})

record = {'review': 2, 'at': NOW.isoformat(), 'epoch': previous['epoch'],
          'previous_review_sha256': sha(O / 'REVIEW_01.json'),
          'rule': previous['rule'], 'states': dict(states),
          'row_decisions_since_previous_review': len(changes), 'row_changes': changes,
          'new_admissions': new_admissions, 'all_admissions': admissions,
          'check_event_count': len(events),
          'new_event_count_reported_without_automatic_movement_credit': len(events) - previous['check_event_count'],
          'actual_undecided_entry_proof_checks': scope_checks,
          'actual_undecided_entry_proof_check_receipt_sha256': sha(R / 'records/INCIDENCE_SCOPE_COMPLETIONS.json'),
          'mathematical_movement': movement, 'consecutive_reviews_without_movement': 0,
          'decision': 'continue', 'next_review_due': '2026-12-11T03:19:03+00:00',
          'current_row_gates_sha256': sha(gate_path),
          'inventory_sha256': sha(R / 'INVENTORY.tsv'),
          'check_events_sha256': sha(R / 'CHECK_EVENTS.tsv')}
DEST.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')

body = f'''\n\n## Second formal progress review, {NOW.isoformat()}

Since the first review, {len(changes)} inventory rows have changed mathematical status and {len(new_admissions)} complete chapter admissions have been recorded. These are actual mathematical movement under message 002. The current states are {json.dumps(dict(states))}. Consecutive reviews without movement: zero. Work continues; the next formal review is due at 03:19:03 UTC.

The {len(events) - previous['check_event_count']} additional checking records are reported separately; their numerical growth has not itself been counted as movement. Four specific targeted proofs for undecided entries are additionally verified against CHECK_EVENTS.tsv and the immutable INCIDENCE_SCOPE_COMPLETIONS.json receipt: the arbitrary-convex minimal-face statement, both full typed-incidence rigidity occurrences, and the arbitrary oriented-contour/permutation statement. Those actual proofs also satisfy message 002(c). Source searches, citations, annotations, comparison administration, builds and checkpoint packaging receive no movement credit. REVIEW_02.json binds each changed row, the complete admission receipts, and the current inventory and checking hashes. ROW_GATES_REVIEW_01.tsv preserves the previous complete gate register; CURRENT_ROW_GATES.tsv records every current row.

The four admitted chapters establish the complete scopes recorded in their admission receipts. The incidence chapter has a complete 51-block draft with main and supporting reconstructions and separate source-scope review; its source amendments, exact contexts, final compilation and admission evidence are being closed. Its unadmitted rows retain their actual current statuses. The convolution packet has a frozen root reconstruction, complete 190-candidate source-assertion comparison, independent integer-path proof, and exact finite controls. The conformal packet has a complete 339-row/1199-occurrence candidate comparison, with the older global connectedness convention still held at its exact scope. Those packets and the profinite and arithmetic packets remain work toward their chapters. All other assigned statements remain in the dated gate register.
'''
ledger = R / 'PROGRESS_LEDGER.md'
ledger.write_text(ledger.read_text().rstrip() + body + '\n')
print(json.dumps({key: value for key, value in record.items() if key != 'row_changes'}, indent=2))
