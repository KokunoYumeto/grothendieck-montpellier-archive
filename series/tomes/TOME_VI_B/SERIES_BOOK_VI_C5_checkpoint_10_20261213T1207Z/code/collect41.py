from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'










dirs=['pathD33','biA33','linear33','vp34','IL34','biB34','univ34','bare34','IL34X','poC35','biC35','bcheck35','IL35','IL35Y','indcheck35','ILC35','FLC35','biD36','ICI36','IL35Z','IL35K','ICI36X','SC36','S2C36','DL36','biE37','DLX37','STEM37','REV37','DLC37','STCHECK','REV37/EF','REV37/ACDG','STEM38','RVD38','DLA39','POF40','LOW40','EXT40','PROP39','REEXT40','BLINDEXT41','GCOUNTER41','BLINDG41','RESCD42','SA42','BECOUNTER41','POG41']
for name in dirs:
 p=H/name
 if not p.is_dir():continue
 dst=B/'records'/('independent_'+name)
 dst.mkdir(exist_ok=True,parents=True)
 for f in p.iterdir():
  if name=='SA42' and (f.suffix not in ('.py','.md','.freeze','.out','.sha256','.tex','.bib') and f.name not in ['PLAN.tsv','ROUTES.tsv']):continue
  if f.name in ['STATEMENTS.txt','statements.tsv']:continue
  if not (f.name.endswith('_UTC') or f.name in ('SHA256SUMS','FROZEN.utc','FREEZE_UTC','scope.id','table')) and (not f.is_file() or f.suffix not in ('.tsv','.py','.part','.sha','.md','.tex','.bib','.sha256','.txt','.json','.jsonl','.out','.sh','.ask','.utc','.timestamp','.freeze','.log')):continue
  if name=='STEM38' and (f.name=='low.ask' or f.name.startswith('trial') and f.suffix=='.log'):
   if (dst/f.name).exists() and sha(f)==sha(dst/f.name):(dst/f.name).unlink()
   continue
  if f.name in ['blind.md','entries.txt','indexonly.txt','inputs.tex','statements.tex','statement.tex','input.tex','input.md','statements_only.md','source.txt'] or (name in ('POG41','BECOUNTER41','GCOUNTER41','BLINDG41','RESCD42','SA42','BLINDEXT41','REEXT40','EXT40','PROP39','RVD38','DLA39','POF40','LOW40','REV37/EF','REV37/ACDG','DL36','S2C36','biE37','REV37','STEM37','DLC37') and f.name not in ['scope.txt','ORDER.txt','roots.txt','finite.log','replay.log','compare.log','exact_reruns.log','typesetting.log','hom.log','controls.log','build.log','primary.log','primary_rows.txt','places.txt','join.log','literature.log','map.txt','loc.txt'] and f.suffix in ('.ask','.txt','.log') and not (name=='EXT40' and f.name=='papers.log') and not (name=='LOW40' and f.name in ('compile.log','rerun.log'))):continue
  if f.name.startswith(('texsys','draft.','test.','proofread.','preview.','check.tex','pdflatex.fmt','source_extract','external','paper.')):continue
  if f.name.endswith('statements.txt') or f.name.startswith(('statement.txt','finstatements.txt','tmp','collected.','pdflatex.')):continue
  if f.name in ['ht-tmp.txt','tmp-sphere.txt','BISITE.txt','POLES.txt','defs.txt','input.txt','c9.txt','_texcheck.tex','statements.txt','problems.tex','problemb.tex','SNAPSHOT.tex','statements','scan25.txt','statementsonly.md','statements.md','problems.md','source_notes.md'] or (name=='towers25' and f.name in ('fetch.py','get_sources.py','retrieve.py')):
   if (dst/f.name).exists() and sha(f)==sha(dst/f.name):(dst/f.name).unlink()
   continue
  if (dst/f.name).exists() and sha(f)==sha(dst/f.name):continue
  if (dst/f.name).exists():(dst/f.name).unlink()
  shutil.copy2(f,dst/f.name)
 js(dst/'REGISTER.json',dict(at=NOW,who=WHO,assignment='Writers and verification workers. For mathematical status see inventory and dated admission receipts. Material without a receipt remains work in progress.',sha256={f.name:sha(f) for f in dst.iterdir() if f.is_file() and f.name!='REGISTER.json'}))
 print(name,sorted(x.name for x in dst.glob('*') if x.suffix in ('.txt','.tex','.json','.out')))

















