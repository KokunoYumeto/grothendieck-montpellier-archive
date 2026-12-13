#!/usr/bin/env python3
"""Align only the 98 new surface events with the prompt's event vocabulary."""
import csv
import hashlib
import importlib.util
import json
import os
import pathlib
import shutil
from collections import Counter
from datetime import datetime, timezone

ROOT = pathlib.Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
HELPER = ROOT / 'records/CH04_SURFACE_MASTER_APPLICATION_V1_20261207/code/raw_records_accepted_v2.py'
RECORD = ROOT / 'records/CH04_SURFACE_EVENT_TAXONOMY_V1_20261207'
PREFIX = 'TOME-II-B-SURFACE-PUBLICATION-V1-20261207-'
MAPPING = {
    'written pre-source reconstruction': 'targeted proof check',
    'statement-only first attempt': 'targeted proof check',
    'complete separate reconstruction after disclosed source warning': 'targeted proof check',
    'exact finite controls': 'computation or formal certificate',
    'separate exact finite controls': 'computation or formal certificate',
    'exact printed-bound countercontrol': 'computation or formal certificate',
    'exposed independent arithmetic assessment': 'targeted proof check',
    'written additional surface-regime counterexample': 'targeted proof check',
    'later primary-informed synthesis': 'used and rechecked in this run',
    'focused exposed original-field descent audit': 'targeted proof check',
    'written Hilbert-polynomial alternative': 'independent re-proof',
    'exposed adversarial smooth-flag audit': 'targeted proof check',
    'separate written Hilbert-polynomial alternative': 'independent re-proof',
    'root full reconstruction review': 'targeted proof check',
    'statement-only cover derivation': 'targeted proof check',
    'later inherited-proof comparison': 'used and rechecked in this run',
    'supplied-primary applicability and bounded literature audit': 'used and rechecked in this run',
    'post-source complete cover supplement': 'independent re-proof',
    'full exposed public proof audit': 'targeted proof check',
    'exposed v2 exact-delta mathematical audit': 'targeted proof check',
    'exposed smooth-flag range clarification': 'targeted proof check',
    'exposed physical v3 exact-delta readback': 'used and rechecked in this run',
    'actual root mathematical acceptance': 'targeted proof check',
    'actual root build acceptance': 'used and rechecked in this run',
    'actual root visual acceptance': 'used and rechecked in this run',
}


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def write_new(p, obj):
    with p.open('x') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')


def main():
    started = now()
    assert not RECORD.exists()
    assert sha(HELPER.read_bytes()) == '9b133fcdea1eee15f4f2a830e67f408dcd9544539352d3d577b413d631b12b31'
    module_spec = importlib.util.spec_from_file_location('accepted_surface_raw', HELPER)
    h = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(h)
    csv.field_size_limit(16 * 1024 * 1024)
    target = ROOT / 'CHECK_EVENTS.tsv'
    before_bytes = target.read_bytes()
    assert len(before_bytes) == 11990375 and sha(before_bytes) == 'e1ce6a4e43e85711d59ed2f7c6aee26d634f2a0c0e85d9fc9607ff87f412f697'
    header, header_raw, rows = h.parse_tsv(before_bytes)
    assert len(rows) == 18917
    affected = [(r, b) for r, b in rows if r['event_id'].startswith(PREFIX)]
    assert len(affected) == 98
    assert set(r['type'] for r, _ in affected) == set(MAPPING)
    original_prefix = header_raw + b''.join(raw for r, raw in rows if not r['event_id'].startswith(PREFIX))
    assert len(original_prefix) == 11928079 and sha(original_prefix) == 'e6295c08cd64a61e16426b99004b4682de32f569995f5dd06ca7a8121fdd9e04'
    RECORD.mkdir()
    with (RECORD / 'ALL_98_EVENTS_BEFORE.raw.tsv').open('xb') as f:
        f.write(header_raw + b''.join(raw for _, raw in affected))
    replacements = {}
    changes = []
    for before, raw in affected:
        after = dict(before)
        after['type'] = MAPPING[before['type']]
        after['provenance'] += ' | Original descriptive type: ' + before['type'] + '. Prompt-taxonomy alignment only; original execution, exposure and scope are unchanged. No new proof or test is claimed.'
        assert 'TOME_II_B' in after['who']
        replacements[before['event_id']] = h.row_bytes(header, after)
        changes.append({'event_id': before['event_id'], 'printed_label': before['statement_id'], 'before_type': before['type'], 'after_type': after['type'], 'before_provenance': before['provenance'], 'after_provenance': after['provenance']})
    after_bytes = header_raw + b''.join(replacements.get(r['event_id'], raw) for r, raw in rows)
    after_header, after_header_raw, after_rows = h.parse_tsv(after_bytes)
    assert header == after_header and header_raw == after_header_raw and len(rows) == len(after_rows)
    for (before, raw), (after, new_raw) in zip(rows, after_rows):
        if before['event_id'].startswith(PREFIX):
            assert {k:v for k,v in before.items() if k not in ('type','provenance')} == {k:v for k,v in after.items() if k not in ('type','provenance')}
            assert after['type'] == MAPPING[before['type']]
            assert after['provenance'].startswith(before['provenance'])
        else:
            assert raw == new_raw
    assert after_bytes.startswith(original_prefix)
    write_new(RECORD / 'EXACT_REVIEWED_TYPE_MAPPING.json', {'actual_root_decision_utc': started, 'source_requirement': 'Uploaded prompt, check-event vocabulary: targeted proof check / independent re-proof / computation or formal certificate / used and rechecked in this run / carried as background without fault found / refuted, with refined statement id.', 'mapping': MAPPING, 'decisions': ['Incomplete first attempts and source-warning-exposed complete reconstructions are conservatively targeted proof checks, with their actual independence chronology retained in prose.', 'The separate complete cover supplement follows its own statement-only freeze and classical-primary review without reading the root proof; its independent route remains explicitly qualified.', 'The separately frozen Hilbert alternatives retain their independence from each other; they are independent alternative methods at that exact proposition scope.', 'Build, selected-page visual inspection and literal-text readback are presentation checks, represented by used and rechecked in this run and the unchanged outcome/record, not new mathematical proof.', 'No written arithmetic assessment is reclassified as an executed program.'], 'changes': changes})
    temp = target.with_name(target.name + '.surface_taxonomy_v1_new')
    assert not temp.exists() and target.read_bytes() == before_bytes
    with temp.open('xb') as f:
        f.write(after_bytes)
        f.flush()
        os.fsync(f.fileno())
    shutil.copymode(target, temp)
    assert temp.read_bytes() == after_bytes
    os.replace(temp, target)
    assert target.read_bytes() == after_bytes
    receipt = {'status': 'APPLIED_EXACT_EVENT_TAXONOMY_ALIGNMENT', 'actual_started_utc': started, 'actual_applied_and_verified_utc': now(), 'before': {'bytes': len(before_bytes), 'sha256': sha(before_bytes)}, 'after': {'path': 'CHECK_EVENTS.tsv', 'bytes': len(after_bytes), 'sha256': sha(after_bytes)}, 'event_rows': len(rows), 'changed_events': 98, 'untouched_previous_events': len(rows)-98, 'original_complete_event_prefix_preserved': True, 'new_type_counts': dict(Counter(x['after_type'] for x in changes)), 'changed_fields_only': ['type','provenance'], 'new_executions_or_proof_claims': 0, 'chapter4_admitted': False}
    write_new(RECORD / 'ACTUAL_TAXONOMY_RECEIPT.json', receipt)
    print(json.dumps(receipt,indent=2))


if __name__ == '__main__':
    main()
