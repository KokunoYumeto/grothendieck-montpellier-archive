"""Copy the complete paused work tree for the still-outstanding scheduled17 save."""
from datetime import datetime,timezone
from pathlib import Path
import hashlib,json,shutil

root=Path(__file__).resolve().parents[1]
base=Path('/dev/shm/tome_ii_b_checkpoint17_retry');base.mkdir(exist_ok=True)
dest=base/'snapshot/TOME_II_B'
assert not dest.exists()
receipt=root/'records/CHECKPOINT_17_RETRY_SNAPSHOT.json';assert not receipt.exists()
record={'snapshot_started_utc':datetime.now(timezone.utc).isoformat(),
 'destination':str(dest),'checkpoint_ordinal':17,
 'policy':'Both proof workers confirmed paused writes. The scope worker was interrupted after repeated pause requests received no acknowledgement; no further model writes can start. Copy the current tree, excluding existing-policy build caches, then compare every source member hash and the complete file set to detect any pending write. Release workers only after this verification.',
 'status':'Snapshot initiation record; the completed result is written beside the archive and copied back after save.',
 'retry_decision':'records/CHECKPOINT_17_RETRY_DECISION.json'}
with receipt.open('x') as f:json.dump(record,f,indent=2);f.write('\n')
def ignored(directory,names):
 return [n for n in names if n=='__pycache__' or any(n.endswith(s) for s in ('.synctex.gz','.fls','.fdb_latexmk'))]
shutil.copytree(root,dest,ignore=ignored)
def included(base):
 return {str(p.relative_to(base)):p for p in base.rglob('*') if p.is_file() and '__pycache__' not in p.parts and not any(p.name.endswith(s) for s in ('.synctex.gz','.fls','.fdb_latexmk'))}
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
source_files=included(root);copied_files=included(dest)
assert source_files.keys()==copied_files.keys(),'File list changed during snapshot'
for n,p in source_files.items():assert digest(p)==digest(copied_files[n]),'File changed during snapshot: '+n
result=dict(record,snapshot_completed_utc=datetime.now(timezone.utc).isoformat(),
 status='complete; immutable snapshot available; writers may resume',
 files=len(copied_files),verification='Complete file set and every member SHA256 equal the paused working tree after copying.')
with (base/'snapshot_completed.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps(result,indent=2))
