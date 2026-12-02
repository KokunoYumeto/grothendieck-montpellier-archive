#!/usr/bin/env python3
"""Receipt-gated ledger of actual final PDF visual inspections.

This utility never treats rendering as viewing. A reviewer explicitly records
the contact sheets and full-size pages after inspecting their image output.
It does not change sources, styles, or PDFs.
"""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
REPORT = OUT / 'reports/VISUAL_REVIEW_FINAL_other.json'
MARKDOWN = REPORT.with_suffix('.md')
TARGETS = [f'AR149_{x}' for x in ('EN_full', 'EN_reading', 'FR_complet', 'FR_lecture')]
TARGETS += [f'AR156-45_{x}' for x in ('EN_full', 'EN_reading', 'FR_complet', 'FR_lecture')]
TARGETS += ['AR156-3_FR_lecture', 'AR156-3_FR_complet']


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def eligible(edition):
    start = datetime.fromisoformat(json.loads((OUT / 'reports/FINAL_BUILD_PLAN.json').read_text())['started_utc'])
    candidates = []
    for path in (OUT / 'reports/compile_receipts').glob(edition + '_*.json'):
        receipt = json.loads(path.read_text())
        if datetime.fromisoformat(receipt['started_utc']) >= start:
            candidates.append((path, receipt))
    if not candidates:
        return None, ['no receipt from the final build window']
    path, receipt = max(candidates, key=lambda x: x[1]['started_utc'])
    problems = []
    if receipt['passes'] != 2 or receipt['exit_code'] != 0:
        problems.append('receipt is not a successful two-pass build')
    for name, digest in receipt['input_sha256'].items():
        if sha(OUT / name) != digest:
            problems.append(name + ': input hash differs')
    if sha(OUT / (edition + '.pdf')) != receipt.get('pdf_sha256'):
        problems.append('PDF hash differs')
    return {'receipt_path': str(path.relative_to(OUT)), **receipt}, problems


def read_report():
    if REPORT.exists():
        return json.loads(REPORT.read_text())
    return {'reviewer': 'translation_other', 'scope': TARGETS,
            'method': 'Receipt-gated final PDF images: each selected page viewed on a contact sheet; dense diagrams, repairs, and key front/back matter additionally viewed at full render size. Automated link/log/ink audits are separate.',
            'editions': {}}


