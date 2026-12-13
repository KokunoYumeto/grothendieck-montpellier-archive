#!/usr/bin/env python3
"""Retrieve only the two independently selected primary PDFs, outside the deliverable."""
from pathlib import Path
import datetime, hashlib, json, urllib.request, urllib.parse
ROOT=Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
CACHE=Path("/tmp/ch04_surface_primaryonly_sources/codim2")
CACHE.mkdir(parents=True,exist_ok=True)
SOURCES=[
 {"id":"ACMV_arxiv_v2","url":"https://arxiv.org/pdf/1911.09911","host":"arxiv.org","filename":"acmv_1911.09911v2.pdf","expected_version":"arXiv:1911.09911v2, 12 October2022; 40pages"},
 {"id":"Conrad_author_2006","url":"https://math.stanford.edu/~conrad/papers/Kktrace.pdf","host":"math.stanford.edu","filename":"conrad_Kktrace_2006.pdf","expected_version":"Author PDF dated17June2006;41pages"},
]
class SameHostRedirect(urllib.request.HTTPRedirectHandler):
 def __init__(self,host):self.host=host
 def redirect_request(self,req,fp,code,msg,headers,newurl):
  parsed=urllib.parse.urlparse(newurl)
  if parsed.scheme!="https" or parsed.hostname!=self.host:
   raise RuntimeError("Redirect outside selected primary host: "+newurl)
  return super().redirect_request(req,fp,code,msg,headers,newurl)
rows=[]
for source in SOURCES:
 row=dict(source)
 row["attempt_utc"]=datetime.datetime.now(datetime.timezone.utc).isoformat()
 try:
  opener=urllib.request.build_opener(SameHostRedirect(source["host"]))
  req=urllib.request.Request(source["url"],headers={"User-Agent":"Mathematical primary-source verification","Accept":"application/pdf"})
  with opener.open(req,timeout=40) as resp:
   final=resp.geturl()
   parsed=urllib.parse.urlparse(final)
   if parsed.scheme!="https" or parsed.hostname!=source["host"]:raise RuntimeError("Final host mismatch")
   row["response_url"]=final
   row["response_content_type"]=resp.headers.get("Content-Type","")
   data=resp.read(20_000_001)
  if len(data)>20_000_000:raise RuntimeError("Unexpectedly large primary response")
  if not data.startswith(b"%PDF-"):raise RuntimeError("Response is not a PDF")
  path=CACHE/source["filename"]
  path.write_bytes(data)
  assert path.read_bytes()==data
  row.update({"status":"RAW_PDF_WRITTEN_AND_BYTES_VERIFIED","cache_path":str(path),"bytes":len(data),"raw_sha256":hashlib.sha256(data).hexdigest(),"host_verified_before_body_read":True,"raw_file_in_deliverable":False})
 except Exception as e:
  row.update({"status":"DOWNLOAD_FAILED","error":type(e).__name__+": "+str(e),"raw_sha256":None})
 rows.append(row)
receipt={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"phase":"POST_COMPLETE_PROOF_PRIMARY_BYTE_RECEIPTS","initial_memory_freeze_utc":"2026-12-06 03:42:02 UTC","complete_proof_sha256":"76f1094c5cf4d700710bbc51244b739d1a2b7251ee331683d7ea4b5ab8618fca","general_search_calls":0,"sources":rows,"raw_sources_and_extractions_location":"External /tmp cache only"}
p=ROOT/"records/derivations/ch04_surface_primaryonly_codim2_primary_download_receipt_v1.json"
if p.exists():raise RuntimeError("Preserve earlier receipt; choose a new version")
p.write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
assert json.loads(p.read_text())==receipt
print(json.dumps(receipt,sort_keys=True))
