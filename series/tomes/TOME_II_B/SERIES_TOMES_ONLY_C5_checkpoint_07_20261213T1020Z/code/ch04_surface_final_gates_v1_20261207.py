#!/usr/bin/env python3
"""Retain reviewed evidence and record root's actual scoped publication gates.

This program records decisions already made by the root reviewer. It does not
infer mathematical or visual validity from hashes, and it changes no masters.
"""
import hashlib
import json
import pathlib
import re
import shutil
from datetime import datetime, timezone

ROOT = pathlib.Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
WORK = ROOT.parent
PACKET = WORK / 'offline_exact_20261206/s2/post_return_20261206T2319Z/surface_master_application_v1_20261207'
RETAIN = ROOT / 'records/CH04_SURFACE_MASTER_APPLICATION_V1_20261207'
GATES = ROOT / 'records/CH04_SURFACE_FINAL_PUBLICATION_GATES_V1_20261207'
VISUAL_SOURCE = WORK / 'offline_exact_20261207/pointed_fibration_reader_visual_20261207T004241Z'
VISUAL_RETAIN = ROOT / 'records/CH04_SURFACE_READER_VISUAL_INSPECTION_V1_20261207'


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fp(p, base=ROOT):
    p = pathlib.Path(p)
    b = p.read_bytes()
    return {'path': str(p.relative_to(base)), 'bytes': len(b), 'sha256': sha(b)}


def check_file(p, expected):
    b = pathlib.Path(p).read_bytes()
    assert len(b) == expected['bytes'] and sha(b) == expected['sha256'], str(p)
    return b


