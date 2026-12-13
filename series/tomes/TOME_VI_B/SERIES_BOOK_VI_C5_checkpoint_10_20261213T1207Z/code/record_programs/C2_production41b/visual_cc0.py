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
    assert all(not record[k] for k in ['bad_log','overfull','missing_labels','no_text','violations'])
    assert record['maximum_end']<=record['edge']+4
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
        forty=next(p for title,p in outline if 'Which monomorphisms' in title)
        after=next(p for title,p in outline if p>forty)
        labels=dict((key,int(page)) for key,page in re.findall(r'^\\newlabel\{([^}]+)\}\{\{[^}]*\}\{(\d+)\}',(root/'TOME.aux').read_text(),re.M))
        offset=new-labels['chap:xv-subobjects']
        assert offset==old-labels['chap:xv-cells']==forty-labels['chap:xvmono']
        counts={'lem:po35-access':3,'thm:dlc37-realization':4,'prop:xiii-projective':2,'thm:xiii-countable':4,'prop:xiv-paste':2}
        chapters = {k:list(range(labels[k]+offset,labels[k]+offset+n)) for k,n in counts.items()}
        chapters['chap:xv-cells']=[old,old+6]+list(range(labels['prop:xv-retracts']+offset,labels['prop:xv-retracts']+offset+2))+list(range(labels['prop:xv-second']+offset,new))
        chapters['chap:xv-subobjects']=[new,new+1,new+3,new+4,new+7,new+10,forty-1]
        chapters['chap:xvmono']=list(range(forty,after))
        chapters['new references']=[i for i in range(after+1,len(doc)+1) if any(t in doc[i-1].get_text().lower() for t in ('purity in algebra','monomorphisms.', 'homotopiques dans', 'cellular categories','cofibrant generation of', 'categories with effective unions', 'on categories with effective'))]
        chapters['Stacks entries']=[i for i in range(after+1,len(doc)+1) if 'Stacks Project Authors' in doc[i-1].get_text()]
        assert chapters['Stacks entries']
        chapters['closing']=[after,len(doc)]
        edges = [line.split() for line in (root/'TOME.edges.tsv').read_text().splitlines()[1:]]
        assert [int(e[0]) for e in edges]==list(range(1,len(doc)+1))
        assert all(e[3]=='0' for e in edges)
        chapters['edge and short pages']=[int(e[0]) for e in edges if int(e[1])<=10 or float(e[2])>518.2]
        chapters['contents and line break']=[i for i in range(55,offset+1) if any(w in doc[i-1].get_text() for w in ('When do bounded','Which monomorphisms'))]+[774+offset,775+offset]
        methods=next(p for title,p in outline if title.strip()=='Methods')
        roman=re.search(r'^\\newlabel\{chap:methods\}\{\{\}\{([^}]+)\}',(root/'TOME.aux').read_text(),re.M).group(1)
        assert roman in doc[methods-1].get_text()
        print('Methods folio',roman)
        chapters['methods']=[methods,methods+1]
        print('Offset',offset,'Methods',methods)
        for k,n in [('prop:xv-retracts','38.10'),('prop:xv-second','38.12'),('thm:xv-selection','38.13'),('prop:xv-least-images','39.1'),('prop:xv-membership','39.10'),('ex:xv-operations','39.18'),('ce:xvmono-graph','40.1'),('ce:xvmono-loopless','40.4'),('lem:xvmono-extension','40.6'),('ce:xvmono-large','40.7'),('thm:xvmono-generation','40.8'),('cor:xvmono-topos','40.9'),('ce:xvmono-beke','40.10'),('ce:xvmono-cat','40.11'),('thm:xvmono-weak','40.12'),('prop:xvmono-interleave','40.13'),('cor:xvmono-model','40.14'),('ce:xvmono-catintersection','40.15')]:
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
    if '--verify' not in sys.argv and '--table' not in sys.argv:
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(render,pp))
    print('Full-size samples',len(pp),'detail pages',len(details),'distinct larger views',len(set(pp+details)))
    assert set(map(name,pp))==set(root.glob('TOME-sample-*.png'))
    previous=root.parent/'C2_production40b'
    if previous.exists():
        known = {sha(p):p.name for p in previous.glob('TOME-sample-*.png')}
        prior = {pg:known[sha(name(pg))] for pg in pp if sha(name(pg)) in known}
        print('Prior identical PNGs',list(prior))
        print('New PNGs',[pg for pg in pp if not pg in prior])
        knownj={sha(p):p.name for p in previous.glob('TOME-*.jpg')}
        print('Prior identical sheets',[x['file'] for x in record['images'] if x['sha256'] in knownj])
    table=[(book,'1–'+str(record['pages']))]
    for item in ['TOME.json','TOME.aux','TOME.bbl','TOME.log','TOME.edges.tsv','TOME.labels.tsv','visual_cc0.py']:
        table.append((root/item,'Build or review file'))
    for x in record['images']:
        label=', '.join(map(str,x['sample'])) if 'sample' in x else f"{x['start']}–{x['end']}"
        table.append((root/x['file'],label))
    table.extend((name(pg),str(pg)) for pg in pp)
    rows=[f'| {p.name} | {label} | {sha(p)} |' for p,label in table]
    if '--table' in sys.argv:
        with (root/'VISUAL_CC0.md').open('a') as f:
            print(file=f)
            print('| File | PDF pages or function | SHA-256 |',file=f)
            print('|---|---|---|',file=f)
            print(*rows,sep=chr(10),file=f)
    if '--verify' in sys.argv:
        body=(root/'VISUAL_CC0.md').read_text()
        assert all(row in body for row in rows)
        print('Verified all image digests.')


