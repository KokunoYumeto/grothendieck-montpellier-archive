"""Index source-bearing references for the reviewed T and D manuscript units."""
from pathlib import Path
import csv,re,collections
from td_page_review import rows
ed=Path('work/editorial')
dnotes={r['arc']:r for r in csv.DictReader((ed/'audit/D10_32_INDEPENDENT.tsv').open(),delimiter='\t')}
tnotes={r['arc']:r for r in csv.DictReader((ed/'audit/T_INDEPENDENT_EXPERT.tsv').open(),delimiter='\t')}
refs=collections.defaultdict(lambda:collections.defaultdict(list))
for arc in {**dnotes,**tnotes}:
 s=(ed/f'chapters/{arc}.tex').read_text();section=re.search(r'\\label\{(sec:[^}]+)\}',s)
 if section: lab=section[1]
 else: lab=next(r['section'] for r in csv.DictReader((ed/f'PLAN_{"topos" if arc[0]=="T" else "descent"}.tsv').open(),delimiter='\t') if r['id']==arc)
 for c,rr in re.findall(r'\\arch\{([^}]+)\}\{([^}]+)\}',s):
  for x,y in re.findall(r'(\d+)(?:\s*(?:[-–]+)\s*(\d+))?',rr):
   for n in range(int(x),int(y or x)+1):
    if (arc,lab) not in refs[c][n]:refs[c][n].append((arc,lab))
routes={
'104':[(2,2,'sec:globular-lifting'),(6,6,'sec:globular-lifting')],
'118':[(11,12,'sec:base-change'),(14,14,'sec:base-change')],
'157-2':[(70,82,'sec:base-change'),(96,99,'sec:base-change'),(328,341,'sec:path-localization')],
'157-4':[(201,225,'sec:small-object'),(226,240,'sec:localizers')],
}
for c,iv in routes.items():
 p=Path('work/records')/(c+'.tsv')
 with p.open() as f:r=list(csv.DictReader(f,delimiter='\t'))
 for v in r:
  n=int(re.search(r'scan(\d+)',v['page_file'])[1]); dest=v['section_or_why']
  for lo,hi,l in iv:
   if lo<=n<=hi and l not in dest and dest.startswith('sec:'):
    dest+='; '+l
  v['section_or_why']=dest
 q=p.with_suffix('.tmp'); f=q.open('w')
 w=csv.DictWriter(f,fieldnames=list(r[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(r);f.close();q.replace(p)
dkeys={(c,n) for c,n,r in rows}
t_primary={'161-3','97','111','103','123','135','134-1','134-2','157-3','158'}
out={'T':[],'D':[]};missing=[]
for p in Path('work/records').glob('*.tsv'):
 if '.flags.' in p.name: continue
 with p.open() as f: rr=list(csv.DictReader(f,delimiter='\t'))
 for v in rr:
  c=v['cote'];n=int(re.search(r'scan(\d+)',v['page_file'])[1])
  for tag,yn in [('D',(c,n) in dkeys),('T',c in t_primary or c=='157-4' and (n<=200 or n in [229,243,355]))]:
   if not yn:continue
   rs=[(k,l) for k,l in refs[c][n] if k[0]==tag]
   val=[c,v['page_file'],v['what_the_page_does'],v['main_statement'],v['section_or_why'],'; '.join(k for k,l in rs),'; '.join(dict.fromkeys(l for k,l in rs))]
   out[tag].append(val)
   if not rs:missing.append((tag,c,n,v['what_the_page_does'][:100],v['section_or_why']))
for tag,vs in out.items():
 vs.sort(key=lambda r:([int(i) for i in r[0].split('-')],r[1]))
 with open(ed/f'audit/{tag}_PHYSICAL_PLACEMENT.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['cote','page_file','action','statement','printed_destination','units_explicitly_citing_this_scan','additional_direct_section_labels']);w.writerows(vs)
 print(tag,len(vs),collections.Counter(v[0] for v in vs))
for item in missing: print(*item)
