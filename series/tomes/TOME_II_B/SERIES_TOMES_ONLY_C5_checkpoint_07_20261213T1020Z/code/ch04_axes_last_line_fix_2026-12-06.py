"""Break the one remaining measured long citation into two precise sentences."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
R=Path(__file__).resolve().parents[1]
O=R/'records/history/ch04_axes_before_last_line_fix_20261206';O.mkdir()
paths=['chapters/04_axes_geometry.tex','TOME.log','TOME_WITH_HIS_TEXT.log','records/BUILD_REPORT.json']
before={}
for rel in paths:
 p=R/rel;d=O/rel;d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,d);before[rel]=hashlib.sha256(p.read_bytes()).hexdigest()
p=R/paths[0];s=p.read_text()
a="Use the blow-up decomposition and its exceptional Gysin maps\n\\citep[Expos\\'e~VII, Theorem~8.1, Corollary~8.3 and\nProposition~8.5(b), pp.~327--332]{CH04-SGA5VII}."
b="Use the blow-up decomposition of\n\\citet[Expos\\'e~VII, Theorem~8.1 and Corollary~8.3,\npp.~327--328]{CH04-SGA5VII}. Its exceptional maps are those of\nProposition~8.5(b), pp.~330--332 of the same exposition."
assert s.count(a)==1;s=s.replace(a,b,1);p.write_text(s)
data={'utc':datetime.now(timezone.utc).isoformat(),'before':before,'after_geometry_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'reason':'Only remaining measured overflow: 7.77155pt in the long blow-up citation. Source scope and mathematical text are unchanged.','validation':'Rebuild pending.'}
(R/'records/CH04_AXES_LAST_LINE_FIX_2026-12-06.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps(data,indent=2))