def write_new(p, obj):
    p = pathlib.Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('xb') as f:
        f.write((json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode())
    return fp(p)


def retain_exact(src, dest, expected):
    assert src.is_file() and not src.is_symlink()
    raw = check_file(src, expected)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open('xb') as f:
        f.write(raw)
    shutil.copymode(src, dest)
    check_file(dest, expected)


def main():
    started = now()
    assert not RETAIN.exists() and not GATES.exists() and not VISUAL_RETAIN.exists()
    baseline = json.loads((PACKET / 'BASELINE_BINDINGS_V1.json').read_bytes())
    for path, spec in baseline['masters'].items():
        check_file(ROOT / path, spec)
    census_path = PACKET / 'RETENTION_CENSUS_PRE_GATE_V1.json'
    census_spec = {'bytes': 7281, 'sha256': '38ce79a6d6a9e7753513b7fcda6194b58e5c42a7f96716dde563a373e30292f9'}
    census = json.loads(check_file(census_path, census_spec))
    assert len(census['files_excluding_census']) == 38
    entries = census['files_excluding_census'] + [dict(path=census_path.name, **census_spec)]
    for ent in entries:
        rel = pathlib.Path(ent['path'])
        assert not rel.is_absolute() and '..' not in rel.parts
        retain_exact(PACKET / rel, RETAIN / rel, ent)
    assert sum(x['bytes'] for x in entries) == 433785
    for name, size, digest in [
        ('READER_VISUAL_INSPECTION_RECEIPT.json', 9638, '596bb514a68f3929ac9f75ed670d85996cda4307c5981cb30a40f815902e83f4'),
        ('READER_VISUAL_INSPECTION.md', 1287, '75d148c03794f39aab40f2b17f7d5b37584c5d51abf22d36dbf5fea97cee2ac1'),
    ]:
        retain_exact(VISUAL_SOURCE / name, VISUAL_RETAIN / name, {'bytes': size, 'sha256': digest})
    template = json.loads((RETAIN / 'PUBLICATION_GATES_PENDING_TEMPLATE_V3_LAYOUT1.json').read_bytes())
    for ent in template['canonical_source_files']:
        check_file(ROOT / ent['path'], ent)
    primary = ROOT / 'records/CH04_SURFACE_ZETA_PUBLIC_INSTALL_V3_20261207/ROOT_COMPLETE_READ_AND_PRIMARY_LOCATORS.json'
    installation = ROOT / 'records/CH04_SURFACE_ZETA_PUBLIC_INSTALL_V3_20261207/INSTALLATION_RECEIPT.json'
    layout_fix = ROOT / 'records/CH04_SURFACE_ZETA_LAYOUT_FIX_V1_20261207/LAYOUT_FIX_RECEIPT.json'
    math = {
        'status': 'PASS', 'actual_root_acceptance_utc': now(),
        'reviewer': '/root', 'authorship': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; no human verification.',
        'covers_printed_labels': template['mathematical']['covers_printed_labels'],
        'decision_scope': 'We accept exactly the ten currently printed statements under their printed hypotheses for this scoped master application. Chapter 4 and the whole tome remain incomplete.',
        'review_basis': [fp(primary), fp(installation), fp(layout_fix), fp(RETAIN / 'APPLICATION_SPEC_V2_LAYOUT1.json'), fp(RETAIN / 'EVIDENCE_IDENTITIES_V1.json')],
        'completed_root_reads': 'The complete pre-source first derivations, later source-informed proofs, exact arithmetic controls, exposed public-v1/v2 audits, scope addendum, physical-v3 review and layout-only delta were read by root. The prior full-read receipt records the exposure chronology; the remaining event-template slice was read before this acceptance. No fresh independent reproof is claimed at this acceptance time.',
        'mathematical_reasons': [
            'The smooth-flag sieve treats all prefixes, compatible finite jets, the corrected finite normalization, a summable medium-degree tail and a separately justified high-degree estimate. The printed range is 1 <= c <= D-1; no endpoint-curve H1 or fundamental-group consequence is claimed.',
            'Prime-to prescribed slope covers use Z times projective space, positive weight ratios, degrees congruent to 1 modulo pM, finite-jet point avoidance, connected smooth complete intersections, geometric fundamental-group and H1 inputs, and explicit Chern/Euler asymptotics. The Euler leading coefficient also has a separately retained Koszul/Hilbert derivation.',
            'The pointed-cover point-count specialization and zero-small-point specialization retain their exact quantifiers and degree restrictions.',
            'The Weil conjugate-sum descent is over the original finite field: primitive cross terms vanish, the self coefficient is nonzero, and the final finite-field norm gives the required nonzero rational-ell-adic multiple. Tate over an unassumed extension is not substituted.',
            'The prescribed-zeta criterion uses the reconstructed original-field descent and the proved numerical construction. The two current quantitative counterexamples and the finite-Taylor normalization correction are scoped to their cited inequalities; they do not purport to disprove the separate asymptotic existence theorem.',
            'Literature claims are confined to actually opened primary sources and supplied SGA2 LaTeX. Earlier internal arguments remain ours. No novelty or priority claim follows from the bounded literature search.'
        ],
        'excluded_source_rows': ['IDX-07309', 'IDX-05652'],
        'equation_label_not_a_statement_row': 'eq:ch04-flag-local-density',
        'no_new_mathematical_test_execution': True,
    }
    math_id = write_new(GATES / 'ROOT_MATHEMATICAL_ACCEPTANCE.json', math)
    build_path = ROOT / 'records/CH04_SURFACE_ZETA_DUAL_BUILD_SECOND_20261207/ACTUAL_RUNTIME_RECEIPT.json'
    build = json.loads(build_path.read_bytes())
    assert build['exit_code'] == 0
    for ent in build['generated_files']:
        check_file(ROOT / ent['path'], ent)
    render_path = ROOT / 'records/layout/ch04_surface_zeta_v1_20261207/RENDER_RECEIPT.json'
    render = json.loads(render_path.read_bytes())
    editions = {}
    for role, name in [('main', 'TOME'), ('reader', 'TOME_WITH_HIS_TEXT')]:
        entry = render['editions'][name]
        for kind in ['pdf', 'aux']:
            check_file(ROOT / f'{name}.{kind}', entry[kind])
        log = (ROOT / f'{name}.log').read_text(errors='replace')
        h = [float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)', log)]
        assert h == render['before_after_build'][name]['horizontal_overflows']
        assert not any(x > 2 for x in h)
        assert 'Overfull \\vbox' not in log and 'Missing character:' not in log
        assert 'There were undefined references' not in log and 'There were undefined citations' not in log
        observed = render['before_after_build'][name]
        assert observed['full_build_passes'] == 2 and observed['auxiliary_bytes_stable'] is True
        editions[role] = {'pdf': fp(ROOT / f'{name}.pdf'), 'aux': fp(ROOT / f'{name}.aux'), 'pages': entry['pages']}
    build_acceptance = {
        'status': 'PASS', 'actual_root_acceptance_utc': now(),
        'actual_runtime': fp(build_path), 'render_and_log_record': fp(render_path),
        'editions': editions, 'current_log_results': render['before_after_build'],
        'decision': 'The repaired second complete dual build is accepted. Both stable auxiliary files and all generated-file hashes were checked again at acceptance; no horizontal overflow exceeds 2pt and no vertical overflow, missing character or unresolved-reference warning remains.',
        'history': 'The first exit-zero dual build had four overflows above 2pt per edition. Its complete outputs remain retained and are not represented as the accepted layout.',
        'mathematical_validation_inferred_from_build': False,
    }
    build_id = write_new(GATES / 'ROOT_DUAL_BUILD_ACCEPTANCE.json', build_acceptance)
    reader = json.loads((VISUAL_RETAIN / 'READER_VISUAL_INSPECTION_RECEIPT.json').read_bytes())
    assert reader['actual_contacts_read'] == 9 and reader['selected_pages_covered'] == 52
    for name, ent in render['editions'].items():
        for contact in ent['contacts']:
            check_file(ROOT / contact['path'], contact)
    assert reader['source_render_receipt_sha256'] == sha(render_path.read_bytes())
    visual = {
        'status': 'PASS', 'actual_root_acceptance_utc': now(),
        'render_receipt': fp(render_path),
        'main_actual_root_inspection': {
            'reviewer': '/root', 'contact_sheets_read': render['editions']['TOME']['contacts'],
            'selected_pages': render['editions']['TOME']['selected_pages'],
            'observation': 'Root actually opened all nine main-edition contact sheets in three groups before the 00:45 context handover. All 50 selected pages, including every new proof page and former overflow locations, showed no blocking clipping, overlap, equation-label collision or unintended blank page.',
            'timing_limit': 'Exact individual main-image call times were not separately recorded; no reconstructed per-image timestamp is asserted. The images were read after their 00:38:56 rendering and before this actual acceptance.',
            'notes': 'The theorem continuation across printed pages 387/388 is intelligible; repaired bibliography tag-list wrapping stays in its margin. The sparse front-matter continuation is intentional content, not a blank page.'
        },
        'reader_separate_actual_inspection': fp(VISUAL_RETAIN / 'READER_VISUAL_INSPECTION_RECEIPT.json'),
        'reader_scope': 'All nine reader contact sheets, covering 52 selected pages, were actually read by the separate same-model worker. Root read that complete receipt and its limitations; root does not claim that a later truncated three-image tool response constituted an additional visual read.',
        'nonblocking_reader_notes': reader['nonblocking_visual_notes'],
        'limitations': 'Selected-page contact-sheet inspection, not a complete glyph-level review of all 541 and 546 pages. No new mathematical verification is inferred from appearance.',
        'blocking_defects_observed': [],
    }
    visual_id = write_new(GATES / 'ROOT_VISUAL_ACCEPTANCE.json', visual)
    gate = template
    gate['status'] = 'ACCEPTED'
    gate['root_approved_staging'] = True
    for role, obj, identity in [('mathematical', math, math_id), ('build', build_acceptance, build_id), ('visual', visual, visual_id)]:
        gate[role].update(status='PASS', actual_utc=obj['actual_root_acceptance_utc'], record=identity)
    gate['editions'] = editions
    gate['literature_receipts'] = [fp(primary)]
    gate['note'] = 'Actual root scoped acceptance after completed mathematical, dual-build and selected-page visual reviews. Only external full-master preparation is authorized by this gate; canonical application follows root exact-preview review. No chapter or tome completion.'
    gate['actual_gate_written_utc'] = now()
    gate_id = write_new(GATES / 'ACTUAL_PUBLICATION_GATES_V1.json', gate)
    for path, spec in baseline['masters'].items():
        check_file(ROOT / path, spec)
    receipt = {'actual_started_utc': started, 'actual_completed_utc': now(), 'status': 'PASS_RETAINED_AND_SCOPED_GATES_RECORDED', 'retained_packet_files': len(entries), 'retained_packet_bytes': sum(x['bytes'] for x in entries), 'reader_receipts_retained': 2, 'gate': gate_id, 'all_seven_master_files_unchanged': True, 'new_mathematical_test_execution': False, 'chapter4_admitted': False}
    write_new(GATES / 'RETENTION_AND_GATE_EXECUTION_RECEIPT.json', receipt)
    print(json.dumps(receipt, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
