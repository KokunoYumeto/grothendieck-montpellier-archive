"""Verify production metadata and reconstruct the pages used for the CC0 visual audit.

At this file's location run python visual_cc0.py to regenerate the full-page samples.
The signed review in VISUAL_CC0.md is a separately written evaluation of the images.
"""
from pathlib import Path
import concurrent.futures, hashlib, json, re, subprocess, sys
import fitz

directory = Path(__file__).resolve().parent
pdf = directory/'TOME.pdf'
manifest = json.loads((directory/'TOME.json').read_text())
def digest(file):
    with file.open("rb") as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def verify():
    assert manifest['sha256'] == digest(pdf)
    thumbs = []
    details = []
    for row in manifest['images']:
        assert digest(directory/row['file']) == row['sha256']
        if 'sample' in row:
            details.extend(row['sample'])
        else:
            thumbs.extend(range(row['start'], row['end']+1))
    assert thumbs == list(range(1,manifest['pages']+1))
    assert {x['file'] for x in manifest['images']} == {p.name for p in directory.glob('TOME-*.jpg')}
    return details
def select():
    with fitz.open(pdf) as doc:
        assert len(doc)==manifest['pages']
        chapters=[(s,p) for level,s,p,*_ in doc.get_toc() if level==1 and p>0]
        start=next(p for s,p in chapters if 'What can a square' in s)
        after=next(p for s,p in chapters if p>start)
        labels = dict((k,int(p)) for k,p in re.findall(r'^\\newlabel\{(chap:xiv|par:c006-[^}]+)\}\{\{[^}]*\}\{(\d+)\}', (directory/'TOME.aux').read_text(), re.M))
        offset=start-labels.pop('chap:xiv')
        changed = set(offset+p for p in labels.values())
        changed.update(offset+labels['par:c006-'+k]+1 for k in ('components','constant','endpoints'))
        pages = sorted(changed | set(range(start,after)) | {4,77,len(doc)})
        print('XIV',start,after-1,'offset',offset,'C2_006',sorted(changed),'front matter', [4,77],'last page',len(doc))
        print('C2_006 labels', {k:offset+p for k,p in labels.items()})
        return pages
def render(page):
    stem=directory/f'TOME-sample-{page:04d}'
    subprocess.run(['pdftoppm','-f',str(page),'-l',str(page),'-r','108','-png','-singlefile',str(pdf),str(stem)],check=True)
    return stem.with_suffix('.png')
if __name__ == '__main__':
    details = verify()
    pages = select()
    if '--verify' not in sys.argv:
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(render,pages))
    print('Overview sheets',sum('sample' not in im for im in manifest['images']))
    print('Detail sheets',sum('sample' in im for im in manifest['images']))
    print('Detail pages',len(details),'samples',len(pages),'distinct',len(set(details+pages)))
    for p in pages:
        path = directory/f'TOME-sample-{p:04d}.png'
        print(path.name,digest(path))
    if '--verify' in sys.argv:
        report=(directory/'VISUAL_CC0.md').read_text()
        files=[directory/r['file'] for r in manifest['images']]+sorted(directory.glob('TOME-sample-*.png'))
        assert all(digest(i) in report for i in files)
        assert digest(pdf) in report
        print('All image digests recorded.')
