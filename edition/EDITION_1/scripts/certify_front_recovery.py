#!/usr/bin/env python3
"""Bind reconstructed front reports to the unchanged final publications."""
from pathlib import Path
import argparse
import datetime
import hashlib
import json


def sha(path):
    with path.open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--edition', type=Path, required=True)
    parser.add_argument('--work', type=Path, required=True)
    args = parser.parse_args()
    edition, work = args.edition.resolve(), args.work.resolve()
    folder = edition / 'reports/front_metadata'
    certificate = edition / 'reports/RECOVERY_FRONT_METADATA.json'
    assert not certificate.exists(), 'Do not overwrite an existing certificate.'
    report = json.loads((folder / 'FRONT_METADATA_FIX.json').read_text())
    identities = json.loads((folder / 'MASTER_IDENTITY_RECOVERED.json').read_text())
    old_hashes = json.loads((work / 'pre_iii_front_master_hashes.json').read_text())
    bindings = []
    for row in report['final_forms']:
        stem = row['stem']
        pdf = edition / row['pdf_path']
        master = pdf.with_suffix('.tex')
        previous = work / 'front_metadata_recovery/reference' / master.name
        assert sha(pdf) == row['pdf_sha256'] and sha(master) == row['master_sha256']
        assert sha(previous) == old_hashes[master.name]
        assert row['manuscript_and_backmatter_suffix_identical']
        assert row['body_glyph_added'] == row['body_glyph_removed'] == 0
        assert row['guide_payload_identical_after_layout_erasure']
        assert row['ordered_toc_titles_levels_destinations_identical']
        bindings.append({'pdf_path': row['pdf_path'], 'pdf_sha256': sha(pdf),
                         'master_path': str(master.relative_to(edition)), 'master_sha256': sha(master),
                         'old_master_sha256': sha(previous), 'old_master_matches_prior_hash_record': True,
                         'unchanged_suffix_sha256': row['suffix_sha256'],
                         'reference_pdf_origin': row['reference']['origin'],
                         'reference_pdf_sha256': row['reference']['reference_pdf_sha256'],
                         'body_glyph_added': 0, 'body_glyph_removed': 0})
    assert len(bindings) == 12 and len(identities['unaffected']) == 16
    for row in identities['unaffected']:
        assert sha(edition / row['path']) == row['sha256']
    files = [{'path': str(p.relative_to(edition)), 'bytes': p.stat().st_size, 'sha256': sha(p)}
             for p in sorted(folder.rglob('*')) if p.is_file()]
    scripts = ['scripts/recover_front_metadata_reports.py', 'scripts/certify_front_recovery.py']
    result = {
        'pass': True,
        'reconstructed_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'scope': 'Reconstructed missing front-metadata evidence; publications, source corpus, styles and prior final gates remain unchanged.',
        'original_report_bytes_recovered': False,
        'reconstructed_reports': files,
        'current_pdf_master_bindings': bindings,
        'old_master_identity_proof': {
            'count': 12, 'all_match': True,
            'prior_hash_record': {'path': 'reports/front_metadata/pre_iii_front_master_hashes.json',
                                  'sha256': sha(folder / 'pre_iii_front_master_hashes.json')},
            'identity_report': {'path': 'reports/front_metadata/MASTER_IDENTITY_RECOVERED.json',
                                'sha256': sha(folder / 'MASTER_IDENTITY_RECOVERED.json')},
            'recovery': 'Eight III/W masters were extracted byte-exactly from checkpoint06; four IV masters survive with the exact original predecessor PDFs. Independently, reversing only the front typography in memory reproduced all12 old hashes.'},
        'references': {'exact_original_pre_front_pdf_count': 4,
                       'checkpoint06_exact_master_reference_pdf_count': 8,
                       'all12_fresh_body_comparisons_zero': True},
        'unchanged_other_book_master_count': 16,
        'visual_recovery_owner': 'map; no visual plan or actual-view claim was created by these scripts.',
        'existing_final_gates_overwritten': False,
        'code': [{'path': p, 'sha256': sha(edition / p)} for p in scripts],
        'reproduction_commands': [
            'python edition/scripts/compare_pdf_glyphs.py --before work/front_metadata_recovery/reference --after edition/books --output edition/reports/front_metadata/recovery_glyph_comparison --stem III_EN_full --stem III_EN_reading --stem III_FR_complet --stem III_FR_lecture --stem IV_EN_full --stem IV_EN_reading --stem IV_FR_complet --stem IV_FR_lecture --stem W_EN_full --stem W_EN_reading --stem W_FR_complet --stem W_FR_lecture --jobs 2',
            'python edition/scripts/recover_front_metadata_reports.py --edition edition --work work',
            'python edition/scripts/certify_front_recovery.py --edition edition --work work'],
        'reproduction_note': 'Report constructors refuse to overwrite existing reports. Use a separate output tree to repeat the reconstruction. PDF reference origins and hashes are explicit in RECOVERY_REFERENCE_ORIGINS.json; the eight checkpoint PDFs are not called the lost immediate predecessors.'}
    certificate.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({'certificate': str(certificate), 'pass': True, 'pdfs': len(bindings),
                      'reports': len(files), 'sha256': sha(certificate)}))


if __name__ == '__main__':
    main()
