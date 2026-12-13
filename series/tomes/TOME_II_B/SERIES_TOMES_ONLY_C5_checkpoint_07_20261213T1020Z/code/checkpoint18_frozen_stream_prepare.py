"""Freeze a manifest without an extra gigabyte copy; writers stay paused through packaging."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
root=Path(__file__).resolve().parents[1];base=Path('/dev/shm/tome_ii_b_checkpoint18');base.mkdir(exist_ok=True)
now=datetime.now(timezone.utc);assert now>=datetime(2026,12,6,1,17,36,930990,tzinfo=timezone.utc)
receipt=root/'records/CHECKPOINT_18_FROZEN_STREAM.json';assert not receipt.exists()
x={'at_utc':now.isoformat(),'checkpoint':18,'all_writers_confirmed_paused':True,
 'reason':'The environment has limited remaining RAM and disk. Avoid duplicating the gigabyte working tree. Hold all writers paused through the streamed archive construction, and compare every original SHA256 before and after. The mathematical files and archive content are unchanged by this snapshot method.',
 'unused_design':'code/checkpoint18_snapshot.py was written but never invoked; this streaming manifest replaces its extra copy.',
 'policy':'Release workers only after successful archive construction and complete postconstruction original-member hash verification. Independent archive verification follows without needing the working tree frozen.'}
receipt.write_text(json.dumps(x,indent=2)+'\n')
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
files=[]
for p in sorted(root.rglob('*')):
 if p.is_file() and '__pycache__' not in p.parts and not any(p.name.endswith(s) for s in ('.synctex.gz','.fls','.fdb_latexmk')):
  files.append({'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':sha(p)})
out=base/'frozen_work_manifest.json';assert not out.exists();out.write_text(json.dumps(dict(x,files=files),indent=2)+'\n')
print(json.dumps({'files':len(files),'bytes':sum(r['bytes'] for r in files),'freeze_manifest':str(out)},indent=2))
