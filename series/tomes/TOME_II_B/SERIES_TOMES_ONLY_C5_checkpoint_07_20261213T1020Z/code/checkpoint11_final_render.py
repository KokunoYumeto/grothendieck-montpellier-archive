"""Final checkpoint11 page sample after keeping passage headings with text."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess
import fitz
from PIL import Image

R = Path(__file__).resolve().parents[1]
OUT = R / 'records/layout/ch03_checkpoint11_final'
assert not OUT.exists()
OUT.mkdir(parents=True)
prior = R / 'records/layout/ch03_checkpoint11_headers'
previous = json.loads((prior / 'PAGE_COMPARISON.json').read_text())
observed = {'at_utc': datetime.now(timezone.utc).isoformat(), 'actor': '/root; TOME_II_B',
    'scope': 'All five contact parts and full-size pages main228, reader122, reader231 and reader123 actually viewed.',
    'unique_pages': 40,
    'finding': 'No clipping or overlap. Reader header at physical122 was separated from its quotation at123. Header/quotation spacing subsequently repaired. The0.98972pt overflow is on reader123, not122; the earlier rendering plan misidentified its page.',
    'pdfs': previous['results']}
(prior / 'VISUAL_REVIEW_BEFORE_ORPHAN_REPAIR.json').write_text(json.dumps(observed, indent=2) + '\n')
results = []
for name in ['TOME', 'TOME_WITH_HIS_TEXT']:
    path = R / (name + '.pdf'); doc = fitz.open(path)
    special = []
    degree = []
    for i, page in enumerate(doc):
        text = ' '.join(page.get_text().split())
        if 'Grothendieck, Montpellier archive' in text:
            special.extend([i + 1, i + 2])
        if '3.17.3 The incidence degree in the Pell and square constructions' in text:
            degree.append(i + 1)
    if name == 'TOME':
        pages = [1, 40, 80, 120, 160, 190, 228, 242, 259]
    else:
        pages = sorted(set([1, 80, 120, 160, 190] + special + degree + list(range(len(doc) - 17, len(doc) + 1))))
    output = OUT / name
    run = subprocess.run(['python', str(R / 'code/render_review.py'), str(path), '--pages', ','.join(map(str, pages)), '--output', str(output)], check=True, capture_output=True, text=True)
    rendered = json.loads(run.stdout)
    sheet = Image.open(output / (name + '_contact.png'))
    parts = []
    for n, y in enumerate(range(0, sheet.height, 1575), 1):
        p = output / (name + f'_contact_part{n}.png')
        sheet.crop((0, y, sheet.width, min(y + 1575, sheet.height))).save(p)
        parts.append(str(p.relative_to(R)))
    old = next(x for x in previous['results'] if x['edition'] == name)
    same = []
    for n in old['new_rendered_pages']:
        if n > len(doc): continue
        im = Image.open(prior / name / (name + f'_p{n}.png')).convert('RGB')
        pix = doc[n - 1].get_pixmap(matrix=fitz.Matrix(1.7, 1.7), alpha=False)
        if im.size == (pix.width, pix.height) and im.tobytes() == pix.samples:
            same.append(n)
    results.append({'edition': name, 'sha256': rendered['sha256'], 'pages': len(doc),
        'new_rendered_pages': pages, 'contact_parts': parts,
        'all_passage_starts_and_next_pages': special,
        'incidence_degree_pages': degree, 'prior_inspected_pages_pixel_identical': same,
        'render_receipt': str((output / (name + '_render.json')).relative_to(R))})
record = {'at_utc': datetime.now(timezone.utc).isoformat(), 'results': results, 'visual_review': 'pending actual viewing'}
(OUT / 'PAGE_COMPARISON.json').write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps(record, indent=2))
