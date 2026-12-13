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





D=B/'records/independent_bare34'
J=B/'records/independent_IL34'
K=B/'records/independent_bcheck35'
N=B/'records/bare35'
for k in ['DECISIVE_STEPS','NOTATION','HOW_THE_RUN_WORKED']:
 add(('records/' if k=='HOW_THE_RUN_WORKED' else '')+k,'Recognition without given localization maps, Chapter 13','\n'.join((D/(k+'.md')).read_text().splitlines()[1:]))
add('REPORT','Recognition and a second proof by subdivision',(D/'REPORT.md').read_text()+'\n\n'+(N/'COMPARISON.md').read_text()+'\n\n'+(J/'initial-report.md').read_text())
add('REFEREE','Independent comparisons of the two bounded recognition assertions',(K/'COMPARISON.md').read_text()+'\n\n'+(N/'COMPARISON.md').read_text())
add('OPEN_DECISIONS','Status of the six questions under D.22',"""The first formulation of part (1) might be read as permitting the structure map from ordinary diagrams. I kept the row open until the stronger reading could also be met. The intrinsic statement now accounts for each size bound using pseudonatural equivalence including transformations. The single primary label and result number remain fixed, with all subsidiary labels in the inventory. Abstract equivalences at separate shapes do not meet the hypothesis. The representability qualification and the dependence on a set-theoretic principle in the universal question are unchanged.""")
add('NOTATION','Subdivision argument for Theorem 13.24',(J/'initial-report.md').read_text().split('Notation is local')[1].strip('. ')+' Also see the definition of the precompletion nerve in that proof.')
add('DECISIVE_STEPS','The opposite face and the new test of 13.24',(J/'initial-report.md').read_text().split('\n\n')[-1])
v=json.loads((N/'PRODUCTION.json').read_text())
shutil.copy2(B/'build/BUILD_AUDIT.json',N/'BUILD_AUDIT.json')
add('REPORT','Production of the recognition results','\n\n'.join(f"{s}, {d['length']} pages, {d['count']} page placements on the visual sheets. Initial {v['before'][s]}. Final {v['after'][s]}." for s,d in v['reviewed'].items())+'\n\nThe visual review, current file hashes and link audit are recorded in records/bare35/PRODUCTION.json.')

