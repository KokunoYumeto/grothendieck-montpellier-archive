from itertools import combinations,permutations,product
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
started=datetime.now(timezone.utc).isoformat()
def graph(V,E=()):return(tuple(V),frozenset(frozenset(e) for e in E))
def discrete(n):return graph(range(n))
def complete(n):return graph(range(n),combinations(range(n),2))
def comp(G):V,E=G;return graph(V,(p for p in combinations(V,2) if frozenset(p) not in E))
def cart(G,H):
 V=tuple(product(G[0],H[0]));return graph(V,((x,y) for x,y in combinations(V,2) if(x[0]==y[0] and frozenset((x[1],y[1])) in H[1])or(x[1]==y[1] and frozenset((x[0],y[0])) in G[1])))
def diamond(G,H):return comp(cart(comp(G),comp(H)))
def moved_edges(E,f):return frozenset(frozenset(f[x] for x in e) for e in E)
small=[discrete(0),discrete(1),discrete(2),complete(2)];assoc=0
for G,H,K in product(small,repeat=3):
 for op in [cart,diamond]:
  L=op(op(G,H),K);R=op(G,op(H,K));f={((x,y),z):(x,(y,z)) for((x,y),z)in L[0]};assert set(f.values())==set(R[0]) and moved_edges(L[1],f)==R[1];assoc+=1
fixed=[];structures=0
for n in range(5):
 pairs=list(combinations(range(n),2));count=0
 for mask in range(1<<len(pairs)):
  G=graph(range(n),(e for i,e in enumerate(pairs) if mask>>i&1));assert comp(comp(G))==G;count+=G==comp(G);structures+=1
 assert count==(1 if n<=1 else 0);fixed.append(count)
rook=cart(complete(3),complete(3));L={(a,b):((a+b)%3,(a-b)%3) for a,b in rook[0]};assert len(set(L.values()))==9 and moved_edges(rook[1],L)==comp(rook)[1]
crowns=[]
for n in range(7):
 G=diamond(discrete(n),discrete(2));assert G[1]==frozenset(frozenset((x,y)) for x,y in combinations(G[0],2) if x[0]!=y[0] and x[1]!=y[1]);crowns.append(len(G[1]))
E=discrete(2);K=complete(2)
table={}
for opname,op in [('cart',cart),('diamond',diamond)]:
 for a,G in [('E',E),('K',K)]:
  for b,H in [('E',E),('K',K)]:
   F=op(G,H);table[opname+a+b]=len(F[1])
assert table=={'cartEE':0,'cartEK':2,'cartKE':2,'cartKK':4,'diamondEE':2,'diamondEK':4,'diamondKE':4,'diamondKK':6}
V=frozenset(range(4));squares=[]
for mate in [1,2,3]:
 D=frozenset([frozenset([0,mate]),V-frozenset([0,mate])]);C=comp(graph(V,D));squares.append(C)
actual_squares=[]
for es in combinations(list(combinations(V,2)),4):
 C=graph(V,es)
 if all(sum(x in e for e in C[1])==2 for x in V):actual_squares.append(C)
assert {C[1] for C in squares}=={C[1] for C in actual_squares}
models=[cart(K,K),diamond(E,K),diamond(K,E)];as4=lambda G:moved_edges(G[1],{(a,b):2*a+b for a,b in G[0]});assert {as4(G) for G in models}=={C[1] for C in squares}
def data(C):
 D=comp(C)[1];Ds=frozenset(frozenset([e,V-e]) for e in C[1]);assert len(D)==len(Ds)==2;return D,Ds
def orientations(C):
 result=[]
 for u in permutations(range(4)):
  if all(frozenset([x,u[x]]) in C[1] for x in V):
   orbit={0};x=u[0]
   while x not in orbit:orbit.add(x);x=u[x]
   if len(orbit)==4:result.append(u)
 assert len(result)==2;return result
def tensor(q,A,Ds,D):return frozenset([(q,A),(next(iter(Ds-{q})),next(iter(D-{A})))])
def orient_class(C,u):
 D,Ds=data(C);classes=set()
 for A in D:
  q=frozenset(frozenset([x,u[x]]) for x in A);assert q in Ds;classes.add(tensor(q,A,Ds,D))
 assert len(classes)==1;return classes.pop()
def inverse(C,pair):
 q,A=pair;D,Ds=data(C);other=next(iter(Ds-{q}));u=[]
 for x in range(4):
  e=next(e for e in(q if x in A else other) if x in e);u.append(next(iter(e-{x})))
 return tuple(u)
checks=0;isos=0;character_checks=0;inverse_checks=0
for C in squares:
 D,Ds=data(C);A=next(iter(D));B=next(iter(D-{A}));sections={frozenset([frozenset([a,b]),V-frozenset([a,b])]) for a in A for b in B};assert sections==set(Ds)
 classes={orient_class(C,u) for u in orientations(C)};assert len(classes)==2
 for u in orientations(C):
  for pair in orient_class(C,u):assert inverse(C,pair)==u;inverse_checks+=1
 for ftuple in permutations(range(4)):
  f=dict(enumerate(ftuple));C2=graph(V,moved_edges(C[1],f));assert C2 in squares;isos+=1
  for u in orientations(C):
   u2=[None]*4
   for x in V:u2[f[x]]=f[u[x]]
   old=orient_class(C,u);transport=frozenset((frozenset(moved_edges(q,f)),frozenset(f[x] for x in A)) for q,A in old);assert transport==orient_class(C2,tuple(u2));checks+=1
  if C2==C:
   u=orientations(C)[0];u2=[None]*4
   for x in V:u2[f[x]]=f[u[x]]
   chiO=1 if tuple(u2)==u else -1
   chiD=1 if all(frozenset(f[x] for x in a)==a for a in D) else -1
   chiDs=1 if all(moved_edges(q,f)==q for q in Ds) else -1
   assert chiO==chiD*chiDs;character_checks+=1
assert isos==72 and checks==144 and inverse_checks==12 and character_checks==24
r=dict(started_at_utc=started,finished_at_utc=datetime.now(timezone.utc).isoformat(),program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),small_graph_associativity_instances=assoc,labelled_graph_structures_complemented=structures,complement_fixed_counts_n0_to4=fixed,self_complementary_grid_vertex_bijection=9,crown_edge_counts_n0_to6=crowns,two_set_product_edge_table=table,labelled_square_structures=3,square_isomorphisms_checked=isos,orientation_naturality_instances=checks,explicit_inverse_instances=inverse_checks,orientation_character_checks=character_checks,all_assertions_passed=True,proof_assistant_verification=False)
Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r))
