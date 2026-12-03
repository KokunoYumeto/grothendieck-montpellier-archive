#!/usr/bin/env python3
"""Refresh read-only final corpus evidence against the exact current sources.

This never edits a source page or reruns a repair. Compiler results are accepted
only when both the complete cote source snapshot and archive style bundle match.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from normalize import normalize


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_tsv(path, rows):
    with path.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--pages', type=Path, required=True)
    parser.add_argument('--logs', type=Path, required=True)
    args = parser.parse_args()
    files = sorted(args.pages.rglob('*.tex'))
    assert len(files) == 4486, len(files)
    report_dir = ROOT / 'reports'
    style_paths = sorted(p for p in ROOT.glob('archive*') if p.suffix in {'.sty', '.lua'})
    style_hash = sha(b''.join(p.read_bytes() for p in style_paths))
    tests = list(csv.DictReader((report_dir / 'standard_after.tsv').open(), delimiter='\t'))
    assert len(tests) == 128
    mismatches = []
    for row in tests:
        cote_files = sorted((args.pages / row['language'] / row['cote']).glob('*.tex'))
        digest = sha(b''.join(p.read_bytes() for p in cote_files))
        if digest != row['source_hash'] or style_hash != row['style_hash']:
            mismatches.append({'cote': row['cote'], 'language': row['language'], 'form': row['form'],
                               'current_source_sha256': digest, 'recorded_source_sha256': row['source_hash'],
                               'current_style_sha256': style_hash, 'recorded_style_sha256': row['style_hash']})
    summary = {'tests': len(tests), 'passes': sum(r['result'] == 'pass' for r in tests),
               'failures': sum(r['result'] != 'pass' for r in tests),
               'missing_glyphs': sum(int(r['missing_characters']) for r in tests),
               'raw_overfull_gt2': sum(int(r['overfull_gt2']) for r in tests),
               'raw_documents_with_overfull': sum(int(r['overfull_gt2']) > 0 for r in tests),
               'current_source_and_style_hash_mismatches': mismatches,
               'style_bundle_sha256': style_hash, 'source_files_per_form': len(files),
               'log_root': str(args.logs),
               'interpretation': 'Compilation test of all normalized raw source macros. Publication overflow, visible ink bounds, and exact PDF link coverage are independently checked on generated books.'}
    (report_dir / 'STANDARD_FINAL_SUMMARY.json').write_text(json.dumps(summary, indent=2) + '\n')
    normal, changed, errors, corpus = [], [], [], hashlib.sha256()
    for path in files:
        relative = path.relative_to(args.pages).as_posix()
        data = path.read_bytes()
        corpus.update(relative.encode() + b'\0' + data + b'\0')
        original = args.input / 'pages' / relative
        mirror = ROOT / 'pages_changed' / relative
        if data != original.read_bytes():
            changed.append(relative)
            if not mirror.exists() or mirror.read_bytes() != data:
                errors.append({'file': relative, 'problem': 'missing or mismatched changed-source mirror'})
        elif mirror.exists():
            errors.append({'file': relative, 'problem': 'unchanged source unnecessarily present in overlay'})
        text = data.decode()
        first, edits = normalize(text)
        second, again = normalize(first)
        normal.append({'file': 'pages/' + relative, 'new_edits': len(edits),
                       'changed_on_final_input': int(first != text), 'second_pass_edits': len(again),
                       'changed_on_second_pass': int(second != first)})
    extra = sorted(p.relative_to(ROOT / 'pages_changed').as_posix()
                   for p in (ROOT / 'pages_changed').rglob('*.tex')
                   if not (args.pages / p.relative_to(ROOT / 'pages_changed')).exists())
    overlay = {'changed_files': len(changed), 'errors': errors, 'extra_files': extra,
               'source_pages': len(files), 'source_corpus_sha256': corpus.hexdigest(), 'files': changed,
               'hash_method': 'SHA-256 of each sorted POSIX relative path, NUL, file bytes, NUL, concatenated for all working .tex pages'}
    (report_dir / 'SOURCE_OVERLAY_FINAL.json').write_text(json.dumps(overlay, indent=2) + '\n')
    write_tsv(report_dir / 'NORMALIZER_IDEMPOTENCE.tsv', normal)
    names = ['archive.sty', 'archive_links.lua', 'archive_walker.py', 'normalize.py', 'lint.py',
             'mark_projection.py', 'reading_layout.py', 'tex_environment.py',
             'scripts/page_projection.py', 'reports/page_projections.json',
             'reports/READING_PAGE_LAYOUT.tsv',
             'FIXES.tsv', 'NORMALIZED.tsv', 'CHANGES_EN.tsv']
    hashes = [{'file': name, 'sha256': sha((ROOT / name).read_bytes())} for name in names]
    hashes += [{'file': 'compiled archive style bundle', 'sha256': style_hash},
               {'file': 'working source corpus (see SOURCE_OVERLAY_FINAL.json for hash method)', 'sha256': corpus.hexdigest()}]
    write_tsv(report_dir / 'STANDARD_FINAL_HASHES.tsv', hashes)
    write_tsv(report_dir / 'STANDARD_CURRENT_STYLE_HASHES.tsv', hashes[:4])
    total_edits = sum(r['new_edits'] + r['changed_on_final_input'] + r['second_pass_edits'] + r['changed_on_second_pass'] for r in normal)
    print(json.dumps({'tests': len(tests), 'passes': summary['passes'], 'stale_tests': len(mismatches),
                      'changed_overlay_files': len(changed), 'overlay_errors': len(errors) + len(extra),
                      'normalizer_changes': total_edits, 'source_sha256': corpus.hexdigest(),
                      'style_bundle_sha256': style_hash}), flush=True)
    if mismatches or errors or extra or total_edits or summary['failures'] or summary['missing_glyphs']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
