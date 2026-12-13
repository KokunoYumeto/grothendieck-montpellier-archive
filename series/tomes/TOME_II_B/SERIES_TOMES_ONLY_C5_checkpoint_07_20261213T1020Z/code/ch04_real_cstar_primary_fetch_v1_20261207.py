"""Fetch only two opened primary sources; retain receipts, not source copies, in the tome."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, urllib.request
R=Path(__file__).resolve().parents[1]
D=Path('/tmp/tome_real_cstar_primary_20261207T0140Z')
D.mkdir(exist_ok=False)
def now(): return datetime.now(timezone.utc).isoformat()
rows=[]
specs=[
 ('Rosenberg2015','https://arxiv.org/pdf/1505.04091','Rosenberg_real_Cstar_arxiv1505.04091.pdf',
  'Jonathan Rosenberg, Structure and applications of real C*-algebras, arXiv:1505.04091v1 (2015).',
  'Theorem 1.3 and Corollary 1.4, p.2; Theorem 1.11, pp.6–8; Remark 1.13, p.8.'),
 ('Li1996','https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0936-8.pdf','Li_real_operator_algebras_1996.pdf',
  'Li Bingren, Real operator algebras, RIMS Kôkyûroku 936 (1996), 58–69.',
  'Lemma 4.1, p.62 (physical page 5); Theorem 4.2, p.63 (physical page 6).')]
for key,url,name,citation,pages in specs:
 row={'identifier':key,'url':url,'citation':citation,'locators':pages,'actual_started_utc':now()}
 p=D/name;h=hashlib.sha256();n=0
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as src,p.open('xb') as dst:
   row['http_status']=getattr(src,'status',None)
   row['resolved_url']=src.geturl()
   while True:
    b=src.read(65536)
    if not b: break
    n+=len(b)
    if n>12000000: raise ValueError('Primary PDF exceeds the bounded fetch size')
    h.update(b);dst.write(b)
  with p.open('rb') as f: assert f.read(5)==b'%PDF-'
  row.update(status='FETCHED_PRIMARY_PDF',bytes=n,sha256=h.hexdigest(),external_path=str(p))
 except Exception as e:
  row.update(status='FETCH_FAILED_NO_SOURCE_ACCEPTANCE',error=repr(e),retained_partial_bytes=p.stat().st_size if p.exists() else 0)
 row['actual_completed_utc']=now();rows.append(row)
 out=R/'records/CH04_REAL_CSTAR_PRIMARY_SOURCES_V1_20261207.json'
 out.write_text(json.dumps({'actual_utc':now(),'source_files_excluded_from_all_deliverables':True,'records':rows},indent=2)+'\n')
 print(json.dumps(row),flush=True)
