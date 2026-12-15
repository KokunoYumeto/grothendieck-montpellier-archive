"""Independent enumerations and pinned reruns for D and E."""
from pathlib import Path
from itertools import product, combinations
from collections import Counter
from hashlib import sha256
from subprocess import check_output
import csv, os, sys
Z=Path(os.environ.get("STRATA_DL","/home/agent/bookVI/strata32"))
R=Path(__file__).resolve().parents[1]/'records/strataDE32'
for name in ['CD_checks','E_finite_checks']:
    log={a['filename']:a['sha256'] for a in csv.DictReader((R/'additional.tsv').open(),delimiter='\t')}
    for f in [name+'.py',name+'_output.txt']:
        assert log[f]==sha256((Z/f).read_bytes()).hexdigest()
    raw=check_output([sys.executable,str(Z/(name+'.py'))],cwd=Z)
    assert raw==(Z/(name+'_output.txt')).read_bytes()
    print(name,len(raw),sha256(raw).hexdigest(),'exact match')
def orders(n):
    V=range(n)
    for bits in product(range(3),repeat=n*(n-1)//2):
        L={(i,i) for i in V}
        for (i,j),b in zip(combinations(V,2),bits):
            if b:L.add((i,j) if b==1 else (j,i))
        if all((i,l) in L for i,j in L for k,l in L if j==k):yield L
def connected(T,L):
    if not T:return False
    U={min(T)}
    for _ in T:U.update({i for i in T for j in U if (i,j) in L or (j,i) in L})
    return U==T
def lifts(L,f):
    # Classify over [1] by universal triangles, without guessing the witness.
    V=range(len(f))
    answers=[]
    for rev in [False,True]:
        D={(j,i) for i,j in L} if rev else L
        a=b=True
        for x in V:
            if f[x]!=int(rev):continue
            U={i for i in V if f[i]!=f[x] and (x,i) in D}
            # Every nonidentity lifting category here has at most three objects.
            # Its order complex is a point, a tree, a filled triangle, disconnected or empty.
            if len(f)<=4: assert len(U)<=3
            a &= connected(U,D)
            tests={z for z in V if (x,z) in D and f[z]!=f[x]}
            b &= any(all((y,z) in D for z in tests) for y in U)
        answers.append((a,b))
    (p,o),(s,c)=answers
    return p,s,c,o
for n in range(5):
    count=Counter()
    lists=list(orders(n));assert len(lists)==[1,1,3,19,219][n]
    for L in lists:
        for f in product(range(2),repeat=n):
            if any(f[x]>f[y] for x,y in L):continue
            z=lifts(L,f);count[''.join(str(int(x)) for x in z)]+=1
            p,s,c,o=z
            assert (not o or p) and (not c or s)
            assert not (s and p and f) or len(set(f))==2
            if n<4:assert c==s and o==p
    print(n,'labelled orders',len(lists),'maps',sum(count.values()),dict(sorted(count.items())))
assert lifts({(0,0)},[0])==(0,1,1,0)
assert lifts({(0,0)},[1])==(1,0,0,1)
# Cones over the discrete two-point set fail although lifts exist.
D={(x,y) for x in range(4) for y in range(4) if x==0 or y==3 or x==y}
assert lifts(D,(0,1,1,1))==(1,1,1,0)
assert lifts({(x,y) for x,y in D if max(x,y)<3},(0,1,1))==(0,1,1,0)
counts=[sum(all((i,j) in D and i!=j for i,j in zip(q,q[1:])) for q in product(range(4),repeat=d)) for d in range(1,5)]
assert counts==[4,5,2,0]
assert [len([1 for (x,y) in D for (w,z) in D if y==w]),sum(1 for x,y in D for z,w in D if y==z for t,v in D if t==w)]==[16,25]
print('diamond',counts, 'contractible by cone, crossed triangle test passes, deleted tip fails')
# Limit of sets for a discrete index of size r.
assert [len(list(product([0,1],repeat=r))) for r in (1,0)]==[2,1]
opens=[set(),{0},{0,1}]
assert [{y for y in (0,1) if all(y not in U or x in U for U in opens)} for x in (0,1)]==[{0,1},{1}]
for n in range(16):
    L={(i,j) for i in range(n+2) for j in range(i,n+2)}
    assert all(lifts(L,f)==(1,1,1,1) for f in [[0]*(n+1)+[1],[0]+[1]*(n+1)])
    for dual in (False,True):
        # Index t by infinity. In the dual t is now least.
        V=list(range(n+2))+[float('inf')]
        rel=lambda a,b:a>=b if dual else a<=b
        old,new,t=n,n+1,V[-1]
        assert (rel(t,new) and not rel(old,new)) if dual else (rel(new,t) and not rel(new,old))
        assert all(rel(old,i) if dual else rel(i,old) for i in V[:-2])
    print('stage',n,'objects',n+2,'arrows',len(L),'old lift lost both orientations at',n+1)
# Common refinement realizes the product, including all zero coordinates.
def partitions(d,r):
    for a in product(range(r+1),repeat=d):
        if sum(a)==r:yield [i for i,k in enumerate(a) for _ in range(k)]
total=0
for n in range(1,8):
    for A,B in product(partitions(3,n),partitions(3,n)):
        support=list(zip(A,B))
        assert (min(A),min(B))==support[0]
        assert sorted(support)==support and [x for x,y in support]==A and [y for x,y in support]==B
        total+=1
print('weighted product tests',total)

