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





D=B/'records/independent_IL35K'
N=B/'records/compress36'
for suffix in ['Y','Z','K']:
 d=B/('records/independent_IL35'+suffix)
 for k in ['DECISIVE_STEPS','REPORT','NOTATION','OPEN_DECISIONS']:
  if (d/(k+'.md')).exists():add(k,'Chapter 14, '+{'Y':'small solution groups','Z':'the perfect subgroup and pointwise width','K':'finite markings'}[suffix],'\n'.join((d/(k+'.md')).read_text().splitlines()[1:]))
add('NOTATION','Marked kernels and their variables','For n marked variables, N_n(p) is the kernel on the first n of the countable relative presentation. Setting coefficients to one gives the homogeneous group P_p. These operations are independent. The capital R in the perfect-group argument denotes the largest perfect subgroup, and the two lengths in the binary argument use conjugacy by all group elements. See the proof and the two comparison files in records/independent_IL35Z and records/independent_IL35K.')
add('records/HOW_THE_RUN_WORKED','The small-group test','The initial presentation, restrictions on perfect groups and marked kernels are in records/independent_IL35Y, records/independent_IL35Z and records/independent_IL35K. The unassisted part of the additional proof by rectify33 is specified in records/independent_ICI36X/BEFORE.md. See records/compress36/QUESTIONS.md for exactly what was supplied. Earlier exposure in the two root arguments is recorded separately.')
add('REPORT','Perfect groups, normal widths and finite markings',(D/'COMPARISON.md').read_text()+'\n\n'+(N/'COMPARISON.md').read_text())
add('REFEREE','The homogeneous obstruction in 14.34–39',(N/'COMPARISON.md').read_text())
v=json.loads((N/'PRODUCTION.json').read_text())
shutil.copy2(B/'build/BUILD_AUDIT.json',N/'BUILD_AUDIT.json')
add('REPORT','Production of the criterion in dimension two',"""The first and final logs include overflow counts, missing characters and unresolved references or citations.\n\n"""+'\n\n'.join(f"{s}, {d['length']} pages, {d['count']} page placements on the visual sheets. Initial {v['before'][s]}. Final {v['after'][s]}." for s,d in v['reviewed'].items())+'\n\nThe visual review, current file hashes and link audit are recorded in records/compress36/PRODUCTION.json.')



