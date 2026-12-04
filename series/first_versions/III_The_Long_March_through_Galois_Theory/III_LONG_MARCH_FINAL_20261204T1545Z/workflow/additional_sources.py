"""Acquire additional exact primary references used in synthesis and independent review."""
from pathlib import Path
from urllib.request import Request,urlopen
import hashlib,csv,concurrent.futures,subprocess
root=Path(__file__).resolve().parents[1]
items=[
('VoightZureick.pdf','https://jvoight.github.io/articles/stacky-canonical-rings-final-fixederrata.pdf','Chapter 3, Theorem 3.2.2 and Max Noether discussion'),
('Progressions.html','https://kokunoyumeto.github.io/open-math-courses-public/courses/NT-DIRL/NT-DIRL-08.html','§6, equation (6.2) and deduction from the explicit formula'),
('Dumas.pdf','https://arxiv.org/pdf/1105.5102','Theorems A–C on holonomy limits, introduction and §§5–6'),
('SaintDonat.pdf','https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0206/PPN235181684_0206.pdf','Article On Petri’s analysis of the linear system of quadrics through a canonical curve, Theorem 2.10, pp. 164–165'),
]
def get(item):
 name,url,loc=item
 try:
  p=root/'working/web'/name
  if not p.is_file():p.write_bytes(urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=22).read())
  data=p.read_bytes()
  if name.endswith('.pdf'):
   assert data.startswith(b'%PDF')
   subprocess.run(['pdftotext','-layout',p,p.with_suffix('.txt')],check=True)
  return name,url,hashlib.sha256(data).hexdigest(),loc
 except Exception as e:return name,url,'',str(e)
with concurrent.futures.ThreadPoolExecutor(4) as pool:rows=list(pool.map(get,items))
with (root/'deliver/planning/root/extra-retrieval.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['file','url','sha256','locator_or_error']);w.writerows(rows)
print(rows)
