from pathlib import Path
import csv,re,sys
from collections import Counter
core=set('104 105 106 107 108 109 112 113 114 115 116 117 118'.split())
extra={'157-2':[(2,29),(55,101),(320,341)],'157-4':[(201,225),(226,243)]}
rows=[]
for r in csv.DictReader(open('work/READING.tsv'),delimiter='\t'):
 c=r['cote']; n=int(re.search(r'scan(\d+)',r['page_file'])[1])
 if c in core or c in extra and any(a<=n<=b for a,b in extra[c]):
  rows.append((c,n,r))
def bilingual(c,r,n):
 lines=[]
 for side in ('his_french','his_english'):
  p=Path('source',side,c,r['page_file'])
  if not p.exists():lines.append('[no file]');continue
  raw=p.read_text().splitlines()
  t=[v for v in raw if len(v)>18 and not v.startswith(('%',r'\begin',r'\end',r'\diagram',r'\figure',r'\draw',r'\path',r'\node'))]
  # Pick an actual mathematical sentence where possible, and retain the lines of
  # a nonmathematical recto/verso when its printed job listing is the only text.
  ranked=sorted(enumerate(t),key=lambda x:-(30<len(x[1])<500 and len(re.findall(r'[A-Za-zÀ-ÿ]{4,}',x[1]))>4))
  line=ranked[0][1] if ranked else ' '.join(raw)
  lines.append(re.sub(r'\s+',' ',line)[:n])
 return lines
if __name__=='__main__':
 if len(sys.argv)==1:print(Counter(c for c,n,r in rows),len(rows));sys.exit()
 start,stop=map(int,sys.argv[1:3])
 for c,n,r in rows[start:stop]:
  print(f'{c}/{n:03}',r['what_the_page_does'][:63], '|',*[s[:40] for s in bilingual(c,r,52)],'|',r['main_statement'][:52])
