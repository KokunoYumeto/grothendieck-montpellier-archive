"""Import exact frozen work after verifying every source and permitted collision."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

root=Path(__file__).resolve().parents[1]
stage=Path('/tmp/tome_ch04_post_checkpoint18')
receipt=root/'records/CH04_STAGED_MEMORY_IMPORT_2026-12-06.json'
assert not receipt.exists()
allowed={
 'chapters/04_axes_geometry.tex':'3f021c09c4f899f71e2e2ec52602c2a07598031bfb2c154cc62c6043e8212e7b',
 'chapters/04_axes_monodromy.tex':'d2c4c0cdd710097cd2f1b2005144e332ff77de71c048bd5599bf7b9e9410e3d2'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
items=[]
for actor in ['root','surface','quaternionic','axes']:
 for p in sorted((stage/actor).rglob('*')):
  assert not p.is_symlink()
  if not p.is_file() or '__pycache__' in p.parts:continue
  assert p.suffix.lower() not in {'.pdf','.zip'},'External or checkpoint binary in staging'
  rel=str(p.relative_to(stage/actor));target=root/rel
  h=sha(p)
  if target.exists() and sha(target)!=h:
   assert rel in allowed and sha(target)==allowed[rel], 'Unexpected collision: '+rel
  items.append((actor,p,rel,h,p.stat().st_size))
out=[]
for actor,p,rel,h,size in items:
 target=root/rel
 assert sha(p)==h and p.stat().st_size==size,'Staging changed during import: '+str(p)
 old=None
 if target.exists() and sha(target)!=h:
  old=sha(target)
  saved=root/'records/history/ch04_axes_before_memory_integration'/rel
  saved.parent.mkdir(parents=True,exist_ok=True)
  assert not saved.exists()
  shutil.copy2(target,saved);assert sha(saved)==old
 if not target.exists() or sha(target)!=h:
  target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,target)
  if rel.startswith('chapters/'):target.chmod(0o644)
 assert sha(target)==h
 out.append({'actor':actor,'source':str(p),'path':rel,'bytes':size,'sha256':h,
             'previous_candidate_sha256_preserved':old})
result={'at_utc':datetime.now(timezone.utc).isoformat(),'files':out,
        'exact_bytes_verified':True,
        'scope':'Frozen derivations, source ledgers, original memory receipts, programs and candidate production sections. No new section is admitted or added to the active chapter wrapper.'}
with receipt.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'files':len(out),'bytes':sum(x['bytes'] for x in out),'receipt':str(receipt)},indent=2))
