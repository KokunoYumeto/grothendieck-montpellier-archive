"""Compile both assembled editions in a transient directory, keeping all logs for diagnostics."""
import argparse, concurrent.futures, os, subprocess, shutil
from pathlib import Path
base=Path(__file__).resolve().parents[1]
work=base/'deliver'
src=base/'source'
dest=base/'working/build'
dest.mkdir(exist_ok=True)
for name in ['POST.tex','POST_WITH_HIS_TEXT.tex','POST.bib','archive_links.lua','HIS_PASSAGES.tsv']:
 shutil.copy2(work/name,dest/name)
for name in ['archive.sty','hislayer.sty']:
 p=dest/name
 if p.is_symlink():p.unlink()
 shutil.copy2(work/name,p)
subprocess.run(['python',str(src/'tools/fill_his.py'),'HIS_PASSAGES.tsv',str(src)],cwd=dest,check=True,stdout=subprocess.DEVNULL)
env={**os.environ,'PATH':str(base/'working/typeset/.TinyTeX/bin/x86_64-linux')+':'+os.environ['PATH']}
def build(job):
 with (dest/(job+'.console')).open('w') as out:
  for cmd in (['lualatex','-halt-on-error',job],['bibtex',job],['lualatex','-halt-on-error',job],['lualatex','-halt-on-error',job]):
   res=subprocess.run(cmd,cwd=dest,stdout=out,stderr=subprocess.STDOUT,env=env)
   if res.returncode:break
 print(job,res.returncode,flush=True)
with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(build,['POST','POST_WITH_HIS_TEXT']))
