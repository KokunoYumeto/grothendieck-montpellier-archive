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





D=B/'records/pof40'
N=B/'records/pof40'
for k in ['DECISIVE_STEPS','NOTATION','HOW_THE_RUN_WORKED']:
 if not (D/(k+'.md')).exists():continue
 add(('records/' if k=='HOW_THE_RUN_WORKED' else '')+k,'Chapter 29, stable detection and the size of an obstruction','\n'.join((D/(k+'.md')).read_text().splitlines()[1:]))
add('REPORT','Stable detection, Chapter 29',(N/'COMPARISON.md').read_text())
add('REFEREE','Stable detection, Chapter 29',(N/'COMPARISON.md').read_text())
v=json.loads((N/'PRODUCTION.json').read_text())
shutil.copy2(B/'build/BUILD_AUDIT.json',N/'BUILD_AUDIT.json')
add('REPORT','Production of Chapter 29, stable detection and the size of an obstruction',"""The preface now states the existence of the primary witnesses established in Chapter 26. The chapter sequence in the old preface was obsolete after extensions and has been corrected. The first and final logs include overflow counts, missing characters and unresolved references or citations.\n\n"""+'\n\n'.join(f"{s}, {d['length']} pages, {d['count']} page placements on the visual sheets. Initial {v['before'][s]}. Final {v['after'][s]}." for s,d in v['reviewed'].items())+'\n\nThe visual review, current file hashes and link audit are recorded in records/pof40/PRODUCTION.json.')












