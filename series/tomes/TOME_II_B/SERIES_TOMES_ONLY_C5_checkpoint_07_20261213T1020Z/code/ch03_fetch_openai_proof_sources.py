#!/usr/bin/env python3
from pathlib import Path
import urllib.request,json,hashlib,datetime
b=Path(__file__).resolve().parents[2]
root="https://raw.githubusercontent.com/openai/math/main/preprints/"
sets={"ks":("A-Conditional-Reduction-for-Algebraic-Kuga-Satake-Correspondences-September-10-2026",["sections/cycles","sections/clifford","sections/generic","sections/specialization","sections/special_data","sections/conclusion","references/dependency-table","references"]),"bloch":("Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026",["sections/reductions","sections/nonrank","sections/conclusion","bibliography"])}
rows=[]
for tag,(folder,files) in sets.items():
 for name in files:
  url=root+folder+"/build/"+name+".tex"
  path=b/"tmp_sources"/("ch03_openai_"+tag+"_"+name.split("/")[-1]+".tex")
  if not path.exists():
   path.write_bytes(urllib.request.urlopen(url,timeout=60).read())
  rows.append({"url":url,"path":str(path.relative_to(b)),"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"bytes":path.stat().st_size})
(b/"tmp_sources/ch03_openai_proof_fetch_receipt.json").write_text(json.dumps({"at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"sources":rows},indent=2)+"\n")
print(json.dumps(rows,indent=2))
