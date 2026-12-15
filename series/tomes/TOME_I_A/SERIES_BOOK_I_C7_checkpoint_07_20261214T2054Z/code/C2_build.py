"""Build both actual LuaLaTeX editions with the installed Type1 font runtime."""
from pathlib import Path
import os,subprocess,json,datetime,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
RUNTIME=Path('/tmp/series_book_i_c2/tex_runtime');RUNTIME.mkdir(exist_ok=True)
REC=ROOT/'records/C2_INTEGRATION/build';REC.mkdir(parents=True,exist_ok=True)
env=os.environ.copy()
env['TEXMF']='{/tmp/series_book_i_c2/tex_runtime/selected_texmf,/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
for name,suffix in [('TEXMFVAR','var'),('TEXMFCONFIG','config'),('TEXMFCACHE','cache')]:
 p=RUNTIME/suffix;p.mkdir(exist_ok=True);env[name]=str(p)
env['TEXINPUTS']=str(ROOT/'tools')+'//:'
events=[]
def run(command,cwd,stem):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat()
 result=subprocess.run(command,cwd=cwd,env=env,capture_output=True,text=True)
 (REC/(stem+'.stdout')).write_text(result.stdout)
 (REC/(stem+'.stderr')).write_text(result.stderr)
 events.append({'command':command,'cwd':str(cwd),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'returncode':result.returncode})
 if result.returncode:
  print(result.stdout[-6000:]);print(result.stderr[-2000:]);raise SystemExit(result.returncode)
fmt=RUNTIME/'lualatex.fmt'
if not fmt.exists():run(['luahbtex','--ini','--jobname=lualatex','--progname=lualatex','--interaction=nonstopmode','--halt-on-error','lualatex.ini'],RUNTIME,'format')
source_paths=sorted({*ROOT.glob('*.tex'),*ROOT.glob('chapters/*.tex'),*ROOT.glob('front/*.tex')})
source_hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in source_paths}
results={}
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 for number in [1,2]:
  run(['lualatex','--fmt='+str(fmt),'--interaction=nonstopmode','--halt-on-error','--file-line-error',stem+'.tex'],ROOT,stem+'_pass'+str(number))
 log=(ROOT/(stem+'.log')).read_text(errors='replace')
 over=[float(n) for n in re.findall(r'Overfull \\[hv]box \(([-.\d]+)pt too (?:wide|high)\)',log)]
 results[stem]={'pdf_sha256':hashlib.sha256((ROOT/(stem+'.pdf')).read_bytes()).hexdigest(),'overfull_boxes':over,'over_2pt':[v for v in over if v>2],'missing_characters':len(re.findall('Missing character:',log)),'undefined_references':len(re.findall('undefined references|undefined on input line',log)),'undefined_citations':len(re.findall(r'Package natbib Warning: Citation',log)),'undefined_citation_authors':len(re.findall(r'Package natbib Warning: Author undefined',log)),'duplicate_destinations':len(re.findall(r'destination with (?:the )?same identifier|duplicate destination|ignoring duplicate',log,re.I)),'latex_warnings':re.findall(r'LaTeX Warning: ([^\n]+)',log)}
(REC/'LATEST_BUILD.json').write_text(json.dumps({'events':events,'environment':{k:env[k] for k in ['TEXMF','TEXMFVAR','TEXMFCONFIG','TEXMFCACHE','TEXINPUTS']},'format':str(fmt),'source_sha256':source_hashes,'results':results},indent=2)+'\n')
print(json.dumps(results,indent=2))
