#!/usr/bin/env python3
"""Isolate compile failures by building one source page in one presentation."""
from pathlib import Path
import sys,argparse,subprocess,csv,json,shutil,time,hashlib
from concurrent.futures import ThreadPoolExecutor,as_completed
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT));from tex_environment import environment
p=argparse.ArgumentParser();p.add_argument('pages',nargs='+',type=Path);p.add_argument('--forms',nargs='+',default=['reading','full']);p.add_argument('--jobs',type=int,default=4);p.add_argument('--output',type=Path,default=ROOT.parent/'work/isolated');p.add_argument('--project',action='store_true');a=p.parse_args();a.output.mkdir(exist_ok=True,parents=True)
records={r['page']:r for r in csv.DictReader((ROOT.parent/'input/records/PAGES.tsv').open(),delimiter='\t')}
style={f.name:f.read_bytes() for f in ROOT.glob('archive*') if f.suffix in ('.sty','.lua')}
env=environment();env['TEXINPUTS']='.:'+str(ROOT)+'//:'+env.get('TEXINPUTS','')
def run(job):
 src,form=job;src=src.resolve();folder=a.output/(src.parent.parent.name+'_'+src.stem+'_'+form);folder.mkdir(exist_ok=True,parents=True)
 for name,data in style.items():(folder/name).write_bytes(data)
 r=records[src.stem];text=src.read_text()
 if a.project:
  from mark_projection import annotate
  text,_=annotate(text,src.stem,form)
 pre=r'\documentclass[11pt]{article}'+'\n'+r'\usepackage[a4paper,left=20mm,right=28mm,top=21mm,bottom=22mm,marginparwidth=21mm,marginparsep=4mm]{geometry}'+'\n'+r'\usepackage['+form+r']{archive}'+'\n'+r'\errorcontextlines=60'+'\n'+r'\begin{document}'+'\n'+r'\ArchiveContext{'+r['cote']+'}{'+r['scan']+'}{'+r['archive_viewer']+'}{'+('1' if r['reading']=='first reading' else '0')+'}'+'\n'
 (folder/'test.tex').write_text(pre+text+'\n'+r'\end{document}')
 started=time.time()
 try:c=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','test.tex'],cwd=folder,env=env,capture_output=True,text=True,timeout=180);output=c.stdout+c.stderr;status='pass' if c.returncode==0 else 'fail'
 except subprocess.TimeoutExpired as e:output=(e.stdout or b'').decode() if isinstance(e.stdout,bytes) else (e.stdout or '');status='timeout'
 (folder/'test.stdout').write_text(output)
 result={'file':str(src),'form':form,'projection':a.project,'status':status,'seconds':round(time.time()-started,2),'tail':output[-1800:]};(folder/'result.json').write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True);return result
with ThreadPoolExecutor(a.jobs) as ex:
 for f in as_completed([ex.submit(run,(src,form)) for src in a.pages for form in a.forms]):f.result()
