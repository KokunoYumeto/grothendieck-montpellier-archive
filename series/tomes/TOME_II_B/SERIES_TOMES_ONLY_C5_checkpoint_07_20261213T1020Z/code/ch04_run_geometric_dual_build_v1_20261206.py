"""Preserve the previous complete build, then run both LuaLaTeX editions with actual clocks."""
from pathlib import Path
import argparse,datetime,hashlib,json,shutil,subprocess,sys
R=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--attempt',required=True);a=p.parse_args()
D=R/'records'/('CH04_GEOMETRIC_DUAL_BUILD_'+a.attempt+'_20261206');assert not D.exists();D.mkdir()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(q):
 h=hashlib.sha256()
 with q.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
saved=[]
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
 for ext in ('pdf','aux','log','bbl','blg','toc','out'):
  q=R/(stem+'.'+ext)
  if q.is_file():
   dest=D/'before'/q.name;dest.parent.mkdir(exist_ok=True);shutil.copy2(q,dest)
   saved.append({'path':str(q.relative_to(R)),'bytes':q.stat().st_size,'sha256':sha(q),'preserved':str(dest.relative_to(R))})
for q in sorted((R/'logs').glob('*')):
 if q.is_file() and ('full_parallel' in q.name or q.name.startswith('bibtex_') or q.name in ('fill_his.txt','passage_headers.txt')):
  dest=D/'before_logs'/q.name;dest.parent.mkdir(exist_ok=True);shutil.copy2(q,dest)
for name in ('BUILD_REPORT.json',):
 q=R/'records'/name
 if q.is_file():shutil.copy2(q,D/('BEFORE_'+name))
before={'actual_utc':now(),'files':saved,'source_root':str((R.parent/'source').resolve()),'scope':'Exact previous generated files retained before compilation. Their coherent source snapshot is checkpoint26; current public source already contains the reviewed new insertions.'}
(D/'BEFORE_RECEIPT.json').write_text(json.dumps(before,indent=2)+'\n')
started=now();print(json.dumps({'build_started_utc':started,'attempt':a.attempt}),flush=True)
command=[sys.executable,str(R/'code/build_parallel.py'),str(R.parent/'source'),'--workers','1']
with (D/'BUILD_STDOUT.txt').open('w') as f:
 result=subprocess.run(command,cwd=R.parent,stdout=f,stderr=subprocess.STDOUT)
after={'actual_started_utc':started,'actual_completed_utc':now(),'exit_code':result.returncode,'command':command,'stdout_sha256':sha(D/'BUILD_STDOUT.txt'),'generated_files':[]}
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
 for ext in ('pdf','aux','log','bbl','blg','toc','out'):
  q=R/(stem+'.'+ext)
  if q.is_file():after['generated_files'].append({'path':q.name,'bytes':q.stat().st_size,'sha256':sha(q)})
q=R/'records/BUILD_REPORT.json'
if q.is_file():shutil.copy2(q,D/'AFTER_BUILD_REPORT.json')
(D/'ACTUAL_RUNTIME_RECEIPT.json').write_text(json.dumps(after,indent=2)+'\n')
print(json.dumps(after,indent=2),flush=True)
if result.returncode:raise SystemExit(result.returncode)
