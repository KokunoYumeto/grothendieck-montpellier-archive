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










dirs=['average_supplement25','reachability23','loc_blind24']
for name in dirs:
 p=H/name
 if not p.is_dir():continue
 dst=B/'records'/('independent_'+name)
 dst.mkdir(exist_ok=True)
 for f in p.iterdir():
  if not f.name.endswith('_UTC') and (not f.is_file() or f.suffix not in ('.tsv','.py','.part','.sha','.md','.tex','.bib','.sha256','.txt','.json','.out')):continue
  if f.name.startswith(('texsys','draft.','test.','proofread.','preview.','source_extract','external','paper.')):continue
  if name=='assembly24' and f.suffix not in ('.py','.md','.sha256','.sha','.txt','.out'):continue
  if f.name.startswith(('tmp','collected.')):continue
  if f.name=="problems.tex":continue
  if (dst/f.name).exists() and sha(f)==sha(dst/f.name):continue
  if (dst/f.name).exists():(dst/f.name).unlink()
  shutil.copy2(f,dst/f.name)
 js(dst/'REGISTER.json',dict(at=NOW,who=WHO,assignment='Writers and verification workers. For mathematical status see inventory and dated admission receipts. Material without a receipt remains work in progress.',sha256={f.name:sha(f) for f in dst.iterdir() if f.is_file() and f.name!='REGISTER.json'}))
 print(name,sorted(x.name for x in dst.glob('*') if x.suffix in ('.txt','.tex','.json','.out')))


p=H/'average_supplement25/code'
d=B/'records/independent_average_supplement25/code';d.mkdir(exist_ok=True)
for f in p.iterdir():
 if f.is_file() and f.suffix in ('.py','.out','.tex','.sh','.json','.tsv'):shutil.copy2(f,d/f.name)

