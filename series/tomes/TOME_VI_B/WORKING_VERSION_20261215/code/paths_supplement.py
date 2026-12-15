from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'

V=B/'records/paths';K=R.parent/'independent_paths_match';G=R.parent/'independent_paths_scans'
for name in ['WITNESS.md','SHA256SUMS']:shutil.copy2(H/'paths_scans'/name,G/name)
for l in (G/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert sha(G/n)==h
p=B/'chapters/paths.tex';s=p.read_text();z=(K/'extensions.tex').read_text()
a=r'\paragraph{The signed indexing sets.}';b=r'\paragraph{The alternating component calculation.}'
u=z[z.index(a):z.index(b)]
s=s[:s.index(a)]+u+r'''The inference from equality on restricted tests would require
faithfulness. Theorem~\ref{thm:free-permutation-failure} shows
why the separate argument for equality of translations was necessary.

'''+s[s.index(b):]
s=s.replace('invertible paths, by addition of lengths. The one-edge assignment',r'''invertible paths, by addition of lengths. Even for two identity
arrows the composite of their one-edge paths has length two, while
the one-edge path of the composite has length one.
The one-edge assignment''')
p.write_text(s)
f=V/'PATHS_RECEIPT.json';j=json.loads(f.read_text());j['after_explicit_endpoint_cases']=sha(p);js(f,j)
print(len(s),len(rows(B/'HIS_PASSAGES.tsv')),len(rows(B/'READING_FLAGS.tsv')))

t=B/'HIS_ALIGNMENTS.tsv';w=rows(t)
if not any(z['id']=='vii-backtracks' for z in w):save(t,w+rows(G/'HIS_ALIGNMENTS.tsv'))

dt=B/'chapters/diagrams.tex'
d=dt.read_text();anchor=r'The alternative on pp.~127--128 is valid conditionally.'
d=d.replace(anchor,r'''At the turn of the page the reading is uncertain. The continuation
in the edition \cite[p.~80]{GrothendieckDerivateursVIIEdition}
suggests bypassing the difficulty by working with Kan complexes.
Filling a two-dimensional inner horn would indeed produce an
outer edge for two composable edges. That existence assertion
does not by itself choose the filler functorially.

'''+anchor)
dt.write_text(d)

