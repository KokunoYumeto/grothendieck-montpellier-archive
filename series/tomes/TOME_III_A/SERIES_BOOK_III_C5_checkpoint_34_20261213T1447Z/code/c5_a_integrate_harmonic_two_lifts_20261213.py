"""Guarded, byte-preserving admission of one complete harmonic native occurrence."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, base64, collections, csv, difflib, hashlib, io, json, os, re, tempfile

A = Path(__file__).resolve().parents[1]
D = A / 'records/C5_root/harmonic_two_lifts_integration_20261213'
P = A / 'records/C5_workers/harmonic_two_lifts_monograph_proposal_01'
C = A / 'records/C5_workers/harmonic_literature_comparison_native_ab_20261213'
W = A / 'records/C5_workers/all_prime_companion_monograph_proposal_01'
ACTOR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
LABEL = 'prop:aq-harmonic-two-geometric-lifts'
TARGET = 'A-6eb9678857063b65ffd8'
csv.field_size_limit(10**9)
sha = lambda b: hashlib.sha256(b).hexdigest()
now = lambda: datetime.now(timezone.utc).isoformat()
b64 = lambda b: base64.b64encode(b).decode()
dec = lambda s: base64.b64decode(s)

def write_json(path, value):
    with path.open('x') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')

def table(data):
    physical = io.StringIO(data.decode(), newline='').readlines()
    reader = csv.reader(io.StringIO(data.decode(), newline=''), delimiter='\t')
    fields = next(reader)
    previous = reader.line_num
    head = ''.join(physical[:previous]).encode()
    offset = len(head)
    rows = []
    for values in reader:
        assert len(values) == len(fields)
        raw = ''.join(physical[previous:reader.line_num]).encode()
        rows.append((dict(zip(fields, values)), offset, raw))
        offset += len(raw)
        previous = reader.line_num
    assert head + b''.join(x[2] for x in rows) == data
    return fields, rows

def serial(fields, rows):
    stream = io.StringIO(newline='')
    csv.DictWriter(stream, fields, delimiter='\t', lineterminator='\n').writerows(rows)
    return stream.getvalue().encode()

def readrows(path):
    return [row for row, _, _ in table(path.read_bytes())[1]]

def transform(data, operations):
    last = len(data) + 1
    for operation in sorted(operations, key=lambda x: x['offset'], reverse=True):
        start = operation['offset']
        old = dec(operation['before_b64'])
        assert start + len(old) <= last
        last = start
        assert data[start:start + len(old)] == old
        data = data[:start] + dec(operation['after_b64']) + data[start + len(old):]
    return data

def prepare():
    assert not (D / 'PLAN.json').exists() and not (D / 'INTEGRATION.json').exists()
    D.mkdir(parents=True, exist_ok=True)
    pins = {
        P / 'FRAGMENT_MANIFEST.json': '6db40d5ff4eafe5b7f58437ab55890a287981b049fd45d419cc49d35e2c0ebda',
        C / 'MANIFEST.json': '9e18930a3f6949cb39d071f7d3717eb1ba6a9cd873a5821830ef32874aae9423',
        A / 'records/C5_root/harmonic_two_lifts_mathematical_acceptance_20261213/ROOT_MATHEMATICAL_ACCEPTANCE.json': 'b53f463e1bce9cc9c128c8235662da8f4d122d89c4e1fe70ac978bede7791dc5',
        A / 'records/C5_root/all_prime_source_comparison_20261213/ROOT_SOURCE_COMPARISON.json': 'cc5019907abe5baba6d47c2767d06786e1bb8e13c189bd423e1b4b9bd5014341',
    }
    manifest = json.loads((P / 'FRAGMENT_MANIFEST.json').read_text())
    for item in list(manifest['active_files'].values()) + manifest['external_pins']:
        pins[Path(item['path'])] = item['sha256']
    for item in json.loads((C / 'MANIFEST.json').read_text())['files']:
        pins[C / item['name']] = item['sha256']
    pins[W / 'PROVENANCE_AI_METHOD_PROPOSED_9COL.tsv'] = sha((W / 'PROVENANCE_AI_METHOD_PROPOSED_9COL.tsv').read_bytes())
    for path, digest in pins.items():
        assert sha(path.read_bytes()) == digest, str(path)
    baselines = {
        'INVENTORY.tsv': 'fbc6d1eb5543aafee009f2ed768fc740fbe9c0c42a4af84a523f13d57e439346',
        'CHECK_EVENTS.tsv': '282b10f427388dabb4d0d28154700c4e130d3bff606739587748eae132113067',
        'PROVENANCE.tsv': 'a2ee00b690248ace116990542b65f0d6e6fe3385785f00099b710219ffeae5c3',
        'LITERATURE.tsv': '4f849ad556ed33f917c959e37af971487ae068688b5a63a798280574fa4187ab',
        'TOME_BODY.tex': '307375641b11954311cbcd65ebf1233cd187bbf441bcf3133fa586c5657218fe',
        'TOME_references.bib': '75d4074d372102a5cbad2dc1480ec94dba69188df03a674790559a90e227f9ce',
    }
    for name, digest in baselines.items():
        assert sha((A / name).read_bytes()) == digest, name
    stamp = now()
    operations = {}

    def replace(name, offset, old, new):
        path = A / name
        original = path.read_bytes() if path.exists() else b''
        assert original[offset:offset + len(old)] == old
        if name not in operations:
            operations[name] = {'before_sha256': sha(original) if path.exists() else None, 'operations': []}
        operations[name]['operations'].append({'offset': offset, 'before_b64': b64(old), 'after_b64': b64(new)})

    def append(name, value):
        original = (A / name).read_bytes()
        replace(name, len(original), b'', value.encode() if isinstance(value, str) else value)

    def append_rows(name, rows):
        fields, _ = table((A / name).read_bytes())
        assert all(set(row) == set(fields) for row in rows)
        append(name, serial(fields, rows))

    original_body = (P / 'HARMONIC_TWO_GEOMETRIC_LIFTS_PROPOSED_v2.tex').read_text()
    assert sha(original_body.encode()) == '0a0a7411b6b3af383d11751a27574d7f7fdc9a283b803c0592ddf21749c47821'
    paragraph = (C / 'PARAGRAPH_EXACT.tex').read_text()
    assert original_body.count('\nWrite\n') == 1
    body = original_body.replace('\nWrite\n', '\n' + paragraph + '\nWrite\n')
    proof_pattern = r'\\begin\{proof\}.*?\\end\{proof\}'
    assert re.findall(proof_pattern, original_body, re.S) == re.findall(proof_pattern, body, re.S)
    body_path = 'chapters/01x_harmonic_two_geometric_lifts.tex'
    assert not (A / body_path).exists()
    replace(body_path, 0, b'', body.encode())
    (D / 'BODY_v3.tex').write_text(body)
    (D / 'BODY_V2_TO_V3.diff').write_text(''.join(difflib.unified_diff(original_body.splitlines(True), body.splitlines(True), fromfile='C_frozen_v2', tofile='root_v3')))
    bibliography = (C / 'BIB_ADDITIONS.bib').read_text()
    assert bibliography.count('  note = {Verified scope:') == 1
    bibliography_final = bibliography.replace('  note = {Verified scope:', '  annote = {Verified scope:')
    (D / 'BIB_ADDITIONS_ROOT.bib').write_text(bibliography_final)
    (D / 'BIB_NOTE_TO_ANNOTE.diff').write_text(''.join(difflib.unified_diff(bibliography.splitlines(True), bibliography_final.splitlines(True), fromfile='AB_bib', tofile='root_bib')))
    assert 'C5ATsunogaiNakamura2002' not in (A / 'TOME_references.bib').read_text()
    append('TOME_references.bib', '\n' + bibliography_final)

    patch = json.loads((P / 'NATIVE_STATEMENT_PATCH_PROPOSED.json').read_text())['patches']
    assert len(patch) == 1 and patch[0]['row_id'] == TARGET
    patch = patch[0]
    inventory = (A / 'INVENTORY.tsv').read_bytes()
    fields, rows = table(inventory)
    assert len(fields) == 22 and len(rows) == 10511
    before, offset, raw = next(x for x in rows if x[0]['row_id'] == TARGET)
    assert before['status'] == patch['status_read'] == ''
    for key in ['source_id', 'source_locator', 'source_statement', 'source_classification_as_received']:
        assert before[key] == patch[key], key
    assert sha(before['source_statement'].encode()) == patch['source_statement_sha256']
    statement = next(m.group(0) for m in re.finditer(r'\\begin\{proposition\}.*?\\end\{proposition\}', body, re.S) if '\\label{' + LABEL + '}' in m.group(0))
    assert ' '.join(statement.split()) == patch['proposed_statement']
    proposal = readrows(P / 'INVENTORY_NATIVE_PROPOSED_22COL.tsv')[0]
    for key, value in patch['proposed_field_values'].items():
        assert proposal[key] == value
    events = readrows(P / 'CHECK_EVENTS_PROPOSED_8COL.tsv')
    assert len(events) == 2
    expected_dates = ['2026-12-13T09:06:04.658880+00:00', '2026-12-13T09:22:37.894261+00:00']
    assert [x['date'] for x in events] == expected_dates
    assert [x['check_id'] for x in events] == patch['check_ids']
    for event in events:
        assert event['statement_id'] == before['source_id']
        event['statement_id'] = LABEL
        event['scope'] = event['scope'].replace(chr(92) * 2, chr(92))
        assert (A / event['record']).is_file()
    old_events = readrows(A / 'CHECK_EVENTS.tsv')
    assert len(old_events) == 288
    assert not {e['check_id'] for e in events} & {e['check_id'] for e in old_events}
    append_rows('CHECK_EVENTS.tsv', events)
    checks = json.loads(before['checks'])
    proposed_checks = json.loads(proposal['checks'])
    assert {k: v for k, v in checks.items() if k != 'this_run'} == {k: v for k, v in proposed_checks.items() if k != 'this_run'}
    assert proposed_checks['this_run'] == checks['this_run'] + readrows(P / 'CHECK_EVENTS_PROPOSED_8COL.tsv')
    checks['this_run'].extend(events)
    after_row = before.copy()
    after_row.update(patch['proposed_field_values'])
    after_row.update(statement=statement, checks=json.dumps(checks, ensure_ascii=False, separators=(',', ':')),
        place='Chapter 1; ' + body_path + '; ' + LABEL + '; pagination pending the next fully reviewed build',
        credited_to='Received and current AI method/authorship are recorded only in the AI provenance new_and_whose field. Human interfaces and comparison sources retain their separate scoped primary-source credits.',
        origin='ours')
    preserved = ['row_id', 'source', 'source_locator', 'source_id', 'id_namespace', 'kind', 'inherited_check_count', 'source_statement', 'source_classification_as_received']
    assert all(after_row[key] == before[key] for key in preserved)
    replace('INVENTORY.tsv', offset, raw, serial(fields, [after_row]))

    provenance = readrows(P / 'PROVENANCE_FINAL_PROPOSED_9COL.tsv')
    assert len(provenance) == 4
    assert provenance[1:] == readrows(A / 'records/C5_workers/01x_three_human_bindings_native_ab_20261213/PROVENANCE_HARMONIC_THREE_CHECKED_9COL.tsv')
    credit_refinements = []
    pf, pr = table((A / 'PROVENANCE.tsv').read_bytes())
    assert len(pf) == 9 and len(pr) == 190
    for old in readrows(W / 'PROVENANCE_AI_METHOD_PROPOSED_9COL.tsv'):
        match = [x for x in pr if x[0] == old]
        assert len(match) == 1
        current, position, current_raw = match[0]
        updated = current.copy()
        assert all(current[k] == '' for k in ['names', 'sources', 'locators'])
        updated['checked_by'] = ACTOR + '; documentary method/source concordance review, distinct from the conversion writer; no new mathematical CHECK'
        updated['checked_at'] = stamp
        updated['new_and_whose'] = updated['new_and_whose'].replace(chr(92) * 2, chr(92))
        replace('PROVENANCE.tsv', position, current_raw, serial(pf, [updated]))
        credit_refinements.append({'statement': current['statement'], 'changed_fields': [k for k in pf if updated[k] != current[k]], 'original_checker': current['checked_by'], 'original_checked_at': current['checked_at']})
    assert all(provenance[0][k] == '' for k in ['names', 'sources', 'locators'])
    provenance[0]['checked_by'] = ACTOR + '; documentary method/source concordance review, distinct from the conversion writer; no new mathematical CHECK'
    provenance[0]['checked_at'] = stamp
    comparison_prov = readrows(C / 'PROVENANCE_9COL.tsv')
    assert len(comparison_prov) == 1
    append_rows('PROVENANCE.tsv', provenance + comparison_prov)

    lf, lr = table((A / 'LITERATURE.tsv').read_bytes())
    assert len(lf) == 9 and len(lr) == 60
    literature_changes = []
    for delta in json.loads((P / 'LITERATURE_COMBINED_APPEND_DELTAS.json').read_text())['deltas']:
        old, position, row_raw = next(x for x in lr if x[0]['identifier'] == delta['identifier'])
        assert all(old[k] == v for k, v in delta['preserved_identity'].items())
        new = old.copy()
        for key, suffix in delta['append_fields'].items():
            assert key in ['where_used', 'how_used', 'verification', 'locator'] and suffix not in old[key]
            new[key] += suffix
        replace('LITERATURE.tsv', position, row_raw, serial(lf, [new]))
        literature_changes.append({'identifier': old['identifier'], 'changed_fields': list(delta['append_fields']), 'all_current_prefixes_preserved': True})
    comparison_lit = readrows(C / 'LITERATURE_9COL.tsv')
    assert len(comparison_lit) == 1 and comparison_lit[0]['identifier'] not in {x[0]['identifier'] for x in lr}
    append_rows('LITERATURE.tsv', comparison_lit)
    append_rows('HUMAN_ACCESS_TIERS.tsv', readrows(P / 'HUMAN_ACCESS_TIER_PROPOSED_5COL.tsv'))
    append_rows('LIBRARY_LINKS.tsv', readrows(P / 'LIBRARY_LINK_PROPOSED_6COL.tsv'))
    main = (A / 'TOME_BODY.tex').read_bytes()
    anchor = b'\\input{chapters/01w_all_odd_companions.tex}\n'
    assert main.count(anchor) == 1
    replace('TOME_BODY.tex', main.index(anchor) + len(anchor), b'', ('\\input{' + body_path + '}\n').encode())
    editorial = {'NEW_FINDINGS.md': 'NEW_FINDINGS_ADDITION.md', 'chapters/00_new_findings.tex': 'NEW_FINDINGS_ADDITION.tex', 'NOTATION.md': 'NOTATION_ADDITION.md', 'DECISIVE_STEPS.md': 'DECISIVE_STEPS_ADDITION.md'}
    for destination, source in editorial.items():
        append(destination, '\n' + (P / source).read_text())
    report = (P / 'REPORT_ADDITION.md').read_text()
    old_sentence = 'Root will bind the separately prepared fresh bibliographic comparison before final admission; this fragment makes no claim of absent literature.'
    assert report.count(old_sentence) == 1
    report = report.replace(old_sentence, 'The source-aware comparison with Tsunogai and Nakamura (2002), Section 1, Theorems 1–2, pp. 198–200, and Section 2, p. 201, is printed with its exact citation. It concerns arithmetic harmonic equations and a double cover; no harmonic transgression theorem is imported from it, and no absence or novelty claim is made.')
    append('REPORT.md', '\n' + report)
    note = '\n## Harmonic two-lifts integration\n\n' + r'One existing native occurrence, A-6eb9678857063b65ffd8, is decided by the complete printed Proposition prop:aq-harmonic-two-geometric-lifts. Its transgression is \(bc_p+B_p\delta_p\); the relative difference extends uniquely and continuously with zero arithmetic restriction. Its vanishing, the comparison with the separate harmonic frame on \(D\), and the tame square criterion remain undecided. The three stronger native statuses are unchanged.' + '\n\nThe two actual mathematical CHECK events retain their performed dates and scopes and target the printed label. The current transaction creates no additional event or independence. Three earlier AI provenance rows receive a root documentary checker distinct from the conversion writer, only their checker and check date change; their original frozen rows and reader history remain preserved. The harmonic AI credit is checked by root on the same documentary basis. Human-source readings are not transferred. Exact current literature prefixes are preserved and the new comparison is separately credited.\n\nEvidence: `records/C5_root/harmonic_two_lifts_integration_20261213/PLAN.json`; the apply receipt records the actual integration time. No chapter admission or PDF promotion occurs here.\n'
    for name in ['OPEN_DECISIONS.md', 'PROGRESS_LEDGER.md']:
        append(name, note)
    append('TOME_PLAN.md', '\n## Integrated harmonic comparison section\n\nThe complete native Proposition 152.231 and its common proof are printed in chapters/01x_harmonic_two_geometric_lifts.tex immediately after 01w. One source comparison and its bibliography entry accompany the section. All previous inputs keep their order. The stronger A-73970fbd3c0fba061651, A-ebe94fa0a0cc81bd0560 and A-73feee9e6ba74dfb9e61 remain unchanged. Pagination and PDF acceptance await the next complete build and actual page review.\n')
    previews = {}
    for name, item in operations.items():
        path = A / name
        original = path.read_bytes() if path.exists() else b''
        updated = transform(original, item['operations'])
        item.update(after_sha256=sha(updated), after_bytes=len(updated))
        previews[name] = updated
    new_rows = table(previews['INVENTORY.tsv'])[1]
    assert len(new_rows) == len(rows)
    assert sum(old[2] == new[2] for old, new in zip(rows, new_rows)) == 10510
    for old, new in zip(rows, new_rows):
        assert all(old[0][key] == new[0][key] for key in preserved)
    assert collections.Counter(x[0]['status'] for x in new_rows) == {'proved': 105, 'known, cited': 23, '': 10383}
    expected_counts = {'INVENTORY.tsv': 10511, 'CHECK_EVENTS.tsv': 290, 'PROVENANCE.tsv': 195, 'LITERATURE.tsv': 61, 'HUMAN_ACCESS_TIERS.tsv': 120, 'LIBRARY_LINKS.tsv': 39}
    for name, count in expected_counts.items():
        assert len(table(previews[name])[1]) == count, name
    assert len(re.findall(rb'\\input\{', previews['TOME_BODY.tex'])) == 26
    plan = dict(prepared_at_utc=stamp, actor=ACTOR, pins={str(path.relative_to(A)): digest for path, digest in pins.items()},
        operations=operations, native_target=TARGET, printed_label=LABEL, preserved_native_fields=preserved,
        native_changed_fields=[key for key in fields if before[key] != after_row[key]],
        events=events, event_target_normalization='Received EID mapped to the actual printed label; event dates, mathematical facts and actual LaTeX spelling preserved.',
        credit_refinements=credit_refinements, literature_changes=literature_changes,
        new_proved_entries=1, new_inventory_rows=0, new_independence=0, unchanged_other_inventory_raw_records=10510,
        source_statements_preserved=True, inherited_check_metadata_preserved=True, all_prior_this_run_checks_preserved=True,
        counts_after=dict(inventory=10511, proved=105, known_cited=23, blank=10383, CHECK=290, PROV=195, LIT=61, TIERS=120, LINKS=39, body_inputs=26),
        proof_bodies_and_statement_unchanged_from_C_v2=True, comparison_paragraph_sha256=sha(paragraph.encode()),
        root_reading_scope='The complete frozen404-line conversion, AB342, historical304–384, comparison120, control237 and report83 were fully read before the root mathematical acceptance. Current actual documentary review reads every proposed native field and inherited metadata, literal literature deltas, editorial fragments, all four AI credits, and complete body/bibliography successor diffs. The AB primary comparison reading remains AB’s own; no primary reading is transferred.',
        stronger_natives_unchanged=['A-73970fbd3c0fba061651', 'A-ebe94fa0a0cc81bd0560', 'A-73feee9e6ba74dfb9e61'])
    write_json(D / 'PLAN.json', plan)
    summary = {k: v for k, v in plan.items() if k not in ['operations', 'pins', 'events']}
    summary['files'] = {name: {'before': value['before_sha256'], 'after': value['after_sha256'], 'delta_count': len(value['operations'])} for name, value in operations.items()}
    write_json(D / 'PLAN_SUMMARY.json', summary)
    print(json.dumps({'plan': str(D / 'PLAN.json'), 'sha256': sha((D / 'PLAN.json').read_bytes()), 'files': len(operations), 'counts_after': plan['counts_after']}, indent=2))

def apply(expected):
    plan_path = D / 'PLAN.json'
    assert sha(plan_path.read_bytes()) == expected
    assert not (D / 'INTEGRATION.json').exists()
    plan = json.loads(plan_path.read_text())
    for name, digest in plan['pins'].items():
        assert sha((A / name).read_bytes()) == digest, name
    originals, updates = {}, {}
    for name, item in plan['operations'].items():
        path = A / name
        data = path.read_bytes() if path.exists() else b''
        assert (sha(data) if path.exists() else None) == item['before_sha256'], name
        originals[name] = data if path.exists() else None
        updates[name] = transform(data, item['operations'])
        assert sha(updates[name]) == item['after_sha256']

    def atomic(path, data):
        descriptor, temporary = tempfile.mkstemp(dir=path.parent, prefix='.harmonic-')
        try:
            with os.fdopen(descriptor, 'wb') as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
            os.replace(temporary, path)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)

    started, completed = now(), []
    try:
        for name, data in updates.items():
            atomic(A / name, data)
            completed.append(name)
    except BaseException:
        for name in reversed(completed):
            if originals[name] is None:
                (A / name).unlink()
            else:
                atomic(A / name, originals[name])
        raise
    for name, data in updates.items():
        assert (A / name).read_bytes() == data
    old_rows = table(originals['INVENTORY.tsv'])[1]
    new_rows = table(updates['INVENTORY.tsv'])[1]
    assert sum(old[2] == new[2] for old, new in zip(old_rows, new_rows)) == 10510
    for old, new in zip(old_rows, new_rows):
        assert all(old[0][key] == new[0][key] for key in plan['preserved_native_fields'])
    receipt = dict(actual_integrated_at_utc=started, completed_at_utc=now(), actor=ACTOR, plan_sha256=expected,
        files={name: sha(data) for name, data in updates.items()}, new_proved_entries=1, new_inventory_rows=0,
        new_independence=0, unchanged_other_inventory_raw_records=10510, source_statements_preserved=True,
        inherited_check_metadata_preserved=True, counts_after=plan['counts_after'], no_chapter_or_pdf_promotion=True)
    write_json(D / 'INTEGRATION.json', receipt)
    print(json.dumps(receipt, indent=2))
    print('receipt_sha256', sha((D / 'INTEGRATION.json').read_bytes()))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['prepare', 'apply'])
    parser.add_argument('--plan-sha256')
    args = parser.parse_args()
    if args.mode == 'prepare':
        prepare()
    else:
        assert args.plan_sha256
        apply(args.plan_sha256)
