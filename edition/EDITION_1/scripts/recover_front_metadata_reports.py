#!/usr/bin/env python3
"""Rebuild lost front-metadata reports from surviving, hash-bound evidence.

This does not modify publications, sources, styles, prior final gates, or visual
plans. The reconstructed reports explicitly distinguish recovery from original
bytes and distinguish the four original IV reference PDFs from checkpoint06
references for III and W.
"""
from pathlib import Path
import argparse
import csv
import datetime
import hashlib
import json
import re
import shutil

import fitz


def sha(path):
    with path.open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()


def json_read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write_json(path, value):
    if path.exists():
        raise FileExistsError('Recovery must not overwrite an existing report: ' + str(path))
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def toc_entries(path):
    rows = []
    for line in path.read_text().splitlines():
        if not line.startswith('\\contentsline'):
            continue
        i, row = len('\\contentsline'), []
        for _ in range(4):
            while line[i].isspace():
                i += 1
            assert line[i] == '{'
            start, i, depth = i + 1, i + 1, 1
            while depth:
                if line[i] == '\\':
                    i += 2
                    continue
                if line[i] == '{':
                    depth += 1
                elif line[i] == '}':
                    depth -= 1
                i += 1
            row.append(line[start:i - 1])
        rows.append(row)
    return rows


