"""Read and fingerprint the two arithmetic-statistics preprints announced on December 3."""
from pathlib import Path
import json,urllib.request,csv,hashlib,subprocess,concurrent.futures
root=Path(__file__).resolve().parents[1]
folder=root/'working/web'
url='https://api.github.com/repos/google-deepmind/superhuman/contents/cohen_lenstra?ref=cec5818b73'
def get(u):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=26).read()
def fetch(r):
 u=r['download_url'];d=get(u);p=folder/('Pagano-'+r['name']);p.write_bytes(d)
 if p.suffix=='.pdf':subprocess.run(['pdftotext','-layout',p,p.with_suffix('.txt')],check=True)
 return [r['name'],u,hashlib.sha256(d).hexdigest()]
with concurrent.futures.ThreadPoolExecutor(4) as pool: rows=list(pool.map(fetch,[r for r in json.loads(get(url)) if r['type']=='file']))
with (root/'deliver/planning/root/arithmetic-preprints.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['work','url','sha256']);w.writerows(rows)
print([r[0] for r in rows])
