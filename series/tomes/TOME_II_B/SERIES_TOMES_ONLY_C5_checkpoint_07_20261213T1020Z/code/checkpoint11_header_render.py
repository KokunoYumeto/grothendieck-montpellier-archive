"""Record the inspected pre-header sample and render the public-header revision."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import subprocess
import fitz
from PIL import Image

R = Path(__file__).resolve().parents[1]
OLD = R / 'records/layout/ch03_checkpoint11'
OUT = R / 'records/layout/ch03_checkpoint11_headers'
assert not OUT.exists()
OUT.mkdir(parents=True)
old = json.loads((OLD / 'PAGE_COMPARISON.json').read_text())
oldreview = {
    'inspected_utc': datetime.now(timezone.utc).isoformat(),
    'reviewer': '/root; TOME_II_B; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
    'scope': 'All six contact-sheet parts individually viewed. The earlier attempted three-image batch was truncated and is not counted.',
    'unique_page_inspections': 53,
    'finding': 'No visible clipping, overlap or displaced formula in this sample. Reader passage headings expose internal filenames and repository URL; subsequently repaired by passage_headers.py. This is a presentation correction, not a quotation-text change.',
    'pdfs': [{'pdf': x['edition'] + '.pdf', 'sha256': x['new_sha256'],
              'physical_pages': x['pages'], 'visually_inspected_physical_pages': x['new_rendered_pages']} for x in old['results']],
}
assert not (OLD / 'VISUAL_REVIEW_BEFORE_HEADER_REPAIR.json').exists()
(OLD / 'VISUAL_REVIEW_BEFORE_HEADER_REPAIR.json').write_text(json.dumps(oldreview, indent=2) + '\n')
results = []
for name in ['TOME', 'TOME_WITH_HIS_TEXT']:
    path = R / (name + '.pdf')
    doc = fitz.open(path)
    earlier = next(x for x in old['results'] if x['edition'] == name)
    same = []
    for number in earlier['new_rendered_pages']:
        if number > len(doc):
            continue
        prev = Image.open(OLD / name / (name + f'_p{number}.png')).convert('RGB')
        pix = doc[number - 1].get_pixmap(matrix=fitz.Matrix(1.7, 1.7), alpha=False)
        if (pix.width, pix.height) == prev.size and pix.samples == prev.tobytes():
            same.append(number)
    if name == 'TOME':
        pages = [1, 40, 80, 120, 160, 190, 228, 242, 259]
        overflows = [228]
    else:
        pages = [1, 10, 30, 40, 67, 80, 120, 122, 128, 160, 190, 231] + list(range(245, 263))
        overflows = [122, 231]
    output = OUT / name
    result = subprocess.run(['python', str(R / 'code/render_review.py'), str(path), '--pages', ','.join(map(str, pages)), '--output', str(output)], check=True, capture_output=True, text=True)
    receipt = json.loads(result.stdout)
    sheet = Image.open(output / (name + '_contact.png'))
    parts = []
    for n, y in enumerate(range(0, sheet.height, 1575), 1):
        p = output / (name + f'_contact_part{n}.png')
        sheet.crop((0, y, sheet.width, min(y + 1575, sheet.height))).save(p)
        parts.append(str(p.relative_to(R)))
    results.append({'edition': name, 'sha256': receipt['sha256'], 'pages': len(doc),
                    'new_rendered_pages': pages, 'contact_parts': parts,
                    'all_current_overflow_physical_pages': overflows,
                    'prior_inspected_pages_exactly_pixel_identical': same,
                    'comparison': 'RGB 1.7-scale byte comparison with the saved pre-header page images',
                    'render_receipt': str((output / (name + '_render.json')).relative_to(R))})
record = {'at_utc': datetime.now(timezone.utc).isoformat(), 'actor': '/root; TOME_II_B',
          'prior_inspection': str((OLD / 'VISUAL_REVIEW_BEFORE_HEADER_REPAIR.json').relative_to(R)),
          'results': results, 'visual_review': 'Pending actual inspection of all newly rendered contact parts and full-size overflow pages.'}
(OUT / 'PAGE_COMPARISON.json').write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps(record, indent=2))
