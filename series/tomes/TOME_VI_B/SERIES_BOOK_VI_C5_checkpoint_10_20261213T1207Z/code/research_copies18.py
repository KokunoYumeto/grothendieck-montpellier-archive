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



# Preserve the run's own supplements only. Keep incoming versions separately on change.
for src,name in [('paths_match/second','paths_second'),('finmon_global','finmon_global'),('next_categorical','next_categorical')]:
 target=B/'records'/('independent_'+name);target.mkdir(exist_ok=True)
 for p in sorted((H/src).iterdir()):
  if not p.is_file() or (p.name!='SHA256SUMS' and p.suffix not in ('.py','.tex','.jsonl','.cpp','.json','.md','.sha256','.tsv','.bib','.txt','.sh','.log','.recheck')):continue
  if p.name.startswith(('wrapper','smoke','compile.log')):continue
  o=target/p.name
  if o.exists() and sha(p)==sha(o):continue
  if o.exists():
   keep=target/'versions';keep.mkdir(exist_ok=True)
   if not (keep/(sha(o)[:12]+'_'+o.name)).exists():shutil.copy2(o,keep/(sha(o)[:12]+'_'+o.name))
   o.unlink()
  shutil.copy2(p,o)
 print(name,len(list(target.iterdir())))

