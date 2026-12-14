"""Compile both current editions, retain their actual build logs, and measure text lines.
Usage: python code/build.py /absolute/path/to/unchanged/TOME_IV/input
Runtime dependencies and the supplied tools stay outside the checkpoint.
"""
from pathlib import Path
import collections,hashlib,json,os,re,shutil,subprocess,sys
from datetime import datetime,timezone
import fitz
ROOT=Path(__file__).resolve().parents[1]
SOURCE=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT.parent.parent/'inputs/TOME_IV'
RUNTIME=ROOT.parent.parent/'tex_runtime_c7'
RECORD=ROOT/'records/build';RECORD.mkdir(parents=True,exist_ok=True)
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
env=dict(os.environ)
if (RUNTIME/'tex_environment.json').exists():env.update(json.loads((RUNTIME/'tex_environment.json').read_text()))
env['TEXINPUTS']=str(ROOT/'code')+os.pathsep+str(SOURCE/'tools')+os.pathsep+env.get('TEXINPUTS','')
now=datetime.now(timezone.utc).isoformat();du=shutil.disk_usage(ROOT)
with (ROOT/'PROGRESS_LEDGER.md').open('a') as f:
 f.write('\nResource observation before the two-edition build, '+now+': disk total '+str(du.total)+' bytes, used '+str(du.used)+', free '+str(du.free)+'. '+next(s for s in Path('/proc/meminfo').read_text().splitlines() if s.startswith('MemAvailable:'))+'. No readable cgroup effective memory limit is inferred.\n')
summary={}
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 print('Building '+stem,flush=True)
 for i,command in enumerate([['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex'],['bibtex',stem],['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex'],['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex']],1):
  run=subprocess.run(command,cwd=ROOT,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  (RECORD/(stem+'_stage_'+str(i)+'.txt')).write_text(run.stdout)
  if run.returncode:
   print(run.stdout[-10000:],flush=True);raise SystemExit(run.returncode)
 log=(ROOT/(stem+'.log')).read_text(errors='replace')
 problems=[line for line in log.splitlines() if re.search(r'Missing character:|undefined|multiply defined',line,re.I)]
 over=[float(s) for s in re.findall(r'Overfull \\[hv]box \((\d+(?:\.\d+)?)pt',log)]
 document=fitz.open(ROOT/(stem+'.pdf'));lines=[]
 for n,page in enumerate(document,1):
  for b in page.get_text('dict')['blocks']:
   for line in b.get('lines',[]):
    text=''.join(s['text'] for s in line['spans'])
    if text.strip():lines.append({'page':n,'bbox':list(line['bbox']),'text':text})
 histogram=collections.Counter(round(l['bbox'][2]*2)/2 for l in lines)
 # The modal endpoint is measured from all final PDF text lines.
 right=histogram.most_common(1)[0][0]
 flags=[dict(l,excess_pt=l['bbox'][2]-right) for l in lines if l['bbox'][2]>right+4]
 row={'pdf_sha256':sha(ROOT/(stem+'.pdf')),'log_sha256':sha(ROOT/(stem+'.log')),'pages':len(document),'log_problems':problems,'overfull_all_pt':over,'overfull_above_2pt':[x for x in over if x>2],'measured_line_count':len(lines),'modal_text_right_pt':right,'geometry_text_right_pt':document[0].rect.width-20*72/25.4,'text_line_endpoints_above_4pt':flags,'visual_pages_reviewed':[]}
 summary[stem]=row
 shutil.copyfile(ROOT/(stem+'.pdf'),RECORD/(stem+'.pdf'));shutil.copyfile(ROOT/(stem+'.log'),RECORD/(stem+'.log'))
 assert sha(RECORD/(stem+'.pdf'))==row['pdf_sha256']
 print(json.dumps({k:v if k!='text_line_endpoints_above_4pt' else len(v) for k,v in row.items()}),flush=True)
 (RECORD/'BUILD_CHECK.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
print('Two-edition build and line measurement complete.',flush=True)
