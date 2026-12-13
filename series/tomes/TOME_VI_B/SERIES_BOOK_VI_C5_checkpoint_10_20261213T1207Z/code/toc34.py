from pathlib import Path
import json,shutil,fitz,re
B=Path(__file__).resolve().parents[1]
n=B/'records'/'rectify34'
H=Path('/tmp/SERIES_BOOK_VI')
dest=H/'root_production_review/v34raw'
dest.mkdir(parents=True,exist_ok=True)
a=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert a['build_success'] and a['started_at_utc'].startswith('2026-12-11T03:07')
(n/'FIRST_PASSES.json').write_text(json.dumps(a,indent=2))
for stem,tag in [('TOME','c'),('TOME_WITH_HIS_TEXT','r')]:
 d=fitz.open(B/(stem+'.pdf'))
 p=B/(stem+'.log')
 shutil.copy2(p,n/(stem+'_first.log'))
 print(stem,a['final'][stem])
 pages={}
 for x in re.finditer(r'Overfull \\[hv]box',p.read_text()):
  prefix=p.read_text()[:x.start()]
  loc=int(re.findall(r'\[(\d+)(?:\{[^}]+\})?\]',prefix)[-1])+1
  pages[loc]=pages.get(loc,0)+1
 print(pages)
 for loc in pages:
  d[loc-1].get_pixmap(matrix=fitz.Matrix(1.05,1.05),alpha=False).save(dest/(tag+'n'+str(loc)+'.png'))
 (n/(stem+'_overflows.json')).write_text(json.dumps(pages))
p=B/'TOME.tex'
s=p.read_text()
token=r'\setcounter{tocdepth}{1}'
assert s.count(token)==1 and r'\@pnumwidth' not in s
s=s.replace(token,token+r'''
\makeatletter
\renewcommand{\@pnumwidth}{2.65em}
\renewcommand{\@tocrmarg}{3.7em}
\makeatother''')
p.write_text(s)

