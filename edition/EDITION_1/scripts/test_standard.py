#!/usr/bin/env python3
"""Compile each cote as one document in both languages and both presentations.
Usage: python scripts/test_standard.py --input INPUT --pages PAGES --phase before|after
Reports compiler facts without interpreting any manuscript proposition.
"""
from pathlib import Path
import argparse,csv,os,sys,subprocess,re,time,json,hashlib,shutil,threading
from concurrent.futures import ThreadPoolExecutor,as_completed
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tex_environment import tex_environment

def run(args):
 src=Path(args.input).resolve();pages=Path(args.pages).resolve();out=Path(args.output).resolve();out.mkdir(parents=True,exist_ok=True)
 records={r['page']:r for r in csv.DictReader((src/'records/PAGES.tsv').open(),delimiter='\t')}
 env=tex_environment();env['TEXINPUTS']='.:'+str(ROOT)+'//:'+env.get('TEXINPUTS','')
 snapshot={f.name:f.read_bytes() for f in ROOT.glob('archive*') if f.suffix in ('.sty','.lua')}
 style_hash=hashlib.sha256(b''.join(snapshot[k] for k in sorted(snapshot))).hexdigest()
 before=(src/'standard/preambles/archive_standard_draft_v7_20261202.tex').read_text()
 geometry=r'\usepackage[a4paper,left=20mm,right=28mm,top=21mm,bottom=22mm,marginparwidth=21mm,marginparsep=4mm]{geometry}'
 def one(job):
  cote,lang,form=job;folder=out/f'{cote}_{lang}_{form}';folder.mkdir(exist_ok=True)
  fs=sorted((pages/lang/cote).glob('*.tex'))
  source_snapshot={f.name:f.read_bytes() for f in fs}
  source_hash=hashlib.sha256(b''.join(source_snapshot[f.name] for f in fs)).hexdigest()
  cache=folder/'result.json'
  if args.resume and cache.exists():
   old=json.loads(cache.read_text())
   if old.get('source_hash')==source_hash and (args.phase=='before' or old.get('style_hash')==style_hash):
    print(json.dumps(old),flush=True);return old
  for name,data in snapshot.items():(folder/name).write_bytes(data)
  localpages=folder/'pages';localpages.mkdir(exist_ok=True)
  for f in fs:(localpages/f.name).write_bytes(source_snapshot[f.name])
  pre=(before+'\n'+geometry+'\n'+r'\pdfextension mapfile{+rsfs.map}') if args.phase=='before' else r'\documentclass[11pt]{article}'+'\n'+geometry+'\n'+r'\usepackage['+form+','+('french' if lang=='fr' else 'english')+r']{archive}'
  if args.phase=='before' and form=='reading':pre+='\n'+r'\ARCHIVEreadingtrue'
  body=[pre,r'\begin{document}']
  for f in fs:
   r=records[f.stem]
   body.append(r'\typeout{STANDARD-PAGE '+f.stem+'}')
   if args.phase=='after':body.append(r'\ArchiveContext{'+cote+'}{'+r['scan']+'}{'+r['archive_viewer']+'}{'+('1' if r['reading']=='first reading' else '0')+'}')
   body.append(r'\begingroup\input{'+(localpages/f.name).as_posix()+r'}\par\endgroup')
   if args.phase=='after':body.append(r'\ArchiveEndScan')
  body.append(r'\end{document}')
  (folder/'test.tex').write_text('\n'.join(body))
  start=time.time()
  try:
   c=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','test.tex'],cwd=folder,env=env,capture_output=True,text=True,timeout=args.timeout)
   output=c.stdout+c.stderr;status='pass' if c.returncode==0 and (folder/'test.pdf').exists() else 'fail';rc=c.returncode
  except subprocess.TimeoutExpired as e:output=(e.stdout or b'').decode() if isinstance(e.stdout,bytes) else (e.stdout or '');status='timeout';rc=-1
  (folder/'test.stdout').write_text(output)
  lg=(folder/'test.log').read_text(errors='replace') if (folder/'test.log').exists() else output
  traced=re.findall(r'STANDARD-PAGE ([^\s]+)',lg);last=traced[-1] if traced else ''
  errs=[l for l in lg.splitlines() if l.startswith('!') or re.search(r'\.tex:\d+:|Error:|capacity exceeded|Undefined control sequence|Double subscript|Incomplete \\if|Missing [^ ]+ (?:inserted|treated)',l)]
  ov=re.findall(r'Overfull \\[hv]box \(([-\d.]+)pt too (?:wide|high)\)',lg)
  miss=re.findall(r'Missing character:[^\n]+',lg)
  result={'cote':cote,'language':lang,'form':form,'phase':args.phase,'pages':len(fs),'result':status,'exit_code':rc,'last_source':last,'errors':' | '.join(errs[-5:]),'overfull_gt2':sum(float(x)>2 for x in ov),'missing_characters':len(miss),'seconds':round(time.time()-start,2),'log':str((folder/'test.log').relative_to(out)),'source_hash':source_hash,'style_hash':style_hash}
  cache.write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True);return result
 jobs=[(d.name,lang,form) for lang in ['fr','en'] for d in sorted((pages/lang).iterdir()) if d.is_dir() for form in ['reading','full']]
 if args.cote:jobs=[j for j in jobs if j[0] in args.cote]
 results=[]
 gate=threading.Condition();active=0
 def limited_one(job):
  nonlocal active
  with gate:
   while True:
    try:cap=max(1,min(args.jobs,int(Path(args.limit_file).read_text().strip()))) if args.limit_file else args.jobs
    except (OSError,ValueError):cap=args.jobs
    if active<cap:active+=1;break
    gate.wait(.25)
  try:return one(job)
  finally:
   with gate:active-=1;gate.notify_all()
 with ThreadPoolExecutor(args.jobs) as ex:
  for fut in as_completed([ex.submit(limited_one,j) for j in jobs]):results.append(fut.result())
 path=ROOT/'reports'/f'standard_{args.phase}.tsv';path.parent.mkdir(exist_ok=True)
 with path.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(results[0]),delimiter='\t');w.writeheader();w.writerows(sorted(results,key=lambda r:(r['cote'],r['language'],r['form'])))
 print('REPORT',path,flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);p.add_argument('--pages',required=True);p.add_argument('--output',required=True);p.add_argument('--phase',choices=['before','after'],required=True);p.add_argument('--jobs',type=int,default=6);p.add_argument('--timeout',type=int,default=240);p.add_argument('--cote',action='append');p.add_argument('--resume',action='store_true');p.add_argument('--limit-file',help='Optional text file containing a live worker cap, bounded by --jobs.');run(p.parse_args())
