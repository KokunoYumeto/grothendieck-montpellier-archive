#!/usr/bin/env python3
"""Compile the unintegrated surface argument outside the deliverable PDF paths."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,json,os,re,subprocess
from local_tex import tex_environment
R=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ap=argparse.ArgumentParser()
ap.add_argument('--output-directory',required=True,type=Path)
ap.add_argument('--receipt',required=True,type=Path)
a=ap.parse_args()
out=a.output_directory.resolve()
assert not out.exists() and not a.receipt.exists()
out.mkdir(parents=True)
tex=out/'surface_scope.tex'
tex.write_text(r'''\input{PREAMBLE}
\begin{document}
\setcounter{chapter}{2}
\chapter{Surface zero-cycle argument: isolated typesetting audit}
\input{chapters/03_quot_coefficient}
\input{chapters/03_surface_zero_cycles}
\bibliographystyle{apalike}
\bibliography{TOME_references}
\end{document}
''')
env=tex_environment()
env['TEXINPUTS']=str(R)+os.pathsep+str(R/'tools')+os.pathsep+str(R.parent/'source/tools')+os.pathsep+env.get('TEXINPUTS','')
env['BIBINPUTS']=str(R)+os.pathsep+env.get('BIBINPUTS','')
inputs={str(p.relative_to(R)):sha(p) for p in [R/'PREAMBLE.tex',R/'chapters/03_quot_coefficient.tex',R/'chapters/03_surface_zero_cycles.tex',R/'TOME_references.bib']}
def run(command,log):
    with (out/log).open('w') as f:
        p=subprocess.run(command,cwd=out,env=env,stdout=f,stderr=subprocess.STDOUT)
    if p.returncode:raise RuntimeError(str(out/log))
cmd=['lualatex','-interaction=nonstopmode','-halt-on-error',tex.name]
run(cmd,'pass1.txt')
run(['bibtex','surface_scope'],'bibtex.txt')
stable=False
for n in range(2,6):
    before=(out/'surface_scope.aux').read_bytes()
    run(cmd,'pass'+str(n)+'.txt')
    if before==(out/'surface_scope.aux').read_bytes():
        stable=True
        break
assert stable
log=(out/'surface_scope.log').read_text(errors='replace')
h=[float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)',log)]
v=[float(x) for x in re.findall(r'Overfull \\vbox \(([\d.]+)pt too high\)',log)]
missing=[s for s in log.splitlines() if 'Missing character:' in s]
unresolved=[s for s in log.splitlines() if 'undefined' in s.lower() and ('Reference' in s or 'Citation' in s)]
record={'at_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root; TOME_II_B','model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed','inputs':inputs,'wrapper_sha256':sha(tex),'output_directory_outside_deliverable':str(out),'passes':n,'aux_stable':stable,'hboxes':h,'hboxes_above_2pt':[x for x in h if x>2],'vboxes':v,'missing_characters':missing,'unresolved_references':unresolved,'pdf_sha256':sha(out/'surface_scope.pdf'),'visual_review':'Not claimed by this compile receipt. No isolated PDF is included in the deliverable.','mathematical_admission':False}
a.receipt.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))

