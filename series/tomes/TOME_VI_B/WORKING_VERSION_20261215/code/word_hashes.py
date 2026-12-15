from pathlib import Path
import hashlib,urllib.request,json,concurrent.futures
U=['https://math.mit.edu/~hrm/papers/miller-sullivan-conjecture.pdf','https://math.mit.edu/~hrm/papers/miller-sullivan-conjecture-correction.pdf','https://arxiv.org/pdf/1910.04141v3','https://msp.org/gtm/2012/18/gtm-2012-18-009s.pdf','https://mathoverflow.net/a/55428']
def get(u):
 try:
  f=urllib.request.urlopen(u,timeout=50);b=f.read()
  return dict(url=u,actual=f.url,status=f.status,size=len(b),mime=f.headers.get("Content-Type"),sha256=hashlib.sha256(b).hexdigest())
 except Exception as e:return dict(url=u,error=str(e))
with concurrent.futures.ThreadPoolExecutor(5) as pool:out=list(pool.map(get,U))
(Path(__file__).resolve().parents[1]/'records/words/PRIMARY_HASHES.json').write_text(json.dumps(out,indent=2))
print([(d.get('status'),d.get('size')) for d in out])

