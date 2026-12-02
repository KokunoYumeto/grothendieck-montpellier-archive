#!/usr/bin/env python3
"""Check saved review evidence, without asserting that rendering equals viewing."""
import argparse
import json
from other_final_visual import OUT, REPORT, TARGETS, eligible, now, sha


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--require-all', action='store_true')
    args = ap.parse_args()
    data = json.loads(REPORT.read_text())
    errors = []
    checked = []
    pending = []

    def check_file(relative, digest, where):
        path = OUT / relative
        if not path.is_file():
            errors.append(where + ': missing ' + relative)
        elif sha(path) != digest:
            errors.append(where + ': hash differs for ' + relative)

    def check_review(row, where):
        selected = {p['physical_page'] for p in row['selected_pages']}
        if selected != set(row['physical_pages_viewed']):
            errors.append(where + ': selected-page inspection is incomplete')
        if not set(row['full_size_pages_viewed']) <= selected:
            errors.append(where + ': full-size view is outside selection')
        for page in row['selected_pages']:
            check_file(page['render'], page['render_sha256'], where)
        for contact in row['contact_sheets_viewed']:
            check_file(contact['image'], contact['image_sha256'], where)

    for edition in TARGETS:
        row = data['editions'].get(edition)
        if not row or row['status'] != 'Visual review complete':
            pending.append(edition)
            continue
        receipt, problems = eligible(edition)
        errors.extend(edition + ': ' + p for p in problems)
        if receipt and row['pdf_sha256'] != receipt['pdf_sha256']:
            errors.append(edition + ': reviewed PDF differs from latest receipt')
        if row.get('final_pdf_sha256_verified') != row['pdf_sha256']:
            errors.append(edition + ': final review hash differs')
        check_review(row, edition)
        checked.append({'edition': edition, 'pdf_sha256': row['pdf_sha256'],
                        'selected_pages_viewed': len(row['physical_pages_viewed']),
                        'full_size_pages_viewed': len(row['full_size_pages_viewed'])})

    archived = []
    for ref in data.get('superseded_editions', []):
        row = json.loads((OUT / ref['review_file']).read_text())
        check_review(row, ref['review_file'])
        archived.append({'edition': row['edition'], 'pdf_sha256': row['pdf_sha256'],
                         'selected_pages_viewed': len(row['physical_pages_viewed'])})
    if args.require_all and pending:
        errors.append('Required final reviews are pending: ' + ', '.join(pending))
    report = {'checked_utc': now(), 'scope': 'Saved visual evidence paths, file hashes, receipt matching and explicit review coverage; this is not a new visual inspection.',
              'completed_current_reviews': checked, 'pending_current_reviews': pending,
              'superseded_reviews_preserved': archived, 'errors': errors}
    path = OUT / 'reports/VISUAL_REVIEW_FINAL_other_integrity.json'
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(len(checked), 'current reviews;', len(archived), 'superseded reviews;', len(pending), 'pending;', len(errors), 'errors')
    for error in errors:
        print(error)
    raise SystemExit(bool(errors))


if __name__ == '__main__':
    main()
