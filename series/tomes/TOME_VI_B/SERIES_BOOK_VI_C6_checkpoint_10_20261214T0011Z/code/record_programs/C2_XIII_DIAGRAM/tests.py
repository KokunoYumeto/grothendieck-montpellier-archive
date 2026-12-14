"""Finite checks for the matching proof, examples, and their false variants."""
from itertools import product,combinations,permutations
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
record={}
def powers(x):
 x=tuple(x)
 return [frozenset(q) for n in range(len(x)+1) for q in combinations(x,n)]
def functions(x,y):
 return product(range(y),repeat=x)
def onto(f,y):return set(f)==set(range(y))
def compose(f,g):return tuple(f[i] for i in g)
def posets(n):
 # Presheaf arrows point down in a linear extension
 for e in powers(combinations(range(n),2)):
  if all((a,c) in e for a,b in e for j,c in e if b==j):yield e
def diagrams(n,e):
 for z in product(range(3),repeat=n):
  for fs in product(*(functions(z[b],z[a]) for a,b in sorted(e))):
   f=dict(zip(sorted(e),fs))
   if all(compose(f[a,b],f[b,c])==f[a,c] for a,b in e for j,c in e if b==j):yield z,f
def natural(X,Y,e):
 z,x=X;t,y=Y
 for p in product(*(functions(i,j) for i,j in zip(z,t))):
  if all(compose(p[a],x[a,b])==compose(y[a,b],p[b]) for a,b in e): yield p
def sections(X,S):
 z,f=X
 return [dict(zip(sorted(S),t)) for t in product(*(range(z[i]) for i in sorted(S))) if all(t[sorted(S).index(i)]==h[t[sorted(S).index(j)]] for (i,j),h in f.items() if i in S and j in S)]
def restrict(a,s):return {i:a[i] for i in s}
def act(p,a):return {i:p[i][x] for i,x in a.items()}
def matching(X,Y,p,t,pred):
 z,x=X;w,y=Y
 for i in t:
  for c in sections(X,pred[i]):
   for d in range(w[i]):
    if all(y[j,i][d]==p[j][c[j]] for j in pred[i]):
     if not any(p[i][b]==d and all(x[j,i][b]==c[j] for j in pred[i]) for b in range(z[i])):return False
 return True
def lift_all_pairs(X,Y,p,S,T):
 # Test against pointwise monos between subdiagrams of the terminal diagram.
 # Each leg is a subterminal section. Its extension is the diagonal.
 for a in sections(X,S):
  for b in sections(Y,T):
   if act(p,a)==restrict(b,S):
    if not any(restrict(c,S)==a and act(p,c)==b for c in sections(X,T)):return False
 return True
c=Counter()
for n in range(5):
 t=frozenset(range(n))
 for e in posets(n):
  c['posets']+=1
  pred={i:frozenset(j for j,k in e if i==k) for i in t}
  sieves=[s for s in powers(t) if all(pred[i]<=s for i in s)]
  maxima=[i for i in t if not any(j==i for j,k in e)]
  if len(maxima)>1:
   U=pred[maxima[0]]|{maxima[0]}
   V=frozenset().union(*(pred[i]|{i} for i in maxima[1:]))
   assert U in sieves and V in sieves and U|V==t and U<t and V<t
   assert all({i,j}<=U or {i,j}<=V for i,j in e)
  if n==4: continue
  ds=list(diagrams(n,e))
  for X in ds:
   c['small_diagrams']+=1
   z,x=X
   if len(maxima)>1:
    c['glued_diagrams']+=1
    joined=[a|b for a in sections(X,U) for b in sections(X,V) if restrict(a,U&V)==restrict(b,U&V)]
    assert sorted(tuple(v[i] for i in range(n)) for v in joined)==sorted(tuple(v[i] for i in range(n)) for v in sections(X,t))
   for Y in ds:
    for p in natural(X,Y,e):
     c['natural_maps']+=1
     match=matching(X,Y,p,t,pred)
     # Principal inclusion tests are necessary and single-vertex extensions suffice.
     all_tests=all(lift_all_pairs(X,Y,p,pred[i],pred[i]|{i}) for i in t)
     assert all_tests==match
     if match:
      c['matching_surjections']+=1
      assert all(onto(p[i],Y[0][i]) for i in t)
      for S in sieves:
       c['relative_limit_comparisons']+=1
       assert lift_all_pairs(X,Y,p,S,t)
     elif all(onto(p[i],Y[0][i]) for i in t):
      c['pointwise_but_not_matching']+=1
      if not all(lift_all_pairs(X,Y,p,S,t) for S in sieves):c['pointwise_bad_restriction']+=1
