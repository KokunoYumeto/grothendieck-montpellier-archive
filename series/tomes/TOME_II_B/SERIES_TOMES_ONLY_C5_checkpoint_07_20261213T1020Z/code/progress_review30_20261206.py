#!/usr/bin/env python3
"""Dated review of every actual row; no reconstruction is counted as a new proof."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import json
import hashlib
import collections
import io

root = Path(__file__).resolve().parents[1]
records = root / 'records'
now = datetime.now(timezone.utc).isoformat()
scheduled = '2026-12-06T19:15:00+00:00'
assert now >= scheduled, 'Review30 is not yet due'
prev = json.loads((records / 'PROGRESS_REVIEW_29.json').read_text())
fields = ['row_id', 'source', 'source_id', 'kind', 'place', 'printed_label', 'status']


def projection(path):
    with path.open(newline='') as stream:
        return [{key: row[key] for key in fields}
                for row in csv.DictReader(stream, delimiter='\t')]


def ident(path):
    count = 0
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        while chunk := stream.read(1048576):
            count += len(chunk)
            digest.update(chunk)
    return dict(path=path.relative_to(root).as_posix(), bytes=count,
                sha256=digest.hexdigest())


rows = projection(root / 'INVENTORY.tsv')
old = projection(records / 'PROGRESS_REVIEW_29_ALL_ROW_STATES_20261206.tsv')
assert len({r['row_id'] for r in rows}) == len(rows)
idx = [r for r in rows if r['source'] == 'index']
oldidx = [r for r in old if r['source'] == 'index']
assert len(idx) == len({r['source_id'] for r in idx}) == 8436
assert {(r['row_id'], r['source_id']) for r in idx} == \
       {(r['row_id'], r['source_id']) for r in oldidx}
snapshot = records / 'PROGRESS_REVIEW_30_ALL_ROW_STATES_20261206.tsv'
with snapshot.open('x', newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
oldby = {r['row_id']: r for r in old}
newby = {r['row_id']: r for r in rows}
changes = [dict(row_id=key, old=oldby.get(key), current=newby.get(key))
           for key in sorted(oldby.keys() | newby.keys())
           if oldby.get(key) != newby.get(key)]
masters = {}
for name in ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'LIBRARY_LINKS.tsv', 'LITERATURE.tsv']:
    path = root / name
    item = ident(path)
    item.pop('path')
    with path.open(newline='') as stream:
        item['rows'] = sum(1 for _ in csv.DictReader(stream, delimiter='\t'))
    masters[name] = item

accept_path = records / 'CH04_ROOT_ALL_WEIGHT_ARBITRARY_BOUNDARY_ACCEPTANCE_RECEIPT_20261206.json'
accepted = json.loads(accept_path.read_text())
assert prev['actual_review_utc'] < accepted['accepted_utc'] < now
assert accepted['qualifies_as_main_gate_reduction'] is True
movement = [dict(actual_utc=accepted['accepted_utc'],
                 kind='required_main_gate_strictly_reduced',
                 source_row=accepted['source_row'], source_eid=accepted['source_eid'],
                 scope=accepted['accepted'], receipt=ident(accept_path))]
master_receipt = records / 'derivations/ch04_s1_reconstruction_v5_20261206/runtime/masters_20261206T183440450312Z/MASTER_APPLICATION_RECEIPT.json'
visual_receipt = records / 'CH04_S1_V5_ROOT_BUILD_VISUAL_APPROVAL_20261206.json'
assert master_receipt.is_file() and visual_receipt.is_file()
gates = dict(prev['current_required_gates'])
gates['chapter4_s2'] = ('The complete all-weight arbitrary-later-boundary main theorem is accepted, '
    'including its separate same-model statement-plus-accepted-lemma derivation, exact actual '
    'annihilator, mixed HL/HR, alternating index and ordered strict continuation. Complete public '
    'drafts and exposed presentation audits are retained. Public insertion, exact source and '
    'inventory placement, final dual-build reading and the other Chapter4 gates remain required.')
gates['chapter4_s1'] = ('The 35-existing-row/3-auxiliary reconstruction has been applied and '
    'independently verified on the actual current files. Both 481/486-page editions and 36 '
    'selected rendered pages were checked. This restores and binds retained proof evidence; '
    'it is not counted as a newly independent main proof. Broader unresolved claims retain '
    'their exact boundaries, including IDX-07311.')
report = dict(review_number=30, scheduled_utc=scheduled, actual_review_utc=now,
    current_filesystem_read=True,
    current_baseline='Actual expanded checkpoint24 tree plus the fully verified S1 reconstruction and later retained proofs; no lost or hypothetical bytes substituted.',
    original_index_rows=8436, original_eids_preserved=8436,
    current_inventory_rows=len(rows), source_counts=dict(collections.Counter(r['source'] for r in rows)),
    status_counts=dict(collections.Counter(r['status'] for r in rows)),
    all_row_snapshot=ident(snapshot), masters=masters,
    comparison_to_actual_review29=dict(changed_or_added_row_states=changes, count=len(changes),
        new_rows=sum(key not in oldby for key in newby),
        interpretation='Actual documentary state changes are enumerated; reconstruction is not counted as a newly proved main theorem.'),
    surface_application_receipts=[ident(master_receipt), ident(visual_receipt)],
    preceding_review=dict(number=29, actual_utc=prev['actual_review_utc'],
        decision=prev['decision'], consecutive_no_movement=prev['consecutive_no_movement']),
    qualifying_movement=movement, current_required_gates=gates,
    excluded_from_progress=['Packaging, transport revisions and durable save',
        'Restoration or reconstruction of already completed outputs',
        'Drafts and source-interface refinements without a narrower main gate',
        'Supporting lemmas and finite controls alone'],
    decision='MOVEMENT', consecutive_no_movement=0,
    admitted_chapters=[1, 2, 3], sole_active_chapter=4, chapter4_admitted=False,
    tome_status='INCOMPLETE', next_review_scheduled_utc='2026-12-06T20:15:00+00:00')
out = records / 'PROGRESS_REVIEW_30.json'
with out.open('x') as stream:
    json.dump(report, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
para = f'''
## Review 30 — scheduled 19:15 UTC; performed {now}

Movement: yes. All {len(rows):,} actual inventory rows and all 8,436 original EIDs were read and compared with review29. The comparison contains {len(changes)} changed or added row states, including three auxiliary additions. The complete arbitrary-later-boundary quaternionic main theorem was accepted at {accepted['accepted_utc']}; its separate required main derivation closes the preceding mathematical gate. The fully applied S1 reconstruction and its current row states are recorded, but reconstruction, packaging and public-draft production are not counted as newly proved main results. Complete current states and all remaining gates are in records/PROGRESS_REVIEW_30.json. Consecutive reviews without movement: 0. Next review: 20:15 UTC. Chapter4 is the sole active, unadmitted chapter; the tome is INCOMPLETE.
'''
for name in ['PROGRESS_LEDGER.md', 'REPORT.md']:
    with (root / name).open('a') as stream:
        stream.write(para)
assert (root / 'REPORT.md').read_text().splitlines()[0] == 'INCOMPLETE'
print(json.dumps(dict(actual_utc=now, review=ident(out), snapshot=ident(snapshot),
    rows=len(rows), original_eids=len(idx), changed_states=len(changes),
    master_counts={key: item['rows'] for key, item in masters.items()},
    decision='MOVEMENT', consecutive_no_movement=0), indent=2))
