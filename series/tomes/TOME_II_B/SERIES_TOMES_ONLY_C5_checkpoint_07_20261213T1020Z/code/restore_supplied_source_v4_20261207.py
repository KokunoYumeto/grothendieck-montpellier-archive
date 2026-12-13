"""Restore the unchanged supplied ZIP into its absent transient source path."""
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone
import hashlib, json, os, shutil, stat, zipfile

R=Path(__file__).resolve().parents[1]
Z=R.parent/'upload/TOME_II_B.zip'
D=Path('/tmp/tome_supplied_source_20261206T2114Z')
O=R/'records/SUPPLIED_SOURCE_EXACT_RESTORATION_V4_20261207'
assert not O.exists() and not D.exists()
assert (R.parent/'source').is_symlink()
assert os.readlink(R.parent/'source')==str(D)
O.mkdir()
def now():return datetime.now(timezone.utc).isoformat()
def identity(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return {'bytes':p.stat().st_size,'sha256':h.hexdigest()}
x={'actual_started_utc':now(),'source_archive':str(Z),'source_archive_identity':identity(Z),
   'destination':str(D),'destination_was_absent':True,'status':'RUNNING','restored_members':0}
p=O/'ACTUAL_RESTORATION_RECEIPT_V4.json'
def save():p.write_text(json.dumps(x,indent=2)+'\n')
save()
try:
 with zipfile.ZipFile(Z) as z:
  infos=z.infolist();names=set();total=0
  for i in infos:
   q=PurePosixPath(i.filename)
   assert not q.is_absolute() and '..' not in q.parts and i.filename not in names
   assert not stat.S_ISLNK(i.external_attr>>16)
   names.add(i.filename);total+=i.file_size
  assert shutil.disk_usage(D.parent).free>=total+64*1048576
  D.mkdir()
  census=hashlib.sha256()
  for i in infos:
   q=D/i.filename
   if i.is_dir():q.mkdir(parents=True,exist_ok=True);continue
   q.parent.mkdir(parents=True,exist_ok=True)
   with z.open(i) as src,q.open('xb') as dst:shutil.copyfileobj(src,dst,1048576)
   h=identity(q);assert h['bytes']==i.file_size
   mode=(i.external_attr>>16)&0o777
   if mode:os.chmod(q,mode)
   census.update((i.filename+'\0'+str(h['bytes'])+'\0'+h['sha256']+'\n').encode())
   x['restored_members']+=1
  x['raw_payload_bytes']=total;x['ordered_member_identity_digest']=census.hexdigest()
 for rel,size,digest in [
  ('tools/tome_done.py',14929,'ffd9d0f3019e903f6a271b720ded0da9fc566502d72072d5eef5ba0be3940927'),
  ('volumes/VOL_III_A_MOTIVES/continuation/axes_integration/full_geometry_referee/stage/VOL_III_A_MOTIVES_papers_axes.tex',523738,'fd9c7226956b94e9280fde3508c489e2279cdac3a8c15e0ceb24e378337714fa')]:
  h=identity(D/rel);assert h=={'bytes':size,'sha256':digest}
 x['two_previously_bound_source_identities_match']=True
 x['archive_unchanged']=identity(Z)==x['source_archive_identity'];assert x['archive_unchanged']
 x['status']='PASS_EXACT_SOURCE_RESTORATION'
except BaseException as e:
 x['status']='FAILED';x['exception']=repr(e);raise
finally:
 x['actual_completed_utc']=now();save();print(json.dumps(x,indent=2))
