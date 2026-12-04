"""Compile the independently audited first section with and without the manuscript module."""
from pathlib import Path
import os,subprocess
root=Path(__file__).resolve().parents[1]
d=root/'working/first-proof'
d.mkdir(exist_ok=True)
work=root/'deliver';source=root/'source'
for name in ('archive.sty','hislayer.sty'):
 (d/name).unlink(missing_ok=True);(d/name).symlink_to(source/'tools'/name)
(d/'archive_links.lua').write_bytes((work/'archive_links.lua').read_bytes())
(d/'POST.bib').write_bytes((work/'POST.bib').read_bytes())
(d/'HIS_PASSAGES.tsv').write_text((work/'planning/root/passage-choices.tsv').read_text())
subprocess.run(['python',str(source/'tools/fill_his.py'),'HIS_PASSAGES.tsv',str(source)],cwd=d,check=True)
body=(work/'book/preamble.tex').read_text()+'\n'+r'\begin{document}\chapter{Surface groupoids}'+'\n'+(work/'book/root/pullback.tex').read_text()+'\n'+r'\bibliographystyle{plain}\bibliography{POST}\end{document}'
(d/'POST.tex').write_text(body);(d/'POST_WITH_HIS_TEXT.tex').write_text((work/'POST_WITH_HIS_TEXT.tex').read_text())
env={**os.environ,'PATH':str(root/'working/typeset/.TinyTeX/bin/x86_64-linux')+':'+os.environ['PATH']}
for job in ('POST','POST_WITH_HIS_TEXT'):
 with (d/(job+'.console')).open('w') as log:
  for cmd in (['lualatex','-halt-on-error',job],['bibtex',job],['lualatex','-halt-on-error',job],['lualatex','-halt-on-error',job]):
   result=subprocess.run(cmd,cwd=d,env=env,stdout=log,stderr=subprocess.STDOUT)
   if result.returncode:break
 if (d/(job+'.pdf')).exists():subprocess.run(['pdftoppm','-scale-to','800','-png',job+'.pdf',job],cwd=d,check=True)
 print(job,result.returncode,flush=True)
