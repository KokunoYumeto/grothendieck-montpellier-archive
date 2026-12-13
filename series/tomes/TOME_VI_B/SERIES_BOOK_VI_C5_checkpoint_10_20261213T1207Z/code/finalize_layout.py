"""Recompile both editions after the two measured checkpoint03 line corrections."""
from pathlib import Path
import subprocess, json, hashlib, datetime
from build_editions import diagnostics
b=Path(__file__).resolve().parents[1]
report=json.loads((b/'build/BUILD_AUDIT.json').read_text())
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
    for n in [1,2]:
        cmd=['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex']
        r=subprocess.run(cmd,cwd=b,capture_output=True,text=True,errors='replace')
        name=f'{stem}_layout{n}.stdout'
        (b/'build'/name).write_text(r.stdout+r.stderr)
        report['commands'].append({'command':cmd,'exit_code':r.returncode,'transcript':'build/'+name})
        if r.returncode:
            print((r.stdout+r.stderr)[-4000:]);raise SystemExit(r.returncode)
    q=diagnostics(b/(stem+'.log'));p=b/(stem+'.pdf')
    q.update(pdf_bytes=p.stat().st_size,pdf_sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    report['final'][stem]=q
report['build_success']=True
report['typesetting_log_gate']=all(q['overfull_gt_2pt']==0 and q['missing_characters']==0 and not q['undefined_references_or_citations'] for q in report['final'].values())
report['layout_amended_at_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
(b/'build/BUILD_AUDIT.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'typesetting_log_gate':report['typesetting_log_gate'],'final':report['final']},indent=2))
