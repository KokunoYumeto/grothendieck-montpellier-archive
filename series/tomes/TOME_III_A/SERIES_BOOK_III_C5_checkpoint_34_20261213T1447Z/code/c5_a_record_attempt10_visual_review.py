"""Record root's actual one-image-per-call inspection, after all views occurred."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json

A = Path(__file__).resolve().parents[1]
B = A / 'records/C5_A_build'
R = B / 'REVIEW_attempt10_review1'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
manifest_path = R / 'TOME/RENDER_MANIFEST.json'
assert sha(manifest_path) == '50e818f32799b991f82ca27ef3ed6a6c0a47e9111e0517221f40a8982ebe007e'
manifest = json.loads(manifest_path.read_text())
assert manifest['image_count'] == 37
assert sha(manifest['pdf']) == manifest['pdf_sha256']
notes = [
    'Title and all named method antecedents fit within the page.',
    'AI-production and dedication notice are complete and legible.',
    'Expanded abstract fits on one page, with the bounded low-central scope visible.',
    'Contents includes all three sections and legible page destinations.',
    'First page of new findings has complete readable statements and proof-page references.',
    'Continuation is legible; running header incorrectly remains CONTENTS. Nonblocking editorial reservation for the next source revision.',
    'Chapter opening, mechanism, fixed generators and first displays are legible.',
    'Schreier tables and their lower entries are fully within the page.',
    'Group convention, braid generators and all three defining relations are legible.',
    'Peripheral action and cohomological convention displays are complete.',
    'The long coordinate row (1.20) has a narrow but nonoverlapping number gap; the lemma remains clear.',
    'Integer constraints and their proof continue without clipped displays.',
    'Theorem 1.2 and shortened crossed-homomorphism heading fit cleanly.',
    'Coordinate law and determinant setup are legible.',
    'Class-two product (1.51) has a narrow but nonoverlapping equation-number gap.',
    'The symmetrized reduction (1.60) is now split cleanly into two lines.',
    'The inflation theorem and normalization lemma have complete displays and proof endings.',
    'Tree and basis tables remain legible; sparse certificate rows begin below them.',
    'All quotient certificate rows and the constants table are readable.',
    'Structural section heading and the fixed results-library links are visible.',
    'Coordinate proof and parity statement are legible.',
    'The group of order thirty-two and parity calculation fit without clipping.',
    'The transported Kummer sign and exact human-source locators are visible.',
    'Arithmetic affine-image statement and radical-degree argument are complete on the page.',
    'Arithmetic-image proof ends correctly and marked-factor theorem begins legibly.',
    'Marked-factor clauses, list and proof displays remain clear.',
    'Marked-factor proof and its exact open boundary are visible.',
    'Low-central section opening and known Lazard statement fit with complete locators.',
    'Integral Magnus coordinates and graded bases are readable.',
    'Cubic direction, historical attribution and two weight arguments are legible.',
    'Schreier-depth identities, known Artin statement and rigidity statement are complete.',
    'Pentagon derivation and the five signed coefficient matrices fit without clipping.',
    'Determinant calculation and relative-vanishing theorem are legible.',
    'The first proof ends and the full collected alternative begins without broken displays.',
    'Collected coefficient table, conclusion and bounded scope are complete.',
    'First bibliography page has readable proper-name capitalization and URLs.',
    'Bibliography continuation and final source locators are legible.'
]
assert len(notes) == 37
pages = []
for row, note in zip(manifest['images'], notes):
    assert sha(row['image']) == row['sha256']
    pages.append({**row, 'actually_viewed': True,
                  'view_mode': 'One successful full-page image tool result; no contact-sheet transfer.',
                  'finding': note})
now = datetime.now(timezone.utc).isoformat()
receipt = {
    'completed_at_utc': now,
    'identity': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root',
    'attempt': 10, 'edition': 'TOME', 'pdf': manifest['pdf'],
    'pdf_sha256': manifest['pdf_sha256'],
    'render_manifest_sha256': sha(manifest_path),
    'source_freeze_sha256': manifest['source_freeze_sha256'],
    'audit_sha256': manifest['audit_sha256'],
    'actual_images_opened_and_inspected': 37, 'pages': pages,
    'all_pages_individually_viewed': True,
    'truncated_image_results_credited': 0,
    'accepted_for_current_partial_draft': True,
    'blocking_visual_findings': [],
    'nonblocking_editorial_reservations': [
        {'physical_page': 6, 'finding': 'The continued New findings page carries the inherited CONTENTS running header.',
         'disposition': 'Correct the chapter mark in the next source revision; no claim that the current PDF is already fixed.'},
        {'physical_pages': [11, 15], 'finding': 'Narrow but disjoint equation-number gaps in (1.20) and (1.51).'}
    ],
    'whole_tome_reading_credit': False,
    'mathematical_check_or_new_independent_procedure_credit': False,
    'canonical_pdf_promotion_performed_here': False
}
out = R / 'ROOT_PUBLIC_ACTUAL_VISUAL_REVIEW.json'
with out.open('x') as f:
    json.dump(receipt, f, indent=2); f.write('\n')
resource_rows = []
for edition in ['TOME', 'TOME_WITH_HIS_TEXT']:
    p = B / f'{edition}_attempt10_BUILD.json'
    build = json.loads(p.read_text())
    resource_rows.append({'edition': edition, 'build_receipt_sha256': sha(p),
                          'before': build['resources_before'], 'after': build['resources_after']})
resource_receipt = R / 'RESOURCE_MEASUREMENTS_RECORDED.json'
resource_receipt.write_text(json.dumps({'recorded_at_utc': now, 'measurements': resource_rows}, indent=2) + '\n')
entry = ('\n\n## ' + now + ': attempt10 build resources and public visual inspection\n\n'
         'Both actual before/after build measurements, with their original timestamps, are retained in '
         '`TOME_III_A/records/C5_A_build/REVIEW_attempt10_review1/RESOURCE_MEASUREMENTS_RECORDED.json`. '
         'Both frozen builds are clean. Root has actually inspected all 37 public page images individually; '
         'one nonblocking running-header reservation is retained. This is typesetting work, not new mathematical movement.\n')
for p in [A / 'PROGRESS_LEDGER.md', A.parent / 'PROGRESS_LEDGER.md']:
    with p.open('a') as f:
        f.write(entry)
print(json.dumps({'receipt': str(out), 'sha256': sha(out), 'actual_images': 37,
                  'resource_receipt_sha256': sha(resource_receipt)}, indent=2))
