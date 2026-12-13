"""Fetch one small primary paper outside the deliverable and retain its identity."""
from pathlib import Path
import datetime,hashlib,json,urllib.request
R=Path(__file__).resolve().parents[1]
D=Path('/tmp/tome_pointed_poonen_primary_v1_20261207');assert not D.exists();D.mkdir()
url='https://math.mit.edu/~poonen/papers/subvariety.pdf'
started=datetime.datetime.now(datetime.timezone.utc).isoformat();p=D/'subvariety_author_corrected.pdf'
with urllib.request.urlopen(url,timeout=30) as response:
 final=response.geturl()
 with p.open('xb') as f:
  size=0
  while True:
   b=response.read(65536)
   if not b:break
   size+=len(b);assert size<=4*1024*1024;f.write(b)
raw=p.read_bytes();assert raw.startswith(b'%PDF-') and b'%%EOF' in raw[-4096:]
receipt={'actual_download_started_utc':started,'actual_download_completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'requested_url':url,'final_url':final,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),
 'primary':'Poonen (2008), Mathematical Research Letters15(2),265–271; author corrected text dated March9,2012.',
 'actual_root_read':'Web primary opens before this download: Theorem1.1 author p.2; Lemmas2.1–2.3 author pp.2–3. The second returned excerpt also exposed later medium/high-degree text; no full-paper proof audit claimed.',
 'other_primary_reads':['Official Stacks0ELE','Official Stacks0BMA clause(1) only','Official Stacks0C0J'],
 'source_bytes_excluded_from_deliverable':True}
out=R/'records/CH04_POINTED_POONEN_PRIMARY_RECEIPT_V1_20261207.json';assert not out.exists();out.write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(receipt,ensure_ascii=False))
