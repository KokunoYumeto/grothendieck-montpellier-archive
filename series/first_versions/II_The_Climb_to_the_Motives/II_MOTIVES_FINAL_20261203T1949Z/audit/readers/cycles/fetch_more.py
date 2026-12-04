import urllib.request,concurrent.futures,hashlib,json
from pathlib import Path
sources=[
('Mukai','https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BDBEBAC584BE15236C2D62C383A34245/S002776300001922Xa.pdf/duality-between-dx-and-with-its-application-to-picard-sheaves.pdf','Duality between D(X) and D(Xhat) with its application to Picard sheaves'),
('BeauvilleFourier','https://math.univ-cotedazur.fr/u/beauvill/pubs/fourier.pdf','Quelques remarques sur la transformation de Fourier dans l anneau de Chow d une variete abelienne'),
('Kleiman','https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/Lehre/WS23.Padische1994.Kleiman.Standard.Conjectures.pdf','The standard conjectures'),
('SpinkArxiv','https://arxiv.org/pdf/1810.00951','Modified diagonals and linear relations between small diagonals')]
def fetch(s):
 key,url,title=s;p=Path('sources_external/cycles')/(key+'.pdf')
 try:
  b=urllib.request.urlopen(url,timeout=40).read()
  if b[:4]!=b'%PDF':return {'title':title,'key':key,'url':url,'error':'Not PDF','bytes':len(b)}
  p.write_bytes(b)
  return {'title':title,'key':key,'url':url,'sha256':hashlib.sha256(b).hexdigest(),'pages_used':'pending targeted read','local_path':str(p.resolve()),'read_extent':'downloaded; reading to follow'}
 except Exception as e:return {'title':title,'key':key,'url':url,'error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:out=list(ex.map(fetch,sources))
p=Path('work/cycles/source_receipts.json');a=json.loads(p.read_text());a.extend(out);p.write_text(json.dumps(a,indent=2))
for x in out:print(x['key'],x.get('sha256','ERROR '+x.get('error','')))
