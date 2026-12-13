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





D=B/'records/independent_biB34'
N=B/'records/spheres35'
for k in ['DECISIVE_STEPS','NOTATION','HOW_THE_RUN_WORKED']:
 add(('records/' if k=='HOW_THE_RUN_WORKED' else '')+k,'Chapter 12, sections 4–6','\n'.join((D/(k+'.md')).read_text().splitlines()[1:]))
add('REPORT','Simplicial tests and covering obstructions',(D/'COMPARISON.md').read_text()+'\n\n'+(N/'COMPARISON.md').read_text())
add('REFEREE','Limitations of the tests for pullback in 12.28–50',(N/'COMPARISON.md').read_text())
v=json.loads((N/'PRODUCTION.json').read_text())
shutil.copy2(B/'build/BUILD_AUDIT.json',N/'BUILD_AUDIT.json')
add('REPORT','Production of the simplicial and covering sections',"""The first reader pass was killed externally on page 145 after three passes of the clean edition. A restart exposed the broken auxiliary file. A second interruption affected the third pass at page 818. The interrupted logs were retained and the truncated auxiliary files cleared. The full reader build was repeated with a single allocator arena and earlier release of memory. The first pass of each edition had the usual unresolved references to new material. Counts of overflows (all and above 2pt), missing glyphs and unresolved references in the first and last successful passes follow. The reference indicator includes citations.\n\n"""+'\n\n'.join(f"{s}, {d['length']} pages, {d['count']} page placements on the visual sheets. Initial {v['before'][s]}. Final {v['after'][s]}." for s,d in v['reviewed'].items())+'\n\nThe visual review, current file hashes and link audit are recorded in records/spheres35/PRODUCTION.json.')

