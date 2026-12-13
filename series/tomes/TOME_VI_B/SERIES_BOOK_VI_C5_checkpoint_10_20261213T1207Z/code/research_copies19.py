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


for nm in ['exact_match18','hammock_referee']:
 U=B/'records'/('independent_'+nm);U.mkdir(exist_ok=True)
 for p in (H/nm).iterdir():
  if not p.is_file() or p.name in ('ranked.tsv','check.tex','smoke.tex') or (p.suffix not in ('.bib','.tsv','.md','.py','.sha256','.tex','.json','.sh','.log') and p.name!='SHA256SUMS'):continue
  if p.name.startswith('wrapper'):continue
  if not (U/p.name).exists():shutil.copy2(p,U/p.name)
  assert sha(p)==sha(U/p.name),p
lit=rows(B/'LITERATURE.tsv')
k=next(x for x in lit if x['key']=='KaledinPaths2026')
k.update(source='https://arxiv.org/pdf/2409.17489v3',access_tier='a',reading_record='records/independent_paths_second/sources.tsv',scope='Examples 7.1.1.5 and 7.2.1.16, pp.420–421, 447. Small represented family with contravariant diagrams. Read original TeX and PDF at these loci.')
save(B/'LITERATURE.tsv',lit)

