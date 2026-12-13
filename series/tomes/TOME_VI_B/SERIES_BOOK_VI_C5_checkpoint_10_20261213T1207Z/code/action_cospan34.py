"""Verify the action category by testing each candidate universal cocone.
Run python code/action_cospan34.py. No external inputs."""
from itertools import product
from collections import Counter
# The transitive closure is given by the following lists of upper sets.
up=[{0,3,5},{1,4,5},{2,3,4,5},{3,5},{4,5},{5}]
V=tuple(range(6))
swap=[1,0,2,4,3,5]
col=[0,1,2,2,2,5]
def act(i,x):return swap[x] if i else x
def hom(x,y):
 if y==5:return {(x,y,None)}
 return {(x,y,i) for i in [0,1] if y in up[act(i,x)]}
arrows=set().union(*(hom(x,y) for x,y in product(V,repeat=2)))
def comp(f,g):
 x,y,r=f;z,w,s=g;assert y==z
 ans=(x,w,None if w==5 else r^s)
 assert ans in arrows
 return ans
ids={(x,x,0 if x<5 else None) for x in V}
iso={f for f in arrows if any(comp(f,g) in ids and comp(g,f) in ids for g in hom(f[1],f[0]))}
W=iso|{f for f in arrows if f[0]==2 and f[1] in (3,4)}
assert W=={(x,y,i) for x,y,i in arrows if col[y]==act(i,col[x])}
pairs=[(f,g) for f in arrows for g in arrows if f[1]==g[0]]
triples=[(f,g,h) for f,g in pairs for h in arrows if g[1]==h[0]]
assert all(comp(comp(f,g),h)==comp(f,comp(g,h)) for f,g,h in triples)
assert all(sum(a in W for a in (f,g,comp(f,g)))!=2 for f,g in pairs)
def cocones(f,g,z):
 return {(u,v) for u in hom(f[1],z) for v in hom(g[1],z) if comp(f,u)==comp(g,v)}
pobs={}
sizes=Counter()
for f,g in product(arrows,repeat=2):
 if f[0]!=g[0]:continue
 cc={z:cocones(f,g,z) for z in V}
 opts=[]
 for z in V:
  for u,v in cc[z]:
   if all(Counter((comp(u,h),comp(v,h)) for h in hom(z,t))==Counter(cc[t]) for t in V):opts.append((u,v))
 assert opts
 sizes[len(opts)]+=1
 y,z=f[1],g[1]
 if y==5 or z==5:J=5
 else:
  s=f[2]^g[2]
  C=up[y]&up[act(s,z)]
  J,=[x for x in C if C<=up[x]]
 expected=((y,J,None if J==5 else 0),(z,J,None if J==5 else s))
 assert expected in opts,(f,g,opts,expected)
 pobs[f,g]=expected
bad={}
for (f,g),(u,v) in pobs.items():
 for h in W:
  if h[0]!=g[1]:continue
  m,n=pobs[f,comp(g,h)]
  k,=[k for k in hom(u[1],m[1]) if comp(u,k)==m and comp(v,k)==comp(h,n)]
  if k not in W:bad[f]=(g,h,k)
C=arrows-set(bad)
assert set(bad)==W-iso
facts={f:[(i,w) for i,w in pairs if i in C and w in W and comp(i,w)==f] for f in arrows}
assert all(facts.values())
print('objects 6, arrows',len(arrows),'isos',len(iso),'weak',len(W),'cofibrations',len(C))
print('pairs',len(pairs),'triples',len(triples),'spans',len(pobs),'pushout choice counts',sizes)
strict=0
for i,j in product([0,1],[2,3,4]):
 ls={(a[2],b[2]) for a,b in product(hom(i,j),repeat=2)}
 assert all(a==b for a,b in ls)
 strict+=len(ls)
print('strict parallel label pairs with lower source and middle target',strict)
print('mixed pairs in quotient',[(a,b) for a,b in product([0,1],repeat=2) if a!=b])
# Pre/postcomposition by isomorphisms in colors adds same label to each arrow.
assert all((a^s^t)!=(b^s^t) for a,b,s,t in product([0,1],repeat=4) if a!=b)
print('CONTROL constant labels have strict representatives')
print('PASS')
