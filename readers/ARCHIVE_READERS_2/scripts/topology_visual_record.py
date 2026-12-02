#!/usr/bin/env python3
"""Record actual visual inspections separately from rendering or PDF checks."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from topology_visual_gate import EDITIONS, ready

OUT = Path(__file__).resolve().parents[1]
REPORT = OUT / 'reports/VISUAL_REVIEW_FINAL_topology.json'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def load():
    if REPORT.exists():
        return json.loads(REPORT.read_text())
    return {'schema': 1, 'reviewer': 'translation_topology', 'started_utc': now(),
            'scope': EDITIONS, 'editions': {}, 'findings': [], 'status': 'in progress',
            'method': 'Qualifying two-pass receipts and current input/PDF hashes are checked before rendering. Every selected page is actually inspected on a contact sheet. Dense diagrams and locally repaired source spans receive full-page views or detailed crops. Rendering alone is not recorded as visual inspection.'}


def save(data):
    data['updated_utc'] = now()
    REPORT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    lines = ['# Final visual review: AR148 and AR142', '',
             f"Status: **{data['status']}**. Updated {data['updated_utc']}.", '',
             data['method'], '', '| Edition | Selected pages | Contact-sheet coverage | Full-page/crop coverage | Status |',
             '|---|---:|---:|---:|---|']
    for edition in EDITIONS:
        d = data['editions'].get(edition)
        if not d:
            lines.append(f'| {edition} | — | — | — | Awaiting qualifying final build |')
            continue
        contacts = {p for v in d['views'] if v['kind'] == 'contact' for p in v['physical_pages']}
        full = {p for v in d['views'] if v['kind'] != 'contact' for p in v['physical_pages']}
        lines.append(f"| {edition} | {len(d['selected_pages'])} | {len(contacts)} | {len(full)} | {d['status']} |")
    for edition, d in data['editions'].items():
        lines += ['', f'## {edition}', '', f"PDF SHA256: `{d['pdf_sha256']}`.",
                  f"Receipt: `{d['receipt']['receipt']}`; two passes, exit code zero; started {d['receipt']['started_utc']}.",
                  f"Inputs: " + '; '.join(f'`{k}`: `{v}`' for k, v in d['receipt']['input_sha256'].items()) + '.',
                  '', 'Selected physical pages: ' + ', '.join(map(str, d['selected_pages'])) + '.', '']
        for v in d['views']:
            lines.append(f"- {v['kind']}, physical page(s) {', '.join(map(str,v['physical_pages']))}, `{v['image']}`: {v['observation']}")
    lines += ['', '## Findings', '']
    if data['findings']:
        for f in data['findings']:
            lines.append('- ' + json.dumps(f, ensure_ascii=False))
    else:
        lines.append('No defect has been recorded in the pages inspected so far. This statement does not assert completion of pending editions.')
    if data.get('retained_source_graphics'):
        lines += ['', '## Source graphics deliberately retained', '']
        for item in data['retained_source_graphics']:
            lines.append('- ' + json.dumps(item, ensure_ascii=False))
    if data.get('audit_false_positives'):
        lines += ['', '## Numerical audit dispositions', '']
        for item in data['audit_false_positives']:
            lines.append('- ' + json.dumps(item, ensure_ascii=False))
    if data.get('historical_editions'):
        lines += ['', '## Preserved review history', '',
                  'Superseded builds and inspected images remain in the JSON record and history directories. They are not counted as current final review coverage.', '']
        for item in data['historical_editions']:
            d = item.get('review', item)
            lines.append(f"- {item['edition']}: PDF `{d['pdf_sha256']}`; {len(d['selected_pages'])} selected pages; {d['status']}.")
    (OUT / 'reports/VISUAL_REVIEW_FINAL_topology.md').write_text('\n'.join(lines) + '\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='command', required=True)
    p = sub.add_parser('init'); p.add_argument('edition', choices=EDITIONS)
    p = sub.add_parser('view'); p.add_argument('edition', choices=EDITIONS)
    p.add_argument('image'); p.add_argument('--pages', required=True)
    p.add_argument('--kind', choices=['contact', 'full', 'crop'], required=True)
    p.add_argument('--note', required=True)
    p = sub.add_parser('complete'); p.add_argument('edition', choices=EDITIONS)
    sub.add_parser('finalize')
    a = ap.parse_args(); data = load()
    if a.command == 'init':
        plan, gate = ready(); g = gate[a.edition]
        assert g['ready'], g['reason']
        p = OUT / 'reports/visual_plan' / (a.edition + '.json')
        vp = json.loads(p.read_text())
        assert vp['pdf_sha256'] == sha(OUT / (a.edition + '.pdf'))
        assert a.edition not in data['editions'], 'Existing review must be archived explicitly if the build changes'
        data['editions'][a.edition] = {'status': 'in progress', 'receipt': g['receipt'],
            'build_plan_started_utc': plan['started_utc'], 'pdf_sha256': vp['pdf_sha256'],
            'visual_plan_sha256': sha(p), 'physical_pages': vp['physical_pages'],
            'selected_pages': [x['physical_page'] for x in vp['pages']],
            'local_repair_pages': [x['physical_page'] for x in vp['pages'] if any(y.startswith('local repair:') for y in x['reasons'])],
            'pages': vp['pages'], 'views': []}
    elif a.command == 'view':
        d = data['editions'][a.edition]
        assert d['pdf_sha256'] == sha(OUT / (a.edition + '.pdf')), 'PDF changed during review'
        im = OUT / a.image; assert im.is_file()
        pages = [int(x) for x in a.pages.split(',')]
        assert set(pages) <= set(d['selected_pages']), 'Additional pages must first be added to the review plan'
        d['views'].append({'inspected_utc': now(), 'kind': a.kind,
            'physical_pages': pages, 'image': str(im.relative_to(OUT)),
            'image_sha256': sha(im), 'observation': a.note})
    elif a.command == 'complete':
        d = data['editions'][a.edition]
        _, gate = ready(); assert gate[a.edition]['ready']
        assert d['pdf_sha256'] == sha(OUT / (a.edition + '.pdf'))
        contacts = {p for v in d['views'] if v['kind'] == 'contact' for p in v['physical_pages']}
        full = {p for v in d['views'] if v['kind'] != 'contact' for p in v['physical_pages']}
        assert set(d['selected_pages']) <= contacts, sorted(set(d['selected_pages']) - contacts)
        assert set(d['local_repair_pages']) <= full, sorted(set(d['local_repair_pages']) - full)
        d['status'] = 'reviewed'; d['finished_utc'] = now()
    else:
        assert set(data['editions']) == set(EDITIONS)
        _, gate = ready()
        for edition, d in data['editions'].items():
            assert d['status'] == 'reviewed'
            assert gate[edition]['ready'] and d['pdf_sha256'] == sha(OUT / (edition + '.pdf'))
        data['status'] = 'complete'; data['finished_utc'] = now()
    save(data)
    print(a.command, getattr(a, 'edition', ''), data['status'])


if __name__ == '__main__':
    main()
