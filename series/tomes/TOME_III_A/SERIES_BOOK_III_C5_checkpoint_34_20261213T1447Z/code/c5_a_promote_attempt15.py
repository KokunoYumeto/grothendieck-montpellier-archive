"""Bind the exact reviewed attempt15 editions and refresh pagination only."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, csv, hashlib, importlib.util, io, json, shutil, sys

sys.dont_write_bytecode = True
csv.field_size_limit(10**9)
A = Path(__file__).resolve().parents[1]
B = A / 'records/C5_A_build'
R = A / 'records/C5_root/attempt15_promotion'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_text())
write = lambda p, x: Path(p).write_text(json.dumps(x, indent=2) + '\n')


def tsv_read(path):
    with path.open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)


def tsv_bytes(cols, rows):
    s = io.StringIO(newline='')
    w = csv.DictWriter(s, fieldnames=cols, delimiter='\t', lineterminator='\n')
    w.writeheader(); w.writerows(rows)
    return s.getvalue().encode()


def verify_inputs():
    pins = {
        'records/C5_A_build/SOURCE_FREEZE_attempt15.json': '1a8cccf86cb86f01ea334f0a010f3dbb0de1c1e27eb544f22c7b98241b86c0eb',
        'records/C5_A_build/REVIEW_attempt15_review1/AUDIT.json': '46ae023073ff04a0a90555708800768cc263d4e3f261b2786310c35d5483e5dc',
        'records/C5_workers/a_fresh/pdf_attempt15/TOME_ACTUAL_VISUAL_REVIEW.json': 'c34bf7f2d7851a612a97c46dd08adce2663b9e87ff2cb232e54eab4f20375b80',
        'records/C5_A_build/REVIEW_attempt15_review1/ROOT_HIS_ACTUAL_VIEWS.json': 'd957f92c276a5a9183989aed2e33550a8d36d19d822cdb562434b87e42938376',
        'records/C5_A_build/TOME_attempt15_BUILD.json': '209d2b99ef60b4e96308f8e1867062262e9b48e73bc92530f9116807f5f20c43',
        'records/C5_A_build/TOME_WITH_HIS_TEXT_attempt15_BUILD.json': '81843ade7a047ab1702476dd908cc2524443c99bcdd135466155a26416773658',
        'code/proposals/tome_a_minimal_v4/c5_a_pdf_review.py': '3c6f96d523a7595fe4ce436ac5bc551c31689c4f6658f138f01cdac279df99f4',
    }
    for p, h in pins.items():
        assert sha(A / p) == h, p
    freeze = load(B / 'SOURCE_FREEZE_attempt15.json')
    for p, h in freeze['source_hashes'].items():
        assert sha(A / p) == h, p
    assert freeze['source_count'] == 19
    audit = load(B / 'REVIEW_attempt15_review1/AUDIT.json')
    assert audit['automated_geometry_navigation_pass'] and not audit['blocking_findings']
    public = load(A / 'records/C5_workers/a_fresh/pdf_attempt15/TOME_ACTUAL_VISUAL_REVIEW.json')
    reader = load(B / 'REVIEW_attempt15_review1/ROOT_HIS_ACTUAL_VIEWS.json')
    assert public['actual_visual_acceptance'] and public['actual_images_opened_and_viewed'] == 61
    assert reader['complete'] and len(reader['viewed']) == 61
    assert not public['blocking_findings'] and not reader['blocking_findings']
    assert public['mathematical_credit'] == reader['mathematical_reading_credit'] == 0
    spec = importlib.util.spec_from_file_location('a_review', A / 'code/proposals/tome_a_minimal_v4/c5_a_pdf_review.py')
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    navs, labels, warnings, copies = {}, {}, {}, []
    for edition, visual, records in [('TOME', public, public['page_records']), ('TOME_WITH_HIS_TEXT', reader, reader['viewed'])]:
        assert sorted(x['physical_page'] for x in records) == list(range(1, 62))
        manifest_path = B / 'REVIEW_attempt15_review1' / edition / 'RENDER_MANIFEST.json'
        assert sha(manifest_path) == visual['render_manifest_sha256']
        manifest = load(manifest_path)
        images = {x['physical_page']: x for x in manifest['images']}
        assert len(images) == 61
        for x in records:
            m = images[x['physical_page']]
            assert sha(m['image']) == m['sha256'] == x['image_sha256']
            if edition == 'TOME':
                assert x['actually_viewed']
        build = load(B / f'{edition}_attempt15_BUILD.json')
        assert build['build_clean'] and build['source_unchanged_during_build']
        assert build['source_freeze_sha256'] == sha(B / 'SOURCE_FREEZE_attempt15.json')
        for support in build['support_files']:
            assert sha(support['path']) == support['sha256']
            assert Path(support['path']).stat().st_size == support['bytes']
        assert not any(build[k] for k in ['errors', 'missing_characters', 'undefined', 'rerun_requests', 'overfull', 'bibliography_warnings', 'unfrozen_local_inputs'])
        pdf = B / f'{edition}_attempt15_final.pdf'
        assert sha(pdf) == visual['pdf_sha256'] == manifest['pdf_sha256'] == build['pdf_sha256'] == audit['editions'][edition]['pdf_sha256']
        info = audit['editions'][edition]
        assert info['physical_page_count'] == 61
        assert not info['body_edge_flags'] and not info['physical_page_edge_flags'] and not info['errors']
        aux = B / f'{edition}_attempt15_support' / f'{edition}.aux'
        assert sha(aux) == info['aux_sha256']
        parsed, duplicates = mod.aux_labels(aux.read_text())
        assert not duplicates
        labels[edition] = parsed
        navs[edition] = {x['label']: x for x in info['navigation']}
        for label, x in navs[edition].items():
            assert x['valid']
            for key in ['number', 'printed_page', 'destination']:
                assert parsed[label][key] == x[key], (edition, label, key)
        warnings[edition] = build['warnings']
        for source, dest in [(pdf, A / f'{edition}.pdf'), (B / f'{edition}_attempt15_support' / f'{edition}.log', A / f'{edition}.log')]:
            assert source.is_file() and dest.is_file()
            copies.append({'source': str(source.relative_to(A)), 'destination': dest.name, 'before_sha256': sha(dest), 'after_sha256': sha(source), 'bytes': source.stat().st_size})
    return pins, freeze, navs, labels, warnings, copies


def prepare():
    pins, freeze, navs, labels, warnings, copies = verify_inputs()
    assert not R.exists()
    assert sha(A / 'INVENTORY.tsv') == '3a73fc61b5aa8039fdd473e4da77a6b7769a8d393203eff5cd66dfde441c7d53'
    assert sha(A / 'LIBRARY_LINKS.tsv') == '2ee04dd2980d24eb9210ff105d61ba89409afa47e7b44446be6a72985803de06'
    cols, rows = tsv_read(A / 'INVENTORY.tsv')
    bindings, changes = {}, []

    def binding(label):
        x = navs['TOME'][label]
        y = navs['TOME_WITH_HIS_TEXT'][label]
        for key in ['number', 'printed_page', 'physical_page', 'source_file']:
            assert x.get(key) == y.get(key), (label, key)
        proofs = []
        for k, v in navs['TOME'].items():
            if k.startswith(label + ':proof') or k == label + ':alternative':
                other = navs['TOME_WITH_HIS_TEXT'][k]
                assert (v['printed_page'], v['physical_page']) == (other['printed_page'], other['physical_page'])
                scope = 'conditional supplementary argument; additional modular hypothesis retained' if k.endswith(':proof-distribution-conditional') else 'printed proof or alternative at its stated scope'
                proofs.append({'label': k, 'printed_page': v['printed_page'], 'physical_page': v['physical_page'], 'scope': scope})
        b = {'label': label, 'kind': x['kind'], 'number': x['number'], 'printed_page': x['printed_page'], 'physical_page': x['physical_page'], 'source_file': x.get('source_file'), 'proofs_and_alternatives': proofs}
        bindings[label] = b
        return b

    for row in rows:
        if row['status'] not in ['proved', 'known, cited']:
            continue
        old = row.copy(); label = row['printed_label']
        if label == 'not printed':
            assert row['row_id'] == 'A-ec87817c84b0596faf73'
            bs = [binding(x) for x in ['thm:aq-arithmetic-affine-quotient', 'thm:aq-marked-abelian-quotient']]
            row['place'] = 'Chapter 1, Section 1.2; introductory occurrence proved by ' + ' and '.join(f"Theorem {b['number']} (statement p. {b['printed_page']}; proof p. {b['proofs_and_alternatives'][0]['printed_page']})" for b in bs) + ' in both attempt15 editions'
        else:
            b = binding(label)
            title = {'lem': 'Lemma', 'thm': 'Theorem', 'prop': 'Proposition', 'eq': 'Equation'}[label.split(':')[0]]
            place = f"Chapter 1; {b['source_file']}; {title} {b['number']}, printed p. {b['printed_page']} (physical p. {b['physical_page']})"
            if b['proofs_and_alternatives']:
                place += '; proof anchors: ' + ', '.join(f"{q['label']} p. {q['printed_page']}" for q in b['proofs_and_alternatives'])
            row['place'] = place + ' in both attempt15 editions'
        assert all(row[k] == old[k] for k in cols if k != 'place')
        changes.append({'row_id': row['row_id'], 'before_place': old['place'], 'after_place': row['place']})
    assert len(rows) == 10446 and len(changes) == 31 and len(bindings) == 27
    lcols, links = tsv_read(A / 'LIBRARY_LINKS.tsv'); link_changes = []
    for row in links:
        old = row.copy(); b = binding(row['label'])
        row['theorem_number'], row['page'] = b['number'], b['printed_page']
        assert all(row[k] == old[k] for k in lcols if k not in ['theorem_number', 'page'])
        link_changes.append({'before': old, 'after': row})
    assert len(links) == 11
    R.mkdir(parents=True); (R / 'candidate').mkdir(); (R / 'before').mkdir()
    (R / 'candidate/INVENTORY.tsv').write_bytes(tsv_bytes(cols, rows))
    (R / 'candidate/LIBRARY_LINKS.tsv').write_bytes(tsv_bytes(lcols, links))
    write(R / 'PAGE_BINDING_CHANGES.json', {'inventory': changes, 'library_links': link_changes})
    write(R / 'COMPILED_BINDINGS.json', bindings)
    now = datetime.now(timezone.utc).isoformat()
    report = '\n\n## Attempt15 editions reviewed and promoted\n\nBoth editions contain 61 physical pages. The public edition was actually inspected by a_fresh; the reader edition by root. Every page was viewed, including fresh successful views after the explicitly uncredited truncated batches. The actual promotion time and exact build, edge, navigation and visual receipts are bound in records/C5_root/attempt15_promotion/PROMOTION.json. Each edition has 302 checked label destinations and 337 checked internal links. Six underfull-box warnings remain in each build; the reader build also records the existing no-shell-escape epstopdf notice. There are no overfull boxes, undefined references, bibliography errors, missing characters, edge violations or blocking visual findings.\n\nCurrent inventory place fields and the eleven results-library number/page bindings are refreshed from both auxiliary files. All 27 distinct printed inventory anchors, their available proof and alternative anchors, and the introductory structural occurrence are reconciled. The 25 proved and six known, cited statuses, all received fields and all mathematical check events remain unchanged. The cubic conditional hypothesis and the full relative-vanishing boundary are retained. This promotion adds no mathematical movement, independent procedure, chapter admission, full-tome reading or completion claim. The previous canonical PDFs and logs are retained with their hashes.\n'
    (R / 'candidate/REPORT.md').write_bytes((A / 'REPORT.md').read_bytes() + report.encode())
    finding = '\n\n## Current attempt15 pagination — ' + now + '\n\n'
    for label, b in sorted(bindings.items(), key=lambda z: (z[1]['physical_page'], z[0])):
        ps = '; '.join(f"{x['label']}: p. {x['printed_page']}" for x in b['proofs_and_alternatives'])
        finding += f"- {label}: {b['number']}, statement/equation p. {b['printed_page']}; {ps or 'no separate proof anchor'}.\n"
    finding += '\nBoth editions agree. Historical locators in earlier receipts remain unchanged. Pagination creates no new proof credit.\n'
    (R / 'candidate/NEW_FINDINGS.md').write_bytes((A / 'NEW_FINDINGS.md').read_bytes() + finding.encode())
    for name in ['INVENTORY.tsv', 'LIBRARY_LINKS.tsv', 'REPORT.md', 'NEW_FINDINGS.md']:
        copies.append({'source': str((R / 'candidate' / name).relative_to(A)), 'destination': name, 'before_sha256': sha(A / name), 'after_sha256': sha(R / 'candidate' / name), 'bytes': (R / 'candidate' / name).stat().st_size})
    unchanged = {name: sha(A / name) for name in ['CHECK_EVENTS.tsv', 'PROVENANCE.tsv', 'LITERATURE.tsv', 'HUMAN_ACCESS_TIERS.tsv']}
    plan = {'prepared_at_utc': now, 'identity': WHO, 'attempt': 15, 'pins': pins, 'source_hashes': freeze['source_hashes'], 'copies': copies, 'unchanged_registries': unchanged, 'warnings': warnings, 'inventory_place_changes': 31, 'library_link_rows': 11, 'distinct_printed_inventory_anchors': 27, 'compiled_bindings_sha256': sha(R / 'COMPILED_BINDINGS.json'), 'page_binding_changes_sha256': sha(R / 'PAGE_BINDING_CHANGES.json'), 'new_mathematical_movement': False, 'chapter_admission': False, 'whole_tome_complete': False}
    write(R / 'PLAN.json', plan)
    print(json.dumps({'plan': str(R / 'PLAN.json'), 'sha256': sha(R / 'PLAN.json'), 'copies': len(copies), 'place_changes': 31, 'printed_anchors': 27}, indent=2))


def apply(expected):
    assert sha(R / 'PLAN.json') == expected
    plan = load(R / 'PLAN.json'); verify_inputs()
    assert not (R / 'PROMOTION.json').exists()
    for name, h in plan['unchanged_registries'].items():
        assert sha(A / name) == h
    for x in plan['copies']:
        assert sha(A / x['source']) == x['after_sha256'] and sha(A / x['destination']) == x['before_sha256']
    for x in plan['copies']:
        shutil.copy2(A / x['destination'], R / 'before' / x['destination'])
        assert sha(R / 'before' / x['destination']) == x['before_sha256']
    for x in plan['copies']:
        temp = A / (x['destination'] + '.attempt15.tmp')
        assert not temp.exists()
        shutil.copy2(A / x['source'], temp); assert sha(temp) == x['after_sha256']
        temp.replace(A / x['destination'])
    assert all(sha(A / x['destination']) == x['after_sha256'] for x in plan['copies'])
    assert all(sha(A / p) == h for p, h in plan['source_hashes'].items())
    assert all(sha(A / p) == h for p, h in plan['unchanged_registries'].items())
    receipt = dict(plan, applied_at_utc=datetime.now(timezone.utc).isoformat(), plan_sha256=expected, driver_sha256=sha(__file__), all_after_hashes_verified=True, previous_canonical_files_retained=True, physical_pages_each=61, actual_public_views=61, actual_reader_views=61, mathematical_check_events_added=0, source_freeze_unchanged=True)
    write(R / 'PROMOTION.json', receipt)
    print(json.dumps({'promotion': str(R / 'PROMOTION.json'), 'sha256': sha(R / 'PROMOTION.json'), 'applied_at_utc': receipt['applied_at_utc'], 'all_after_hashes_verified': True}, indent=2))


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--apply-plan-sha256'); args = p.parse_args()
    apply(args.apply_plan_sha256) if args.apply_plan_sha256 else prepare()
