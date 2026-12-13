from pathlib import Path
from datetime import datetime, timezone
import re, csv, json, fitz, hashlib
from collections import Counter
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');I=H/'source_b/index'
V=B/'records/finite20';prefix='https://kokunoyumeto.github.io/results-library/'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def links(pdf):
 with fitz.open(pdf) as d:
  return [(i+1,l['uri']) for i,p in enumerate(d) for l in p.get_links() if l.get('uri','').startswith(prefix)]
def save(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')

pr=json.loads((V/'links_absolute20.json').read_text())
reg={x['library_number']:x['url'] for x in rows(I/'LIBRARY.tsv') if x['library_number']}
required={reg[r['library_number']] for r in rows(B/'LIBRARY_LINKS.tsv')}
audit={}
for name,t in pr['pdfs'].items():
 live=links(B/name)
 assert [list(x) for x in live]==t['links']
 missing=sorted(required-set(u for _,u in live))
 assert len(missing)==4 and not set(u for _,u in live)-required
 audit[name]=dict(original=t['sha256'],updated=sha(B/name),exact_same_pages_urls_and_order=True,total=len(live),missing_prior_destinations=missing,distinct=len(required)-len(missing),visible_hostname_pages=[])
 with fitz.open(B/name) as d:
  audit[name]['visible_hostname_pages']=[i+1 for i,p in enumerate(d) if 'kokunoyumeto' in p.get_text().lower()]
  if name=='TOME.pdf':assert not audit[name]['visible_hostname_pages']
print(audit)
save(V/'links_relative20.json',dict(verified=datetime.now(timezone.utc).isoformat(),pdfs=audit,style_sha256=sha(B/'resultslibrary.sty')))

