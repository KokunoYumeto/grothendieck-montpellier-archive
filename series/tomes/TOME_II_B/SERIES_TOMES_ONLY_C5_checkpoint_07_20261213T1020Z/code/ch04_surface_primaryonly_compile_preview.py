#!/usr/bin/env python3
"""Compile only the worker's standalone candidate and retain every pass output."""
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys
ROOT=Path("/tmp/tome_ch04_post_checkpoint18/surface")
CODE=ROOT/"code"
BUILD=CODE/"ch04_surface_primaryonly_preview_build"
BUILD.mkdir(parents=True,exist_ok=True)
job="ch04_surface_primaryonly_section_preview"
tex=job+".tex"
commands=[
 ["pdflatex","-interaction=nonstopmode","-halt-on-error","-output-directory",str(BUILD),tex],
 ["bibtex",str(BUILD/job)],
 ["pdflatex","-interaction=nonstopmode","-halt-on-error","-output-directory",str(BUILD),tex],
 ["pdflatex","-interaction=nonstopmode","-halt-on-error","-output-directory",str(BUILD),tex],
]
results=[]
for index, command in enumerate(commands,1):
    proc=subprocess.run(command,cwd=CODE,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=45)
    out=BUILD/("ch04_surface_primaryonly_compile_pass_"+str(index)+".txt")
    out.write_text(proc.stdout,encoding="utf-8")
    results.append({"pass":index,"command":command,"exit_code":proc.returncode,"output":str(out),"output_sha256":hashlib.sha256(out.read_bytes()).hexdigest()})
    if proc.returncode:
        print(proc.stdout[-6000:])
        break
pdf=BUILD/(job+".pdf")
report={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"passes":results,"success":len(results)==4 and all(x["exit_code"]==0 for x in results)}
if pdf.exists():
    report["pdf"]={"path":str(pdf),"sha256":hashlib.sha256(pdf.read_bytes()).hexdigest(),"bytes":pdf.stat().st_size}
dest=ROOT/"records"/"derivations"/"ch04_surface_primaryonly_compile_receipt_v1.json"
dest.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,sort_keys=True))
sys.exit(0 if report["success"] else 1)
