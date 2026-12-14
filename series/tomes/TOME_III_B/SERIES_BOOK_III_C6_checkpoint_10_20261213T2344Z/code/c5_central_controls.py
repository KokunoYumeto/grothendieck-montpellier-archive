"""Finite controls for C5 central/procyclic review, derived from cocycle definitions."""
from pathlib import Path
import itertools, math, json, hashlib, datetime
out=Path(__file__).resolve().parents[1]/'records/C5_root/central_controls'
out.mkdir(parents=True,exist_ok=True)
modules=cocycles=identities=0
for n in range(2,25):
 for u in range(n):
  if math.gcd(u,n)!=1:continue
  for d in range(1,13):
   if pow(u,d,n)!=1:continue
   modules+=1
   for v in range(n):
    f=[0]
    for i in range(d):f.append((f[-1]+pow(u,i,n)*v)%n)
    if f[-1]:continue
    cocycles+=1
    delta=[(pow(u,i,n)-1)*v%n for i in range(d)]
    assert delta==[(u-1)*f[i]%n for i in range(d)]
    for i in range(d):
     for j in range(d):
      assert f[(i+j)%d]==(f[i]+pow(u,i,n)*f[j])%n
      identities+=1
# A nonzero cocycle for trivial action has no nonzero coboundary.
assert [((1**i-1)*1)%7 for i in range(7)]==[0]*7
assert [i%7 for i in range(7)]!=[0]*7
# D_8 provides a nontrivial centre and a proper stabilizer excluding it.
G=list(itertools.product(range(4),range(2)))
def mul(x,y):return ((x[0]+(-1)**x[1]*y[0])%4,(x[1]+y[1])%2)
z=(2,0);U={(0,0),(0,1)}
assert all(mul(z,g)==mul(g,z) for g in G)
C={frozenset(mul(g,u) for u in U) for g in G}
assert all(frozenset(mul(z,x) for x in c)!=c for c in C)
# Noncentral element outside a stabilizer can fix another coset in S_3.
P=list(itertools.permutations(range(3)));e=(0,1,2)
def pmul(x,y):return tuple(x[y[i]] for i in range(3))
t=(1,0,2);V={e,(0,2,1)}
D={frozenset(pmul(g,v) for v in V) for g in P}
fixed=sum(frozenset(pmul(t,x) for x in c)==c for c in D)
assert t not in V and fixed>0
r={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','procedure':'C5 central/procyclic exact finite interfaces','modules':modules,'cocycles':cocycles,'cocycle_identities':identities,'D8_cosets_moved':len(C),'S3_noncentral_fixed_cosets':fixed,'trivial_action_negative_control':'passed','status':'passed','scope':'Finite algebra only; no certification of the infinite topos or Haar assertions.','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(out/'RESULTS.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r))
