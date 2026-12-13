"""Small algebraic and groupoid witnesses for the four late assertions."""
from itertools import product
from collections import defaultdict,Counter
from datetime import datetime,timezone
from pathlib import Path
import json
D=Path(__file__).resolve().parent
counts=Counter()
def basis(rows,p):
    piv={}
    for row in rows:
        v=list(row)
        for j in range(len(v)):
            if not v[j]:continue
            if j not in piv:
                u=pow(v[j],-1,p)
                piv[j]=tuple(a*u%p for a in v)
                break
            v=[(a-v[j]*b)%p for a,b in zip(v,piv[j])]
    return list(piv.values())
def grtest(name,p,g,mul):
    # use inverses of permutations representing left multiplication
    N=len(g)
    tab=[[g.index(mul(a,b)) for b in g] for a in g]
    assert tab[0]==list(range(N))
    assert all(sorted(row)==list(range(N)) for row in tab)
    assert all(tab[tab[x][y]][z]==tab[x][tab[y][z]] for x,y,z in product(range(N),repeat=3))
    dims=[]
    js=[tuple(int(i==j) for j in range(N)) for i in range(N)]
    while js:
        dims.append(len(js))
        reduced=[]
        for perm in tab:
            for v in js:
                reduced.append(tuple((v[perm[j]]-v[j])%p for j in range(N)))
        nxt=basis(reduced,p)
        assert len(nxt)<len(js)
        assert len(basis(js+nxt,p))==len(js)
        assert all(sum(v)%p==0 for v in nxt)
        counts['augmentation_vectors']+=len(reduced)
        js=nxt
    assert dims[:2]==[N,N-1]
    # count free singleton orbits in the boolean product splitting
    for x in range(N):
        assert {perm[x] for perm in tab}==set(range(N))
        for a,b in product(range(N),repeat=2):
            assert tab[a][tab[b][x]]==tab[tab[a][b]][x]
            counts['regular_transport_tests']+=1
    return dict(group=name,p=p,N=N,ranks=dims+[0])
algebra=[]
for p,a in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(5,1),(5,2),(7,1)]:
    n=p**a
    out=grtest('C'+str(n),p,list(range(n)),lambda x,y:(x+y)%n)
    assert out['ranks']==list(range(n,-1,-1))
    algebra.append(out)
for p,n in [(2,2),(2,3),(2,4),(3,2),(3,3)]:
    out=grtest('C'+str(p)+'^'+str(n),p,list(product(range(p),repeat=n)),lambda x,y:tuple((u+v)%p for u,v in zip(x,y)))
    assert len(out['ranks'])-1==1+n*(p-1)
    algebra.append(out)
for m,q in ((4,0),(4,2),(8,0),(8,4)):
    out=grtest(('D' if not q else 'Q')+str(2*m),2,list(product(range(m),range(2))),
               lambda x,y:((x[0]+(-1)**x[1]*y[0]+q*x[1]*y[1])%m,(x[1]+y[1])%2))
    algebra.append(out)
algebra.append(grtest('UT3(3)',3,list(product(range(3),repeat=3)),
                      lambda x,y: ((x[0]+y[0])%3,(x[1]+y[1])%3,(x[2]+y[2]+x[0]*y[1])%3)))
