"""Prepare and apply the single-native GF1 integration with byte-preserving guards."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import collections
import csv
import difflib
import hashlib
import io
import json
import os
import re
import tempfile

A = Path(__file__).resolve().parents[1]
D = A / 'records/C5_root/gf1_integration_20261213'
TARGET = 'A-a633cad0530bcc29b320'
LABEL = 'prop:aq-normalized-GF1-from-dyadic'
BODY = 'chapters/01y_normalized_harmonic_braid.tex'
ACTOR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
csv.field_size_limit(10**9)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def dump(path, value):
    with path.open('x') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')


def table(data):
    physical = io.StringIO(data.decode(), newline='').readlines()
    reader = csv.reader(io.StringIO(data.decode(), newline=''), delimiter='\t')
    fields = next(reader)
    previous = reader.line_num
    header = ''.join(physical[:previous]).encode()
    records = []
    for values in reader:
        assert len(values) == len(fields)
        raw = ''.join(physical[previous:reader.line_num]).encode()
        records.append((dict(zip(fields, values)), raw))
        previous = reader.line_num
    assert header + b''.join(raw for _, raw in records) == data
    return fields, header, records


def serialize(fields, rows):
    out = io.StringIO(newline='')
    csv.DictWriter(out, fields, delimiter='\t', lineterminator='\n').writerows(rows)
    return out.getvalue().encode()


def prepare():
    assert not (D / 'PLAN.json').exists()
    payload_path = D / 'PAYLOAD.json'
    payload = json.loads(payload_path.read_text())
    assert payload['native_row'] == TARGET
    for name, pin in payload['pins'].items():
        assert digest((A / name).read_bytes()) == pin, name
    baseline = {
        'INVENTORY.tsv': '54a0096840ca66baa0e8b2e741af8faf4d5be18ca9b4acb947383eed9f294417',
        'CHECK_EVENTS.tsv': '72e18c5f03c665f822d036e900a18da5800ad423d125a855a49b3ead42032fdf',
        'PROVENANCE.tsv': '588b103c2be6a8423893de06d11b44a258708081acb8ce3621bec5331614c9d7',
        'LITERATURE.tsv': 'fa140a6d283a82710afcfc6226887023a413a1b83d496397b1fd1738f48c007c',
        'HUMAN_ACCESS_TIERS.tsv': '3ea599af9d4ac9a7e8ce8a17f7ff33afb18fd58c827405c4492f6c4954e0dc8b',
        'LIBRARY_LINKS.tsv': '7aaa5b4f31cae1168cd557a41f5cafb1383a1537d2e8063f673d789170e035c2',
        'TOME_BODY.tex': '813cd52142491a6a3b037134d23b7ebee4e848849096b58d60747fb20bffb137',
    }
    for name, pin in baseline.items():
        assert digest((A / name).read_bytes()) == pin, name
    old, new = {}, {}

    def get(name):
        if name not in old:
            old[name] = (A / name).read_bytes() if (A / name).exists() else None
            new[name] = old[name] or b''
        return new[name]

    def append(name, data):
        new[name] = get(name) + (data.encode() if isinstance(data, str) else data)

    def append_rows(name, rows):
        fields, _, _ = table(get(name))
        assert all(set(row) == set(fields) for row in rows)
        append(name, serialize(fields, rows))

    body = (D / 'BODY_PROPOSED.tex').read_text()
    assert digest(body.encode()) == payload['body_sha256']
    assert not (A / BODY).exists()
    get(BODY)
    new[BODY] = body.encode()
    statements = re.findall(r'\\begin\{proposition\}.*?\\end\{proposition\}', body, re.S)
    assert len(statements) == 1 and '\\label{' + LABEL + '}' in statements[0]
    statement = statements[0]
    events = payload['events']
    assert len(events) == 2 and len({row['check_id'] for row in events}) == 2
    assert all(row['statement_id'] == LABEL and (A / row['record']).is_file() for row in events)
    old_events = table(get('CHECK_EVENTS.tsv'))[2]
    assert len(old_events) == 290
    assert not {r['check_id'] for r in events} & {r['check_id'] for r, _ in old_events}
    append_rows('CHECK_EVENTS.tsv', events)
    fields, header, rows = table(get('INVENTORY.tsv'))
    inventory_fields = list(fields)
    assert len(fields) == 22 and len(rows) == 10511
    index = next(i for i, (r, _) in enumerate(rows) if r['row_id'] == TARGET)
    before = rows[index][0]
    assert before['status'] == '' and before['processing_state'] == 'unprocessed'
    assert before['source_id'] == 'E:GT_AFTER_H17:prop:normalized-GF1-from-dyadic'
    checks = json.loads(before['checks'])
    assert checks['this_run'] == []
    checks['this_run'].extend(events)
    after = before.copy()
    after.update(payload['native_fields'])
    after.update(statement=statement, checks=json.dumps(checks, ensure_ascii=False, separators=(',', ':')),
                 place='Chapter 1; ' + BODY + '; ' + LABEL + '; pagination pending the next fully reviewed build',
                 printed_label=LABEL, status='proved', origin='ours',
                 processing_state='Complete scoped native GF1 decision integrated; pagination pending the next fully reviewed build; no chapter admission.')
    preserved = ['row_id', 'source', 'source_locator', 'source_id', 'id_namespace', 'kind',
                 'inherited_check_count', 'source_statement', 'source_classification_as_received']
    assert all(after[key] == before[key] for key in preserved)
    new['INVENTORY.tsv'] = header + b''.join(serialize(fields, [after]) if i == index else raw
                                            for i, (_, raw) in enumerate(rows))
    _, _, compared = table(new['INVENTORY.tsv'])
    assert sum(a[1] == b[1] for a, b in zip(rows, compared)) == 10510
    assert all(all(a[0][k] == b[0][k] for k in preserved) for a, b in zip(rows, compared))
    assert collections.Counter(r['status'] for r, _ in compared) == {'proved': 106, 'known, cited': 23, '': 10382}
    append_rows('PROVENANCE.tsv', payload['provenance_rows'])
    append_rows('HUMAN_ACCESS_TIERS.tsv', payload['tier_rows'])
    append_rows('LIBRARY_LINKS.tsv', payload['link_rows'])
    fields, header, literature = table(get('LITERATURE.tsv'))
    deltas = payload['literature_deltas']
    assert set(deltas) <= {r['identifier'] for r, _ in literature}
    updated = []
    for row, raw in literature:
        if row['identifier'] not in deltas:
            updated.append(raw)
            continue
        changed = row.copy()
        for key, suffix in deltas[row['identifier']].items():
            assert key in ['where_used', 'how_used', 'verification', 'locator']
            assert suffix and suffix not in row[key]
            changed[key] += suffix
        updated.append(serialize(fields, [changed]))
    new['LITERATURE.tsv'] = header + b''.join(updated)
    anchor = b'\\input{chapters/01x_harmonic_two_geometric_lifts.tex}\n'
    main = get('TOME_BODY.tex')
    assert main.count(anchor) == 1
    new['TOME_BODY.tex'] = main.replace(anchor, anchor + ('\\input{' + BODY + '}\n').encode())
    for name, text in payload['editorial_appends'].items():
        assert text not in get(name).decode()
        append(name, '\n' + text)
    counts = {'INVENTORY.tsv': 10511, 'CHECK_EVENTS.tsv': 292, 'PROVENANCE.tsv': 195 + len(payload['provenance_rows']),
              'LITERATURE.tsv': 61, 'HUMAN_ACCESS_TIERS.tsv': 121, 'LIBRARY_LINKS.tsv': 40}
    for name, count in counts.items():
        assert len(table(new[name])[2]) == count
    assert len(re.findall(rb'\\input\{', new['TOME_BODY.tex'])) == 27
    files = {}
    for name, data in new.items():
        stage = D / 'staged' / name
        stage.parent.mkdir(parents=True, exist_ok=True)
        with stage.open('xb') as handle:
            handle.write(data)
        if old[name] is not None:
            backup = D / 'before' / name
            backup.parent.mkdir(parents=True, exist_ok=True)
            with backup.open('xb') as handle:
                handle.write(old[name])
        diff = ''.join(difflib.unified_diff((old[name] or b'').decode().splitlines(True),
                                          data.decode().splitlines(True), fromfile='before/' + name, tofile='after/' + name))
        (D / (name.replace('/', '__') + '.diff')).write_text(diff)
        files[name] = {'before_sha256': digest(old[name]) if old[name] is not None else None,
                       'after_sha256': digest(data), 'after_bytes': len(data)}
    plan = {'prepared_at_utc': now(), 'actor': ACTOR, 'payload_sha256': digest(payload_path.read_bytes()),
            'pins': payload['pins'], 'files': files, 'native_row': TARGET, 'printed_label': LABEL,
            'preserved_native_fields': preserved, 'native_changed_fields': [k for k in inventory_fields if before[k] != after[k]],
            'counts_after': {'inventory': 10511, 'proved': 106, 'known_cited': 23, 'blank': 10382,
                             'CHECK': 292, 'PROV': counts['PROVENANCE.tsv'], 'LIT': 61, 'TIERS': 121, 'LINKS': 40, 'body_inputs': 27},
            'unchanged_other_inventory_raw_records': 10510, 'new_independence': 0,
            'new_whole_native_decisions': 1, 'stronger_harmonic_natives_unchanged': payload['stronger_harmonic_natives_unchanged']}
    dump(D / 'PLAN.json', plan)
    print(json.dumps(plan, ensure_ascii=False, indent=2))
    print('PLAN_SHA256', digest((D / 'PLAN.json').read_bytes()))


def atomic(path, data):
    fd, temp = tempfile.mkstemp(dir=path.parent, prefix='.gf1-')
    try:
        with os.fdopen(fd, 'wb') as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def apply(expected):
    plan_path = D / 'PLAN.json'
    assert digest(plan_path.read_bytes()) == expected
    assert not (D / 'INTEGRATION.json').exists()
    plan = json.loads(plan_path.read_text())
    assert digest((D / 'PAYLOAD.json').read_bytes()) == plan['payload_sha256']
    for name, pin in plan['pins'].items():
        assert digest((A / name).read_bytes()) == pin, name
    originals, updates = {}, {}
    for name, item in plan['files'].items():
        data = (A / name).read_bytes() if (A / name).exists() else None
        assert (digest(data) if data is not None else None) == item['before_sha256'], name
        updated = (D / 'staged' / name).read_bytes()
        assert digest(updated) == item['after_sha256'], name
        originals[name], updates[name] = data, updated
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
    old_rows, new_rows = table(originals['INVENTORY.tsv'])[2], table(updates['INVENTORY.tsv'])[2]
    assert sum(a[1] == b[1] for a, b in zip(old_rows, new_rows)) == 10510
    for a, b in zip(old_rows, new_rows):
        assert all(a[0][k] == b[0][k] for k in plan['preserved_native_fields'])
    receipt = {'actual_integrated_at_utc': started, 'completed_at_utc': now(), 'actor': ACTOR,
               'plan_sha256': expected, 'files': {n: digest(b) for n, b in updates.items()},
               'counts_after': plan['counts_after'], 'unchanged_other_inventory_raw_records': 10510,
               'source_statements_and_inherited_metadata_preserved': True, 'new_independence': 0,
               'new_whole_native_decisions': 1, 'no_chapter_admission_or_pdf_promotion': True}
    dump(D / 'INTEGRATION.json', receipt)
    print(json.dumps(receipt, indent=2))
    print('RECEIPT_SHA256', digest((D / 'INTEGRATION.json').read_bytes()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['prepare', 'apply'])
    parser.add_argument('--plan-sha256')
    arguments = parser.parse_args()
    if arguments.mode == 'prepare':
        prepare()
    else:
        assert arguments.plan_sha256
        apply(arguments.plan_sha256)
