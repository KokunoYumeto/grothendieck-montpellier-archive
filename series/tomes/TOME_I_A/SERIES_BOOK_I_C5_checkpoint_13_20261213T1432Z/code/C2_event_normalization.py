"""Render the audited event view without changing historical event records.

This module classifies the record, not the mathematics.  The explicit policy is
bound to the original event's actor, date, outcome, scope and evidence.  A later
occurrence-to-label crosswalk may change only the three binding fields.
"""
import collections
import csv
import hashlib
import json
from pathlib import Path
import re

ALLOWED_TYPES = {
    'targeted proof check',
    'independent re-proof',
    'computation or formal certificate',
    'used and rechecked in this run',
    'carried as background without fault found',
    "refuted, with the refined statement's id",
}
BINDING_FIELDS = {'statement_id', 'row_id', 'linked_statement_ids'}


def _write(path, fields, rows):
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t',
                                lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def normalize_events(root, raw_rows, now):
    """Preserve all records and return the strictly typed, printed-label view."""
    root = Path(root)
    rec = root / 'records/C2_INTEGRATION'
    policy_path = rec / 'C2_EVENT_TYPE_POLICY.json'
    policy = json.loads(policy_path.read_text())
    assert len({r['event_id'] for r in raw_rows}) == len(raw_rows)
    raw_ids = {r['event_id'] for r in raw_rows}
    assert set(policy['events']) <= raw_ids, 'An audited event disappeared'
    fields = list(raw_rows[0])
    for row in raw_rows:
        assert set(row) == set(fields), row['event_id']
    raw_path = rec / 'CHECK_EVENTS_ALL_REGISTERED_RAW.tsv'
    _write(raw_path, fields, raw_rows)

    # Include real auxiliary labels, not merely labels counted as admitted units.
    labels = set()
    visited, visiting = set(), set()

    def read_wired_labels(relative):
        # A section may include a separate chapter fragment. Follow the same
        # explicit chapter inputs as TeX, rather than declaring its real labels
        # unprinted merely because the input is nested by one level.
        assert relative not in visiting, ('cyclic chapter input', relative)
        if relative in visited:
            return
        visiting.add(relative)
        content = (root / relative).read_text()
        labels.update(re.findall(r'\\label\{([^}]+)\}', content))
        for child in re.findall(r'\\input\{(chapters/[^}]+)\}', content):
            assert (root / child).resolve().is_relative_to(root.resolve())
            read_wired_labels(child)
        visiting.remove(relative)
        visited.add(relative)

    read_wired_labels('TOME.tex')

    canonical, administrative, partial, unbound, crosswalk = [], [], [], [], []
    changes = 0
    for original in raw_rows:
        row = dict(original)
        event_id = row['event_id']
        decision = policy['events'].get(event_id)
        if decision is not None:
            baseline = decision['original']
            payload = json.dumps(baseline, ensure_ascii=False,
                                 separators=(',', ':')).encode()
            assert hashlib.sha256(payload).hexdigest() == decision['original_row_sha256']
            for key, value in baseline.items():
                if key not in BINDING_FIELDS:
                    assert original.get(key) == value, (event_id, key)
            disposition = decision['disposition']
            proposed = decision['proposed_type']
            reason = decision['reason']
            refined = decision.get('refined_statement_id', '')
        else:
            # New executions require an already valid deliberate method; an
            # unknown category cannot silently become a mathematical check.
            assert row['type'] in ALLOWED_TYPES, (event_id, row['type'])
            disposition = 'mathematical_type_proposal'
            proposed = row['type']
            reason = 'New event already uses a prescribed method; no type transformation.'
            refined = row.get('refined_statement_id', '')

        if disposition == 'separate_administrative':
            administrative.append(original)
            destination = 'CHECK_EVENTS_ADMINISTRATIVE_AUDIT.tsv'
        elif disposition == 'hold_scoped_mathematical_attempt':
            partial.append(original)
            destination = 'CHECK_EVENTS_PARTIAL_ATTEMPTS.tsv'
        else:
            assert disposition == 'mathematical_type_proposal', disposition
            assert proposed in ALLOWED_TYPES, (event_id, proposed)
            row['type'] = proposed
            row['refined_statement_id'] = refined
            changes += proposed != original['type']
            if proposed == "refuted, with the refined statement's id":
                assert refined in labels, (event_id, refined)
            if row['statement_id'] not in labels:
                assert row['statement_id'] == 'not printed', (event_id, row['statement_id'])
                unbound.append(row)
                destination = 'CHECK_EVENTS_UNBOUND_MATHEMATICAL.tsv'
            else:
                for linked in row.get('linked_statement_ids', '').split(';'):
                    if linked:
                        assert linked in labels, (event_id, linked)
                canonical.append(row)
                destination = 'CHECK_EVENTS.tsv'
        crosswalk.append({'event_id': event_id, 'raw_type': original['type'],
                          'canonical_type': proposed, 'disposition': disposition,
                          'destination': destination, 'reason': reason})

    mathematical_fields = fields + ['refined_statement_id']
    _write(root / 'CHECK_EVENTS.tsv', mathematical_fields, canonical)
    _write(rec / 'CHECK_EVENTS_UNBOUND_MATHEMATICAL.tsv', mathematical_fields, unbound)
    _write(rec / 'CHECK_EVENTS_ADMINISTRATIVE_AUDIT.tsv', fields, administrative)
    _write(rec / 'CHECK_EVENTS_PARTIAL_ATTEMPTS.tsv', fields, partial)
    _write(rec / 'CHECK_EVENT_VIEW_CROSSWALK.tsv', list(crosswalk[0]), crosswalk)
    assert len(canonical) + len(unbound) + len(administrative) + len(partial) == len(raw_rows)
    inherited = sum(r['source_ledger'].startswith('records/CURRENT_RUN_CHECK_EVENTS')
                    for r in raw_rows)
    result = {
        'at': now,
        'raw_registered_event_rows': len(raw_rows),
        'raw_inherited_event_rows': inherited,
        'raw_C2_event_rows': len(raw_rows) - inherited,
        'canonical_printed_mathematical_event_rows': len(canonical),
        'unbound_mathematical_event_rows': len(unbound),
        'administrative_event_rows': len(administrative),
        'partial_mathematical_attempt_rows': len(partial),
        'mathematical_type_changes': changes,
        'canonical_type_counts': dict(collections.Counter(r['type'] for r in canonical)),
        'all_original_events_preserved': True,
        'actors_dates_outcomes_scopes_evidence_preserved': True,
        'new_mathematical_checks_from_normalization': 0,
        'mathematical_movement_from_normalization': False,
        'policy_sha256': hashlib.sha256(policy_path.read_bytes()).hexdigest(),
        'raw_view_sha256': hashlib.sha256(raw_path.read_bytes()).hexdigest(),
    }
    (rec / 'CHECK_EVENT_VIEW_COUNTS.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    return result
