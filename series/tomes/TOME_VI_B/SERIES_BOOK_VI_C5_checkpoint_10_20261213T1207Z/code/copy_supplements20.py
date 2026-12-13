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





for nm in ['exact_match20','ind_strict','total_counter20','minima20','general49','blind_local_groups']:
 root=H/nm
 if nm=='minima20':root=root/'final'
 if not root.is_dir():continue
 U=B/'records'/('independent_'+nm);U.mkdir(exist_ok=True)
 for p in sorted(root.iterdir()):
  if not p.is_file() or p.name in ['FIRST_INPUTS.tsv','ranked.tsv','catalog.tsv','audit.tex','checks.tex','compile.log','audit-compile.log','bib.log','first.log'] or p.name.startswith(('wrapper','smoke','tmp_')):continue
  if p.name!='SHA256SUMS' and p.suffix not in ('.py','.txt','.tsv','.md','.tex','.json','.bib','.sha256','.sh','.log','.cpp','.out'):continue
  dest=U/p.name
  if dest.exists():
   if sha(p)==sha(dest):continue
   pre=U/'versions';pre.mkdir(exist_ok=True);shutil.copy2(dest,pre/(sha(dest)[:12]+'_'+dest.name))
  shutil.copy2(p,dest)
 if nm=='minima20':
  for p in (root/'replay').glob('*'):
   if p.is_file() and not p.read_bytes().startswith(b'\x7fELF'):
    (U/'replay').mkdir(exist_ok=True);shutil.copy2(p,U/'replay'/p.name)
 print(nm,len(list(U.iterdir())))

