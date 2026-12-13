#!/usr/bin/env python3
"""Postfreeze primary-site retrieval for the inherited-method comparison only."""
import datetime, hashlib, json
from pathlib import Path
import urllib.parse, urllib.request
ROOT=Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
CACHE=Path("/tmp/ch04_surface_primaryonly_sources")
LOG=ROOT/"records"/"derivations"/"ch04_surface_primaryonly_postfreeze_exposure_log.jsonl"
TARGETS=[
 ("postfreeze_biswas_hogadi_v1.pdf","https://arxiv.org/pdf/1311.6086v1","Primary theorem behind inherited Hilbert-square fundamental groups"),
 ("postfreeze_ambrosi_v1.pdf","https://arxiv.org/pdf/1810.06480v1","Primary hypotheses for the separate geometric-Tate corollary"),
 ("postfreeze_borel_serre_1958.pdf","https://www.numdam.org/item/BSMF_1958__86__97_0.pdf","Direct arbitrary-characteristic GRR formulation and bibliography locator precision"),
 ("postfreeze_morrow_query.xml","https://export.arxiv.org/api/query?"+urllib.parse.urlencode({"search_query":'ti:"A variational Tate conjecture in crystalline cohomology"',"start":0,"max_results":3}),"Direct primary-site metadata discovery for the exact Morrow work named in incoming current001"),
]
class Guard(urllib.request.HTTPRedirectHandler):
    def __init__(self,host): super().__init__(); self.host=host
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        q=urllib.parse.urlparse(newurl)
        if q.scheme!="https" or q.hostname!=self.host:
            raise RuntimeError("Cross-host redirect rejected before reading "+newurl)
        return super().redirect_request(req,fp,code,msg,headers,newurl)
CACHE.mkdir(parents=True,exist_ok=True)
records=[]
for name,url,purpose in TARGETS:
    item={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"phase":"POSTFREEZE_PRIMARY_SOURCE_RETRIEVAL","url":url,"purpose":purpose,"independent_proof_v2_sha256":"decf37a0a91d986f34e9f08dd956a1e936290565998f84afe60dadb79f179dda"}
    try:
        host=urllib.parse.urlparse(url).hostname
        opener=urllib.request.build_opener(Guard(host))
        with opener.open(urllib.request.Request(url,headers={"User-Agent":"Primary-source verification"}),timeout=30) as resp:
            final=resp.geturl()
            if urllib.parse.urlparse(final).hostname!=host:
                raise RuntimeError("Final host rejected before reading")
            raw=resp.read()
        p=CACHE/name
        if p.exists() and p.read_bytes()!=raw:
            raise FileExistsError("Differing cached source "+str(p))
        if not p.exists(): p.write_bytes(raw)
        item.update({"status":"retrieved","final_url":final,"final_host":host,"path":str(p),"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),"text_opened_by_this_retrieval":False})
    except Exception as exc:
        item.update({"status":"failed","error":repr(exc)})
    with LOG.open("a",encoding="utf-8") as stream: stream.write(json.dumps(item,sort_keys=True)+"\n")
    records.append(item)
    print(json.dumps(item,sort_keys=True),flush=True)
dest=ROOT/"records"/"derivations"/"ch04_surface_primaryonly_postfreeze_primary_retrieval_v1.json"
payload=(json.dumps(records,indent=2,sort_keys=True)+"\n").encode()
if dest.exists() and dest.read_bytes()!=payload: raise FileExistsError(str(dest))
if not dest.exists(): dest.write_bytes(payload)
