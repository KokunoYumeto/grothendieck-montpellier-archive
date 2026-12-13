"""Reproducer of the executed local emergency-stretch pass; do not rerun on later text."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib
r=Path(__file__).resolve().parents[1]
p=r/'chapters/03_surface_zero_cycles.tex'
h=r/'records/history/ch03_before_surface_emergency_stretch'
h.mkdir(exist_ok=False)
b=p.read_bytes(); (h/p.name).write_bytes(b)
s=b.decode(); needle='\\section{Proposed surface argument}\n'
assert s.count(needle)==1
s=s.replace(needle,needle+'\\begingroup\n\\setlength{\\emergencystretch}{3em}\n',1)
s=s.rstrip()+'\n\\par\\endgroup\n';p.write_text(s)
record={'created_utc':datetime.now(timezone.utc).isoformat(),'before_sha256':hashlib.sha256(b).hexdigest(),'after_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'change':'Local emergency stretch increased from1.5em to3em for the proposed surface section; all wording and formulas retained. Group closed after final paragraph.','overfull_before':[12.60506,6.27803,4.28282,2.1108],'mathematical_change':False,'verification':'pending full build and visual inspection'}
(r/'records/CH03_SURFACE_PARAGRAPH_REFLOW.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
