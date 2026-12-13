#!/usr/bin/env python3
"""Import only derived CP05-freeze records; never copy primary originals."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil

ROOT = Path('/workspace/scratch/5bf771930fc0')
SRC = ROOT / 'tmp_work_cp05/proof_structure'
DST = ROOT / 'TOME_II_B'
MAPPING = {
    'ch02_rectangle_converse_before_new_audit.md': 'records/derivations/ch02_rectangle_converse_before_new_audit.md',
    'ch02_rectangle_converse_new_audit_comparison.md': 'records/derivations/ch02_rectangle_converse_new_audit_comparison.md',
    'CH02_RECTANGLE_EXACT_CHECKS.json': 'records/CH02_RECTANGLE_EXACT_CHECKS.json',
    'CH02_RECTANGLE_PRIMARY_RECEIPTS.json': 'records/CH02_RECTANGLE_PRIMARY_RECEIPTS.json',
    'CH02_RECTANGLE_CONVERSE_REFERENCES_PROPOSED.bib': 'records/CH02_RECTANGLE_CONVERSE_REFERENCES_PROPOSED.bib',
    'ch02_rectangle_exact_checks.py': 'code/ch02_rectangle_exact_checks.py',
    'ch02_rectangle_primary_receipt.py': 'code/ch02_rectangle_primary_receipt.py',
}


def main():
    entries = []
    for source_name, destination_name in MAPPING.items():
        source = SRC / source_name
        destination = DST / destination_name
        data = source.read_bytes()
        if destination.exists() and destination.read_bytes() != data:
            raise RuntimeError(f'Refusing to overwrite changed file: {destination}')
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        entries.append({'source': str(source), 'destination': str(destination),
                        'sha256': hashlib.sha256(data).hexdigest()})
    result = {
        'imported_utc': datetime.now(timezone.utc).isoformat(),
        'before_new_audit_saved_utc': '2026-12-05T15:28:27.150843+00:00',
        'before_new_audit_sha256': '0d127784773b6c1b97678b81b81e02187ed0252e2aa8648358db898d148b10ed',
        'authorization': 'Root released CP05 TOME mutation freeze after immutable ZIP creation and requested this import.',
        'primary_originals_copied': False,
        'files': entries,
    }
    out = DST / 'records/CH02_RECTANGLE_CP05_IMPORT.json'
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'imported_files': len(entries), 'manifest': str(out),
                      'imported_utc': result['imported_utc']}, indent=2))


if __name__ == '__main__':
    main()
