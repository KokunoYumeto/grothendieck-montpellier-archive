#!/usr/bin/env python3
"""Capture primary sources for a source-aware provenance comparison only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, urllib.request, urllib.error, sys
ROOT = Path('/workspace/scratch/318630248380')
OUT = ROOT / 'work/tome_b_picard_provenance/tau_degree_two_01'
OUT.mkdir(parents=True, exist_ok=True)
SOURCES = {
 'EnriquesOne2024': 'https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf',
 'BombieriMumford1976': 'https://www.dam.brown.edu/people/mumford/alg_geom/papers/1976e--EnriquesIII-Bombieri-GT.pdf',
 'Raynaud1979': 'https://numdam.org/item/AST_1979__64__87_0.pdf',
 'Liedtke2015': 'https://arxiv.org/pdf/1007.0787',
 'Serre1956': 'https://csg.igrothendieck.org/wp-content/uploads/2024/05/serremex.pdf',
}
def now(): return datetime.now(timezone.utc).isoformat()
def sha(b): return hashlib.sha256(b).hexdigest()
def fetch(name):
 receipt_path = OUT / (name + '.fetch.json')
 if receipt_path.exists():
  raise SystemExit('Immutable capture already exists: ' + str(receipt_path))
 r={'name':name,'url':SOURCES[name],'started_at_utc':now(),'source_body_deliverable':False}
 try:
  req=urllib.request.Request(SOURCES[name],headers={'User-Agent':'Mozilla/5.0 (source provenance research)'})
  with urllib.request.urlopen(req,timeout=45) as f:
   b=f.read();r.update(status=f.status,final_url=f.url,content_type=f.headers.get('Content-Type'))
  r.update(bytes=len(b),sha256=sha(b))
  if not b.startswith(b'%PDF'): raise ValueError('Response is not PDF')
  p=OUT/(name+'.pdf');p.write_bytes(b);r['path']=str(p)
  import fitz
  doc=fitz.open(stream=b,filetype='pdf');pages=[]
  for n,page in enumerate(doc,1):
   pages.append({'pdf_page_1based':n,'text':page.get_text()})
  t=OUT/(name+'.pages.json');tb=(json.dumps(pages,ensure_ascii=False,indent=2)+'\n').encode();t.write_bytes(tb)
  r.update(pages=len(doc),text_pages_path=str(t),text_pages_sha256=sha(tb),success=True)
 except Exception as e:
  r.update(success=False,error_type=type(e).__name__,error=str(e))
 r['completed_at_utc']=now()
 receipt_path.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(r,ensure_ascii=False))
if __name__=='__main__':
 for name in sys.argv[1:]: fetch(name)
