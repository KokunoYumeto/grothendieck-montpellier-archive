"""Compare every rebuilt page with the frozen label-only baseline and render anchors."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re
import fitz
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parents[1]
out = root / 'records/layout/ch03_admission_proof_anchors'
baseline = json.loads((out / 'BASELINE.json').read_text())
bindings = json.loads((root / 'records/CH03_EXISTING_PROOF_ANCHOR_BINDINGS.json').read_text())
labels = [label + ':proof' for change in bindings['changes'] for label in change['labels']]
result = {'at_utc': datetime.now(timezone.utc).isoformat(),
          'actor': '/root; TOME_II_B; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
          'operation': 'all-page pixel and text identity check after seven invisible proof labels',
          'baseline_sha256': hashlib.sha256((out / 'BASELINE.json').read_bytes()).hexdigest(),
          'editions': {}}
for name in ['TOME', 'TOME_WITH_HIS_TEXT']:
    pdf = root / (name + '.pdf')
    doc = fitz.open(pdf)
    prior = baseline['editions'][name]
    assert len(doc) == prior['count']
    differences = []
    for i, page in enumerate(doc):
        pix = page.get_pixmap(matrix=fitz.Matrix(1, 1), colorspace=fitz.csRGB,
                             alpha=False, annots=True)
        observed = {'physical_page': i + 1,
                    'pixel_sha256': hashlib.sha256(pix.samples).hexdigest(),
                    'width': pix.width, 'height': pix.height,
                    'text_sha256': hashlib.sha256(page.get_text().encode()).hexdigest()}
        if observed != prior['pages'][i]:
            differences.append({'page': i + 1, 'observed': observed,
                                'baseline': prior['pages'][i]})
    aux = (root / (name + '.aux')).read_text()
    physical_by_label = {p.get_label(): i + 1 for i, p in enumerate(doc)}
    anchor_pages = []
    for label in labels:
        match = re.search(r'\\newlabel\{' + re.escape(label) + r'\}\{\{[^}]*\}\{([^}]+)\}', aux)
        assert match, label
        page_number = physical_by_label[match.group(1)]
        anchor_pages.append({'label': label, 'printed_page': match.group(1),
                             'physical_page': page_number})
    pages = sorted({entry['physical_page'] for entry in anchor_pages})
    thumbs = []
    rendered = []
    for number in pages:
        page = doc[number - 1]
        pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False)
        path = out / (name + '_page_' + str(number) + '.png')
        pix.save(path)
        rendered.append(str(path.relative_to(root)))
        im = Image.open(path).convert('RGB')
        im.thumbnail((612, 792))
        tile = Image.new('RGB', (632, 824), 'white')
        tile.paste(im, ((632 - im.width) // 2, 26))
        ImageDraw.Draw(tile).text((12, 8), f'{name}: physical page {number}', fill='black')
        thumbs.append(tile)
    contact = Image.new('RGB', (632 * 2, 824 * ((len(thumbs) + 1) // 2)), '#cccccc')
    for i, im in enumerate(thumbs):
        contact.paste(im, ((i % 2) * 632, (i // 2) * 824))
    contact_path = out / (name + '_anchor_contact.png')
    contact.save(contact_path)
    result['editions'][name] = {
        'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
        'pages_compared': len(doc), 'pixel_and_text_differences': differences,
        'all_pages_identical': not differences, 'anchors': anchor_pages,
        'rendered_files': rendered, 'contact': str(contact_path.relative_to(root))}
with (out / 'ALL_PAGE_COMPARISON.json').open('x') as f:
    json.dump(result, f, indent=2); f.write('\n')
print(json.dumps({name: {'pages': data['pages_compared'],
                         'identical': data['all_pages_identical'],
                         'anchor_pages': [a['physical_page'] for a in data['anchors']]}
                  for name, data in result['editions'].items()}, indent=2))
assert all(data['all_pages_identical'] for data in result['editions'].values())
