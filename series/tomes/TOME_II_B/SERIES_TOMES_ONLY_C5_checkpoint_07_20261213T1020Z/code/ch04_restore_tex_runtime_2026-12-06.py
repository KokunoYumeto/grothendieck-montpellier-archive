"""Recreate only the reproducible TeX dependency tree after temporary storage reset."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, subprocess
from local_tex import PACKAGES, bootstrap, tex_environment
R=Path(__file__).resolve().parents[1]
public=R.parent/'tex-runtime'
base=Path('/tmp/tome_local_tex_runtime')
assert public.is_symlink() and public.resolve()==base
logs=R/'records/CH04_TEX_RUNTIME_REBUILD_2026-12-06'
logs.mkdir(exist_ok=True)
packages=base/'packages'
install=base/'install'
packages.mkdir(parents=True,exist_ok=True)
install.mkdir(parents=True,exist_ok=True)
receipt={'started_utc':datetime.now(timezone.utc).isoformat(),'public_path':str(public),
         'runtime_path':str(base),'packages':PACKAGES,'operations':[]}
def run(cmd,cwd,name):
    with (logs/name).open('w') as stream:
        r=subprocess.run(cmd,cwd=cwd,stdout=stream,stderr=subprocess.STDOUT)
    receipt['operations'].append({'command':cmd,'cwd':str(cwd),'log':str((logs/name).relative_to(R)),
                                  'exit_code':r.returncode})
    (logs/'RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    if r.returncode: raise RuntimeError(f'{name}: process exited {r.returncode}')
run(['apt-get','download',*PACKAGES],packages,'download.log')
receipt['downloaded_packages']=[]
for n,deb in enumerate(sorted(packages.glob('*.deb')),1):
    receipt['downloaded_packages'].append({'name':deb.name,'bytes':deb.stat().st_size,
         'sha256':hashlib.sha256(deb.read_bytes()).hexdigest()})
    run(['dpkg-deb','-x',str(deb),str(install)],packages,f'extract_{n:02d}.log')
bootstrap()
env=tex_environment()
fmt=Path(env['TEXMFVAR'])/'web2c/luahbtex/lualatex.fmt'
assert fmt.is_file()
for name in ['font-map-build.txt','lualatex-format-build.txt']:
    p=Path(env['TEXMFVAR'])/name
    if p.exists(): (logs/name).write_bytes(p.read_bytes())
receipt.update(completed_utc=datetime.now(timezone.utc).isoformat(),
               format_bytes=fmt.stat().st_size,format_sha256=hashlib.sha256(fmt.read_bytes()).hexdigest(),
               status='runtime rebuilt; no monograph build performed')
(logs/'RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k not in ['operations','downloaded_packages']},indent=2))
