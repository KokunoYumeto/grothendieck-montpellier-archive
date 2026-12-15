"""Resume the interrupted reader edition from valid delivered auxiliary files."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil,subprocess
from c6_runtime import TOME,RT,environment
from c6_build import diagnostics

stem='TOME_WITH_HIS_TEXT'
build=RT/'build'/stem
for ext in ('aux','toc','out'):
 shutil.copyfile(TOME/(stem+'.'+ext),build/(stem+'.'+ext))
env=environment();env['BIBINPUTS']=str(TOME)+':'+env.get('BIBINPUTS','')
cmd=['luahbtex','--fmt=lualatex','--interaction=nonstopmode','--halt-on-error','--output-directory='+str(build),stem+'.tex']
commands=[];started=datetime.now(timezone.utc).isoformat()
def run(number):
 with (build/('resume'+str(number)+'.stdout')).open('w') as f:
  p=subprocess.run(cmd,cwd=TOME,env=env,stdout=f,stderr=subprocess.STDOUT)
 commands.append(dict(command=cmd,exit_code=p.returncode))
 print(stem,'resume',number,'exit',p.returncode,flush=True)
 if p.returncode:raise RuntimeError('Reader resume failed; see its complete stdout')
run(1);run(2)
final=diagnostics(build/(stem+'.log'))
if final['rerun_requested']:
 run(3);final=diagnostics(build/(stem+'.log'))
for ext in ('pdf','log','aux','bbl','blg','toc','out'):
 src=build/(stem+'.'+ext)
 if src.exists():shutil.copyfile(src,TOME/src.name)
pdf=TOME/(stem+'.pdf')
result=dict(final,commands=commands,pdf_bytes=pdf.stat().st_size,pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),resumed_at_utc=started)
report=json.loads((TOME/'records/current_build.json').read_text())
main=report['editions']['TOME']
assert main['pdf_sha256']==hashlib.sha256((TOME/'TOME.pdf').read_bytes()).hexdigest()
assert report['started_at_utc']>'2026-12-14T01:35:00'
report['editions'][stem]=result
report.pop('error',None)
report['build_success']=True
report['typesetting_log_gate']=all(v['overfull_gt_2pt']==v['missing_characters']==v['tex_errors']==0 and not v['undefined_references_or_citations'] and not v['rerun_requested'] for v in report['editions'].values())
report['finished_at_utc']=datetime.now(timezone.utc).isoformat()
report['recovery']='Interrupted first build left a truncated reader aux. Main completed two continuation passes; reader restored the last valid aux/toc/out, reused complete bibliography and ran the listed continuation/stabilization commands.'
(TOME/'records/current_build.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2),flush=True)
