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





V=B/'records/finite20';F=B/'records/independent_blind_local_groups'
for rel in ['blind_local_groups.pdf','README.txt','SHA256SUMS','verification.txt','FROZEN_UTC.txt','blind_local_groups.tex','verify_local_groups.py']:
 shutil.copy2(H/'blind_local_groups'/rel,F/rel)
for line in (F/'SHA256SUMS').read_text().splitlines():
 if line.strip():
  k,n=line.split()
  assert sha(F/n)==k
for name in ('minima20/final/exact','blind_strict'):
 src=H/name
 dst=(B/'records/independent_minima20/exact' if name.startswith('minima') else B/'records/independent_blind_strict')
 dst.mkdir(parents=True,exist_ok=True)
 for p in src.rglob('*'):
  if not p.is_file() or p.is_symlink() or '__pycache__' in p.parts or p.name.startswith(('wrapper','compile_probe')):continue
  if p.suffix in {'.aux','.pyc','.out','.toc','.bbl','.blg'} or p.read_bytes().startswith(b'\x7fELF'):continue
  u=dst/p.relative_to(src);u.parent.mkdir(exist_ok=True,parents=True)
  shutil.copy2(p,u)
print(NOW)

