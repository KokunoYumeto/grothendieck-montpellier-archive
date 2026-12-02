#!/usr/bin/env python3
"""Package the certified release, then check every ZIP member against its manifest.

Run only after finalize_delivery_reports.py succeeds and all writers have stopped.
The final ZIP is outside this directory and never contains a checkpoint container.
"""
import csv
import hashlib
import json
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / 'reports'
DEST = ROOT.parent / 'ARCHIVE_READERS_2_FINAL.zip'
MANIFEST = ROOT / 'FILE_MANIFEST.tsv'
BOOKS = ['AR13', 'AR156-3', 'AR156-45', 'AR149', 'AR148', 'AR142', 'AR10', 'AR12']
FORMS = ['FR_lecture', 'FR_complet', 'EN_reading', 'EN_full']


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def included(path):
    rel = path.relative_to(ROOT)
    return (path.is_file() and not rel.parts[0].startswith('probe')
            and '__pycache__' not in rel.parts
            and path.suffix not in {'.aux', '.toc', '.out', '.pyc', '.zip'}
            and not path.name.endswith('.synctex.gz'))


def main():
    if DEST.exists():
        raise SystemExit('Refusing to overwrite an existing final archive.')
    validation = json.loads((REPORTS / 'FINAL_DELIVERY_VALIDATION.json').read_text())
    assert validation['passed'] and validation['editions'] == 32
    required = {'CHANGES_EN.tsv', 'TERMS_CHANGED.tsv', 'TERMS_ADDED.tsv',
                'REPORT.tsv', 'REPORT_EXCEPTIONS.md', 'CHECK_EVENTS.tsv',
                'OPEN_DECISIONS.md', 'SUSPECT_READINGS.tsv', 'EN_WRITTEN_HERE.tsv',
                'README.md', 'TYPESETTING.md', 'style.tex'}
    for book in BOOKS:
        required.update(book + '_' + lang + '_master.tex' for lang in ['FR', 'EN'])
        required.update(book + '_' + form + ext for form in FORMS for ext in ['.tex', '.pdf'])
    assert all((ROOT / name).is_file() for name in required), 'Required deliverable missing'
    english = sorted((ROOT / 'english_new').rglob('*.tex'))
    assert len(english) == 1168
    assert len(list(ROOT.glob('AR*.pdf'))) == 32
    for item in validation['books']:
        assert digest(ROOT / (item['edition'] + '.pdf')) == item['pdf_sha256']

    # Check that no unchanged attached source has slipped into the package.
    # The explicitly required complete English outputs are the sole exception.
    source = ROOT.parent / 'archive_work'
    source_index = {}
    with (source / 'MANIFEST.tsv').open(newline='') as stream:
        for row in csv.DictReader(stream, delimiter='\t'):
            source_index.setdefault(row['sha256 (16)'], []).append(row['file'])
    copies = []
    symlinks = []
    for path in sorted(ROOT.rglob('*')):
        if not included(path) or path == MANIFEST:
            continue
        rel = path.relative_to(ROOT)
        if path.is_symlink():
            symlinks.append(rel.as_posix())
        if rel.parts[0] == 'english_new':
            continue
        h = digest(path)
        for candidate in source_index.get(h[:16], []):
            if digest(source / candidate) == h:
                copies.append({'output': rel.as_posix(), 'source': candidate})
    assert not copies, ('Unchanged attached source copies', copies)
    assert not symlinks, ('Unexpected symlinks', symlinks)
    package_info = {
        'recorded_utc': datetime.now(timezone.utc).isoformat(),
        'english_pages': 1168, 'book_groups': 8, 'annotated_masters': 16,
        'edition_tex_files': 32, 'pdfs': 32,
        'required_top_level_files_present': sorted(required),
        'unchanged_attached_sources_outside_required_english': copies,
        'excluded': ['attached input package and its source directories',
                     'runtime packages', 'previous ZIP containers',
                     'disposable probe builds', 'TeX auxiliary/cache files'],
        'release_validation_sha256': digest(REPORTS / 'FINAL_DELIVERY_VALIDATION.json'),
        'manifest': 'FILE_MANIFEST.tsv',
        'manifest_scope': 'Every included regular file except the manifest itself',
        'passed': True,
    }
    (REPORTS / 'PACKAGE_CONTENTS.json').write_text(json.dumps(package_info, indent=2) + '\n')
    paths = sorted(p for p in ROOT.rglob('*') if included(p) and p != MANIFEST)
    rows = [{'path': p.relative_to(ROOT).as_posix(), 'bytes': p.stat().st_size,
             'sha256': digest(p)} for p in paths]
    with MANIFEST.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=['path', 'bytes', 'sha256'], delimiter='\t')
        writer.writeheader()
        writer.writerows(rows)
    with zipfile.ZipFile(DEST, 'x', zipfile.ZIP_DEFLATED, compresslevel=9, allowZip64=True) as archive:
        for path in paths + [MANIFEST]:
            archive.write(path, path.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(DEST) as archive:
        names = archive.namelist()
        assert len(names) == len(set(names)) == len(rows) + 1
        assert set(names) == {x['path'] for x in rows} | {'FILE_MANIFEST.tsv'}
        assert archive.testzip() is None
        assert archive.read('FILE_MANIFEST.tsv') == MANIFEST.read_bytes()
        for row in rows:
            h = hashlib.sha256()
            size = 0
            with archive.open(row['path']) as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b''):
                    h.update(block)
                    size += len(block)
            assert size == row['bytes'] and h.hexdigest() == row['sha256'], row['path']
    receipt = {'path': str(DEST), 'bytes': DEST.stat().st_size, 'sha256': digest(DEST),
               'members': len(rows) + 1, 'crc_and_all_member_hashes_verified': True,
               'file_manifest_sha256': digest(MANIFEST),
               'verified_utc': datetime.now(timezone.utc).isoformat()}
    (ROOT.parent / 'ARCHIVE_READERS_2_FINAL_receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
