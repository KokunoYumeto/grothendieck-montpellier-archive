#!/usr/bin/env python3
"""Download exact independently selected Milne primary author PDFs to an external cache."""
from pathlib import Path
import datetime,hashlib,json,urllib.request,urllib.parse
ROOT=Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
CACHE=Path("/tmp/ch04_surface_primaryonly_sources/picalb")
CACHE.mkdir(parents=True,exist_ok=True)
class Guard(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,req,fp,code,msg,headers,newurl):
  u=urllib.parse.urlparse(newurl)
  if u.scheme!="https" or u.hostname!="www.jmilne.org":raise RuntimeError("Unexpected redirect host")
  return super().redirect_request(req,fp,code,msg,headers,newurl)
sources=[("MilneAV2022","https://www.jmilne.org/math/xnotes/AVs.pdf","milne_AVs_2022.pdf"),("MilneJV2021","https://www.jmilne.org/math/xnotes/JVs.pdf","milne_JVs_2021.pdf"),("MilneLEC2013","https://www.jmilne.org/math/CourseNotes/LEC.pdf","milne_LEC_2013.pdf")]
rows=[]
for ident,url,name in sources:
 row={"id":ident,"url":url,"utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  with urllib.request.build_opener(Guard()).open(urllib.request.Request(url,headers={"User-Agent":"Primary mathematical source verification"}),timeout=40) as r:
   final=r.geturl();u=urllib.parse.urlparse(final)
   assert u.scheme=="https" and u.hostname=="www.jmilne.org"
   data=r.read(30_000_001)
  assert len(data)<=30_000_000 and data.startswith(b"%PDF-")
  p=CACHE/name;p.write_bytes(data);assert p.read_bytes()==data
  row.update({"status":"VERIFIED_RAW_PDF","response_url":final,"bytes":len(data),"raw_sha256":hashlib.sha256(data).hexdigest(),"external_cache":str(p),"host_checked_before_body":True})
 except Exception as e:row.update({"status":"FAILED","error":type(e).__name__+": "+str(e)})
 rows.append(row)
receipt={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"initial_derivation_sha256":"9750b566a0a77019ec3926c94b5a3d79c52f65a23c6e131775313f455194a55e","initial_physically_frozen_before_source_access":True,"sources":rows,"raw_files_inside_deliverable":False,"general_search_calls":0}
p=ROOT/"records/derivations/ch04_surface_primaryonly_picalb_primary_download_receipt_v1.json"
if p.exists():raise RuntimeError("Preserve earlier receipt")
p.write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
print(json.dumps(receipt,sort_keys=True))
