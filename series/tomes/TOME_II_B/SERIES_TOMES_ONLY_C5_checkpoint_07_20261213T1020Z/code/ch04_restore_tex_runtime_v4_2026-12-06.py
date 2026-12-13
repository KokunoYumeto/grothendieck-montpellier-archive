"""Rebuild TeX from configured signed repositories using user-writable APT state."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess
from local_tex import PACKAGES, bootstrap, tex_environment
R=Path(__file__).resolve().parents[1]
base=Path('/tmp/tome_local_tex_runtime')
assert (R.parent/'tex-runtime').is_symlink() and (R.parent/'tex-runtime').resolve()==base
logs=R/'records/CH04_TEX_RUNTIME_REBUILD_V4_2026-12-06'
assert not logs.exists()
logs.mkdir()
packages=base/'packages'; install=base/'install'; state=base/'apt-state'; cache=base/'apt-cache'
for p in [packages,install,state/'lists/partial',cache/'archives/partial']: p.mkdir(parents=True,exist_ok=True)
opts=['-o',f'Dir::State::lists={state}/lists','-o',f'Dir::Cache={cache}']
receipt={'started_utc':datetime.now(timezone.utc).isoformat(),'operations':[],
         'predecessor':'CH04_TEX_RUNTIME_REBUILD_V3_2026-12-06/RECEIPT.json',
         'reason':'The host interruption starting approximately 03:14 UTC cleared the verified V3 runtime; replay its local bootstrap with separate logs after recovery at 04:05 UTC.'}
def run(cmd,cwd,name):
    with (logs/name).open('w') as stream:
        r=subprocess.run(cmd,cwd=cwd,stdout=stream,stderr=subprocess.STDOUT)
    receipt['operations'].append({'command':cmd,'cwd':str(cwd),'log':str((logs/name).relative_to(R)),'exit_code':r.returncode})
    (logs/'RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    if r.returncode: raise RuntimeError(f'{name}: process exited {r.returncode}')
run(['apt-get',*opts,'update'],packages,'update.log')
run(['apt-get',*opts,'download',*PACKAGES],packages,'download.log')
receipt['packages']=[]
for n,deb in enumerate(sorted(packages.glob('*.deb')),1):
    receipt['packages'].append({'name':deb.name,'bytes':deb.stat().st_size,
                                 'sha256':hashlib.sha256(deb.read_bytes()).hexdigest()})
    run(['dpkg-deb','-x',str(deb),str(install)],packages,f'extract_{n:02d}.log')
bootstrap()
env=tex_environment(); fmt=Path(env['TEXMFVAR'])/'web2c/luahbtex/lualatex.fmt'
assert fmt.is_file()
for name in ['font-map-build.txt','lualatex-format-build.txt']:
    p=Path(env['TEXMFVAR'])/name
    if p.exists(): (logs/name).write_bytes(p.read_bytes())
receipt.update(completed_utc=datetime.now(timezone.utc).isoformat(),format_bytes=fmt.stat().st_size,
               format_sha256=hashlib.sha256(fmt.read_bytes()).hexdigest(),status='rebuilt; no monograph build performed')
(logs/'RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k not in ['operations','packages']},indent=2))
