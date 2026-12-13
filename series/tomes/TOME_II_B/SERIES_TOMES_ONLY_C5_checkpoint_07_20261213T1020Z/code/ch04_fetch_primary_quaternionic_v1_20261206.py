import urllib.request,hashlib,datetime,json
from pathlib import Path
D=Path('/tmp/tome_ch04_primary_quaternionic_20261206');D.mkdir(exist_ok=True)
for name,url in [('Amini_Huh_Larson_251102026v2.pdf','https://arxiv.org/pdf/2511.02026v2'),('Own_Positive_Forms_261103124v7.pdf','https://arxiv.org/pdf/2611.03124v7')]:
 start=datetime.datetime.now(datetime.timezone.utc).isoformat()
 try:
  with urllib.request.urlopen(url,timeout=25) as f: data=f.read()
  assert data.startswith(b'%PDF'),data[:60]
  p=D/name
  if p.exists(): assert p.read_bytes()==data
  else:p.write_bytes(data)
  print(json.dumps({'started_utc':start,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'url':url,'path':str(p),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}))
 except Exception as e: print(json.dumps({'started_utc':start,'url':url,'error':str(e),'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}))
