"""Preserve the accepted surface editions and build the installed pointed-fibration text."""
from pathlib import Path
import argparse,datetime,hashlib,json,shutil,subprocess,sys
R=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--attempt',required=True);a=p.parse_args()
D=R/'records'/('CH04_POINTED_FIBRATION_DUAL_BUILD_'+a.attempt+'_20261207');assert not D.exists();D.mkdir()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def ident(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return {'bytes':p.stat().st_size,'sha256':h.hexdigest()}
installation=R/'records/CH04_POINTED_FIBRATION_PUBLIC_INSTALL_V1_20261207/INSTALLATION_RECEIPT.json'
installed=json.loads(installation.read_bytes())
for row in installed['all_final_source_guards']:
 assert ident(R/row['path'])=={k:row[k] for k in ('bytes','sha256')}
saved=[]
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
 for ext in ('pdf','aux','log','bbl','blg','toc','out'):
  q=R/(stem+'.'+ext)
  if q.is_file():
   dest=D/'before'/q.name;dest.parent.mkdir(exist_ok=True);shutil.copy2(q,dest)
   assert ident(q)==ident(dest)
   saved.append({'path':q.name,**ident(q),'preserved':str(dest.relative_to(R))})
for q in sorted((R/'logs').glob('*')):
 if q.is_file() and ('full_parallel' in q.name or q.name.startswith('bibtex_') or q.name in ('fill_his.txt','passage_headers.txt')):
  dest=D/'before_logs'/q.name;dest.parent.mkdir(exist_ok=True);shutil.copy2(q,dest)
q=R/'records/BUILD_REPORT.json'
if q.is_file():shutil.copy2(q,D/'BEFORE_BUILD_REPORT.json')
source_files=sorted((R/'chapters').glob('*.tex'))+[R/'TOME.tex',R/'TOME_WITH_HIS_TEXT.tex',R/'TOME_references.bib',R/'tools/resultslinks.sty']
before={'actual_utc':now(),'files':saved,'source_root':str((R.parent/'source').resolve()),
 'scope':'Exact previous accepted surface editions retained before pointed-fibration compilation.',
 'installation_receipt':ident(installation),
 'current_build_sources':[{'path':str(q.relative_to(R)),**ident(q)} for q in source_files]}
(D/'BEFORE_RECEIPT.json').write_text(json.dumps(before,indent=2)+'\n')
started=now();print(json.dumps({'build_started_utc':started,'attempt':a.attempt}),flush=True)
command=[sys.executable,str(R/'code/build_parallel.py'),str(R.parent/'source'),'--workers','1']
with (D/'BUILD_STDOUT.txt').open('x') as f:
 result=subprocess.run(command,cwd=R.parent,stdout=f,stderr=subprocess.STDOUT)
after={'actual_started_utc':started,'actual_completed_utc':now(),'exit_code':result.returncode,
 'command':command,'stdout':ident(D/'BUILD_STDOUT.txt'),'generated_files':[]}
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
 for ext in ('pdf','aux','log','bbl','blg','toc','out'):
  q=R/(stem+'.'+ext)
  if q.is_file():after['generated_files'].append({'path':q.name,**ident(q)})
q=R/'records/BUILD_REPORT.json'
if q.is_file():shutil.copy2(q,D/'AFTER_BUILD_REPORT.json')
(D/'ACTUAL_RUNTIME_RECEIPT.json').write_text(json.dumps(after,indent=2)+'\n')
print(json.dumps(after,indent=2),flush=True)
raise SystemExit(result.returncode)
