from pathlib import Path
from datetime import datetime, timezone
import re, csv, json, fitz, hashlib
from collections import Counter
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');I=H/'source_b/index'
V=B/'records/finite20';prefix='https://kokunoyumeto.github.io/results-library/'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def links(pdf):
 with fitz.open(pdf) as d:
  return [(i+1,l['uri']) for i,p in enumerate(d) for l in p.get_links() if l.get('uri','').startswith(prefix)]
def save(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
book=B/'TOME.tex';s=book.read_text()
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
pairs={(x['library_number'],x['url']) for x in lib.values()}
sty=B/'resultslibrary.sty'
ps={}
r=re.compile(r'\\resultslibrary\{([0-9.]+)\}\{([^}]+)\}')
for p in sorted((B/'chapters').glob('*.tex')):
 old=p.read_text()
 for n,u in r.findall(old):
  url=u.replace(r'\#','#')
  if not url.startswith(prefix):url=prefix+url
  assert (n,url) in pairs,(n,url)
 if prefix in old:ps[p]=old.replace(prefix,'')
if not sty.exists():
 assert not (V/'links_absolute20.json').exists()
 oldcommand=r'\newcommand{\resultslibrary}[2]{\par\smallskip{\normalfont\small results library \href{#2}{#1}.}\par\smallskip}'
 assert s.count(oldcommand)==1
 save(V/'links_absolute20.json',dict(at=datetime.now(timezone.utc).isoformat(),TOME=sha(book),pdfs={name:dict(sha256=sha(B/name),links=links(B/name)) for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']},chapters={p.name:sha(p) for p in ps}))
 sty.write_text(r"""\NeedsTeXFormat{LaTeX2e}
\ProvidesPackage{resultslibrary}[2026/12/10 Numbered references to the results library]
\RequirePackage{hyperref}
\newcommand{\ResultsLibraryBase}{"""+prefix+r"""}
\newcommand{\resultslibrary}[2]{\par\smallskip{\normalfont\small results library \href{\ResultsLibraryBase#2}{#1}.}\par\smallskip}
\endinput
""")
 book.write_text(s.replace(oldcommand,r'\usepackage{resultslibrary}'))
for p,v in ps.items():p.write_text(v)
print('Rebased',len(ps),'chapter sources; common authority',prefix)

