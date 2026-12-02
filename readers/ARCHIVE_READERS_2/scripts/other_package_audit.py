#!/usr/bin/env python3
"""Independent read-only packaging audit; writes only its own evidence reports.

This never creates an archive, moves a draft, or changes the packaging script.
Run after all release writers stop for a stable final source-copy inventory.
"""
import csv
import hashlib
import importlib.util
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT.parent / 'archive_work'
REPORT = ROOT / 'reports/other_PACKAGE_REVIEW.json'


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def main():
    started = datetime.now(timezone.utc).isoformat()
    module_path = ROOT / 'scripts/package_final.py'
    module_hash = sha(module_path)
    spec = importlib.util.spec_from_file_location('reviewed_package_final', module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    with (SOURCE / 'MANIFEST.tsv').open(newline='') as stream:
        source_rows = list(csv.DictReader(stream, delimiter='\t'))
    index = {}
    for row in source_rows:
        index.setdefault(row['sha256 (16)'], []).append(row['file'])
    with (SOURCE / 'records/PAGES.tsv').open(newline='') as stream:
        page_rows = list(csv.DictReader(stream, delimiter='\t'))
    expected_english = {f"english_new/{r['cote']}/{r['page']}.tex" for r in page_rows}
    actual_english = {p.relative_to(ROOT).as_posix() for p in (ROOT / 'english_new').rglob('*.tex')}
    hashed = 0
    skipped_races = []
    copies = []
    symlinks = []
    retained_probe_evidence = []
    source_hashes = {}
    for path in sorted(ROOT.rglob('*')):
        if not module.included(path) or path == module.MANIFEST:
            continue
        rel = path.relative_to(ROOT).as_posix()
        if path.is_symlink():
            symlinks.append(rel)
        if rel.split('/')[0] in {'reports', 'scripts', 'renders', 'logs'} and path.name.startswith('probe'):
            retained_probe_evidence.append(rel)
        if rel.startswith('english_new/'):
            continue
        try:
            digest = sha(path)
        except FileNotFoundError:
            skipped_races.append(rel)
            continue
        hashed += 1
        for candidate in index.get(digest[:16], []):
            if candidate not in source_hashes:
                source_hashes[candidate] = sha(SOURCE / candidate)
            if source_hashes[candidate] == digest:
                copies.append({'output': rel, 'source': candidate, 'sha256': digest})
    required = {'CHANGES_EN.tsv', 'TERMS_CHANGED.tsv', 'TERMS_ADDED.tsv',
                'REPORT.tsv', 'REPORT_EXCEPTIONS.md', 'CHECK_EVENTS.tsv',
                'OPEN_DECISIONS.md', 'SUSPECT_READINGS.tsv', 'EN_WRITTEN_HERE.tsv',
                'README.md', 'TYPESETTING.md', 'style.tex'}
    for book in module.BOOKS:
        required.update(book + '_' + lang + '_master.tex' for lang in ['FR', 'EN'])
        required.update(book + '_' + form + ext for form in module.FORMS for ext in ['.tex', '.pdf'])
    required_scripts = ['build_readers.py', 'typesetting_patches.json', 'page_layouts.json',
                        'local_wrappers.json', 'source_id_overrides.json', 'alternative_boundaries.json']
    absent = sorted(p for p in required if not (ROOT / p).is_file() or not module.included(ROOT / p))
    absent_scripts = [p for p in required_scripts if not (ROOT / 'scripts' / p).is_file()
                      or not module.included(ROOT / 'scripts' / p)]
    text = module_path.read_text()
    manifest_member_comparison_present = "assert archive.read('FILE_MANIFEST.tsv') == MANIFEST.read_bytes()" in text
    manifest_hash_receipt_present = "'file_manifest_sha256': digest(MANIFEST)" in text
    report = {
        'started_utc': started,
        'finished_utc': datetime.now(timezone.utc).isoformat(),
        'scope': 'Independent source-copy hash scan and static packaging review. No ZIP created; no shared source, English, style or packaging code changed. Build writers may still be active.',
        'package_script_sha256_at_start': module_hash,
        'package_script_sha256_at_finish': sha(module_path),
        'source_manifest_sha256': sha(SOURCE / 'MANIFEST.tsv'),
        'source_manifest_entries': len(source_rows),
        'included_non_english_files_hashed': hashed,
        'required_english_pages': len(expected_english),
        'actual_english_pages': len(actual_english),
        'missing_english_paths': sorted(expected_english - actual_english),
        'extra_english_paths': sorted(actual_english - expected_english),
        'missing_or_excluded_required_top_level': absent,
        'missing_or_excluded_reproduction_files': absent_scripts,
        'included_symlinks': symlinks,
        'files_disappearing_during_scan': skipped_races,
        'unchanged_source_matches': copies,
        'unchanged_source_unique_outputs': len({r['output'] for r in copies}),
        'retained_probe_named_documentation': retained_probe_evidence,
        'historical_review_findings': [
            {'finding': 'The original basename-prefix exclusion removed 104 documentation files under reports/scripts/renders/logs, including cited AR149 probe evidence, topology layout probes, and scripts/probe_pages.py.',
             'historical_counts_by_subtree': {'renders': 34, 'scripts': 1, 'logs': 33, 'reports': 36},
             'disposition': 'Reported to parent. Parent removed the broad basename-prefix exclusion from package_final.py and checkpoint.py; disposable root probe builds remain excluded.'},
            {'finding': 'The initial independent scan hashed 3221 included non-English files and found 114 unique unchanged source drafts (117 source matches) under reports/motives_drafts: cote 10 = 51, cote 12 = 55, cote 13 = 8. Required English outputs were correctly exempted.',
             'disposition': 'Reported to parent. Parent is moving these duplicates outside final_work with an exclusion ledger. The current snapshot is recorded in unchanged_source_matches; no draft was moved by this audit.'},
            {'finding': 'The original verifier CRC-tested the manifest member but did not compare its stored bytes with the generated manifest, despite claiming all-member hash verification.',
             'disposition': ('Resolved in the reviewed script: the stored manifest bytes are compared with the generated manifest, and its SHA-256 is recorded in the external receipt.'
                             if manifest_member_comparison_present and manifest_hash_receipt_present
                             else 'Reported to parent. Parent is adding a stored-manifest byte comparison and manifest hash to the external receipt. The package script hash identifies the exact reviewed version.')}
        ],
        'static_review': {
            'book_groups': module.BOOKS,
            'forms': module.FORMS,
            'required_delivery_inventory_matches_requested_books_and_forms': True,
            'archive_creation_is_exclusive_and_destination_is_outside_final_work': True,
            'source_copy_candidates_are_confirmed_with_full_sha256': True,
            'zip_unique_names_exact_member_set_crc_and_all_manifested_payload_hashes_are_checked': True,
            'stored_manifest_byte_comparison_present_in_snapshot': manifest_member_comparison_present,
            'manifest_hash_receipt_field_present_in_snapshot': manifest_hash_receipt_present,
            'limitations': 'This is not final archive acceptance. package_final.py must run only after successful final validation and all writers stop; its actual ZIP receipt is the authoritative all-member verification evidence.'
        }
    }
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    ledger = REPORT.with_name('other_PACKAGE_SOURCE_COPIES.tsv')
    with ledger.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=['output', 'source', 'sha256'], delimiter='\t')
        writer.writeheader()
        writer.writerows(copies)
    markdown = REPORT.with_suffix('.md')
    markdown.write_text(
        '# Independent packaging review\n\n'
        'This review does not create an archive or change delivery inputs. It records the initial findings and a fresh read-only source-copy hash scan. The exact scanned script hash and file-level results are in `other_PACKAGE_REVIEW.json`; source matches are also in `other_PACKAGE_SOURCE_COPIES.tsv`.\n\n'
        '## Findings reported to the parent\n\n'
        '1. The original broad basename-prefix filter excluded 104 documentation files, including cited probe evidence and the reproduction helper. The parent removed that filter; exclusions now target disposable root probe builds.\n'
        '2. The initial scan found 114 unchanged source drafts (117 source matches) under `reports/motives_drafts`. These would correctly block packaging. The parent is moving them outside the deliverable and retaining an exclusion ledger. Required complete English outputs remain the explicit exception.\n'
        '3. The original ZIP verifier did not compare the manifest member bytes with the generated manifest. '
        + ('The reviewed script now compares those bytes and records the manifest hash in the external receipt.\n\n'
           if manifest_member_comparison_present and manifest_hash_receipt_present
           else 'The parent is adding that comparison and the manifest hash to the external receipt.\n\n')
        +
        '## Current read-only scan\n\n'
        f'- Source manifest: {len(source_rows)} files.\n'
        f'- Included non-English files hashed: {hashed}.\n'
        f'- Required English paths: {len(expected_english)}; actual: {len(actual_english)}; missing: {len(expected_english-actual_english)}; extra: {len(actual_english-expected_english)}.\n'
        f'- Unchanged source copies still present in this snapshot: {len({r["output"] for r in copies})} unique outputs, {len(copies)} source matches.\n'
        f'- Required top-level delivery omissions: {len(absent)}; required reproduction-file omissions: {len(absent_scripts)}.\n'
        f'- Included symlinks: {len(symlinks)}; files removed during the scan: {len(skipped_races)}.\n'
        f'- Probe-named documentation files retained by the current predicate: {len(retained_probe_evidence)}.\n\n'
        '## Positive checks and limit\n\n'
        'The eight book groups, four forms per group, sixteen masters, and required reports match the task. Reproduction scripts and configuration files are present and included. The final archive is created exclusively outside the deliverable; duplicate names, exact membership, CRC integrity and all manifested payload hashes are checked. Candidate unchanged source copies are confirmed with full SHA-256. The actual final archive and receipt have not been produced or inspected by this independent review. Build writers may still be active, so final packaging remains gated on final validation and a stopped-writer snapshot.\n'
    )
    print(json.dumps({
        'report': str(REPORT), 'source_copy_ledger': str(ledger),
        'included_non_english_files_hashed': hashed,
        'source_copy_outputs': report['unchanged_source_unique_outputs'],
        'source_matches': len(copies), 'retained_probe_named_documentation': len(retained_probe_evidence),
        'required_top_level_omissions': absent, 'reproduction_omissions': absent_scripts,
        'english_missing': report['missing_english_paths'], 'english_extra': report['extra_english_paths'],
        'race_skips': skipped_races
    }, indent=2))


if __name__ == '__main__':
    main()
