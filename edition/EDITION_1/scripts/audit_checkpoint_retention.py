#!/usr/bin/env python3
"""Confirm checkpoint retention, with four exact lossless fixture encodings."""
from pathlib import Path
import argparse
import hashlib
import json
import zipfile

from package_delivery import files
from caption_pdf_evidence import ALLOWED_ORIGINAL_PATHS, MANIFEST, read_verified


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source', type=Path, required=True)
    p.add_argument('--edition', type=Path, required=True)
    p.add_argument('--work', type=Path, required=True)
    p.add_argument('--checkpoint', type=Path, action='append', required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    encoded, decoded, encoding_errors = {}, {}, []
    encoding_manifest = a.edition / MANIFEST
    if encoding_manifest.exists():
        try:
            manifest, decoded = read_verified(a.edition, require_no_originals=True)
            encoded = {row['original_path']: row for row in manifest['files']}
        except (OSError, ValueError, KeyError, TypeError) as exc:
            encoding_errors.append(str(exc))
    originals = {sha(f) for f in a.source.rglob('*') if f.is_file()}
    available = {'PACKAGE_MANIFEST.json'}
    for f in files(a.edition):
        if f.is_file() and f.suffix not in {'.zip', '.pyc'} and '__pycache__' not in f.parts and sha(f) not in originals:
            available.add(f.relative_to(a.edition).as_posix())
    for f in files(a.work):
        if not f.is_file() or f.suffix not in {'.log', '.stdout', '.tsv', '.csv', '.json', '.md', '.py', '.txt'}:
            continue
        if any(x in f.parts for x in {'pages', 'research', 'tex_install'}) or sha(f) in originals:
            continue
        available.add('work_records/' + f.relative_to(a.work).as_posix())
    records = []
    for checkpoint in a.checkpoint:
        with zipfile.ZipFile(checkpoint) as z:
            expected = set(z.namelist())
            missing = expected - available
            retained_encoded = []
            for original in sorted(missing & ALLOWED_ORIGINAL_PATHS):
                if original not in decoded:
                    continue
                checkpoint_bytes = z.read(original)
                if checkpoint_bytes != decoded[original]:
                    encoding_errors.append(
                        checkpoint.name + ': decoded evidence differs from ZIP member ' + original)
                    continue
                row = encoded[original]
                retained_encoded.append({
                    'original_path': original,
                    'encoded_path': row['encoded_path'],
                    'original_bytes': len(checkpoint_bytes),
                    'original_sha256': hashlib.sha256(checkpoint_bytes).hexdigest(),
                    'encoded_sha256': row['encoded_sha256'],
                    'decoded_bytes_identical_to_checkpoint_member': True
                })
                missing.remove(original)
        records.append({'checkpoint': checkpoint.name, 'sha256': sha(checkpoint),
                        'paths': len(expected), 'missing': sorted(missing),
                        'losslessly_encoded_diagnostic_paths': retained_encoded})
    result = {'pass': all(not r['missing'] for r in records) and not encoding_errors,
              'checkpoints': records,
              'staged_paths': len(available),
              'encoded_retention_manifest': MANIFEST if encoding_manifest.exists() else None,
              'encoded_retention_manifest_sha256': sha(encoding_manifest) if encoding_manifest.exists() else None,
              'encoded_retention_allowed_paths': sorted(ALLOWED_ORIGINAL_PATHS),
              'encoded_retention_errors': encoding_errors,
              'meaning': 'Every checkpoint path is present in final staging at its current version, or is one of exactly four diagnostic caption PDFs retained as verified lossless base64. Each encoded exception must decode byte-for-byte to its original checkpoint ZIP member. No other missing path is excused. Earlier ZIP archives themselves are excluded and unchanged. Other file contents may be superseded by documented final repairs.'}
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'pass': result['pass'], 'checkpoints': len(records),
                      'missing': sum(len(r['missing']) for r in records),
                      'encoded_diagnostic_retentions': sum(len(r['losslessly_encoded_diagnostic_paths']) for r in records),
                      'encoding_errors': encoding_errors}))
    if not result['pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
