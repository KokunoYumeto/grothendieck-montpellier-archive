"""Fetch the opened Kashiwara–Kawai primary PDF outside the deliverable."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,urllib.request
R=Path(__file__).resolve().parents[1]
D=Path('/tmp/tome_kashiwara_kawai_primary_v1_20261207');D.mkdir(exist_ok=False)
P=D/'Kashiwara_Kawai_PRIMS_23_1987.pdf';url='https://ems.press/content/serial-article-files/42383'
now=lambda:datetime.now(timezone.utc).isoformat()
a={'actual_started_utc':now(),'url':url,'citation':'Kashiwara, M., & Kawai, T. (1987). The Poincaré lemma for variations of polarized Hodge structure. Publications of the Research Institute for Mathematical Sciences, 23(2), 345–407. https://doi.org/10.2977/PRIMS/1195176545',
 'locators':'Section1.2 setup p.351; Proposition1.2.2 p.352 and proof pp.353–354.',
 'external_path':str(P),'source_excluded_from_all_deliverables':True}
h=hashlib.sha256();n=0
try:
 with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as src,P.open('xb') as dst:
  a['http_status']=getattr(src,'status',None);a['resolved_url']=src.geturl()
  while True:
   b=src.read(65536)
   if not b:break
   n+=len(b)
   if n>20000000:raise ValueError('Bounded primary fetch exceeded20MB')
   dst.write(b);h.update(b)
 with P.open('rb') as f:assert f.read(5)==b'%PDF-'
 a.update(status='FETCHED_PRIMARY_PDF',bytes=n,sha256=h.hexdigest())
except Exception as e:a.update(status='FETCH_FAILED_NO_SOURCE_ACCEPTANCE',error=repr(e),retained_partial_bytes=P.stat().st_size if P.exists() else 0)
a['actual_completed_utc']=now()
p=R/'records/CH04_CONVEXITY_KASHIWARA_KAWAI_PRIMARY_FETCH_V1_20261207.json';assert not p.exists()
p.write_text(json.dumps(a,indent=2)+'\n');print(json.dumps(a,indent=2))
