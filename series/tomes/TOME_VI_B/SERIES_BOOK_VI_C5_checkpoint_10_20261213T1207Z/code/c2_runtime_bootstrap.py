"""Prepare a private TeX tree for the incomplete Debian environment.
Use the same runtime dependency versions as the CP41 archive. Supply dependency
files by their names in a local cache. If --download is given, missing files
are obtained from their public locations and independently digest-checked.
From workspace root: source b/code/c2_runtime.sh; python b/code/c2_runtime_bootstrap.py --download.
"""
from pathlib import Path
import argparse,base64,hashlib,json,os,shutil,subprocess
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--cache',type=Path,default=Path('runtime/deps'))
ap.add_argument('--download',action='store_true')
ap.add_argument('--check-only',action='store_true')
args=ap.parse_args()
r=Path(os.environ['C2RT'])
archive=Path(__file__).resolve().parents[1]/'records'/'runtime_recovery_20261210'
cache=args.cache
cache.mkdir(parents=True,exist_ok=True)
extra=r/'extra'
sty=extra/'tex/latex/archive'
font=extra/'fonts/opentype/c2'
fmt=r/'var/web2c/luahbtex'
for p in (sty,font,fmt,r/'config',r/'install',extra/'maps'):p.mkdir(parents=True,exist_ok=True)
def check(p,h):
 with p.open('rb') as stream:
  found=hashlib.file_digest(stream,'sha256').hexdigest()
 if found!=h:raise ValueError('Digest mismatch: '+str(p))
 print(p.name,found)
def fetch(name,url,digest,git=False):
 p=cache/name
 if not p.exists() and args.download:
  tmp=p.with_suffix('.download')
  subprocess.run(['curl','-fsSL','--max-time','180','-o',str(tmp),url],check=True)
  if git:tmp.write_bytes(base64.b64decode(json.loads(tmp.read_bytes())['content']))
  check(tmp,digest)
  tmp.replace(p)
 check(p,digest)
 return p
for dep in json.loads((archive/'SOURCE_DOWNLOADS.json').read_text()):
 if dep['status']!='downloaded':continue
 name=dep['name']
 if args.check_only and not name.endswith('.deb'):
  check((sty if name.endswith('.sty') else font)/name,dep['sha256'])
  continue
 d=fetch(name,dep['requested_url'],dep['sha256'])
 if args.check_only:continue
 if name.endswith('.deb'):
  subprocess.run(['dpkg-deb','-x',str(d),str(r/'install')],check=True)
 else:
  dst=(sty if name.endswith('.sty') else font)/name
  if dst.is_symlink():dst.unlink()
  shutil.copyfile(d,dst)
helper=json.loads((archive/'ARCHIVE_HELPER_RECOVERY_RECEIPT.json').read_text())
if args.check_only:check(sty/'archive_links.lua',helper['sha256'])
else:shutil.copyfile(fetch('archive_links.lua',helper['api_url'],helper['sha256'],True),sty/'archive_links.lua')
table={}
for item in json.loads((archive/'MAP_RECONSTRUCTION.json').read_text())['source_maps']:
 p=Path(item['path'])
 check(p,item['sha256'])
 for row in p.read_text().splitlines():
  if row.strip() and not row.startswith(('%',';','#')) and row.split()[0] in item['font_names']:
   table.setdefault(row.split()[0],row)
assert len(table)==755
pdfmap=extra/'maps/pdftex.map'
if not args.check_only:pdfmap.write_text('\n'.join(table.values())+'\n')
check(pdfmap,'fff3e8ded91f57e60b8af514148e85d488923e88061464ae78468325cc5b4c04')
if not args.check_only:
 with (fmt/'init.stdout').open('wb') as log:
  subprocess.run(['luahbtex','-ini','-progname=lualatex','-jobname=lualatex','-interaction=nonstopmode','-halt-on-error','lualatex.ini'],cwd=fmt,stdout=log,stderr=subprocess.STDOUT,check=True)
for key in ('lualatex.fmt','luaotfload-main.lua','hislayer.sty','archive.sty','LibertinusSerif-Regular.otf','archive_links.lua','pdftex.map','ulem.sty','plainnat.bst'):
 p=subprocess.check_output(['kpsewhich',key],text=True).strip()
 assert p,key
 print(key,p)
