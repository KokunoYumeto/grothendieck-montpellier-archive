#!/usr/bin/env python3
"""Root-authorized compiled locator update; no inventory or check-event mutation."""
import csv
import hashlib
import io
import json
import re
from datetime import datetime, timezone
from pathlib import Path

T = Path(__file__).resolve().parents[1]
S = T.parent / 'source/index'
H = lambda b: hashlib.sha256(b).hexdigest()

def table(p):
    with p.open(newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        return reader.fieldnames, list(reader)

def encoded(fields, rows):
    f = io.StringIO(newline='')
    w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return f.getvalue().encode()

before = {p: (T / p).read_bytes() for p in
          ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'records/INVENTORY_AMENDMENTS.jsonl', 'LIBRARY_LINKS.tsv']}
fields, links = table(T / 'LIBRARY_LINKS.tsv')
_, inventory = table(T / 'INVENTORY.tsv')
_, catalogue_rows = table(S / 'LIBRARY.tsv')
catalogue = {r['eid']: r for r in catalogue_rows}
units = {}
unit_lines = {}
for n, line in enumerate((S / 'LIBRARY_UNITS.jsonl').open(), 1):
    u = json.loads(line)
    assert u['id'] not in units
    units[u['id']] = u
    unit_lines[u['id']] = n

aux_bytes = (T / 'TOME.aux').read_bytes()
aux = aux_bytes.decode()
actual = {}
for label, number, page in re.findall(r'\\newlabel\{([^}]+)\}\{\{([^{}]*)\}\{([^{}]*)\}', aux):
    assert label not in actual, label
    actual[label] = (number, page)

specs = [
    ('E:VOL_III_A_MOTIVES:lem-height-finitefield-tau', 'cor:finite-field-usual-tau'),
    ('E:VOL_III_A_MOTIVES_papers:lem-height-finitefield-tau', 'cor:finite-field-usual-tau'),
    ('E:VOL_III_A_MOTIVES:prop-morphic-adequate-relations', 'prop:albanese-product-kernels'),
]
added = []
for eid, label in specs:
    if not any(r['eid'] == eid and r['label'] == label for r in links):
        r = dict(eid=eid, library_number='', tome='TOME_II_B', label=label, theorem_number='', page='')
        links.append(r)
        added.append(eid)

resolutions = []
seen = set()
for r in links:
    assert (r['eid'], r['label']) not in seen
    seen.add((r['eid'], r['label']))
    original = r['eid']
    eid = original
    chain = [eid]
    while units.get(eid, {}).get('same_as'):
        assert units[eid].get('clean', {}).get('action') == 'merge', eid
        eid = units[eid]['same_as']
        assert eid not in chain, chain
        chain.append(eid)
    assert eid in catalogue and catalogue[eid]['library_number'], eid
    number = catalogue[eid]['library_number']
    if original not in added:
        assert r['library_number'] == number, (original, r['library_number'], number)
    r['library_number'] = number
    assert r['label'] in actual, r['label']
    r['theorem_number'], r['page'] = actual[r['label']]
    assert re.fullmatch(r'[0-9ivxlcdm]+', r['page'], re.I)
    resolutions.append({
        'eid': original, 'catalogue_number': catalogue[original]['library_number'],
        'surviving_eid': eid, 'survivor_number': number, 'survivor_url': catalogue[eid]['url'],
        'alias_chain': ' -> '.join(chain),
        'unit_lines': ';'.join(str(unit_lines[e]) for e in chain),
        'catalogue_survivor_field': catalogue[original]['survivor'] or 'blank in supplied catalogue',
        'resolution_basis': 'explicit same_as plus clean.action=merge' if len(chain) > 1 else 'unmerged catalogue entry',
        'printed_label': r['label'], 'theorem_number': r['theorem_number'], 'page': r['page'],
    })

want = {r['source_id'] for r in inventory if r['source_id'] in catalogue and r['printed_label'] in actual}
have = {r['eid'] for r in links}
assert not want - have, sorted(want - have)
assert not have - want, sorted(have - want)
for eid, label in specs:
    matched = [r for r in inventory if r['source_id'] == eid]
    assert len(matched) == 1 and matched[0]['printed_label'] == label

out = encoded(fields, links)
annex = encoded(list(resolutions[0]), resolutions)
at = datetime.now(timezone.utc).isoformat()
receipt = {
    'at_utc': at,
    'authorization': 'Root authorized both433.27 alias backlinks and401.6 after final dual recompilation; all existing compiled locators refreshed.',
    'scope': 'Mechanical compiled metadata and explicit existing alias resolution only; no mathematical admissions or check events.',
    'rows_before': len(table(T / 'LIBRARY_LINKS.tsv')[1]), 'rows_after': len(links),
    'added_eids': added, 'printed_numbered_eids': len(want), 'missing_printed_numbered_eids': [],
    'alias_resolution': 'The508.30 source occurrence explicitly merges into433.27 in LIBRARY_UNITS.jsonl although LIBRARY.tsv leaves survivor blank. Both backlinks use433.27; the original catalogue number is retained in the annex.',
    'before_sha256': {p: H(b) for p, b in before.items()},
    'after_sha256': {**{p: H(b) for p, b in before.items()}, 'LIBRARY_LINKS.tsv': H(out)},
    'source_sha256': {str(p.relative_to(T.parent)): H(p.read_bytes()) for p in [S / 'LIBRARY.tsv', S / 'LIBRARY_UNITS.jsonl']},
    'compiled_aux_sha256': H(aux_bytes),
    'compiled_pdf_sha256': {p.name: H(p.read_bytes()) for p in [T / 'TOME.pdf', T / 'TOME_WITH_HIS_TEXT.pdf']},
    'resolution_annex_sha256': H(annex),
    'dedicated_placements': [r for r in resolutions if r['eid'] in {x[0] for x in specs}],
    'inventory_and_events_unchanged': True,
}
for p, b in before.items():
    assert (T / p).read_bytes() == b, 'concurrent mutation: ' + p
assert (T / 'TOME.aux').read_bytes() == aux_bytes, 'concurrent rebuild'
dest = T / 'LIBRARY_LINKS.tsv'
temp = dest.with_suffix('.tmp')
temp.write_bytes(out)
temp.replace(dest)
(T / 'records/CH02_LIBRARY_BACKLINK_RESOLUTION.tsv').write_bytes(annex)
(T / 'records/CH02_LIBRARY_BACKLINK_REFRESH_RECEIPT.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
for p, b in before.items():
    if p != 'LIBRARY_LINKS.tsv':
        assert (T / p).read_bytes() == b
print(json.dumps({'rows': len(links), 'unique_printed_eids': len(want), 'added_eids': added, 'links_sha256': H(out), 'dedicated_placements': receipt['dedicated_placements']}, ensure_ascii=False, indent=2))
