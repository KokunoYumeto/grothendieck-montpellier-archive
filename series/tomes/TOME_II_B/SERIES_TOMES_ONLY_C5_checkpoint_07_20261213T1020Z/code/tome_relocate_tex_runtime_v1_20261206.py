from pathlib import Path
import hashlib,shutil,os,json,datetime
root=Path('/workspace/scratch/5bf771930fc0')
src=root/'tex-runtime/install';dst=Path('/dev/shm/tome_tex_runtime_install_20261206T2031Z')
receipt=Path('/tmp/TOME_TEX_RUNTIME_RELOCATION_V1_20261206.json')
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def census(base):
 out=[]
 for folder,dirs,files in os.walk(base,followlinks=False):
  for name in sorted(dirs+files):
   p=Path(folder)/name;row={'path':str(p.relative_to(base)),'mode':p.lstat().st_mode}
   if p.is_symlink():row.update(kind='symlink',target=os.readlink(p))
   elif p.is_dir():row.update(kind='directory')
   elif p.is_file():row.update(kind='file',bytes=p.stat().st_size,sha256=sha(p))
   else:raise ValueError(str(p))
   out.append(row)
 return sorted(out,key=lambda r:r['path'])
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
assert src.is_dir() and not src.is_symlink() and not dst.exists() and not receipt.exists()
before=census(src);shutil.copytree(src,dst,symlinks=True)
after=census(dst);assert before==after
old=src.with_name('install_verified_relocation_before');assert not old.exists()
os.rename(src,old)
try:os.symlink(dst,src,target_is_directory=True)
except BaseException:
 os.rename(old,src);raise
assert census(src)==before
shutil.rmtree(old)
result={'started_utc':started,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_path_preserved_as_symlink':str(src),'exact_content_target':str(dst),'reason':'Workspace volume filled; reusable external TeX runtime moved without changing any deliverable, source attachment or checkpoint.','all_entries_verified':len(before),'regular_files':sum(r['kind']=='file' for r in before),'total_regular_bytes':sum(r.get('bytes',0) for r in before),'census_sha256':hashlib.sha256(json.dumps(before,sort_keys=True).encode()).hexdigest(),'free_workspace_bytes':shutil.disk_usage(root).free,'checkpoint_files_changed':False}
receipt.write_text(json.dumps(result,indent=2)+'\n')
shutil.copy2(Path(__file__),root/'TOME_II_B/code'/Path(__file__).name)
shutil.copy2(receipt,root/'TOME_II_B/records'/receipt.name)
print(json.dumps(result,indent=2))
