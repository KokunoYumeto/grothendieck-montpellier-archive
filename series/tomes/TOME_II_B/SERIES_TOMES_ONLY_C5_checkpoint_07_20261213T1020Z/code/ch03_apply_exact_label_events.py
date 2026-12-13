"""Append 58 reviewed documentary bindings while preserving all historical event bytes."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, os

root = Path(__file__).resolve().parents[1]
prefix = 'CH03_EXACT_LABEL_EVENT_SUPPLEMENT_'
digest = lambda data: hashlib.sha256(data).hexdigest()
receipt = json.loads((root / ('records/' + prefix + 'RECEIPT.json')).read_text())
assert digest((root / ('records/' + prefix + 'RECEIPT.json')).read_bytes()) == 'fbcbbebed4cc7ac023d034f2d61509761ef4721139916e5e2f76c0893cfef06a'
for path, expected in receipt['baseline_hashes'].items():
    assert digest((root / path).read_bytes()) == expected, path
for entry in receipt['outputs'].values():
    assert digest((root / entry['path']).read_bytes()) == entry['sha256']
read_rows = lambda p: list(csv.DictReader((root / p).open(newline=''), delimiter='\t'))
old_path = root / 'CHECK_EVENTS.tsv'
old_bytes = old_path.read_bytes()
old_events = read_rows('CHECK_EVENTS.tsv')
old_by = {e['event_id']: e for e in old_events}
events = read_rows('records/' + prefix + 'EVENTS.tsv')
cross = read_rows('records/' + prefix + 'CROSSWALK.tsv')
assert len(events) == len(cross) == len({e['statement_id'] for e in events}) == 58
assert len(old_by) == len(old_events) == 18479
for e, c in zip(events, cross):
    assert e['event_id'] == c['proposed_event_id'] and e['statement_id'] == c['printed_label']
    assert e['event_id'] not in old_by and e['date'] == c['original_date']
    assert e['who'].startswith(c['original_actor_and_settings']) and 'TOME_II_B' in e['who']
    assert e['type'] == 'documentary exact-label binding of existing mathematical check/receipt; no new mathematical check'
    expected_outcome = ('Documentary per-label import of existing checked evidence; no new mathematical check. Exact bound statement '
                        + c['printed_label'] + ': ' + c['current_mathematical_status'] + '. '
                        + c['scope_rationale']
                        + ' Original actor/model/date/exposure and underlying outcomes are preserved in provenance and the unchanged source receipts.')
    assert e['outcome'] == expected_outcome
    provenance = json.loads(e['provenance'])
    assert provenance['documentary_import_only'] is True
    assert provenance['new_mathematical_check'] is False and provenance['new_primary_opening'] is False
    assert provenance['original_evidence'] == json.loads(c['underlying_event_or_receipt_provenance'])
    if 'event' in provenance['original_evidence']:
        original = provenance['original_evidence']['event']
        assert original == old_by[original['event_id']]
    for path, expected in provenance['receipt_hashes'].items():
        assert digest((root / path).read_bytes()) == expected, path
buffer = io.StringIO(newline='')
writer = csv.DictWriter(buffer, fieldnames=list(old_events[0]), delimiter='\t', lineterminator='\n')
writer.writerows(events)
new_bytes = old_bytes + buffer.getvalue().encode()
assert digest(new_bytes) == receipt['expected_event_hash_after_append']
record_path = root / 'records/CH03_EXACT_LABEL_EVENTS_APPLIED.json'
assert not record_path.exists()
backup = root / 'records/history/CHECK_EVENTS_before_ch03_exact_label_append.tsv'
with backup.open('xb') as f:
    f.write(old_bytes); f.flush(); os.fsync(f.fileno())
temporary = root / 'records/CH03_EXACT_LABEL_EVENT_REPLACEMENT.tmp'
with temporary.open('xb') as f:
    f.write(new_bytes); f.flush(); os.fsync(f.fileno())
assert old_path.read_bytes() == old_bytes
os.replace(temporary, old_path)
assert old_path.read_bytes()[:len(old_bytes)] == old_bytes
record = {
    'applied_utc': datetime.now(timezone.utc).isoformat(),
    'actor': '/root; TOME_II_B; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no human verification',
    'root_review': 'Read all 58 labels, current statuses, evidence selectors, actors/dates, binding bases and exact applicability rationales in three bounded outputs; read the complete 120-line preparation program and receipt. Repeated original provenance objects are verified byte-for-byte against their previously reviewed existing events; direct KS/Moretti receipts retain the established exposed review history. This is documentary indexing, not a new proof check.',
    'events_before': len(old_events), 'events_added': len(events), 'events_after': len(old_events) + len(events),
    'old_sha256': digest(old_bytes), 'new_sha256': digest(new_bytes),
    'historical_prefix_bytes_preserved': len(old_bytes), 'historical_event_changes': 0,
    'mathematical_status_changes': 0, 'new_mathematical_checks': 0,
    'baseline_backup': str(backup.relative_to(root)),
    'four_global_surface_statements': 'OPEN, unchanged',
    'full_finish_checker': 'not yet rerun by this script',
    'chapter_admitted': False}
with record_path.open('x') as f:
    json.dump(record, f, indent=2); f.write('\n')
print(json.dumps(record, indent=2))
