#!/usr/bin/env python3
"""Transfer visual evidence only when the delivered rendered image is byte-identical.

The new PDF is separately hash-checked against its new review plan. Matching
file names or unchanged page numbers alone never establish visual identity.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

def rows(path):
    with path.open(encoding='utf-8', newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--previous', type=Path, required=True)
parser.add_argument('--current', type=Path, required=True)
parser.add_argument('--pdf-dir', type=Path, required=True)
parser.add_argument('--output', type=Path, required=True)
parser.add_argument('--pdf', action='append', help='Limit transfer to this PDF stem; repeat as needed.')
args = parser.parse_args()
evidence = []
for plan_path in sorted(args.current.glob('*_review_plan.tsv')):
    if args.pdf and plan_path.name.removesuffix('_review_plan.tsv') not in args.pdf:
        continue
    old_path = args.previous / plan_path.name
    if not old_path.exists():
        continue
    stem = plan_path.name.removesuffix('_review_plan.tsv')
    pdf = args.pdf_dir / (stem + '.pdf')
    pdf_hash = sha(pdf)
    old = {row['physical_page']: row for row in rows(old_path)}
    current = rows(plan_path)
    for row in current:
        if row['pdf_sha256'] != pdf_hash:
            raise ValueError('Stale current review plan: ' + stem)
        prior = old.get(row['physical_page'])
        if not prior or prior.get('viewed', '').lower() != 'yes':
            continue
        if prior.get('review_status', '').startswith('needs_'):
            continue
        if prior.get('review_status', '').upper().startswith('BLOCK'):
            continue
        if prior.get('finding', '').startswith('DEFECT'):
            continue
        if prior.get('finding', '').upper().startswith('BLOCK'):
            continue
        a, b = Path(prior['image']), Path(row['image'])
        if not a.exists() or not b.exists():
            continue
        prior_hash, current_hash = sha(a), sha(b)
        if prior_hash != current_hash:
            continue
        row['viewed'] = 'yes'
        row['reviewer'] = prior.get('reviewer', 'recorded prior reviewer')
        row['finding'] = prior.get('finding', '')
        row['review_status'] = prior.get('review_status') or 'reviewed'
        if prior.get('low_fill_classification'):
            row['low_fill_classification'] = prior['low_fill_classification']
        row['visual_evidence'] = 'Byte-identical rendered image of previously viewed page; see transfer report'
        evidence.append({'pdf': stem, 'physical_page': int(row['physical_page']),
                         'previous_pdf_sha256': prior['pdf_sha256'], 'current_pdf_sha256': pdf_hash,
                         'rendered_image_sha256': current_hash, 'previous_plan': str(old_path),
                         'current_plan': str(plan_path), 'reviewer': row['reviewer']})
    fields = list(dict.fromkeys(key for row in current for key in row))
    with plan_path.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(current)
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps({'transferred_pages': len(evidence), 'evidence': evidence}, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'transferred_pages': len(evidence)}))
