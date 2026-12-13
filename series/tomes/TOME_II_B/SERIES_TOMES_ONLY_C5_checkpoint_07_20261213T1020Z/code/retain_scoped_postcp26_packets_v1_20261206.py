"""Copy only explicitly listed authored audit payloads; verify hashes before and after."""
from pathlib import Path, PurePosixPath
import datetime, hashlib, json, shutil, stat

R=Path(__file__).resolve().parents[1]
W=R.parent
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''): h.update(b)
 return h.hexdigest()
def safe(s):
 p=PurePosixPath(s)
 assert s and not p.is_absolute() and '..' not in p.parts and str(p)==s
 return s
specs=[
 ('offline_exact_20261206/s1/post_checkpoint26','GEOMETRIC_AUDIT_RETENTION_MANIFEST_V1.json','a15ed9009fb87947c875bee72bab3d62e828ecbc9b843f504da3578b299d671b','records/CH04_GEOMETRIC_S1_AUDIT_AND_PRIMARY_V1_20261206'),
 ('offline_exact_20261206/s1/post_checkpoint26/geometric_row_concordance_v1_20261206','RETENTION_MANIFEST_V1.json','ab3b3879bda9ac99ceab9e38e9db96f8a476847970ae360df1d05f302d590ce2','records/CH04_GEOMETRIC_ROW_CONCORDANCE_V1_20261206'),
 ('offline_exact_20261206/s1/post_checkpoint26/spectral_literature_primary_v1_20261206','RETENTION_MANIFEST_V1.json',None,'records/CH04_GEOMETRIC_SPECTRAL_PRIMARY_V1_20261206'),
 ('offline_exact_20261206/guard/telegram004_metadata_intake_v1_20261206','FINAL_CENSUS_V1.json','00aadb55c0c7e7c5ea38a918b1a55906d99a67b2e893d23d08e665707a9db0a3','records/TELEGRAM004_METADATA_INTAKE_V1_20261206'),
]
out=[]
for source,manifest,expected,dest in specs:
 src=W/source; m=src/manifest; digest=sha(m)
 if expected is not None: assert digest==expected
 d=json.loads(m.read_text()); rows=d.get('entries',d.get('files'))
 assert isinstance(rows,list)
 normalized=[]
 for v in rows:
  rel=safe(v['relative_path']); p=src/rel
  assert p.is_file() and not p.is_symlink()
  assert p.stat().st_size==v['bytes'] and sha(p)==v['sha256']
  if 'mode' in v:
   mode=int(v['mode'],8) if isinstance(v['mode'],str) else v['mode']
   assert stat.S_IMODE(p.stat().st_mode)==mode
  normalized.append((rel,p,v['bytes'],v['sha256']))
 assert len({v[0] for v in normalized})==len(normalized)
 assert manifest not in {v[0] for v in normalized}
 if 'entry_count' in d: assert len(rows)==d['entry_count']
 if 'total_bytes' in d: assert sum(v[2] for v in normalized)==d['total_bytes']
 if 'files_before_self' in d:
  assert len(rows)==d['files_before_self']
  assert sum(v[2] for v in normalized)==d['bytes_before_self']
 normalized.append((manifest,m,m.stat().st_size,digest))
 target=R/dest; assert not target.exists(); target.mkdir(parents=True)
 for rel,p,size,hash_ in normalized:
  q=target/rel; q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
  assert q.stat().st_size==size and sha(q)==hash_
 assert {str(p.relative_to(target)) for p in target.rglob('*') if p.is_file()}=={v[0] for v in normalized}
 out.append({'source':str(src),'destination':dest,'manifest_sha256':digest,'manifest_hash_preannounced':expected is not None,'files':len(normalized),'bytes':sum(v[2] for v in normalized),'all_sizes_and_hashes_verified':True})
result={'actual_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'packets':out,'raw_external_source_pdfs_images_extractions_copied':False,'mathematical_statuses_changed':False}
p=R/'records/POSTCP26_SCOPED_PACKET_RETENTION_ACTUAL_V1_20261206.json';assert not p.exists();p.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
