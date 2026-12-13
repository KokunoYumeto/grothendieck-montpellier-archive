"""Compare all pages and render changed pages plus a whole-book sample."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
import fitz
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parents[1]
out = root / 'records/layout/ch04_initial_sections'
baseline = json.loads((out / 'BASELINE.json').read_text())
receipt = out / 'RENDER_COMPARISON.json'
assert not receipt.exists()
result = {'utc': datetime.now(timezone.utc).isoformat(),
          'actor': 'TOME_II_B; /root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
          'visual_status': 'pending inspection of rendered images', 'editions': {}}

def signature(page):
    pix = page.get_pixmap(matrix=fitz.Matrix(1, 1), alpha=False)
    return hashlib.sha256(pix.samples).hexdigest()

for name in ['TOME', 'TOME_WITH_HIS_TEXT']:
    oldpath = root / baseline['editions'][name]['baseline_pdf']
    assert hashlib.sha256(oldpath.read_bytes()).hexdigest() == baseline['editions'][name]['sha256']
    old, new = fitz.open(oldpath), fitz.open(root / (name + '.pdf'))
    prior = {}
    for i, page in enumerate(old):
        prior.setdefault(signature(page), []).append(i + 1)
    matches, changed = [], []
    for i, page in enumerate(new):
        sig = signature(page)
        if sig in prior:
            matches.append({'new_physical_page': i + 1, 'old_physical_pages': prior[sig], 'pixel_sha256': sig})
        else:
            changed.append(i + 1)
    sample = sorted({1, 2, len(new), *range(25, len(new), 50)})
    selected = sorted(set(changed + sample))
    files, contacts, tiles = [], [], []
    for number in selected:
        page = new[number - 1]
        path = out / f'{name}_p{number:03d}.png'
        page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False).save(path)
        files.append({'physical_page': number, 'printed_page': page.get_label(),
                      'file': str(path.relative_to(root)), 'changed': number in changed})
        im = Image.open(path).convert('RGB')
        im.thumbnail((612, 792))
        tile = Image.new('RGB', (632, 824), 'white')
        tile.paste(im, ((632-im.width)//2, 26))
        ImageDraw.Draw(tile).text((12,8), f'{name} physical {number} / printed {page.get_label()}', fill='black')
        tiles.append(tile)
    for offset in range(0, len(tiles), 6):
        group = tiles[offset:offset+6]
        contact = Image.new('RGB', (1264, 824*((len(group)+1)//2)), '#cccccc')
        for j, tile in enumerate(group):
            contact.paste(tile, ((j % 2)*632, (j//2)*824))
        path = out / f'{name}_contact_{offset//6+1:02d}.png'
        contact.save(path)
        contacts.append(str(path.relative_to(root)))
    result['editions'][name] = {
        'old_pages': len(old), 'new_pages': len(new),
        'pdf_sha256': hashlib.sha256((root/(name+'.pdf')).read_bytes()).hexdigest(),
        'log_sha256': hashlib.sha256((root/(name+'.log')).read_bytes()).hexdigest(),
        'identical_pages': matches, 'changed_pages': changed, 'spread_sample': sample,
        'rendered': files, 'contacts': contacts}
with receipt.open('x') as f:
    json.dump(result, f, indent=2); f.write('\n')
print(json.dumps({name: {'old_pages': x['old_pages'], 'new_pages':x['new_pages'],
                       'identical_pages': len(x['identical_pages']),
                       'changed_pages':x['changed_pages'], 'contacts':x['contacts']}
                  for name,x in result['editions'].items()}, indent=2))
