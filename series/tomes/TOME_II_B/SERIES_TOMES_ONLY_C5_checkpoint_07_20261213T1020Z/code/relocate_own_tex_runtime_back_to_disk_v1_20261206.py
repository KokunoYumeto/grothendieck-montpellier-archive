"""Reduce shared-memory residency without changing any TeX runtime byte or interface."""
from pathlib import Path
import hashlib,shutil,os,json,datetime
W=Path(__file__).resolve().parents[2];R=W/'TOME_II_B'
S=Path('/dev/shm/tome_tex_runtime_install_20261206T2031Z');D=W/'tex-runtime/install_disk_20261206T2210Z';link=W/'tex-runtime/install'
receipt=R/'records/TOME_TEX_RUNTIME_DISK_RETURN_V1_20261206.json'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def census(base):
 rows=[]
 for folder,dirs,files in os.walk(base,followlinks=False):
  for name in sorted(dirs+files):
   p=Path(folder)/name;r={'path':str(p.relative_to(base)),'mode':p.lstat().st_mode}
   if p.is_symlink():r.update(kind='symlink',target=os.readlink(p))
   elif p.is_dir():r.update(kind='directory')
   elif p.is_file():r.update(kind='file',bytes=p.stat().st_size,sha256=sha(p))
   else:raise ValueError(str(p))
   rows.append(r)
 return sorted(rows,key=lambda r:r['path'])
started=now();assert S.is_dir() and not S.is_symlink() and link.is_symlink() and link.resolve()==S and not D.exists() and not receipt.exists()
before=census(S);assert len(before)==33936 and sum(r.get('bytes',0) for r in before)==332558557
assert shutil.disk_usage(W).free>sum(r.get('bytes',0) for r in before)+50*1024*1024
shutil.copytree(S,D,symlinks=True);assert census(D)==before
temp=link.with_name('install_disk_link_new');assert not temp.exists();os.symlink(D,temp,target_is_directory=True);os.replace(temp,link)
assert census(link)==before
result={'actual_started_utc':started,'actual_verified_utc':now(),'source':str(S),'destination':str(D),'interface_preserved':str(link),'all_entries':len(before),'regular_files':sum(r['kind']=='file' for r in before),'regular_bytes':sum(r.get('bytes',0) for r in before),'exact_census_sha256':hashlib.sha256(json.dumps(before,sort_keys=True).encode()).hexdigest(),'scope':'Only the reusable downloaded TeX runtime; every byte, mode and symlink target verified before removing its redundant shared-memory copy. No deliverable, supplied source or earlier checkpoint changed.','reason':'Repeated LuaLaTeX child signal9; cause not established. Measured host shared-memory residency is high. This bounded reversible runtime relocation frees332.6MB shared memory without changing software.'}
receipt.write_text(json.dumps(result,indent=2)+'\n')
shutil.rmtree(S);assert link.resolve()==D and D.is_dir()
result.update(actual_completed_utc=now(),redundant_shared_memory_copy_removed_after_exact_verification=True,workspace_free_bytes=shutil.disk_usage(W).free)
receipt.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
