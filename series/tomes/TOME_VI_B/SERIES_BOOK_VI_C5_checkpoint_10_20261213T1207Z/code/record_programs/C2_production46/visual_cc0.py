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
        last=next(p for title,p in outline if 'Accessibility of intrinsic' in title)
        fortytwo=next(p for title,p in outline if 'Properness and the category of elements' in title)
        fortythree=next(p for title,p in outline if 'Test categories and change of base' in title)
        fortyfour=next(p for title,p in outline if 'Which equivalences do constant diagrams detect' in title)
        fortyfive=next(p for title,p in outline if 'What the axioms of XVI determine' in title)
        after=next(p for title,p in outline if p>fortyfive)
        labels=dict((key,int(page)) for key,page in re.findall(r'^\\newlabel\{([^}]+)\}\{\{[^}]*\}\{(\d+)\}',(root/'TOME.aux').read_text(),re.M))
        offset=new-labels['chap:xv-subobjects']
        assert offset==old-labels['chap:xv-cells']==forty-labels['chap:xvmono']==last-labels['chap:xv-intrinsic']
        assert offset == fortytwo-labels['chap:xv-presheaves']==fortythree-labels['chap:xv-tests']==fortyfour-labels['chap:xv-constants']
        assert offset==fortyfive-labels['chap:xvi-descent']
        chapters={'front':[1,2,44,45,65,67,68,74,79,80,81,82]}
        chapters['chap12']=[1071,1073,1074,1075,1076,1077,1080,1082,1083,1084,1085,1099,1109,1126,1127]
        chapters['former']=[labels[k]+offset for k in ['prop:wk27-left','prop:xiv-paste','thm:xv-selection','prop:xv-least-images','ce:xvmono-graph','thm:xv-intrinsic-access','cor:xv-intrinsic-inclusion','cor:xv-proper','thm:xv-reverse-right','prop:xv-cylinder-test','prop:xv-synthesis','thm:xv-constant-labels']]
        chapters['44.7']=list(range(labels['ce:xv-constant-posets']+offset-1,fortyfive))
        chapters['45']=list(range(fortyfive,after))
        chapters['end']=[after,after+1,after+2,after+12,after+26,len(doc)]
        edges = [line.split() for line in (root/'TOME.edges.tsv').read_text().splitlines()[1:]]
        assert [int(e[0]) for e in edges]==list(range(1,len(doc)+1))
        assert all(e[3]=='0' for e in edges)
        chapters['extreme margins']=[int(e[0]) for e in edges if float(e[2])>=518.3]
        methods=next(p for title,p in outline if title.strip()=='Methods')
        roman=re.search(r'^\\newlabel\{chap:methods\}\{\{\}\{([^}]+)\}',(root/'TOME.aux').read_text(),re.M).group(1)
        assert roman in doc[methods-1].get_text()
        print('Methods folio',roman)
        chapters['methods']=[methods,methods+1]
        print('Offset',offset,'Methods',methods)
        for k,n in [('prop:xv-retracts','38.10'),('prop:xv-second','38.12'),('thm:xv-selection','38.13'),('prop:xv-least-images','39.1'),('prop:xv-membership','39.10'),('ex:xv-operations','39.18'),('ce:xvmono-graph','40.1'),('ce:xvmono-loopless','40.4'),('lem:xvmono-extension','40.6'),('ce:xvmono-large','40.7'),('thm:xvmono-generation','40.8'),('cor:xvmono-topos','40.9'),('ce:xvmono-beke','40.10'),('ce:xvmono-cat','40.11'),('thm:xvmono-weak','40.12'),('prop:xvmono-interleave','40.13'),('cor:xvmono-model','40.14'),('ce:xvmono-catintersection','40.15'),('thm:xv-intrinsic-access','41.1'),('cor:xv-intrinsic-ordinary','41.2'),('thm:xv-intrinsic-capture','41.3'),('thm:xv-intrinsic-small','41.4'),('thm:xv-intrinsic-recovery','41.5'),('lem:xv-intrinsic-cones','41.6'),('thm:xv-intrinsic-vp','41.7'),('cor:xv-intrinsic-vp-right','41.8'),('cor:xv-intrinsic-inclusion','41.9'),('cor:xv-proper','42.1'),('ce:xv-proper-vertical','42.2'),('lem:xv-inverse-class','42.3'),('cor:xv-elements-rank','42.4'),('prop:xv-pushout','42.5'),('cor:xv-presheaf-model','42.6'),('cor:xv-presheaf-properness','43.1'),('thm:xv-reverse-right','43.2'),('prop:xv-weak-test','43.3'),('lem:xv-test-cylinder','43.4'),('thm:xv-local-test','43.5'),('prop:xv-four-tests','43.6'),('lem:xv-weak-retract','43.7'),('prop:xv-cylinder-test','43.8'),('ce:xv-cylinder-fail','43.9'),('prop:xv-synthesis','44.1'),('prop:xv-constants','44.2'),('ce:xv-constants','44.3'),('thm:xv-constant-labels','44.4'),('thm:xv-shift','44.5'),('ce:xv-shift','44.6'),('ce:xv-constant-posets','44.7'),('ce:xvi-base-change','45.1'),('cor:xvi-absolute-eight','45.2'),('ce:xvi-transfer','45.3'),('prop:xvi-perfect-colimits','45.4'),('lem:xvi-bounded','45.5'),('thm:xvi-fibre-size','45.6'),('cor:xvi-perfect-size','45.7')]:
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
    previous=root.parent/'C2_production45'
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


