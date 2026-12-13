"""Remove only byte-proved scratch duplicates; never touch checkpoint ZIPs or deliverables."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
R=Path(__file__).resolve().parents[1];W=R.parent
out=R/'records/CH04_TEMPORARY_DUPLICATE_RECLAMATION_2026-12-06.json'
assert not out.exists()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
targets=[W/'tmp_work_source001_approved',W/'tmp_work_cp05',W/'tmp_work_cp08',W/'tmp_sources']
candidate=[]
for base in targets:
 for p in base.rglob('*'):
  if p.is_file() and not p.is_symlink() and p.suffix.lower() not in ['.zip']:
   candidate.append((p,p.stat().st_size))
sizes={n for _,n in candidate if n>0};retained={}
# Only frozen/historical records and immutable supplied inputs serve as witnesses.
for base in [R/'records',W/'source',W/'source_updates']:
 for p in base.rglob('*'):
  if p.is_file() and not p.is_symlink() and p.stat().st_size in sizes:
   retained.setdefault((p.stat().st_size,sha(p)),p)
removed=[]
for p,size in candidate:
 if size==0:continue
 h=sha(p);witness=retained.get((size,h))
 if witness is None:continue
 assert str(p).startswith(str(W)+'/tmp_') and '.zip'!=p.suffix.lower()
 assert p.read_bytes()==witness.read_bytes()
 removed.append({'scratch_duplicate':str(p),'retained_identical_file':str(witness),'bytes':size,'sha256':h})
 # Record and flush the reconstructible destination before removing the duplicate.
 data={'utc':datetime.now(timezone.utc).isoformat(),'policy':'Only pre-existing temporary working copies exactly equal to a retained immutable record/input; no checkpoint archive or file inside TOME_II_B is removed. Unique work remains untouched.','items':removed,'reclaimed_bytes':sum(x['bytes'] for x in removed)}
 out.write_text(json.dumps(data,indent=2)+'\n')
 p.unlink()
if not removed:out.write_text(json.dumps({'utc':datetime.now(timezone.utc).isoformat(),'items':[],'reclaimed_bytes':0},indent=2)+'\n')
print(json.dumps({'files':len(removed),'reclaimed_bytes':sum(x['bytes'] for x in removed),'receipt':str(out)},indent=2))
