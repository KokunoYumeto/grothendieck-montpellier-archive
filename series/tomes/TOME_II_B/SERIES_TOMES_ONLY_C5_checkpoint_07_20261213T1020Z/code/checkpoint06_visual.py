"""Verify final render continuity against the seventy actually inspected pages."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
import fitz

R = Path(__file__).resolve().parents[1]
D = R / 'records/layout/checkpoint06'
report = {
    'at_utc': datetime.now(timezone.utc).isoformat(),
    'inspector': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_II_B root',
    'assessment': 'All four contact-sheet segments per edition actually viewed. Main segments before context compaction; reader segments after compaction. Main p63 and reader p120 additionally viewed full size. No clipping, overlap or unreadable display found. The reader p120 quotation overflow of0.98972pt is below2pt and visually acceptable.',
    'continuity_scope': 'Each final selected page is rendered anew with the identical PyMuPDF settings and compared byte for byte with the image actually viewed. This is pixel continuity, not a claim that unrendered pages were visually inspected.',
    'editions': [],
}
updates=[]
for name in ['TOME', 'TOME_WITH_HIS_TEXT']:
    receipt_path = D / (name + '_render.json')
    old = json.loads(receipt_path.read_text())
    pdf = R / (name + '.pdf')
    doc = fitz.open(pdf)
    comparisons=[]
    for n in old['rendered_pages']:
        png = D / f'{name}_p{n}.png'
        before = hashlib.sha256(png.read_bytes()).hexdigest()
        data = doc[n-1].get_pixmap(matrix=fitz.Matrix(1.7,1.7), alpha=False).tobytes('png')
        after = hashlib.sha256(data).hexdigest()
        comparisons.append({'physical_page':n, 'old_png_sha256':before,
                            'new_png_sha256':after, 'identical':before==after})
    prior = old['sha256']
    final = hashlib.sha256(pdf.read_bytes()).hexdigest()
    report['editions'].append({'pdf':pdf.name, 'prior_sha256':prior,
                              'final_sha256':final, 'physical_pages':len(doc),
                              'rendered_pages':old['rendered_pages'],
                              'pixel_continuity':comparisons})
    old.update(prior_pdf_sha256=prior, sha256=final,
               inspection='Actual contact and specified individual-page views, plus exact pixel continuity after the link-metadata rebuild with source whitespace preserved.')
    updates.append((receipt_path,old))
assert all(c['identical'] for e in report['editions'] for c in e['pixel_continuity']), 'Changed pages require actual inspection; no final visual receipt written.'
for path, record in updates:
    path.write_text(json.dumps(record,indent=2)+'\n')
(D/'VISUAL_REVIEW.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'all_identical':True, 'pages':sum(len(e['rendered_pages']) for e in report['editions']),
                  'pdfs':[(e['pdf'], e['final_sha256']) for e in report['editions']]}))
