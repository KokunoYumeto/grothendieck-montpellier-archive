"""Check the revised short edition and render its additional inspection pages.

Run python -B visual_cc0.py from the production folder to generate the PNGs.
Use --verify to check the recorded page lists and digests without writing images.
"""
from pathlib import Path
import concurrent.futures, hashlib, json, re, subprocess, sys
import fitz
root = Path(__file__).resolve().parent
book = root/'TOME.pdf'
record = json.loads((root/'TOME.json').read_text())
def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def check():
    assert sha(book)==record['sha256']
    thumbs, details=[], []
    assert {x['file'] for x in record['images']}=={p.name for p in root.glob('TOME-*.jpg')}
    for row in record['images']:
        assert row['sha256']==sha(root/row['file'])
        if 'sample' in row:
            details.extend(row['sample'])
        else:
            thumbs.extend(range(row['start'],row['end']+1))
    assert thumbs==list(range(1,record['pages']+1))
    return details
def select():
    with fitz.open(book) as doc:
        assert len(doc)==record['pages']
        outline=[(title,page) for level,title,page,*_ in doc.get_toc() if level==1 and page>0]
        new=next(p for title,p in outline if 'How many cells' in title)
        after=next(p for title,p in outline if p>new)
        labels=dict((key,int(page)) for key,page in re.findall(r'^\\newlabel\{([^}]+)\}\{\{[^}]*\}\{(\d+)\}',(root/'TOME.aux').read_text(),re.M))
        offset=new-labels['chap:xv-cells']
        counts={'lem:po35-access':3,'thm:dlc37-realization':4,'prop:xiii-projective':2,'thm:xiii-countable':4,'prop:xiv-paste':2}
        chapters = {k:list(range(labels[k]+offset,labels[k]+offset+n)) for k,n in counts.items()}
        chapters['chap:xv-cells']=list(range(new,after))
        chapters['closing']=[after,len(doc)]
        edges = [line.split() for line in (root/'TOME.edges.tsv').read_text().splitlines()[1:]]
        assert [int(e[0]) for e in edges]==list(range(1,len(doc)+1))
        assert all(e[3]=='0' for e in edges)
        chapters['edge and short pages']=[int(e[0]) for e in edges if int(e[1])<=10 or float(e[2])>518.2]
        chapters['contents and line break']=[77,853,854]
        p=labels['prop:xv-retracts']+offset
        assert '38.10' in doc[p-1].get_text()
        print('Offset',offset,'Proposition 38.10',p)
        print(chapters)
        return sorted({i for pages in chapters.values() for i in pages})
def name(page):
    return root/f'TOME-sample-{page:04d}.png'
def render(page):
    stem=name(page).with_suffix('')
    subprocess.run(['pdftoppm','-f',str(page),'-l',str(page),'-r','108','-png','-singlefile',str(book),str(stem)],check=True)
if __name__=='__main__':
    details=check()
    pp=select()
    if '--verify' not in sys.argv:
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(render,pp))
    print('Full-size samples',len(pp),'detail pages',len(details),'distinct larger views',len(set(pp+details)))
    assert set(map(name,pp))==set(root.glob('TOME-sample-*.png'))
    if '--verify' in sys.argv:
        body=(root/'VISUAL_CC0.md').read_text()
        assert all(sha(p) in body for p in [book,root/'TOME.json',*map(name,pp),*(root/x['file'] for x in record['images'])])
        print('Verified all image digests.')

