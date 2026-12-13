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











def add(n,h,t):
 p=B/(n+'.md')
 marker='## '+h+'\n'
 if marker in p.read_text():return
 with p.open('a') as g:g.write('\n\n'+marker+'\n'+t.strip()+'\n')


records=['stable30/STABLE','fibrations30/FIBRATIONS','spectral30/SPECTRAL']
rec=dict(labels={})
for k in records:rec['labels'].update(json.loads((B/('records/'+k+'_RECEIPT.json')).read_text())['labels'])
assert len(rec['labels'])==31
v=json.loads((H/'root_production_review/v30s2/sheet_index.json').read_text())
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 a=(B/(stem+'.aux')).read_text()
 for n,l in rec['labels'].items():assert r'\newlabel{'+l+'}{{8.'+n+'}' in a,l

 assert sha(B/(stem+'.pdf'))==v['after'][stem]['pdf_sha256']
 assert v['reviewed'][stem]['count']>=30
v.update(at_check=datetime.now(timezone.utc).isoformat(),who=WHO,review='Examined 59 pages of each PDF on the first full build. Examined renewed sheets 3 and 5 (24 pages in each edition) after setting out the two counterexamples with their proofs and adding the integral splitting. All 31 printed numbers, links and annotation destinations match.',final_source_sha256={k:sha(B/k) for k in ['chapters/stable_coefficients.tex','chapters/fibration_comparisons.tex','chapters/spectral_tests.tex','chapters/coefficient_tests.tex','HIS_PASSAGES.tsv','READING_FLAGS.tsv','TOME.tex','TOME_references.bib']})
v['prior_render']=json.loads((H/'root_production_review/v30s/sheet_index.json').read_text())
for k in records:js(B/('records/'+k.split('/')[0]+'/PRODUCTION.json'),v)
print({k:[r['length'],r['count']] for k,r in v['reviewed'].items()})
