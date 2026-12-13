"""Render all full CC0 pages in Chapter 35 for independent visual reading.
11 December 2026 UTC. GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution),
SERIES_BOOK_VI_C2, TOME_VI_B, blind31.
"""
from pathlib import Path
import hashlib,csv,datetime,subprocess,re,fitz
D=Path(__file__).resolve().parent
out=D/'chapter35-pages';out.mkdir(exist_ok=True)
src=D/'TOME.pdf'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
doc=fitz.open(src)
toc=[(t,n) for depth,t,n in doc.get_toc() if depth==1]
j=next(i for i,(t,n) in enumerate(toc) if t=='Counting arrows in finite models')
lo=toc[j][1];hi=toc[j+1][1]-1
print(lo,hi)
digest=sha(src)
subprocess.run(['pdftoppm','-f',str(lo),'-l',str(hi),'-r','120','-png',str(src),str(out/'page')],check=True)
rows=[]
for i in range(lo,hi+1):
 page=doc[i-1];t=page.get_text().splitlines()
 image=out/('page-%04d.png'%i)
 assert image.exists()
 links=[l for l in page.get_links() if l['kind']==fitz.LINK_URI]
 results=[l for l in links if 'results-library' in l['uri']]
 boxes=[line['bbox'] for b in page.get_text('dict')['blocks'] if 'lines' in b for line in b['lines']]
 rows.append(dict(file=image.relative_to(D),pdf_page=i,printed_page=t[-1],sha256=sha(image),pdf_sha256=digest,
       leftmost=min(ln[0] for ln in boxes),rightmost=max(ln[2] for ln in boxes),results_links=len(results),date_utc=datetime.datetime.now(datetime.timezone.utc).isoformat()))
with (D/'chapter35-pages.tsv').open('w') as o:
 w=csv.DictWriter(o,list(rows[0]),delimiter='\t',lineterminator='\n')
 w.writeheader();w.writerows(rows)
print(digest,len(rows),sum(r['results_links'] for r in rows))