assert c['pointwise_but_not_matching']>0 and c['pointwise_bad_restriction']>0
record['matching']=dict(c)
# Test the free-factor counterexample and both structural controls.
source=[0]; target=[0,1]; d={0:1}
fills=[(a,b) for a in source for b in target if d[a]==b]
assert len(fills)==1 and not [h for h in fills if h[1]==0] and [h for h in fills if h[1]==1]
record['arrow']={'source_possible':1,'target_prescribed':0,'natural_diagonals':0,'control_second_injection':1}
# Equivariance under cyclic actions, by listing all possible image permutations.
def actions(m,n):
 for p in permutations(range(n)):
  q=tuple(range(n))
  for _ in range(m):q=compose(p,q)
  if q==tuple(range(n)):yield p
def fixed(p):return [i for i,x in enumerate(p) if i==x]
def equivariant(p,q):return [f for f in functions(len(p),len(q)) if compose(q,f)==compose(f,p)]
assert len(fixed((1,0)))==0 and len(fixed((0,1)))==2
assert all(list(actions(3,j))==[tuple(range(j))] for j in range(3))
assert not equivariant((0,),(1,2,0)) and not equivariant((0,1),())
assert not equivariant((1,2,0),())
# Check extension to a trivial action along every invariant subset of every involution through size 5.
test_count=0
for n in range(6):
 for p in actions(2,n):
  for S in powers(range(n)):
   if any(p[i] not in S for i in S): continue
   for k in (2,3):
    for v in product(range(k),repeat=len(S)):
     a=dict(zip(sorted(S),v))
     if all(a[p[i]]==a[i] for i in S):
      f=tuple(a.get(i,0) for i in range(n))
      assert compose(f,p)==f
      test_count+=1
assert not {2,3}&{j*j for j in range(12)} and 4 in {j*j for j in range(12)}
record['actions']={'extension_tests':test_count,'C3_small_actions':[len(list(actions(3,j))) for j in range(4)],'C2_fixed_points':[0,2],'cofree_controls':[0,1,4,9]}
# Full simplex subcategory, opposite-category limit test. Distinct arrows retained.
def monotone(a,b):return [x for x in functions(a+1,b+1) if tuple(sorted(x))==x]
h=[[len(monotone(i,j)) for j in range(2)] for i in range(2)]
assert h==[[1,2],[1,3]] and all(h[x][0]==1 for x in (0,1)) and not all(h[x][1]==1 for x in (0,1))
record['simplex_hom']=h
# A pushout of sets by computing the equivalence relation on the tagged union.
def pushout(k,l,u,v):
 labels=list(range(k+l))
 for a,b in zip(u,v):
  b+=k;s,t=labels[a],labels[b]
  labels=[s if x==t else x for x in labels]
 return labels
def pullback(u,v):return [(i,j) for i,a in enumerate(u) for j,b in enumerate(v) if a==b]
assert not pullback([0],[1]) and len(pullback([0],[0]))==1
assert pushout(1,1,[],[])==[0,1] and pushout(1,1,[0],[0])==[0,0] and not pushout(0,0,[],[])
# Two parallel edges on two vertices. Count 1-cycles by incidence over F2.
def cycles(edges):
 return sum(all(sum((a==i)+(b==i) for a,b in subset)%2==0 for i in {0,1}) for m in range(len(edges)+1) for subset in combinations(edges,m))
assert cycles([(0,1),(0,1)])==2 and cycles([(0,1)])==1 and cycles([])==1
record['ordinary_operations']={'pullback_sizes':[0,1],'pushout_sizes':[2,1,0],'two_interval_cycle_count':[2,1]}
# Towers formed by deleting the last coordinate have exactly the compatible families specified by the last term.
tower=[]
for n in range(1,9):
 final=list(product((0,1),repeat=n))
 paths={tuple(u[:i] for i in range(1,n+1)) for u in final}
 assert len(paths)==2**n and all(path[i-1]==path[i][:-1] for path in paths for i in range(1,n))
 if n>1:assert {u[:-1] for u in final}==set(product((0,1),repeat=n-1))
 tower.append(len(paths))
record['tower_prefixes']=tower
support=[-n for n in range(1001)]
assert all(min(support[:n])==1-n and support[n]<1-n for n in range(1,len(support)))
record['bounded_prefixes']=[min(support[:n]) for n in [1,2,9,1001]]
record['utc']=datetime.now(timezone.utc).isoformat()
record['program_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
(D/'tests.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record))
