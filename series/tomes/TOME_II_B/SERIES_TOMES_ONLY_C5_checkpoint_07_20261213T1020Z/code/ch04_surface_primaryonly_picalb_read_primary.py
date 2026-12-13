#!/usr/bin/env python3
"""Read only selected primary-author PDF pages; cache source text/images externally."""
from pathlib import Path
import argparse,datetime,hashlib,json
import fitz
P=argparse.ArgumentParser()
P.add_argument("source",choices=["avs","jvs","lec"]);P.add_argument("pages",nargs="+",type=int)
P.add_argument("--render",action="store_true")
a=P.parse_args()
root=Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
cache=Path("/tmp/ch04_surface_primaryonly_sources/picalb")
names={"avs":"milne_AVs_2022.pdf","jvs":"milne_JVs_2021.pdf","lec":"milne_LEC_2013.pdf"}
path=cache/names[a.source];doc=fitz.open(path)
out=[];images=[]
for page in a.pages:
 assert 1<=page<=len(doc)
 text=doc[page-1].get_text()
 out.append("PRIMARY "+a.source+" PDF PAGE "+str(page)+"\n"+text)
 if a.render:
  p=cache/(a.source+"_page_"+str(page)+".png")
  doc[page-1].get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(p);images.append(str(p))
w=cache/(a.source+"_read_"+"_".join(map(str,a.pages))+".txt")
w.write_text("\n\n".join(out))
receipt={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"source":a.source,"primary_path":str(path),"raw_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"pdf_pages":len(doc),"opened_pages":a.pages,"text_witness":str(w),"text_witness_sha256":hashlib.sha256(w.read_bytes()).hexdigest(),"rendered_images":images,"visual_read_claimed":False,"raw_text_and_images_inside_deliverable":False}
with (root/"records/derivations/ch04_surface_primaryonly_picalb_primary_read_events_v1.jsonl").open("a") as f:f.write(json.dumps(receipt,sort_keys=True)+"\n")
print("\n\n".join(out))
print("RECEIPT "+json.dumps(receipt,sort_keys=True))
