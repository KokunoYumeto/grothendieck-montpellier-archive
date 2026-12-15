from pathlib import Path
from urllib.request import urlopen
import csv,json,hashlib,concurrent.futures,datetime
H=Path('/tmp/SERIES_BOOK_VI');A=H/'primary20';A.mkdir(exist_ok=True)
sources=dict(Evens='https://www.ams.org/journals/tran/1961-101-02/S0002-9947-1961-0137742-1/S0002-9947-1961-0137742-1.pdf',HatcherK='https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf',Fied='https://www.uio.no/studier/emner/matnat/math/MAT9580/gamle-undervisningsressurser/varen-2018/documents/fiedorowicz-classifying-spaces-of-topological-monoids-and-categories-amer-j-math-1984.pdf')
def fetch(x):
 k,url=x
 try:
  with urlopen(url,timeout=30) as q:v=q.read()
  p=A/(k+('.pdf' if b'%PDF' in v[:8] else '.html'))
  p.write_bytes(v)
  return dict(name=k,url=url,sha256=hashlib.sha256(v).hexdigest(),size=len(v),type=p.suffix)
 except Exception as e:return dict(name=k,url=url,error=str(e)[:100])
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:r=list(ex.map(fetch,sources.items()))
(A/'receipt2.json').write_text(json.dumps(dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),results=r),indent=2))
for x in r:print(x['name'],x.get('size'),x.get('type'),x.get('error',''))
