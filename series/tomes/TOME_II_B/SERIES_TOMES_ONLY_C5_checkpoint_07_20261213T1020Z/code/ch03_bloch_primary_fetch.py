"""Fetch exact primary PDFs outside the deliverable tree; retain byte receipts only."""
from pathlib import Path
import concurrent.futures, datetime, hashlib, json, urllib.request
R=Path(__file__).resolve().parents[1]
W=R.parent/'tmp_sources'
sources=[
('ch03_bloch_cky14124137v1_primary','https://arxiv.org/pdf/1412.4137v1'),
('ch03_bloch_chang_kiem12050848v1_primary','https://arxiv.org/pdf/1205.0848v1'),
('ch03_bloch_gp9708001v2_primary','https://arxiv.org/pdf/alg-geom/9708001v2'),
('ch03_bloch_bf1997_published_primary','https://www.math.utah.edu/~yplee/teaching/7800f23/Behrend_Fantechi_Invent_1997.pdf')]
def fetch(item):
    name,url=item
    p=W/(name+'.pdf')
    try:
        if not p.exists():
            req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
            with urllib.request.urlopen(req,timeout=40) as response: data=response.read()
            if not data.startswith(b'%PDF'): raise ValueError('Returned bytes are not a PDF')
            p.write_bytes(data)
        data=p.read_bytes()
        return {'name':name,'url':url,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'status':'downloaded; no reading certified by this fetch','outside_package':True}
    except Exception as exc:
        return {'name':name,'url':url,'status':'fetch failed','error':str(exc)}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: result=list(pool.map(fetch,sources))
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
p=R/'records/CH03_BLOCH_FOUR_PRIMARY_FETCHES.json'
if p.exists(): raise SystemExit('Refusing to overwrite fetch receipt')
p.write_text(json.dumps({'saved_utc':stamp,'files':result},indent=2)+'\n')
print(json.dumps(result,indent=2))
