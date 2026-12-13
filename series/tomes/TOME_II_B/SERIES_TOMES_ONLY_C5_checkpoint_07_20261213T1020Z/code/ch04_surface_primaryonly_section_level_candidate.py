#!/usr/bin/env python3
"""Preserve the frozen integrated chapter candidate, then make it a section insert."""
import datetime, hashlib, json, re
from pathlib import Path
ROOT=Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
REC=ROOT/"records"/"derivations"
path=ROOT/"chapters"/"04_surface_reduction.tex"
raw=path.read_bytes()
old_hash=hashlib.sha256(raw).hexdigest()
if old_hash!="55c34cb4c855cb3e44768753b8ed9137671b4cda0ceed89cb68cf45a8a396935":
    raise ValueError("Current candidate differs from the frozen review version")
backup=REC/"ch04_surface_primaryonly_integrated_candidate_v2.tex"
if backup.exists():
    if backup.read_bytes()!=raw:
        raise FileExistsError(str(backup))
else:
    backup.write_bytes(raw)
text=raw.decode()
if text.count(r"\chapter{")!=1 or text.count(r"\section{")!=4:
    raise ValueError("Unexpected heading hierarchy")
formal_before=re.findall(r"\\label\{((?:thm|lem):[^}]+)\}",text)
text=text.replace(r"\section{",r"\subsection{")
text=text.replace(r"\chapter{",r"\section{")
text=text.replace(r"\label{chap:ch04-surface-reduction}",r"\label{sec:ch04-surface-reduction}")
formal_after=re.findall(r"\\label\{((?:thm|lem):[^}]+)\}",text)
if formal_before!=formal_after:
    raise ValueError("Result labels changed")
new=text.encode()
path.write_bytes(new)
receipt=json.loads((REC/"ch04_surface_primaryonly_integrated_candidate_receipt_v2.json").read_text())
receipt.update({
 "utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "bytes":len(new),
 "sha256":hashlib.sha256(new).hexdigest(),
 "previous_integrated_candidate":str(backup),
 "previous_integrated_sha256":old_hash,
 "heading_scope":"Section-level insert beneath the chapter heading already supplied by chapters/04_standard_conjectures.tex; four internal headings are subsections.",
 "all_labels":re.findall(r"\\label\{([^}]+)\}",text),
 "compiled":False
})
receipt["changes"].append("Preserved the chapter-level freeze, then changed only heading hierarchy and the top heading label for insertion under the existing Chapter 4.")
out=REC/"ch04_surface_primaryonly_integrated_candidate_receipt_v3.json"
payload=(json.dumps(receipt,indent=2,sort_keys=True)+"\n").encode()
if out.exists():
    raise FileExistsError(str(out))
out.write_bytes(payload)
print(payload.decode(),end="")
