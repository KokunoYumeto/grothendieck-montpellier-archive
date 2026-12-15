from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,subprocess,sys,os
from build_editions import diagnostics
import fitz
B=Path.cwd()
H=Path('/tmp/SERIES_BOOK_VI'); p=B/'TOME.tex'
a=B/'build/BUILD_AUDIT.json'
n=B/'records/rectify34'
event=json.loads(a.read_text())
assert event['typesetting_log_gate'] 
(n/'PAGES_WIDENED.json').write_text(a.read_text())
s=p.read_text()
before=r'\renewcommand{\@tocrmarg}{3.7em}'
assert before in s and r'\renewcommand*\l@section' not in s
p.write_text(s.replace(before,before+'\n'+r'\renewcommand*\l@section{\@dottedtocline{1}{1.5em}{3.2em}}'))
env=os.environ.copy()
env['TEXINPUTS']=str(H/'source_b/tools')+os.pathsep+env.get('TEXINPUTS','')
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 def toc():return (B/(stem+'.toc')).read_bytes()
 def aux():return (B/(stem+'.aux')).read_bytes()
 for i in range(4,7):
  old=toc(),aux()
  cmd=['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex']
  fp=B/('build/'+stem+'_pass'+str(i)+'.stdout')
  with fp.open('wb') as f:r=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,cwd=B,env=env)
  event['commands'].append(dict(command=cmd,exit_code=r.returncode,transcript=str(fp.relative_to(B))))
  assert r.returncode==0,fp
  if old==(toc(),aux()):break
 else:raise RuntimeError('Unstable table '+stem)
 pdf=B/(stem+'.pdf')
 event['final'][stem]=dict(diagnostics(B/(stem+'.log')),pdf_bytes=pdf.stat().st_size,pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest())
 print(stem,i,event['final'][stem],flush=True)
event['typesetting_log_gate']=all(d["overfull_gt_2pt"]==d["missing_characters"]==0 and not d["undefined_references_or_citations"] for d in event['final'].values())
event['finished_at_utc']=datetime.now(timezone.utc).isoformat()
event['additional_passes']='The section-number column was widened after inspection. Both auxiliary file and table of contents were required to stabilize byte for byte.'
a.write_text(json.dumps(event,indent=2))

