"""Bind the exact reviewed attempt17 editions and refresh pagination only."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, csv, hashlib, importlib.util, io, json, shutil, sys

sys.dont_write_bytecode = True
csv.field_size_limit(10**9)
A = Path(__file__).resolve().parents[1]
B = A / 'records/C5_A_build'
R = A / 'records/C5_root/attempt17_promotion'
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
    pins = load(A / 'records/C5_root/attempt17_INPUT_PINS.json')
    for p, h in pins.items():
        assert sha(A / p) == h, p
    freeze = load(B / 'SOURCE_FREEZE_attempt17.json')
    for p, h in freeze['source_hashes'].items():
        assert sha(A / p) == h, p
    assert freeze['source_count'] == 20
    audit = load(B / 'REVIEW_attempt17_review1/AUDIT.json')
    assert audit['automated_geometry_navigation_pass'] and not audit['blocking_findings']
    public = load(A / 'records/C5_workers/h17_human_interface_audit_20261212/pdf_attempt17_public/TOME_ACTUAL_VISUAL_REVIEW.json')
    reader = load(A / 'records/C5_workers/a_fresh/pdf_attempt17_reader/TOME_WITH_HIS_TEXT_ACTUAL_VISUAL_REVIEW.json')
    assert public['actual_visual_acceptance'] and public['actual_images_opened_and_viewed'] == 67
    assert reader['actual_visual_acceptance'] and reader['actual_images_opened_and_viewed'] == 67
    assert not public['blocking_findings'] and not reader['blocking_findings']
    assert public['mathematical_credit'] == reader['mathematical_credit'] == 0
    spec = importlib.util.spec_from_file_location('a_review', A / 'code/proposals/tome_a_minimal_v4/c5_a_pdf_review.py')
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    navs, labels, warnings, copies = {}, {}, {}, []
    for edition, visual, records in [('TOME', public, public['page_records']), ('TOME_WITH_HIS_TEXT', reader, reader['page_records'])]:
        assert sorted(x['physical_page'] for x in records) == list(range(1, 68))
        manifest_path = B / 'REVIEW_attempt17_review1' / edition / 'RENDER_MANIFEST.json'
        assert sha(manifest_path) == visual['render_manifest_sha256']
        manifest = load(manifest_path)
        images = {x['physical_page']: x for x in manifest['images']}
        assert len(images) == 67
        for x in records:
            m = images[x['physical_page']]
            assert sha(m['image']) == m['sha256'] == x['image_sha256']
            assert x['actually_viewed']
        build = load(B / f'{edition}_attempt17_BUILD.json')
        assert build['build_clean'] and build['source_unchanged_during_build']
        assert build['source_freeze_sha256'] == sha(B / 'SOURCE_FREEZE_attempt17.json')
        for support in build['support_files']:
            assert sha(support['path']) == support['sha256']
            assert Path(support['path']).stat().st_size == support['bytes']
        assert not any(build[k] for k in ['errors', 'missing_characters', 'undefined', 'rerun_requests', 'overfull', 'bibliography_warnings', 'unfrozen_local_inputs'])
        pdf = B / f'{edition}_attempt17_final.pdf'
        assert sha(pdf) == visual['pdf_sha256'] == manifest['pdf_sha256'] == build['pdf_sha256'] == audit['editions'][edition]['pdf_sha256']
        info = audit['editions'][edition]
        assert info['physical_page_count'] == 67
        assert not info['body_edge_flags'] and not info['physical_page_edge_flags'] and not info['errors']
        aux = B / f'{edition}_attempt17_support' / f'{edition}.aux'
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
        for source, dest in [(pdf, A / f'{edition}.pdf'), (B / f'{edition}_attempt17_support' / f'{edition}.log', A / f'{edition}.log')]:
            assert source.is_file() and dest.is_file()
            copies.append({'source': str(source.relative_to(A)), 'destination': dest.name, 'before_sha256': sha(dest), 'after_sha256': sha(source), 'bytes': source.stat().st_size})
    return pins, freeze, navs, labels, warnings, copies


def prepare():
    pins, freeze, navs, labels, warnings, copies = verify_inputs()
    assert not R.exists()
    assert sha(A / 'INVENTORY.tsv') == '4b8dfcde5e6a8318a08ab5b9309b528abb5fca2cb82eb0fc02b812fb84978d87'
    assert sha(A / 'LIBRARY_LINKS.tsv') == 'c8980eaddb00fb46a79838d3c7d06dc08d43f6a2d900fd979c337dfc2192d313'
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
            row['place'] = 'Chapter 1, Section 1.2; introductory occurrence proved by ' + ' and '.join(f"Theorem {b['number']} (statement p. {b['printed_page']}; proof p. {b['proofs_and_alternatives'][0]['printed_page']})" for b in bs) + ' in both attempt17 editions'
        else:
            b = binding(label)
            title = {'lem': 'Lemma', 'thm': 'Theorem', 'prop': 'Proposition', 'eq': 'Equation', 'cor': 'Corollary'}[label.split(':')[0]]
            chapter = 2 if str(b['source_file']).endswith('02_relation_IV_outer_reduction.tex') else 1
            place = f"Chapter {chapter}; {b['source_file']}; {title} {b['number']}, printed p. {b['printed_page']} (physical p. {b['physical_page']})"
            if b['proofs_and_alternatives']:
                place += '; proof anchors: ' + ', '.join(f"{q['label']} p. {q['printed_page']}" for q in b['proofs_and_alternatives'])
            row['place'] = place + ' in both attempt17 editions'
        allowed = {'place'}
        if row['row_id'] in {'A-e030cec9f35a6858d91c','A-0e85c40d5f7f0a3bd0e2','A-4a02f3ad0ddaa45f659d'}:
            row['processing_state'] = 'integrated at the exact bounded scope; compiled pagination verified in both attempt17 editions'
            allowed.add('processing_state')
        assert all(row[k] == old[k] for k in cols if k not in allowed)
        changes.append({'row_id': row['row_id'], 'before_place': old['place'], 'after_place': row['place'], 'before_processing_state':old['processing_state'], 'after_processing_state':row['processing_state']})
    assert len(rows) == 10449 and len(changes) == 34 and len(bindings) == 30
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
    audit = load(B / 'REVIEW_attempt17_review1/AUDIT.json')
    report = '\n\n## Attempt17 editions reviewed and promoted\n\nBoth editions contain 67 physical pages. The public edition was actually inspected by prompt_audit and the reader edition by chapter3_fresh. Every page has an exact image-hash view receipt. The source correction after attempt16 replaces the stale arithmetic-chapter restriction in the New findings opening; no mathematical statement changed. The actual promotion time and exact source, build, edge, navigation and visual receipts are bound in records/C5_root/attempt17_promotion/PROMOTION.json.\n'
    for edition in ('TOME','TOME_WITH_HIS_TEXT'):
        info = audit['editions'][edition]
        underfull = sum('Underfull' in w['text'] for w in warnings[edition])
        report += edition + ': ' + str(len(info['navigation'])) + ' checked label destinations, ' + str(info['internal_links_checked']) + ' checked internal links, and ' + str(underfull) + ' underfull-box warnings.\n'
    report += '\nThe reader build also retains the no-shell-escape epstopdf notice. There are no overfull boxes, undefined references, bibliography errors, missing characters, edge violations or blocking visual findings. All 34 decided inventory rows have current locations, covering 30 distinct printed anchors and the introductory occurrence; the eleven results-library bindings agree between editions. The 27 proved and seven known, cited statuses and all mathematical events remain unchanged. The native full relation IV stays unadmitted, as does the full relative-vanishing assertion. This pagination and PDF promotion adds no mathematical movement, independent procedure, chapter admission or tome completion. Previous canonical PDFs and logs are retained with their hashes.\n'
    report += '\nTwo nonblocking capitalization findings remain in bibliography titles on public physical pages 65 and 66: Nakamura and Schneps with relation numerals, and Grothendieck--Teichmuller. The public view receipt preserves them. This promotion does not claim their repair; they are reserved for the next substantive source build.\n'
    (R / 'candidate/REPORT.md').write_bytes((A / 'REPORT.md').read_bytes() + report.encode())
    finding = '\n\n## Current attempt17 pagination — ' + now + '\n\n'
    for label, b in sorted(bindings.items(), key=lambda z: (z[1]['physical_page'], z[0])):
        ps = '; '.join(f"{x['label']}: p. {x['printed_page']}" for x in b['proofs_and_alternatives'])
        finding += f"- {label}: {b['number']}, statement/equation p. {b['printed_page']}; {ps or 'no separate proof anchor'}.\n"
    finding += '\nBoth editions agree. Historical locators in earlier receipts remain unchanged. Pagination creates no new proof credit.\n'
    (R / 'candidate/NEW_FINDINGS.md').write_bytes((A / 'NEW_FINDINGS.md').read_bytes() + finding.encode())
    for name in ['INVENTORY.tsv', 'LIBRARY_LINKS.tsv', 'REPORT.md', 'NEW_FINDINGS.md']:
        copies.append({'source': str((R / 'candidate' / name).relative_to(A)), 'destination': name, 'before_sha256': sha(A / name), 'after_sha256': sha(R / 'candidate' / name), 'bytes': (R / 'candidate' / name).stat().st_size})
    unchanged = {name: sha(A / name) for name in ['CHECK_EVENTS.tsv', 'PROVENANCE.tsv', 'LITERATURE.tsv', 'HUMAN_ACCESS_TIERS.tsv']}
    plan = {'prepared_at_utc': now, 'identity': WHO, 'attempt': 17, 'pins': pins, 'source_hashes': freeze['source_hashes'], 'copies': copies, 'unchanged_registries': unchanged, 'warnings': warnings, 'inventory_place_changes': 34, 'library_link_rows': 11, 'distinct_printed_inventory_anchors': 30, 'compiled_bindings_sha256': sha(R / 'COMPILED_BINDINGS.json'), 'page_binding_changes_sha256': sha(R / 'PAGE_BINDING_CHANGES.json'), 'new_mathematical_movement': False, 'chapter_admission': False, 'whole_tome_complete': False}
    write(R / 'PLAN.json', plan)
    print(json.dumps({'plan': str(R / 'PLAN.json'), 'sha256': sha(R / 'PLAN.json'), 'copies': len(copies), 'place_changes': 34, 'printed_anchors': 30}, indent=2))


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
        temp = A / (x['destination'] + '.attempt17.tmp')
        assert not temp.exists()
        shutil.copy2(A / x['source'], temp); assert sha(temp) == x['after_sha256']
        temp.replace(A / x['destination'])
    assert all(sha(A / x['destination']) == x['after_sha256'] for x in plan['copies'])
    assert all(sha(A / p) == h for p, h in plan['source_hashes'].items())
    assert all(sha(A / p) == h for p, h in plan['unchanged_registries'].items())
    receipt = dict(plan, applied_at_utc=datetime.now(timezone.utc).isoformat(), plan_sha256=expected, driver_sha256=sha(__file__), all_after_hashes_verified=True, previous_canonical_files_retained=True, physical_pages_each=67, actual_public_views=67, actual_reader_views=67, mathematical_check_events_added=0, source_freeze_unchanged=True)
    write(R / 'PROMOTION.json', receipt)
    print(json.dumps({'promotion': str(R / 'PROMOTION.json'), 'sha256': sha(R / 'PROMOTION.json'), 'applied_at_utc': receipt['applied_at_utc'], 'all_after_hashes_verified': True}, indent=2))


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--apply-plan-sha256'); args = p.parse_args()
    apply(args.apply_plan_sha256) if args.apply_plan_sha256 else prepare()
