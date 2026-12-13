from pathlib import Path
import hashlib,csv,subprocess,concurrent.futures
B=Path(__file__).resolve().parents[1];D=B.parents[1]/'input/pog'
D.mkdir(exist_ok=True)
R=B/'records/independent_POG41'
def get(r):
 p=D/r['key'];src=r['url']
 assert src.startswith('https://raw.githubusercontent.com/KokunoYumeto/grothendieck-derivateurs/0a67baefdb41dc2778c50d6d171ed2c46dfc882b/') and p.parent==D
 if not p.exists():subprocess.run(['curl','-fsSL','--max-time','40','--retry','2',src,'-o',str(p)],check=True)
 h=hashlib.sha256(p.read_bytes()).hexdigest()
 assert h==r['sha256_or_error']
 return r['key']+' '+h+' '+src
with concurrent.futures.ThreadPoolExecutor(6) as pool:
 for v in pool.map(get,csv.DictReader(open(R/'retrieval.tsv'),delimiter='\t')):print(v,flush=True)