def write_report(data):
    data['updated_utc'] = now()
    REPORT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    lines = ['# Final visual review — other tranche', '', data['method'], '',
             'Only successful two-pass receipts from the final build window, with matching current TeX/style/PDF hashes, qualify for this review. Rendering alone is never recorded as inspection.', '',
             '| Edition | PDF pages | Selected pages viewed | Full-size pages viewed | Status |',
             '|---|---:|---:|---:|---|']
    for edition in TARGETS:
        row = data['editions'].get(edition)
        if not row:
            lines.append(f'| {edition} | — | — | — | Pending eligible build |')
            continue
        lines.append(f"| {edition} | {row['physical_pages']} | {len(row['physical_pages_viewed'])}/{len(row['selected_pages'])} | {len(row['full_size_pages_viewed'])} | {row['status']} |")
    for edition in TARGETS:
        row = data['editions'].get(edition)
        if not row:
            continue
        lines += ['', '## ' + edition, '',
                  '- PDF SHA-256: `' + row['pdf_sha256'] + '`.',
                  '- Qualifying receipt: `' + row['compile_receipt']['receipt_path'] + '`.',
                  '- Physical pages actually viewed: ' + ', '.join(map(str, row['physical_pages_viewed'])) + '.',
                  '- Full-size views: ' + ', '.join(map(str, row['full_size_pages_viewed'])) + '.',
                  '- Render directory: `' + row['render_directory'] + '`.', '']
        if row['findings']:
            for finding in row['findings']:
                lines.append('- ' + finding)
        else:
            lines.append('Visual inspection is in progress; no conclusion recorded yet.')
    if data.get('superseded_editions'):
        lines += ['', '## Superseded visual evidence', '']
        for row in data['superseded_editions']:
            lines.append('- ' + row['edition'] + ': `' + row['review_file'] + '`; PDF SHA-256 `' + row['pdf_sha256'] + '`. ' + row['reason'])
    lines += ['', 'The JSON records the page-to-source mapping, selection reasons, render hashes, contact-sheet coverage, explicit full-size views, receipt hashes, and the final PDF hash check. The inspection is a visual sample including every local repair span and continuation selected by the shared rendering script; it is not a claim that every physical page was visually inspected.', '']
    MARKDOWN.write_text('\n'.join(lines))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action', choices=['ready', 'init', 'record', 'finish'])
    ap.add_argument('edition', nargs='?')
    ap.add_argument('--contact', nargs='*', type=int, default=[])
    ap.add_argument('--full', nargs='*', type=int, default=[])
    ap.add_argument('--finding', action='append', default=[])
    args = ap.parse_args()
    if args.action == 'ready':
        for edition in TARGETS:
            receipt, problems = eligible(edition)
            print(edition, 'READY' if not problems else '; '.join(problems))
        return
    assert args.edition in TARGETS, args.edition
    receipt, problems = eligible(args.edition)
    assert not problems, problems
    data = read_report()
    plan = json.loads((OUT / 'reports/visual_plan' / (args.edition + '.json')).read_text())
    assert plan['pdf_sha256'] == receipt['pdf_sha256'], 'render plan is stale'
    if args.action == 'init':
        previous = data['editions'].get(args.edition)
        assert not previous or previous['pdf_sha256'] == plan['pdf_sha256'], 'explicitly archive stale review before replacement'
        if not previous:
            data['editions'][args.edition] = {
                'edition': args.edition, 'pdf_sha256': plan['pdf_sha256'],
                'compile_receipt': receipt, 'receipt_hashes_verified_utc': now(),
                'physical_pages': plan['physical_pages'], 'dpi': plan['dpi'],
                'selected_pages': plan['pages'], 'render_directory': f"renders/final/{args.edition}",
                'contact_sheets_viewed': [], 'full_size_pages_viewed': [],
                'physical_pages_viewed': [], 'findings': [], 'status': 'Visual inspection in progress'}
    else:
        row = data['editions'][args.edition]
        assert row['pdf_sha256'] == receipt['pdf_sha256'], 'review PDF changed'
        if args.action == 'record':
            for number in args.contact:
                sheet = plan['contact_sheets'][number - 1]
                assert (OUT / sheet['image']).is_file()
                if not any(x['image'] == sheet['image'] for x in row['contact_sheets_viewed']):
                    row['contact_sheets_viewed'].append({**sheet, 'image_sha256': sha(OUT / sheet['image']), 'actually_viewed_utc': now()})
            selected = {x['physical_page'] for x in plan['pages']}
            assert set(args.full) <= selected, 'full-size page not in rendered selection'
            row['full_size_pages_viewed'] = sorted(set(row['full_size_pages_viewed']) | set(args.full))
            viewed = set(row['full_size_pages_viewed'])
            for sheet in row['contact_sheets_viewed']:
                viewed.update(sheet['physical_pages'])
            row['physical_pages_viewed'] = sorted(viewed)
            row['findings'].extend(args.finding)
        else:
            assert set(row['physical_pages_viewed']) == {x['physical_page'] for x in plan['pages']}, 'selected pages still unviewed'
            assert 2 in row['full_size_pages_viewed'], 'guide on physical page 2 requires a full-size view'
            row['findings'].extend(args.finding)
            assert row['findings'], 'write actual findings before completing'
            row['status'] = 'Visual review complete'
            row['final_pdf_sha256_verified'] = sha(OUT / (args.edition + '.pdf'))
            row['completed_utc'] = now()
    write_report(data)
    print(args.action, args.edition)


if __name__ == '__main__':
    main()
