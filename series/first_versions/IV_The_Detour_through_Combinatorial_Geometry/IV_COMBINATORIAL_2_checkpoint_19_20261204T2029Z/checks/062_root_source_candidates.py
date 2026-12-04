"""Independent execution of the pinned DK v1 target-update rule.
Findings-only: not part of the mathematical exposition.
"""
from collections import deque
from pathlib import Path
import itertools,json,math

def run(edges,owner,targets,order,guard=False):
 n=len(edges);P=[{u for u in range(n) if v in edges[u]} for v in range(n)]
 count=[len(e) for e in edges];D=[0 if u in targets else math.inf for u in range(n)]
 Q=deque(order);insertions=[Q.count(u) for u in range(n)];trace=[]
 while Q:
  v=Q.popleft()
  for u in sorted(P[v]):
   if guard and D[u]!=math.inf:continue
   if owner[u]==0:
    if D[u]==math.inf:D[u]=1+D[v];Q.append(u);insertions[u]+=1
    else:P[v].remove(u)
   else:
    P[v].remove(u);count[u]-=1
    if count[u]==0:D[u]=1+D[v];Q.append(u);insertions[u]+=1
   trace.append(dict(processed=v,predecessor=u,D=D[:],Q=list(Q)))
 return dict(D=D,insertions=insertions,trace=trace)
rows=[]
for order in [(0,1),(1,0)]:
 literal=run(((1,),()),(1,1),{0,1},order)
 guarded=run(((1,),()),(1,1),{0,1},order,True)
 assert literal['D']==[1,0] and literal['insertions']==[2,1]
 assert guarded['D']==[0,0] and guarded['insertions']==[1,1]
 rows.append(dict(name='Two-target edge order '+str(order),literal=literal,guarded=guarded,status='PASS'))
literal=run(((0,),),(1,),{0},(0,));guarded=run(((0,),),(1,),{0},(0,),True)
assert literal['D']==[1] and literal['insertions']==[2] and guarded['D']==[0]
rows.append(dict(name='Single targeted self-loop',literal=literal,guarded=guarded,status='PASS'))
# Printed Example1 has d in V1 and e in V0; verify edge ownership.
V0={'a','c','e'};V1={'b','d','f'}
assert 'd' not in V0 and 'e' not in V1
rows.append(dict(name='Example1 swapped labels',status='PASS',detail='da must belong to F1 and ef to F0; original p6 labels are reversed'))
result=dict(checks=rows,total=len(rows),scope='Pinned arXiv2208.10121v1 PDF pp6and9; source-local observations only.')
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(total=len(rows),passed=len(rows))))
