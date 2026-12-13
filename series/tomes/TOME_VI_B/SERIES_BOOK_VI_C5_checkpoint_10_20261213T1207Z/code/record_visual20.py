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





V=B/'records/strict20'
st=json.loads((H/'root_production_review/v20b/sheet_index.json').read_text())
st.update(visual_at=NOW,reviewed_by=WHO,full_size=['TOME p. 5 and 11, physical 25 and 31','TOME_WITH_HIS_TEXT p. 12, physical 33'],sample_fr='Relecture visuelle des huit planches des deux éditions, et agrandissement des renvois 1.6 et 1.14, pages 5 et 11 sans extraits, p. 12 du lecteur pour 1.14. Les renvois rétablis tiennent dans la justification. Aucun chevauchement visible dans les pages examinées.',result='Physical pages as listed. Includes the strict sections through the integral result, start and end matter, main tables and inserted integration labels. No visible clipping, collisions or overshoot. The page break before the links at the top of p. 5 separates them from the preceding result but not its proof.')
js(V/'PRODUCTION.json',st)
print([x['count'] for x in st['reviewed'].values()])

