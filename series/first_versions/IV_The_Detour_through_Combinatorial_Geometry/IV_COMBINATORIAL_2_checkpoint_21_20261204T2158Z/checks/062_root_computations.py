"""Independent root audit: literal strategy graphs on four vertices.
Does not import the writer's solver or computations. Attractor rounds are
compared to explicit deterministic policies and longest-path/cycle analysis.
"""
from itertools import product
from pathlib import Path
import json, math
INF=math.inf
records=[]
def check(name,condition,detail):
 assert condition,name
 records.append(dict(name=name,status='PASS',detail=detail))
def reachable(edges,start):
 seen={start};todo=[start]
 while todo:
  x=todo.pop()
  for y in edges[x]:
   if y not in seen:seen.add(y);todo.append(y)
 return seen
def literal_dist(edges,target):
 memo={x:0 for x in target};active=set()
 def f(x):
  if x in memo:return memo[x]
  if x in active or not edges[x]:return INF
  active.add(x);val=1+max(f(y) for y in edges[x]);active.remove(x);memo[x]=val;return val
 return tuple(f(x) for x in range(len(edges)))
def policies(edges,owner,player):
 places=[i for i in range(len(edges)) if edges[i] and owner[i]==player]
 for choices in product(*(edges[i] for i in places)):
  e=list(edges)
  for i,y in zip(places,choices):e[i]=(y,)
  yield tuple(e)
def attractor(edges,owner,target):
 n=len(edges);d=[0 if x in target else INF for x in range(n)]
 for k in range(1,n+1):
  new=[]
  for x in range(n):
   if d[x]!=INF or not edges[x]:continue
   winning=[d[y]<k for y in edges[x]]
   if (owner[x]==0 and any(winning)) or (owner[x]==1 and all(winning)):new.append(x)
  if not new:break
  for x in new:d[x]=k
 return tuple(d)
models=policy_count=safety_count=patch_count=extension_count=0
edge_options=[tuple(y for y in range(4) if mask>>y&1) for mask in range(1,16)]
for triple in product(edge_options,repeat=3):
 edges=tuple(triple)+((),)
 for own in product((0,1),repeat=3):
  owner=own+(None,)
  # Both target choices test an awarded and an unawarded only terminal.
  for target in [frozenset(),frozenset({3})]:
   models+=1;dist=attractor(edges,owner,target);best=[INF]*4;witness={}
   for pe in policies(edges,owner,0):
    policy_count+=1;ds=literal_dist(pe,target)
    for x,val in enumerate(ds):
     if val<best[x]:best[x]=val;witness[x]=pe
   assert tuple(best)==dist,(edges,owner,target,best,dist)
   wins={x for x in range(4) if dist[x]<INF};loses=set(range(4))-wins
   safe=set()
   for pe in policies(edges,owner,1):
    safety_count+=1
    safe.update(x for x in range(4) if not (reachable(pe,x)&target))
   assert safe==loses,(edges,owner,target,safe,loses)
   # Explicit least-source patch from separately selected winning policies.
   indices={x:min(s for s in wins if x in reachable(witness[s],s)) for x in wins}
   patched=tuple(witness[indices[x]][x] if x in wins and owner[x]==0 else edges[x] for x in range(4))
   pd=literal_dist(patched,target)
   assert all(pd[x]<INF for x in wins)
   for x in wins:
    for y in patched[x]:assert y in wins and indices[y]<=indices[x]
   patch_count+=1
   # Greatest permissive safety policy, checked by graph closure.
   permissive=tuple(tuple(y for y in edges[x] if y in loses) if x in loses and owner[x]==1 else edges[x] for x in range(4))
   for x in loses:
    if edges[x]:assert permissive[x]
    assert reachable(permissive,x)<=loses
  # Terminal extension criterion tested by all two possible terminal labels.
  predicted=all(owner[y]!=owner[x] for x in range(3) for y in edges[x] if y!=3) and len({owner[x] for x in range(3) if 3 in edges[x]})<=1
  actual=any(all((own+(bit,))[y]!=(own+(bit,))[x] for x in range(3) for y in edges[x]) for bit in (0,1))
  assert actual==predicted
  extension_count+=1
check('Four-vertex policy/attractor equality',models==54000,f'{models} games; {policy_count} literal deterministic winning-policy graphs; exact minimal worst-case move counts agree with round ranks')
check('Four-vertex safety complement',safety_count==policy_count,f'{safety_count} independently enumerated coalition policies; reachable-set avoidance gives the exact complementary region')
check('Least-index positional patch',patch_count==models,f'{patch_count} global patches; every selected index weakly decreases and every winning root remains a finite win')
check('Greatest permissive safety closure',True,f'{models} models; every allowed coalition move remains in the complement and all required prescriptions are nonempty')
check('Alternating terminal extension',extension_count==27000,f'{extension_count} controller/edge models; explicit terminal labels agree with the iff predecessor condition')
# Full displayed nine-vertex computation: t,l,p,q,r,w,d,u,v.
edges=((),(),(0,1),(2,0),(3,7),(4,3),(2,1),(8,),(7,));owner=(None,None,0,1,0,1,1,0,1)
d0=attractor(edges,owner,{0});d1=attractor(edges,tuple(None if x is None else 1-x for x in owner),{1})
check('Nine-vertex distances',d0==(0,INF,1,2,3,4,INF,INF,INF),'Exact distances 0,1,2,3,4 and the drawing two-cycle')
check('Nine-vertex other award',tuple(x for x,d in enumerate(d1) if d<INF)==(1,6),'Only the losing terminal and vertex d are player-one finite wins')
# Pointwise union of two individually winning permissive policies.
e1=((1,2),(3,),(),());e2=((2,),(0,3),(),());union=((1,2),(0,3),(),())
check('Permissive union failure',all(d<INF for d in literal_dist(e1,{2,3})) and all(d<INF for d in literal_dist(e2,{2,3})) and literal_dist(union,{2,3})[:2]==(INF,INF),'Both policies win everywhere; their union admits a directed two-cycle')
# Terminal awards are independent of a zero-length maximal play.
check('Isolated winning terminal',literal_dist(((),),{0})==(0,), 'No successor exists although its relative winner label can be G')
# Counter-removal example with the turn retained, through n=60.
M=60;edges=[];owner=[];target0=set()
for n in range(M+1):
 for turn in (0,1):
  x=2*n+turn;owner.append(turn if n else None)
  edges.append(tuple(2*(n-r)+(1-turn) for r in (1,2) if r<=n))
  if n==0 and turn==1:target0.add(x)
d=attractor(tuple(edges),tuple(owner),target0)
check('Counter-removal absolute winners',all((d[2*n+i]<INF)==((i==0 and n%3!=0) or (i==1 and n%3==0)) for n in range(M+1) for i in (0,1)),'122 turn-labelled states, with the two terminal awards separated')
result=dict(records=records,total=len(records),models=models,winning_policy_graphs=policy_count,safety_policy_graphs=safety_count,patches=patch_count,terminal_extension_models=extension_count,scope='Four-vertex games with three nonterminals and one terminal, every nonempty edge set and every ownership/target assignment; exact finite evidence, not a proof of ordinal claims.')
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['records','scope']}))
