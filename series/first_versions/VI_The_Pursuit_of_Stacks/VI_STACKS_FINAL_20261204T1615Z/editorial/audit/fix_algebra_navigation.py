"""Reconcile the reading-stage destinations with the final, narrower book arcs."""
from pathlib import Path
import csv,re
from collections import defaultdict
def read(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows):
 q=p.with_suffix('.tmp'); f=q.open('w')
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
 w.writeheader();w.writerows(rows);f.close();q.replace(p)
chap=Path('work/editorial/chapters'); records=Path('work/records')
plan=read(Path('work/editorial/PLAN_algebra.tsv'))
for c in ['161-2']+[f'134-{i}' for i in range(3,9)]:
 primary=defaultdict(list)
 for r in plan:
  match=re.match(re.escape(c)+r'/([\d,–—-]+)(?:$|;)',r['cotes_scans'])
  if not match:continue
  for t in match[1].split(','):
   ns=list(map(int,re.findall(r'\d+',t)))
   for n in range(ns[0],ns[-1]+1):primary[n].append(r['section'])
 p=records/(c+'.tsv');rr=read(p)
 count=0
 for r in rr:
  n=int(re.search(r'scan(\d+)',r['page_file'])[1]);old=r['section_or_why']
  if not old.startswith('sec:') or not primary[n] or any(x in old for x in primary[n]):continue
  # Keep original smaller claim labels, and retain the directed mathematical
  # connection between raw integrators and the derived integration theorem.
  have={x['section'] for x in plan}; nexts=primary[n][:]
  if old not in have or (c=='134-6' and 52<=n<=63) or (c=='134-8' and 61<=n<=86):
   nexts.append(old)
  r['section_or_why']='; '.join(dict.fromkeys(nexts));count+=1
 if count:write(p,rr)
 print(c,count)
