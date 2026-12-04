"""Compile in the deliverable directory and run the supplied independent completion program."""
from pathlib import Path
import os,sys,subprocess,concurrent.futures,re
base=Path(__file__).resolve().parents[1]
d=base/'deliver';src=base/'source'
env={**os.environ,'PATH':str(base/'working/typeset/.TinyTeX/bin/x86_64-linux')+':'+os.environ['PATH'],'SOURCE_DATE_EPOCH':'1796392800','FORCE_SOURCE_DATE':'1'}
subprocess.run([sys.executable,str(src/'tools/fill_his.py'),'HIS_PASSAGES.tsv',str(src)],cwd=d,check=True,stdout=subprocess.DEVNULL)
def build(job):
 with (base/'working/build'/(job+'-final.console')).open('w') as out:
  for args in (['lualatex','-halt-on-error',job],['bibtex',job],['lualatex','-halt-on-error',job],['lualatex','-halt-on-error',job]):
   subprocess.run(args,cwd=d,env=env,check=True,stdout=out,stderr=subprocess.STDOUT)
 log=(d/(job+'.log')).read_text()
 assert 'Output written on '+job+'.pdf' in log
 failures=[k for k in ('Missing character:','There were undefined references','multiply defined','undefined citations') if k in log]
 big=[float(x) for x in re.findall(r'Overfull \\hbox \(([0-9.]+)pt too wide',log) if float(x)>2]
 if big or failures:raise RuntimeError((job,big,failures))
 print(job,re.search(r'Output written on [^(]+\((\d+) pages',log)[1],'pages',flush=True)
with concurrent.futures.ThreadPoolExecutor(2) as ex:list(ex.map(build,['POST','POST_WITH_HIS_TEXT']))
report=subprocess.run([sys.executable,str(src/'tools/series_done.py'),str(src)],cwd=d,text=True,capture_output=True,check=True).stdout
(d/'audits/series-done.txt').write_text(report)
print(report,flush=True)
assert report.strip()=='complete'