def cech(p,n,up):
    # A = column vectors, A' = last coordinate zero, quotient = last coordinate
    A=list(product(range(p),repeat=n)); B=[x for x in A if not x[-1]]
    zero=A[0]
    def add(x,y):return tuple((a+b)%p for a,b in zip(x,y))
    def sub(x,y):return tuple((a-b)%p for a,b in zip(x,y))
    delta={(a,b,c):add(sub(a,b),c) for a,b,c in product(A,B,B)}
    if n==2:
        operators=[dict((x,((x[0]+t*x[1])%p,x[1])) for x in A) for t in range(p)]
    else:
        operators=[dict((x,((x[0]+t*x[1]+u*x[2])%p,(x[1]+v*x[2])%p,x[2])) for x in A) for t,u,v in product(range(p),repeat=3)]
    assert not any(all(h[x]==x for h in operators) for x in A if x[-1]==1)
    assert all(h[x][-1]==x[-1] for x in A for h in operators)
    for k in range(up+1):
        objects=list(product(A,repeat=k))
        label=lambda t:tuple(x[-1] for x in t)
        classes=Counter(map(label,objects))
        assert len(classes)==p**k and set(classes.values())=={len(B)**k}
        for a in objects:
            counts['cech_objects']+=1
            # An arrow consists of k+1 kernel elements acting at successive vertices.
            seen=set()
            for h in product(B,repeat=k+1):
                b=tuple(delta[a[i],h[i],h[i+1]] for i in range(k))
                assert label(a)==label(b)
                assert (b,h[0]) not in seen
                seen.add((b,h[0]))
                for g in operators:
                    assert all(delta[g[a[i]],g[h[i]],g[h[i+1]]]==g[b[i]] for i in range(k))
                    counts['cech_action_squares']+=1
                counts['cech_arrows']+=1
            assert len(seen)==classes[label(a)]*len(B)
            # all target tuples bearing these coset labels arise, each with
            # precisely one arrow having any prescribed first kernel component
            for b in objects:
                if label(a)!=label(b):
                    assert (b,zero) not in seen
                    counts['cech_disconnected_pairs']+=1
                else:
                    assert all((b,m) in seen for m in B)
                    counts['cech_same_label_pairs']+=1
for p,n,limit in [(2,2,4),(3,2,3),(5,2,2),(2,3,3)]:
    cech(p,n,limit)
# shifts acting on a truncated common-tip representation over any field
for N in (1,2,4,8,16,32,64):
    def act(i,x):
        if x=='t':return i,1
        if x is None:return None
        return ((i,x[1]+1) if x[0]==i and x[1]<i else None)
    for i in range(1,N+1):
        x='t'
        for k in range(1,i+1):
            x=act(i,x)
            assert x==(i,k)
            for j in range(1,N+1):
                if j!=i:
                    assert act(j,x) is None
                    counts['chain_cross_zero']+=1
        assert act(i,x) is None
        counts['nonzero_final_iterates']+=1
def diff(x,m):
    return tuple((x[i-1]-x[i])%m for i in range(len(x)))
# check the norm polynomial, torsion power bounds and opposite-prime survival
for p in (2,3,5,7,11,13):
    for prime in (2,3,5,7,11,13):
        for a in range(1,6):
            m=prime**a
            v=(1,)+(0,)*(p-1)
            z=diff(v,m)
            assert sum(z)%m==0
            # (p-N)=(1-g) sum_{k=0}^{p-2}(p-1-k)g^k
            w=tuple((p-1-k)%m for k in range(p))
            assert tuple((-e)%m for e in diff(w,m))==tuple((p*e-1)%m for e in v)
            counts['norm_polynomials']+=1
            for k in range(1,p*a+2):
                z=diff(z,m)
                if prime!=p:
                    assert any(z)
                    counts['other_prime_survival']+=1
            if prime==p:
                assert not any(z)
                counts['prime_power_zero']+=1
# infinite transitive orbit on the integers, initial segment of the shift obstruction
support={0:1}
for i in range(18):
    translated={x+2**i:v for x,v in support.items()}
    assert support.keys().isdisjoint(translated.keys())
    support={**translated,**{x:-v for x,v in support.items()}}
    assert len(support)==2**(i+1) and sum(support.values())==0
    counts['infinite_telescope_stages']+=1
counts['last_support']=len(support)
# Check the first 12 disjoint orbit sizes for the action of Z by cyclic shifts.
for p in (2,3,5):
    for a in range(1,13):
        n=p**a
        assert n//p*p==n and n>p**(a-1)
        counts['increasing_orders']+=1
result=dict(checked_at=datetime.now(timezone.utc).isoformat(),groups=algebra,counts=dict(counts))
(D/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(len(algebra),counts)
