#!/usr/bin/env python3
"""Build checkpoint07 metadata exclusively from completed current evidence.

Run after c7_checkpoint07_pdf_check.py. This program does not build, inspect
images, set archive readiness, or assert completion of the mathematical tome.
"""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re

B = Path(__file__).resolve().parents[1]
D = B / 'records/build_current'
STEMS = ('TOME', 'TOME_WITH_HIS_TEXT')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def log_checks(path):
    text = path.read_text(errors='replace')
    sizes = [float(x) for x in re.findall(
        r'Overfull \\[hv]box \(([-.0-9]+)pt too (?:wide|high)\)', text)]
    return dict(overfull_sizes_pt=sizes,
                missing_characters=text.count('Missing character:'),
                undefined_references_or_citations=bool(re.search(
                    r'There were undefined (references|citations)|(?:Reference|Citation) .* undefined', text)),
                tex_errors=len(re.findall(
                    r'^! |^.*:\d+: (?:LaTeX|Package .*?) Error', text, re.M)),
                rerun_requested=bool(re.search(
                    r'Rerun to get|Label\(s\) may have changed|Please rerun', text)))


def main():
    boundary = read(B / 'records/checkpoint07_source_boundary.json')
    digest = boundary['source_manifest_sha256']
    assert boundary['checkpoint'] == 7
    editions = {}
    for stem in STEMS:
        report = read(D / f'checkpoint07_{stem}_lua.json')
        assert report['checkpoint'] == 7 and report['engine'] == 'lua'
        assert report['build_success'] and report['source_hashes_unchanged']
        assert report['source_manifest_sha256'] == digest
        assert all(c['exit_code'] == 0 for c in report['commands'])
        assert sha(B / (stem + '.pdf')) == report['pdf_sha256']
        assert sha(B / (stem + '.log')) == report['log_sha256']
        report['normalized_log_checks'] = log_checks(B / (stem + '.log'))
        report['engine_header'] = (B / (stem + '.log')).read_text(errors='replace').splitlines()[0]
        report['completed_canonical_files'] = {
            stem + '.' + ext: dict(sha256=sha(B / (stem + '.' + ext)),
                                   bytes=(B / (stem + '.' + ext)).stat().st_size)
            for ext in ('pdf', 'log', 'aux', 'bbl', 'blg', 'toc', 'out')}
        editions[stem] = report

    compatibility = read(D / 'checkpoint07_TOME_pdftex.json')
    assert compatibility['checkpoint'] == 7 and compatibility['engine'] == 'pdftex'
    assert compatibility['build_success'] and compatibility['source_hashes_unchanged']
    assert compatibility['source_manifest_sha256'] == digest
    assert all(c['exit_code'] == 0 for c in compatibility['commands'])
    compatibility_path = B / 'records/pdflatex_compatibility.log'
    assert sha(compatibility_path) == compatibility['log_sha256']
    compatibility.update(log='records/pdflatex_compatibility.log',
                         retained_log_matches_report=True,
                         normalized_log_checks=log_checks(compatibility_path))

    checks = read(B / 'records/current_pdf_checks.json')
    assert checks['checkpoint'] == 7
    assert checks['source_manifest_sha256'] == digest
    for stem in STEMS:
        assert checks[stem]['pdf_sha256'] == editions[stem]['pdf_sha256']
    assert checks['library_locator_count'] == 750
    manifest = read(D / 'checkpoint07_render_manifest.json')
    assert all(item['pdf_sha256'] == editions[Path(item['pdf']).stem]['pdf_sha256']
               for item in manifest)
    source_matches = all((B / name).is_file() and sha(B / name) == expected
                         for name, expected in boundary['source_hashes'].items())
    assert source_matches
    clean = all(not (any(x > 2 for x in r['normalized_log_checks']['overfull_sizes_pt'])
                         or r['normalized_log_checks']['missing_characters']
                         or r['normalized_log_checks']['undefined_references_or_citations']
                         or r['normalized_log_checks']['tex_errors']
                         or r['normalized_log_checks']['rerun_requested'])
                for r in editions.values())
    edge_pass = all(checks[stem]['flagged_lines'] == 0 for stem in STEMS)
    empty_pass = all(not checks[stem]['empty_pages'] for stem in STEMS)
    result = dict(
        run='SERIES_BOOK_VI_C7', checkpoint=7,
        recorded_at_utc=datetime.now(timezone.utc).isoformat(),
        engine='LuaHBTeX 1.18; LuaLaTeX format',
        his_passages='Existing adopted files retained; no fill_his regeneration.',
        source_boundary_utc=boundary['source_boundary_utc'],
        source_manifest_sha256=digest,
        source_record='records/checkpoint07_source_boundary.json',
        original_decisions=boundary['original_decisions'],
        new_numbered_statements=boundary['new_numbered_statements'],
        editions=editions, pdftex_compatibility=compatibility,
        build_success=True, lua_typesetting_log_gate=clean,
        source_hashes_still_match_boundary=source_matches,
        typesetting_repair=(
            'Two filename wraps repaired before the initial boundary. The first '
            'Lua production exposed a 14.23346 pt long Tor-profile display; the '
            'corresponding pdfTeX warning was 9.94525 pt. Root split that numbered '
            'display across two lines without changing its mathematics, retained '
            'the initial attempt, and restarted production at the corrected boundary.'),
        restart_record='records/checkpoint07_layout_restart.json',
        filename_repair_record='records/checkpoint07_filename_repairs.json',
        pdf_edge_gate=edge_pass,
        pdf_edge_status=('Every extracted line in both checkpoint07 canonical PDFs '
                         'measured against the modal right edge plus 4 pt.'),
        empty_page_gate=empty_pass,
        library_locator_gate=dict(expected=750,
                                  mapped=checks['mapped_locator_count'],
                                  missing=checks['missing_library_labels'],
                                  edition_number_mismatches=checks['edition_number_mismatches']),
        measurement_program='code/c7_checkpoint07_pdf_check.py',
        measurement_summary={stem: {k: checks[stem][k] for k in (
            'pdf_sha256', 'pages', 'lines', 'modal_right_edge_pt',
            'maximum_right_end_pt', 'flagged_lines', 'empty_pages',
            'rendered_pages', 'new_proof_ranges')} for stem in STEMS},
        visual_sample_pass=None,
        visual_scope='Contact sheets rendered; actual root image inspection pending.',
        visual_receipt='records/checkpoint07_visual_review.json',
        visual_render_manifest='records/build_current/checkpoint07_render_manifest.json',
        rendered_sample_pages=sum(len(checks[stem]['rendered_pages']) for stem in STEMS),
        rendered_contact_sheets=len(manifest),
        completion='The unchanged canonical checker has not yet been rerun for checkpoint07.')
    target = B / 'records/current_build.json'
    temp = target.with_suffix('.json.tmp')
    temp.write_text(json.dumps(result, indent=2) + '\n')
    temp.replace(target)
    print(json.dumps({k: result[k] for k in (
        'checkpoint', 'recorded_at_utc', 'source_boundary_utc',
        'source_manifest_sha256', 'build_success', 'lua_typesetting_log_gate',
        'pdf_edge_gate', 'empty_page_gate', 'library_locator_gate',
        'rendered_sample_pages', 'rendered_contact_sheets', 'visual_scope')}, indent=2))


if __name__ == '__main__':
    main()
