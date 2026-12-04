"""Package newly written work and its records, excluding all supplied/fetched sources."""
import argparse,hashlib,json,shutil,zipfile
from datetime import datetime,timezone
from pathlib import Path
parser=argparse.ArgumentParser();parser.add_argument('kind',choices=['checkpoint','final']);parser.add_argument('--number',type=int);a=parser.parse_args()
out=Path(__file__).resolve().parents[1];workspace=out.parent
work=workspace/'work'
if work.exists():
    shutil.copytree(work,out/'audit/readers',dirs_exist_ok=True)
# Preserve compiler evidence, including unsuccessful engine setup logs.
build=out/'audit/build';build.mkdir(parents=True,exist_ok=True)
for ext in ['log','blg','fdb_latexmk']:
    p=out/('POST.'+ext)
    if p.exists():shutil.copy2(p,build/p.name)
for p in out.glob('*.fls'):shutil.copy2(p,build/p.name)
excluded={'.aux','.out','.toc','.bbl','.xdv','.synctex','.fdb_latexmk','.fls','.blg','.log'}
files=[]
for p in sorted(out.rglob('*')):
    if not p.is_file():continue
    rel=p.relative_to(out)
    if p.suffix=='.zip' or '__pycache__' in p.parts:continue
    if len(rel.parts)==1 and p.suffix in excluded:continue
    files.append(p)
# A byte-identity check provides a concrete guard against unchanged attachment copies.
source_hashes={}
for source_root in [workspace/'sources',workspace/'sources_external']:
    if source_root.exists():
        for p in source_root.rglob('*'):
            if p.is_file():source_hashes.setdefault(hashlib.sha256(p.read_bytes()).hexdigest(),[]).append(str(p.relative_to(workspace)))
unchanged=[]
for p in files:
    h=hashlib.sha256(p.read_bytes()).hexdigest()
    if h in source_hashes:unchanged.append({'package_path':str(p.relative_to(out)),'source_paths':source_hashes[h]})
if unchanged:raise ValueError('Unchanged supplied source in package: '+json.dumps(unchanged))
name='HEXAGON_SERIES_II_MOTIVES_FINAL.zip' if a.kind=='final' else f'HEXAGON_SERIES_II_MOTIVES_checkpoint_{a.number:02d}.zip'
target=workspace/name
if target.exists():raise FileExistsError(target)
record={'kind':a.kind,'created_utc':datetime.now(timezone.utc).isoformat(),'source_copy_check':'No byte-identical supplied file, fetched primary document, or source-cache extraction among package files. Both source trees excluded by path.','included_files':len(files),'contents':[{'path':str(p.relative_to(out)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files]}
if a.kind=='final':
    final_names={str(p.relative_to(out)) for p in files}
    checkpoint_coverage=[]
    for checkpoint in sorted(workspace.glob('HEXAGON_SERIES_II_MOTIVES_checkpoint_*.zip')):
        with zipfile.ZipFile(checkpoint) as z:missing=sorted(set(z.namelist())-final_names)
        if missing:raise ValueError('Checkpoint files absent from final package: '+json.dumps(missing))
        checkpoint_coverage.append({'name':checkpoint.name,'all_paths_retained':True,'note':'Current versions retain corrections; original checkpoint archive remains separately saved.'})
    record['checkpoint_coverage']=checkpoint_coverage
record_path=out/'audit'/('package_'+a.kind+('_'+str(a.number).zfill(2) if a.number else '')+'.json')
record_path.write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
if record_path not in files:files.append(record_path)
with zipfile.ZipFile(target,'x',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
    for p in files:z.write(p,p.relative_to(out))
print(json.dumps({'path':str(target),'bytes':target.stat().st_size,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'files':len(files)},indent=2))
