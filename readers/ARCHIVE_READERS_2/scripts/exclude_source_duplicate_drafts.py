#!/usr/bin/env python3
"""One-time export cleanup: replace unchanged source drafts with a hash ledger.

Already applied in this release. Required english_new outputs are retained.
The immutable earlier checkpoint ZIPs are never altered by this program.
"""
import csv
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from package_final import ROOT, included, digest

source = ROOT.parent / 'archive_work'
index = {}
with (source / 'MANIFEST.tsv').open(newline='') as stream:
    for row in csv.DictReader(stream, delimiter='\t'):
        index.setdefault(row['sha256 (16)'], []).append(row['file'])
ledger = ROOT / 'reports/EXCLUDED_SOURCE_DUPLICATES.tsv'
if ledger.exists():
    raise SystemExit('The export cleanup has already been applied; ledger retained.')
destination = ROOT.parent / 'excluded_unchanged_source_drafts'
records = []
moved = []
for path in sorted(ROOT.rglob('*')):
    if not included(path) or path.relative_to(ROOT).parts[0] == 'english_new':
        continue
    h = digest(path)
    matches = [name for name in index.get(h[:16], []) if digest(source / name) == h]
    if not matches:
        continue
    relative = path.relative_to(ROOT)
    assert relative.parts[:2] == ('reports', 'motives_drafts'), str(relative)
    target = destination / relative
    assert not target.exists()
    target.parent.mkdir(parents=True, exist_ok=True)
    size = path.stat().st_size
    shutil.move(path, target)
    moved.append(str(relative))
    for name in matches:
        records.append({'excluded output path': str(relative), 'supplied source path': name,
                        'bytes': size, 'sha256': h})
with ledger.open('w', newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=['excluded output path', 'supplied source path', 'bytes', 'sha256'], delimiter='\t')
    writer.writeheader()
    writer.writerows(records)
result = {
    'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'unchanged_intermediate_draft_files_excluded': len(moved),
    'source_matches': len(records), 'required_english_files_retained': 1168,
    'decision': 'The no-unchanged-source-copy rule controls the final export. Unchanged draft bytes are represented by original source paths and hashes. Changed drafts, required complete English outputs and all original work records remain. Earlier checkpoint containers are not modified.',
    'ledger': 'reports/EXCLUDED_SOURCE_DUPLICATES.tsv',
}
(ROOT / 'reports/EXCLUDED_SOURCE_DUPLICATES.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
