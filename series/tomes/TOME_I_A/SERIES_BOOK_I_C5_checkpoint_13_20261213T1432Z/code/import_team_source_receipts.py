#!/usr/bin/env python3
"""Import attributed source receipts without claiming a fresh source reopening."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path('SERIES_BOOK_I/TOME_I_A')
target = BASE / 'records/SOURCE_ACCESS.tsv'
with target.open() as handle:
    reader = csv.DictReader(handle, delimiter='\t')
    fields, rows = reader.fieldnames, list(reader)
existing = {row['source_key'] for row in rows}
with (BASE / 'records/PAPER_SOURCE_CENSUS.tsv').open() as handle:
    bibliography = {(r['paper'], r['citation_key']): r
                    for r in csv.DictReader(handle, delimiter='\t')}
imports = [
    ('natural-root', 'records/NATURAL_BUNDLES_ROOT_SOURCE_RECEIPTS.json', 'natural_bundles'),
    ('henselian-A-inventory', 'records/HENSELIAN_A_SOURCE_RECEIPTS.json', 'henselian'),
    ('henselian-B-inventory', 'records/HENSELIAN_B_SOURCE_RECEIPTS.json', 'henselian'),
]
aliases = {
    'Archive23Natural': 'ArchiveNaturalBundles',
    'EGAIV4Natural': 'EGAIVfour',
    'Grothendieck Montpellier cote66': 'Grothendieck66',
    'SGA4 Expose XII original': 'SGA4',
    'Pippi 2017': 'Pippi2017',
    'Haine–Holzschuh–Wolf published 2024': 'HHW2024',
    'Hall–Rydh arXiv:1606.08517v2, 3 April2023': 'HallRydh2023',
    'Masayoshi Nagata1952': 'Nagata1952',
    'Masayoshi Nagata1955': 'Nagata1955',
    'Robert W. Gilmer Jr1966': 'Gilmer1966PseudoRadical',
    'Bruce Olberding arXiv1710.01774v1,4Oct2017': 'Olberding2017ValuationTopology',
    'Heinzer–Loper–Olberding–Toeniskoetter arXiv2406.10966v1,16Jun2024':
        'HeinzerLoperOlberdingToeniskoetter2024',
}
summary = []
for prefix, relative, paper in imports:
    receipt_path = BASE / relative
    receipt = json.loads(receipt_path.read_text())
    added = 0
    for i, src in enumerate(receipt['sources'], 1):
        identity = src.get('source_key', src.get('source'))
        key = f'{prefix}-{i:02d}'
        if key in existing:
            continue
        bkey = 'Stacks' if identity.startswith('Stacks') else aliases.get(identity, identity)
        bib = bibliography.get((paper, bkey), {})
        local = src.get('path', src.get('local'))
        sha = src.get('sha256', '')
        if local:
            actual_sha = hashlib.sha256(Path(local).read_bytes()).hexdigest()
            assert not sha or actual_sha == sha, (relative, identity, 'hash mismatch')
            sha = actual_sha
        who = src.get('who', src.get('checked_by', receipt.get('worker', '')))
        assert who, (relative, identity, 'missing actual reader')
        date = src.get('recorded_at', src.get('checked_at_utc',
                       receipt.get('recorded_at', receipt.get('recorded_at_utc'))))
        scope = src.get('scope_actually_read', src.get('read'))
        assert scope
        values = {
            'source_key': key,
            'authors': src.get('authors', bib.get('authors_inherited', '')),
            'title': bib.get('title_inherited', identity),
            'locator': src.get('locator', src.get('place')),
            'access': 'Reading by the named worker; imported receipt only by /root/sources',
            'path_or_url': src.get('url', local),
            'sha256': sha,
            'scope_read': scope,
            'edition_caveat': (
                f'Imported from {relative}; the individual actual reader, exact version and scope '
                'are preserved. This import is not a fresh reopening, a whole-work access tier '
                'or a whole dependency-tree verification. '
                + src.get('reading_kind', '')
            ),
            'who': who,
            'checked_at': date,
        }
        assert set(values) == set(fields)
        rows.append(values)
        existing.add(key)
        added += 1
    summary.append({
        'receipt': relative,
        'receipt_sha256': hashlib.sha256(receipt_path.read_bytes()).hexdigest(),
        'source_events_in_receipt': len(receipt['sources']),
        'source_events_newly_imported': added,
        'event_prefix': prefix,
        'scope': 'Attributed receipt import, not a new source reading',
    })

with target.open('w', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t')
    writer.writeheader()
    writer.writerows(rows)
(BASE / 'records/SOURCE_ACCESS_TEAM_IMPORT.json').write_text(json.dumps({
    'recorded_at': datetime.now(timezone.utc).isoformat(),
    'imported_by': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources',
    'receipts': summary, 'total_scoped_events_after_import': len(rows),
    'inventory_edited': False,
}, indent=2, ensure_ascii=False) + '\n')
print(json.dumps({'new_events': sum(x['source_events_newly_imported'] for x in summary),
                  'total_scoped_events': len(rows)}))
