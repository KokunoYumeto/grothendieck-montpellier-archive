"""Correct the final interface check without repeating the completed relocation."""
from pathlib import Path
import datetime,hashlib,json,os,shutil,stat
R=Path(__file__).resolve().parents[1]
D=R/'records/TOME_TEX4HT_RUNTIME_PARTIAL_RELOCATION_V1_20261206'
S=R.parent/'tex-runtime/install_disk_20261206T2210Z/usr/share/texlive/texmf-dist/tex4ht'
T=Path('/dev/shm/tome_tex4ht_runtime_20261206T2226Z')
before=json.loads((D/'BEFORE_CENSUS.json').read_text());out=[]
assert S.is_symlink() and S.resolve()==T
for p in [T]+sorted(T.rglob('*')):
 st=p.lstat();v={'path':str(p.relative_to(T)),'mode':stat.S_IMODE(st.st_mode)}
 if p.is_symlink():v.update(kind='symlink',target=os.readlink(p))
 elif p.is_dir():v.update(kind='directory')
 elif p.is_file():
  h=hashlib.sha256()
  with p.open('rb') as f:
   for b in iter(lambda:f.read(1048576),b''):h.update(b)
  v.update(kind='file',bytes=st.st_size,sha256=h.hexdigest())
 else:raise RuntimeError('unsupported file kind')
 out.append(v)
assert out==before
j={'status':'PASS_FINAL_PHYSICAL_READBACK_AND_INTERFACE','actual_verified_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_interface':str(S),'physical_target':str(T),'entries':len(out),'regular_bytes':sum(x.get('bytes',0) for x in out),'original_v1_exit_code':1,'original_failure':'The final assertion compared the newly created root symlink lstat against the original root directory lstat; the earlier complete physical copy/readback had passed, and the relocation/symlink creation had already completed. No regular file mismatch occurred.','correction':'Check source interface symlink separately; compare original census against resolved physical destination. All paths, regular bytes/hashes, directory modes and interior symlink targets agree.','workspace_free_bytes_after':shutil.disk_usage(R).free,'no_deliverable_source_or_checkpoint_removed':True}
with (D/'FINAL_INTERFACE_CORRECTION_AND_READBACK.json').open('x') as f:json.dump(j,f,indent=2);f.write('\n')
print(json.dumps(j,indent=2))
