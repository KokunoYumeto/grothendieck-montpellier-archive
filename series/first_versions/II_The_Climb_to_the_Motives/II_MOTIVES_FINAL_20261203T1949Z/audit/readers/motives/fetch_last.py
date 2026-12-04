import urllib.request,hashlib,json,concurrent.futures,subprocess
from pathlib import Path
rs=json.loads(Path('work/motives/source_receipts.json').read_text())
items=[('beauvillePic','Some surfaces with maximal Picard number','https://math.univ-cotedazur.fr/~beauvill/pubs/Picmax.pdf','section4 Proposition5 and Example2'),('mukai','Duality between D(X) and D(Xhat) with its application to Picard sheaves','https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BDBEBAC584BE15236C2D62C383A34245/S002776300001922Xa.pdf/duality-between-d-x-and-with-its-application-to-picard-sheaves.pdf','section1 equation1.4; Theorem2.2'),('ellenberg','Galois representations attached to Q-curves and the generalized Fermat equation','https://people.math.wisc.edu/~ellenberg/A4B2Cp.pdf','section4 equation4.7 pp15-16')]
def get(v):
 key,title,url,pages=v;p=Path('sources_external/motives')/(key+'.pdf')
 try:
  b=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read()
  if not b.startswith(b'%PDF'):raise ValueError('not PDF')
  p.write_bytes(b);subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],capture_output=True)
  return {'key':key,'title':title,'url':url,'sha256':hashlib.sha256(b).hexdigest(),'pages_used':pages,'local_path':str(p.resolve()),'read_extent':'targeted passages pending read','status':'downloaded','bytes':len(b)}
 except Exception as e:return {'key':key,'title':title,'url':url,'pages_used':pages,'status':'failed','error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:r=list(pool.map(get,items))
for x in r:rs=[y for y in rs if y['key']!=x['key']];rs.append(x);print(x['key'],x['status'],x.get('error',''))
Path('work/motives/source_receipts.json').write_text(json.dumps(rs,indent=2))