def guide_payload(text):
    front = text.split('\n\\EditionContents\n', 1)[0]
    payload = front[front.index('\\noindent\\textbf{'):]
    payload = payload.replace('\\bigskip\\noindent', '\\noindent')
    return re.sub(r'\\vspace\{[\d.]+pt\}\\noindent', lambda _: '\\noindent', payload)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--edition', type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument('--work', type=Path, required=True)
    args = ap.parse_args()
    edition, work = args.edition.resolve(), args.work.resolve()
    base = edition.parent
    output = edition / 'reports/front_metadata'
    references = work / 'front_metadata_recovery/reference'
    output.mkdir(parents=True, exist_ok=True)
    assert (edition / 'reports/CHECKPOINT_06_RESTORATION.json').exists()
    prior_hashes = json_read(work / 'pre_iii_front_master_hashes.json')
    origins = {r['stem']: r for r in json_read(work / 'front_metadata_recovery/REFERENCE_ORIGINS.json')}
    carry = {}
    for book in ('III', 'IV', 'W'):
        for row in json_read(edition / f'reports/{book}_FRONT_REVIEW_CARRY.json')['pdfs']:
            carry[row['pdf']] = row
    assert len(origins) == len(carry) == 12
    rows, manifests, identities = [], [], []
    delimiter = b'\n\\EditionContents\n'
    for stem in sorted(origins):
        origin, proof = origins[stem], carry[stem]
        old_master, master = references / (stem + '.tex'), edition / 'books' / (stem + '.tex')
        pdf = master.with_suffix('.pdf')
        assert sha(old_master) == prior_hashes[old_master.name] == origin['master_sha256']
        assert sha(pdf) == proof['new_pdf_sha256']
        old, new = old_master.read_bytes(), master.read_bytes()
        old_suffix, new_suffix = old.split(delimiter, 1)[1], new.split(delimiter, 1)[1]
        assert new_suffix.startswith(b'\\par\\endgroup\n')
        new_suffix = new_suffix[len(b'\\par\\endgroup\n'):]
        assert old_suffix == new_suffix
        old_guide, new_guide = guide_payload(old.decode()), guide_payload(new.decode())
        assert old_guide == new_guide
        old_toc, new_toc = toc_entries(references / (stem + '.toc')), toc_entries(master.with_suffix('.toc'))
        assert len(old_toc) == len(new_toc)
        assert all((a[0], a[1], a[3]) == (b[0], b[1], b[3]) for a, b in zip(old_toc, new_toc))
        numeric_deltas = sorted({int(b[2]) - int(a[2]) for a, b in zip(old_toc, new_toc)
                                 if a[2].isdigit() and b[2].isdigit()})
        glyph_path = output / 'recovery_glyph_comparison' / (stem + '.json')
        glyph = json_read(glyph_path)
        assert glyph['before']['sha256'] == origin['reference_pdf_sha256']
        assert glyph['after']['sha256'] == sha(pdf)
        assert glyph['added'] == glyph['removed'] == 0
        with fitz.open(pdf) as doc:
            page_count = len(doc)
        with fitz.open(references / (stem + '.pdf')) as doc:
            reference_pages = len(doc)
        manifest = {'stem': stem, 'pdf_path': str(pdf.relative_to(edition)), 'pdf_sha256': sha(pdf),
                    'master_sha256': sha(master), 'pages': page_count}
        manifests.append(manifest)
        identities.append({'master': master.name, 'previous_sha256': sha(old_master),
                           'current_sha256': sha(master), 'suffix_identical': True,
                           'suffix_sha256': hashlib.sha256(old_suffix).hexdigest()})
        rows.append({**manifest, 'reference': origin, 'reference_pdf_pages': reference_pages,
                     'historical_immediate_pre_front_pages_from_carry_targets': max(p['old_physical_page'] for p in proof['pages']),
                     'manuscript_and_backmatter_suffix_identical': True,
                     'suffix_sha256': hashlib.sha256(old_suffix).hexdigest(),
                     'guide_payload_identical_after_layout_erasure': True,
                     'guide_payload_sha256': hashlib.sha256(old_guide.encode()).hexdigest(),
                     'ordered_toc_titles_levels_destinations_identical': True,
                     'toc_entries': len(new_toc), 'observed_numeric_reference_deltas': numeric_deltas,
                     'body_glyph_added': 0, 'body_glyph_removed': 0,
                     'body_glyph_comparison': str(glyph_path.relative_to(edition)),
                     'body_glyph_comparison_sha256': sha(glyph_path),
                     'historical_visual_carry_report': f'reports/{stem.split("_")[0]}_FRONT_REVIEW_CARRY.json'})
    unaffected = []
    for name, expected in prior_hashes.items():
        if name.split('_')[0] in {'III', 'IV', 'W'}:
            continue
        current = edition / 'books' / name
        assert sha(current) == expected
        unaffected.append({'path': str(current.relative_to(edition)), 'sha256': expected, 'unchanged': True})
    assert len(unaffected) == 16
    profiles = list(csv.DictReader((edition / 'FRONT_LAYOUT.tsv').open(), delimiter='\t'))
    evidence_names = ['III_FRONT_REVIEW_CARRY.json', 'IV_FRONT_REVIEW_CARRY.json', 'W_FRONT_REVIEW_CARRY.json',
                      'III_FRONT_STANDARD_ACTUAL_VIEWS.json', 'IV_FRONT_STANDARD_ACTUAL_VIEWS.json',
                      'III_IV_FRONT_STANDARD_VISUAL_REVIEW.json', 'IV_FRONT_ROOT_VISUAL_REVIEW.json',
                      'W_FRONT_FINAL_VISUAL_REVIEW.json', 'FRONT_REVIEW_CARRY_GUARD_TESTS.json',
                      'FRONT_CONTENTS_TAIL_CENSUS.json', 'FINAL_FULL_GLYPH_GATE.json',
                      'CHECKPOINT_06_RESTORATION.json']
    evidence = [{'path': 'reports/' + name, 'sha256': sha(edition / 'reports' / name)} for name in evidence_names]
    compile_all = list(csv.DictReader((edition / 'books/reports/COMPILE.tsv').open(), delimiter='\t'))
    compile_rows = [r for r in compile_all if r['book'] in origins]
    assert len(compile_rows) == 12 and all(r['ok'] == 'True' and r['references_settled'] == 'True' for r in compile_rows)
    for filename, books in [('COMPILE_III_FRONT.tsv', {'III'}), ('COMPILE_IV_W_FRONT.tsv', {'IV', 'W'})]:
        path = output / filename
        assert not path.exists()
        with path.open('w', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=list(compile_rows[0]), delimiter='\t', lineterminator='\n')
            writer.writeheader()
            writer.writerows(r for r in compile_rows if r['book'].split('_')[0] in books)
    write_json(output / 'PROMOTED_ALL12_HASHES.json', {'pdfs': manifests})
    write_json(output / 'PROMOTED_III_HASHES.json', {'pdfs': [r for r in manifests if r['stem'].startswith('III_')]})
    write_json(output / 'MASTER_IDENTITY_RECOVERED.json', {'affected': identities, 'unaffected': unaffected})
    recovery = {
        'reconstructed_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'original_report_bytes_recovered': False,
        'original_front_metadata_fix_sha256_recorded_in_prior_tool_output': '90ec4e10ee6293448850266ca4a342dc7bdd414cb9fa06e44573164a6a646004',
        'lost_material': 'The former RAM-backed front_metadata reports, front-only probe directories, immediate pre-front III/W PDFs, and their original images were absent after the environment interruption.',
        'exact_recoveries': 'All12 previous master byte strings match the separately surviving pre-front master hashes. Four immediate pre-front IV PDFs survive byte-exactly. All12 final publications remain byte-exactly unchanged.',
        'alternate_references': 'For III and W, checkpoint06 PDFs have the exact previous masters but differ in PDF bytes from the immediate pre-front references. They are identified separately and are not claimed to be the lost PDFs.',
        'fresh_checks': 'Exact post-contents master suffixes, guide payloads and ordered ToC titles/destinations were rechecked. All12 fresh whole-body glyph comparisons are 0 additions and0 removals. III French checkpoint references have numeric ToC shifts of -1 or0 because their earlier pagination differs; the other references shift by -1.',
        'visual_scope': 'No visual plan was changed by this recovery script. The cited surviving historical view/carry records remain the evidence of actual inspection; rendering or hashing alone is never claimed as a new view.',
        'unchanged_final_gates': ['reports/ORPHAN_NOTE_LABEL_FINAL.json', 'reports/scaling_final/SCALING_SUMMARY.json', 'reports/FINAL_FULL_GLYPH_GATE.json'],
        'script': {'path': 'scripts/recover_front_metadata_reports.py', 'sha256': sha(Path(__file__).resolve())},
        'surviving_evidence': evidence,
    }
    report = {
        'status': 'PASS: reconstructed preservation report, with recovery provenance and independently rerun checks.',
        'recovery': recovery,
        'scope': {'books': ['III', 'IV', 'W'], 'affected_forms': 12, 'source_changes': 0, 'shared_style_changes': 0},
        'reason': 'Remove the short contents-tail leaves by locally compacting editorial front matter while preserving every guide sentence and contents entry.',
        'profiles': profiles,
        'mechanism': 'Only front metadata font sizes, leading and heading/entry gaps are changed inside a group ending before the first chapter. No resizing is used.',
        'frozen_files': [{'path': p, 'sha256': sha(edition / p)} for p in ['build_edition.py', 'FRONT_LAYOUT.tsv', 'archive.sty', 'edition-book.sty', 'scripts/compare_pdf_glyphs.py']],
        'final_forms': rows, 'unaffected_book_masters': unaffected, 'compile_results': compile_rows,
        'original_probe_status': 'The original 12 front-only probe reports and images were lost; their old bytes are not fabricated. Current exact-master, guide, ToC and body checks provide fresh preservation evidence.',
        'sample_scope': 'The builder profile selects III, IV and W only. SAMPLE was outside this change; its independently surviving final reports and unchanged publication hashes remain authoritative.',
        'limitations': ['A character multiset does not establish order, cancellation strokes or lack of overlap; source-suffix identity and surviving visual/bounds/control gates supply complementary evidence.', 'Historical actual-view records are cited as historical evidence. This recovery does not create new claims of viewing.'],
    }
    write_json(output / 'FRONT_METADATA_FIX.json', report)
    write_json(output / 'RECOVERY_REPORT.json', recovery)
    write_json(output / 'FOLIO_EXTRACTION_CORRECTION.json', {
        'reconstructed': True,
        'original_bytes_recovered': False,
        'current_helper_sha256': sha(edition / 'scripts/compare_pdf_glyphs.py'),
        'method': 'The centered bottom numeric span must equal the expected running folio (the zero-based physical page index), lie in the narrow footer geometry, and have PDF size8.8–10.5pt. This includes TeX9.5pt, which is approximately9.4645 PDF points.',
        'scope': 'Only comparison extraction changes; no publication, manuscript glyph or PDF is altered. The exact current helper survived the interruption.',
        'fresh_validation': 'All12 recovery-reference comparisons have zero manuscript-body additions/removals.'})
    (output / 'FRONT_METADATA_FIX.md').write_text(
        '# Reconstructed front-metadata preservation report\n\n'
        'The twelve final forms of Books III, IV and W remain byte-identical to the promoted publications. '
        'Their complete reading guides and contents occupy the page after the title. Book III uses9.5pt guide text '
        'and9pt contents; IV and W use9pt for both, with local leading and spacing changes and no scaling.\n\n'
        'This report was reconstructed after the RAM-backed report directory was lost. It is not presented as '
        'the original report bytes. All twelve previous masters were recovered and match the independently retained '
        'pre-front SHA256 values. The four IV reference PDFs are the exact immediate predecessors. The III/W '
        'references come from checkpoint06 and have the exact previous masters, but are explicitly distinguished '
        'from the lost immediate predecessors.\n\n'
        'Fresh checks establish identical manuscript/backmatter suffixes, identical guide payloads after removal of '
        'layout commands, and identical ordered contents titles and link destinations. Twelve whole-body glyph '
        'comparisons each show0 additions and0 removals. The sixteen other book masters remain unchanged. '
        'The surviving records of actual visual inspections and strict raster transfers are cited in the JSON. '
        'No existing final gate or visual plan was overwritten.\n', encoding='utf-8')
    for name in ('pre_iii_front_master_hashes.json', 'front_master_reconstruction_precheck.json'):
        target = output / name
        assert not target.exists()
        shutil.copyfile(work / name, target)
    print(json.dumps({'report': str(output / 'FRONT_METADATA_FIX.json'), 'forms': 12,
                      'exact_old_masters': 12, 'exact_old_pdfs': 4, 'body_comparisons_zero': 12,
                      'unaffected_book_masters': 16}))


if __name__ == '__main__':
    main()
