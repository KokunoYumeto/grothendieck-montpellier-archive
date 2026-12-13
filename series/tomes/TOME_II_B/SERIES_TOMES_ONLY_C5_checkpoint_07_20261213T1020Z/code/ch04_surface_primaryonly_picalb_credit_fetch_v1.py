import concurrent.futures,datetime,hashlib,json,pathlib,urllib.parse,urllib.request
cache=pathlib.Path("/tmp/ch04_surface_primaryonly_credit_sources")
cache.mkdir(parents=True,exist_ok=True)
items=[
 ("milne_AVs_2022.pdf","https://www.jmilne.org/math/xnotes/AVs.pdf"),
 ("milne_JVs_2021.pdf","https://www.jmilne.org/math/xnotes/JVs.pdf"),
 ("milne_LEC_2013.pdf","https://www.jmilne.org/math/CourseNotes/LEC.pdf"),
 ("acmv_published_2023.pdf","https://api.algebraicgeometry.nl/Article/19846/2023-1-003.pdf")]
def fetch(item):
 name,url=item;host=urllib.parse.urlparse(url).hostname
 class Guard(urllib.request.HTTPRedirectHandler):
  def redirect_request(self,req,fp,code,msg,headers,newurl):
   target=urllib.parse.urljoin(req.full_url,newurl);parsed=urllib.parse.urlparse(target)
   if parsed.scheme!="https" or parsed.hostname!=host: raise RuntimeError("Cross-host redirect rejected")
   return super().redirect_request(req,fp,code,msg,headers,target)
 begin=datetime.datetime.now(datetime.timezone.utc).isoformat()
 try:
  with urllib.request.build_opener(Guard()).open(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"}),timeout=45) as response:
   final=response.geturl()
   if urllib.parse.urlparse(final).hostname!=host: raise RuntimeError("Response host rejected before body read")
   raw=response.read()
  if not raw.startswith(b"%PDF"): raise RuntimeError("Not a PDF")
  p=cache/name;p.write_bytes(raw)
  return {"name":name,"requested_url":url,"final_url":final,"verified_host":host,"path":str(p),"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),"fetch_begin_utc":begin,"fetch_end_utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}
 except Exception as e:
  return {"name":name,"requested_url":url,"fetch_begin_utc":begin,"error":str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 rows=list(pool.map(fetch,items))
receipt={"phase":"Postfreeze C4b credit and unscaled-polarization primary verification","rows":rows}
(cache/"download_receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
print(json.dumps(receipt))
