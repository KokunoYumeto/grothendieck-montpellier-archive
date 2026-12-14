#!/usr/bin/env python3
"""Verify primary PDF versions and retain only external bounded text witnesses."""
from pathlib import Path
import datetime,hashlib,json,re,subprocess
ROOT=Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
CACHE=Path("/tmp/ch04_surface_primaryonly_sources/codim2")
specs=[
 ("acmv_1911.09911v2.pdf",[1,8,9,10,18,19,22,25,26,27,28],40,["1911.09911v2","12 Oct 2022"]),
 ("conrad_Kktrace_2006.pdf",[1,20,21],41,["June 17, 2006"]),
]
rows=[]
try:
 import fitz
 method="PyMuPDF"
except ImportError:
 fitz=None;method="pdftotext"
for name,pages,count,markers in specs:
 path=CACHE/name
 if fitz is not None:
  doc=fitz.open(path);actual_count=len(doc)
  texts={p:doc[p-1].get_text() for p in pages}
 else:
  info=subprocess.check_output(["pdfinfo",str(path)],text=True)
  actual_count=int(re.search(r"^Pages:\s+(\d+)",info,re.M).group(1))
  texts={p:subprocess.check_output(["pdftotext","-f",str(p),"-l",str(p),"-layout",str(path),"-"],text=True) for p in pages}
 assert actual_count==count,(name,actual_count)
 first=texts[1]
 for marker in markers:assert marker in first,(name,marker)
 witness=CACHE/(path.stem+"_selected_pages.txt")
 content="\n\n".join("PDF PAGE "+str(p)+"\n"+texts[p] for p in pages)
 witness.write_text(content)
 rows.append({"cache_path":str(path),"raw_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"pdf_pages":actual_count,"version_markers_verified":markers,"bounded_pages_extracted":pages,"external_witness":str(witness),"external_witness_sha256":hashlib.sha256(witness.read_bytes()).hexdigest(),"extraction_method":method,"visual_read_claimed":False})
 for p,t in texts.items():
  if p==1:
   print(name+" PAGE1 MARKERS: "+" | ".join(markers))
  for line in t.splitlines():
   if any(x in line for x in ["Theorem 5.10","Theorem 6.1","Lemma 4.7","Proposition 5.1","Definition 6.1","Theorem 6.2","Theorem 6.4"]):
    print(name+" PAGE"+str(p)+": "+line)
receipt={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"status":"RAW_PRIMARY_VERSIONS_AND_PAGE_COUNTS_VERIFIED","rows":rows,"all_raw_or_extracted_source_files_outside_deliverable":True}
p=ROOT/"records/derivations/ch04_surface_primaryonly_codim2_primary_version_receipt_v1.json"
if p.exists():raise RuntimeError("Preserve earlier receipt")
p.write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
print(json.dumps(receipt,sort_keys=True))
