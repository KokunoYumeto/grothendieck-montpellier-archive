"""Take the complete paused checkpoint18 snapshot and verify every copied byte."""
from datetime import datetime,timezone
from pathlib import Path
import hashlib,json,shutil
root=Path(__file__).resolve().parents[1]
base=Path('/dev/shm/tome_ii_b_checkpoint18');base.mkdir(exist_ok=True)
dest=base/'snapshot/TOME_II_B';assert not dest.exists()
now=datetime.now(timezone.utc);assert now>=datetime(2026,12,6,1,17,36,930990,tzinfo=timezone.utc)
record={'snapshot_started_utc':now.isoformat(),'checkpoint_ordinal':18,'destination':str(dest),
 'writers':'All three active workers explicitly confirmed paused filesystem writes. The quaternionic computation completed before its pause. The root waits for the unchanged checker to finish before invoking this snapshot.',
 'policy':'Complete immutable working-tree copy. Existing build-cache exclusions only; no source or historical audit material removed. Every included file set and SHA256 is checked after copying.'}
receipt=root/'records/CHECKPOINT_18_SNAPSHOT.json';assert not receipt.exists();receipt.write_text(json.dumps(record,indent=2)+'\n')
def ignored(directory,names):return [n for n in names if n=='__pycache__' or any(n.endswith(s) for s in ('.synctex.gz','.fls','.fdb_latexmk'))]
shutil.copytree(root,dest,ignore=ignored)
def included(tree):return {str(p.relative_to(tree)):p for p in tree.rglob('*') if p.is_file() and '__pycache__' not in p.parts and not any(p.name.endswith(s) for s in ('.synctex.gz','.fls','.fdb_latexmk'))}
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
source=included(root);copied=included(dest);assert source.keys()==copied.keys(),'Concurrent file-set change'
for n,p in source.items():assert sha(p)==sha(copied[n]),'Concurrent modification: '+n
result=dict(record,snapshot_completed_utc=datetime.now(timezone.utc).isoformat(),files=len(copied),bytes=sum(p.stat().st_size for p in copied.values()),status='Complete; every included member hash equals the paused working tree; workers may resume.')
(base/'snapshot_completed.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
