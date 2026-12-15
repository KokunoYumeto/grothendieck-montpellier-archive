from pathlib import Path
import datetime
import hashlib
import json
import fitz

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'records/C2_INTEGRATION/visual_known_d11_20261211T0954Z/enlargements'
OUT.mkdir(exist_ok=True)
PAGES = {
    'TOME': [71, 75, 235, 250, 251, 252, 253, 254, 255, 256],
    'TOME_WITH_HIS_TEXT': [3, 32, 72, 83, 177, 237, 252, 253, 254, 255, 256, 257, 258],
}
rows = []
for stem, pages in PAGES.items():
    pdf = ROOT / (stem + '.pdf')
    pdf_hash = hashlib.sha256(pdf.read_bytes()).hexdigest()
    with fitz.open(pdf) as doc:
        for page in pages:
            out = OUT / f'{stem}_{page:03d}.png'
            pix = doc[page - 1].get_pixmap(matrix=fitz.Matrix(1.3, 1.3), alpha=False)
            pix.save(out)
            del pix
            rows.append({'pdf': pdf.name, 'pdf_sha256': pdf_hash,
                         'pdf_page': page, 'image': str(out.relative_to(ROOT)),
                         'image_sha256': hashlib.sha256(out.read_bytes()).hexdigest(),
                         'scale': 1.3})
receipt = {'at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'method': 'Stream one page at a time with PyMuPDF; rendering is not visual inspection.',
           'reason': 'Every unique page with >2.5-point body-edge flags, the new D11 placement and final references, and the historical passages.',
           'rows': rows}
(OUT / 'RENDER_RECEIPT.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps({'rendered': len(rows), 'receipt': str(OUT / 'RENDER_RECEIPT.json')}))
