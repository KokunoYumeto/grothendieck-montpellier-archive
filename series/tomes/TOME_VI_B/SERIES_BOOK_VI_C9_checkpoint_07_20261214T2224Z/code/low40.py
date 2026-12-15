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






import runpy
D=B/'records/independent_LOW40'
N=B/'records/low40'
N.mkdir(exist_ok=True)
for line in (D/'final.freeze').read_text().splitlines()[1:]:
 if '  ' in line:
  a,b=line.split('  ',1)
  assert sha(D/b)==a,b
f=B/'chapters/hopf.tex'
s=runpy.run_path(str(D/'add.py'))['insert'](f.read_text())
a=rows(B/'CHECK_EVENTS.tsv')
j=rows(D/'CHECK_EVENTS.tsv')
assert all(z not in a for z in j)
m=B/'HIS_FRONT.tex'
t=m.read_text()
u=t[:t.index('This edition')]+"""We print selected manuscript passages alongside the arguments.
These include the assertion on excision, the author's correction of the
finite sphere example and his question on ordinary bifibrations.
The diplomatic
"""+t[t.index('marks distinguish'):]
p=B/'TOME.tex'
x=p.read_text()
w=r'\setsansfont{Latin Modern Sans}'
assert x.count(w)==1
y=x.replace(w,w+'\n'+r'\DeclareFontFamilySubstitution{OMS}{LatinModernRoman(0)}{cmsy}')
for n in ('PRODUCTION.json','BUILD_AUDIT.json'):
 src=B/'records/stiefel40'/n
 assert not src.with_name('PRE_LOW_'+n).exists()
 shutil.copy2(src,src.with_name('PRE_LOW_'+n))
f.write_text(s)
m.write_text(u)
p.write_text(y)
save(B/'CHECK_EVENTS.tsv',a+j)
v=(D/'COMPARISON.md').read_text()
(N/'COMPARISON.md').write_text(v+'\n\n'+(D/'REPORT.md').read_text())
add('records/hopf40/COMPARISON','Second independent low-stem calculation',v)
js(N/'ADDED.json',dict(at=NOW,who=WHO,extra_events=j,passage_rows=len(rows(B/'HIS_PASSAGES.tsv')),passage_ids=len({z['id'] for z in rows(B/'HIS_PASSAGES.tsv')}),old_front=t,new_front=u,chapter=sha(f)))

