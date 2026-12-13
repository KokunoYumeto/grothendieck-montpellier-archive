"""Relocate only this task's reusable tex4ht runtime, with exact readback first."""
from pathlib import Path
import datetime,hashlib,json,os,shutil,stat
R=Path(__file__).resolve().parents[1]
SRC=R.parent/'tex-runtime/install_disk_20261206T2210Z/usr/share/texlive/texmf-dist/tex4ht'
DST=Path('/dev/shm/tome_tex4ht_runtime_20261206T2226Z')
D=R/'records/TOME_TEX4HT_RUNTIME_PARTIAL_RELOCATION_V1_20261206'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def census(root):
 out=[]
 for p in [root]+sorted(root.rglob('*')):
  st=p.lstat();v={'path':str(p.relative_to(root)),'mode':stat.S_IMODE(st.st_mode)}
  if p.is_symlink():v.update(kind='symlink',target=os.readlink(p))
  elif p.is_dir():v.update(kind='directory')
  elif p.is_file():v.update(kind='file',bytes=st.st_size,sha256=sha(p))
  else:raise RuntimeError('unsupported file kind')
  out.append(v)
 return out
def write(p,obj):
 with p.open('x') as f:json.dump(obj,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
assert SRC.is_dir() and not SRC.is_symlink() and not DST.exists() and not D.exists()
D.mkdir();started=now();before=census(SRC);size=sum(x.get('bytes',0) for x in before)
write(D/'BEFORE_CENSUS.json',before)
assert shutil.disk_usage(DST.parent).free>size+16*1048576
shutil.copytree(SRC,DST,symlinks=True,copy_function=shutil.copy2)
after=census(DST);assert before==after
write(D/'EXACT_READBACK_BEFORE_SOURCE_REMOVAL.json',{'actual_readback_utc':now(),'source':str(SRC),'target':str(DST),'entries':len(before),'regular_bytes':size,'all_paths_modes_sizes_hashes_symlink_targets_equal':True})
shutil.rmtree(SRC);os.symlink(DST,SRC,target_is_directory=True)
assert SRC.resolve()==DST and census(SRC)==before
receipt={'status':'PASS','started_utc':started,'completed_utc':now(),'source_interface':str(SRC),'physical_target':str(DST),'entries':len(before),'regular_bytes':size,'census_sha256':sha(D/'BEFORE_CENSUS.json'),'scope':'Only our reusable tex4ht runtime subtree; no source attachment, checkpoint or deliverable removed. Exact byte/mode/link readback before removing the redundant original subtree; same source interface retained by symlink. No TeX process active. This is a runtime layout change after the earlier whole-runtime disk return receipt.','workspace_free_bytes_after':shutil.disk_usage(R).free,'shared_memory_free_bytes_after':shutil.disk_usage(DST).free}
write(D/'RECEIPT.json',receipt);print(json.dumps(receipt,indent=2))
