"""Build the two current editions and measure every PDF line; retain no prior builds."""
from pathlib import Path
import subprocess,os,json,re,datetime,shutil,sys
R=Path(__file__).resolve().parents[1]
# A generated format is runtime state, not a manuscript dependency or copied source.
FMT=R.parents[1]/'tex_runtime/lualatex.fmt'
if not FMT.is_file():
 from setup_tex_runtime import setup
 FMT=setup()
env=os.environ.copy();env['TEXINPUTS']=str(R)+':'+str(R/'tools')+':'
env['TEXMFCACHE']=str(FMT.parent/'cache')
env['TEXMF']='{'+str(FMT.parent/'selected_texmf')+',/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
logfile=R/'records/C6_build_current.json'
stems=sys.argv[1:] or ['TOME','TOME_WITH_HIS_TEXT']
assert all(s in ['TOME','TOME_WITH_HIS_TEXT'] for s in stems)
out=json.loads(logfile.read_text()) if len(stems)==1 and logfile.exists() else {}
for stem in stems:
 result={};started=now()
 for n in range(1,4):
  cmd=['lualatex','--fmt='+str(FMT),'--interaction=nonstopmode','--halt-on-error','--file-line-error',stem+'.tex']
  p=subprocess.run(cmd,cwd=R,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
  print(stem,'pass',n,'exit',p.returncode,flush=True)
  if p.returncode:
   print(p.stdout[-1500:],flush=True);result={'error':p.returncode};break
  log=(R/(stem+'.log')).read_text(errors='replace')
  if n>=2 and not any(x in log for x in ['Rerun to get cross-references right','Label(s) may have changed','undefined references','undefined citations']):break
 log=(R/(stem+'.log')).read_text(errors='replace')
 over=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([-0-9.]+)pt',log)]
 result.update(started_utc=started,completed_utc=now(),passes=n,returncode=p.returncode,overfull_all=len(over),overfull_over_2pt=sum(x>2 for x in over),max_overfull_pt=max(over,default=0),missing_characters=log.count('Missing character:'),undefined=len(re.findall(r'(?:Reference|Citation) .*? undefined',log)),undefined_authors=log.count('Author undefined for citation'),latex_errors=max(int(bool(p.returncode)),len(re.findall(r'^!|LaTeX Error:',log,re.M))))
 out[stem]=result;logfile.write_text(json.dumps(out,indent=2)+'\n');print(result,flush=True)
 if p.returncode:raise SystemExit(p.returncode)
import fitz,collections,hashlib
for stem in out:
 doc=fitz.open(R/(stem+'.pdf'));flags=[];pageoutside=[];lines=[];counts=collections.Counter()
 for i,page in enumerate(doc):
  for block in page.get_text('dict')['blocks']:
   for line in block.get('lines',[]):
    box=line['bbox'];txt=''.join(s['text'] for s in line['spans'])
    lines.append((i+1,box,txt))
    if box[1]>=45 and box[3]<=page.rect.height-55 and box[2]-box[0]>100:counts[round(box[2],1)]+=1
  for w in page.get_text('words'):
   if w[0]<-.5 or w[1]<-.5 or w[2]>page.rect.width+.5 or w[3]>page.rect.height+.5:pageoutside.append({'pdf_page':i+1,'word':w[4]})
 modal_right=counts.most_common(1)[0][0]
 for page,box,txt in lines:
  excess=box[2]-modal_right
  if excess>4:flags.append({'pdf_page':page,'right_excess_pt':excess,'text':txt,'bbox':box})
 out[stem].update(pages=len(doc),modal_right_edge_pt=modal_right,modal_line_count=counts[modal_right],text_lines_measured=len(lines),right_edge_excess_over_4pt=flags,outside_page_words=pageoutside,pdf_sha256=hashlib.file_digest(open(R/(stem+'.pdf'),'rb'),'sha256').hexdigest())
 logfile.write_text(json.dumps(out,indent=2)+'\n');print(stem,'pages',len(doc),'modal right',modal_right,'right-edge flags',len(flags),'outside page',len(pageoutside),flush=True)
