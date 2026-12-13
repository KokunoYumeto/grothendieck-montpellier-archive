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
        old=next(p for title,p in outline if 'How many cells' in title)
        new=next(p for title,p in outline if 'When do bounded' in title)
        after=next(p for title,p in outline if p>new)
        labels=dict((key,int(page)) for key,page in re.findall(r'^\\newlabel\{([^}]+)\}\{\{[^}]*\}\{(\d+)\}',(root/'TOME.aux').read_text(),re.M))
        offset=new-labels['chap:xv-subobjects']
        assert offset==old-labels['chap:xv-cells']
        counts={'lem:po35-access':3,'thm:dlc37-realization':4,'prop:xiii-projective':2,'thm:xiii-countable':4,'prop:xiv-paste':2}
        chapters = {k:list(range(labels[k]+offset,labels[k]+offset+n)) for k,n in counts.items()}
        chapters['chap:xv-cells']=list(range(old,new))
        chapters['chap:xv-subobjects']=list(range(new,after))
        chapters['Stacks entries']=[i for i in range(after+1,len(doc)+1) if 'Stacks Project Authors' in doc[i-1].get_text()]
        assert chapters['Stacks entries']
        chapters['closing']=[after,len(doc)]
        edges = [line.split() for line in (root/'TOME.edges.tsv').read_text().splitlines()[1:]]
        assert [int(e[0]) for e in edges]==list(range(1,len(doc)+1))
        assert all(e[3]=='0' for e in edges)
        chapters['edge and short pages']=[int(e[0]) for e in edges if int(e[1])<=10 or float(e[2])>518.2]
        chapters['contents and line break']=[i for i in range(55,offset+1) if 'When do bounded' in doc[i-1].get_text()]+[774+offset,775+offset]
        methods=next(p for title,p in outline if title.strip()=='Methods')
        assert 'lxxvii' in doc[methods-1].get_text()
        chapters['methods']=[methods,methods+1]
        print('Offset',offset,'Methods',methods)
        for k,n in [('prop:xv-retracts','38.10'),('prop:xv-second','38.12'),('thm:xv-selection','38.13'),('prop:xv-least-images','39.1'),('prop:xv-membership','39.10'),('ex:xv-operations','39.18')]:
            p=labels[k]+offset
            assert n in doc[p-1].get_text(),(n,p)
            print(k,n,p)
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
    previous=root.parent/'C2_production39b'
    if previous.exists():
        known = {sha(p):p.name for p in previous.glob('TOME-sample-*.png')}
        prior = {pg:known[sha(name(pg))] for pg in pp if sha(name(pg)) in known}
        print('Prior identical PNGs',list(prior))
        print('New PNGs',[pg for pg in pp if not pg in prior])
    if '--verify' in sys.argv:
        body=(root/'VISUAL_CC0.md').read_text()
        assert all(sha(p) in body for p in [book,root/'TOME.json',*map(name,pp),*(root/x['file'] for x in record['images'])])
        print('Verified all image digests.')


