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






D=B/'records/independent_IL34';X=B/'records/independent_IL34X';N=B/'records/indlocal35'
for k in ['DECISIVE_STEPS','NOTATION','REPORT']:
 for j,p in enumerate([D,X]):
  add(k,['Chapter 14, acyclic resolutions','Chapter 14, the first uncountable bound'][j],'\n'.join((p/(k+'.md')).read_text().splitlines()[1:]))
add('REPORT','Comparison with the group-resolution source','\n\n'.join((p/'COMPARISON.md').read_text() for p in [D,X,N]))
add('REFEREE','The resolution bounds and the remaining gap',(N/'COMPARISON.md').read_text())
add('records/HOW_THE_RUN_WORKED','Group equations and cardinality',(D/'EXPOSURE.md').read_text()+'\n\n'+(X/'exposure.md').read_text()+'\n\n'+(X/'REPORT.md').read_text().split('## Input dependencies')[0])
add('OPEN_DECISIONS','The extent of the question about two-dimensional resolutions',(N/'COMPARISON.md').read_text().split('## Which question remains open')[1].split('## The calculations')[0]+'\n\n'+(X/'OPEN_DECISIONS.md').read_text())
v=json.loads((N/'PRODUCTION.json').read_text())
shutil.copy2(B/'build/BUILD_AUDIT.json',N/'BUILD_AUDIT.json')
add('REPORT','Production of the acyclic resolutions chapter','\n\n'.join(f"{s}, {d['length']} pages, {d['count']} page placements on the visual sheets. Initial {v['before'][s]}. Final {v['after'][s]}." for s,d in v['reviewed'].items())+'\n\nThe visual review, current file hashes and link audit are recorded in records/indlocal35/PRODUCTION.json.')

