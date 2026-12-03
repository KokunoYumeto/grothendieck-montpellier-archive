#!/usr/bin/env python3
"""Independent PDF annotation regression: cached leaders across three scans."""
from pathlib import Path
import csv,json,re,subprocess,sys
import fitz
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tex_environment import environment
OUT=ROOT.parent/'work/link_reuse'
OUT.mkdir(parents=True,exist_ok=True)
report=[]
for form in ('reading','full'):
    folder=OUT/form;folder.mkdir(exist_ok=True)
    for p in ROOT.glob('archive*'):
        if p.suffix in ('.sty','.lua'):(folder/p.name).write_bytes(p.read_bytes())
    body=[]
    for scan in (1,2,3):
        if scan>1:body.append(r'\newpage')
        body.append(r'\ArchiveContext{fixture}{'+str(scan)+r'}{https://example.invalid/fixture.pdf#page='+str(scan)+r'}{0}')
        body.append(r'\ArchiveSourceMark{s'+str(scan)+r'}{\scanpage{'+str(scan)+'}}')
        body.append(r'\ArchiveSourceMark{a'+str(scan)+r'}{\ArchiveDoubt{alpha|beta}{alpha}} and '+
                    r'\ArchiveSourceMark{b'+str(scan)+r'}{\ArchiveDoubt{bravo|charlie}{bravo}}.')
        body.append(r'\ArchiveSourceMark{p'+str(scan)+r'}{\ArchiveDoubt{\ArchiveSourceMark{c'+str(scan)+r'}{\ArchiveDoubt{nested}{nested}}}{\ArchiveSourceMark{c'+str(scan)+r'}{\ArchiveDoubt{nested}{nested}}}}')
        body.append(r'\ArchiveSourceMark{e'+str(scan)+r'}{\ArchiveDoubt{}{}}')
        body.append(r'$\mathrm{catégorie}\quad\mathrm{Pr\acute epic}\quad x_\nu\deleted{)}_{\rm tame}$ '+r'\deleted{[} '+r'\inserted{$a$}.')
    (folder/'test.tex').write_text(r'\documentclass{article}'+'\n'+r'\usepackage['+form+r']{archive}'+'\n'+r'\begin{document}'+'\n'+'\n'.join(body)+'\n'+r'\end{document}')
    r=subprocess.run(['lualatex','-halt-on-error','-interaction=nonstopmode','test.tex'],cwd=folder,env=environment(),text=True,capture_output=True)
    (folder/'test.stdout').write_text(r.stdout+r.stderr)
    if r.returncode:raise RuntimeError(r.stdout[-2000:])
    ledger={int(x['marker']):x for x in csv.DictReader((folder/'test.archive-links.tsv').open(),delimiter='\t')}
    doc=fitz.open(folder/'test.pdf');wrong=[];found=set();rects=0
    for pn,page in enumerate(doc,1):
        for link in page.get_links():
            nm=doc.xref_get_key(link['xref'],'NM')[1]
            if not nm.startswith('ARCH'):continue
            rects+=1
            for k in map(int,nm[4:].split(',')):
                found.add(k);m=ledger[k]
                if link.get('uri')!=m['url'] or int(m['scan'])!=pn:wrong.append((pn,k,nm,link.get('uri'),m['url']))
    missing=sorted(set(ledger)-found)
    row={'form':form,'physical_pages':len(doc),'markers':len(ledger),'rectangles':rects,'wrong_uri_or_page':len(wrong),'missing_markers':len(missing),'result':'pass' if not wrong and not missing else 'fail'}
    report.append(row)
    if wrong or missing:raise AssertionError((wrong,missing))
with (ROOT/'reports/LINK_REUSE_TEST.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=report[0],delimiter='\t');w.writeheader();w.writerows(report)
print(json.dumps(report))
