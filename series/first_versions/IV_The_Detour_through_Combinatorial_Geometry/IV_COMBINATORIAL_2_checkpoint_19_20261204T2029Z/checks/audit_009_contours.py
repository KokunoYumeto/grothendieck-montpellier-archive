"""Independent exact audit, written without importing the writer certificate."""
from collections import Counter
from fractions import Fraction
from itertools import permutations,product
from math import factorial,gcd
from pathlib import Path
import json

def compose(a,b):return tuple(a[b[i]] for i in range(len(a)))
def inverse(a):
    b=[0]*len(a)
    for i,j in enumerate(a):b[j]=i
    return tuple(b)
def cycles(p):
    todo=set(range(len(p)));out=[]
    while todo:
        a=min(todo);c=[]
        while a in todo:
            todo.remove(a);c.append(a);a=p[a]
        out.append(c)
    return out
def ctype(p):return tuple(sorted(map(len,cycles(p)),reverse=True))
def sign(p):return (-1)**(len(p)-len(cycles(p)))
def cycleperm(c,n):
    p=list(range(n))
    for i,j in zip(c,c[1:]+c[:1]):p[i]=j
    return tuple(p)
def build_even(p):
    """Reconstruct the actual Bertram fragment/gluing/lengthening argument."""
    n=len(p);cs=[c for c in cycles(p) if len(c)>1]
    if not cs:
        a=list(range(n));return cycleperm(a,n),inverse(cycleperm(a,n))
    odd=[c for c in cs if len(c)%2];even=[c for c in cs if not len(c)%2]
    assert len(even)%2==0
    aa=[];bb=[]
    for c in odd:
        k=len(c)//2
        aa.append(c[k+1:]+[c[0]]);bb.append(c[:k+1])
    for x,y in zip(even[::2],even[1::2]):
        r=len(x)//2;s=len(y)//2
        aa.append(y[s:]+[y[0]]+x[1:r+1])
        bb.append(x[r:]+[x[0]]+y[:s])
    a=sum([aa[0]]+aa[:0:-1],[]);b=sum(bb,[])
    assert compose(cycleperm(a,n),cycleperm(b,n))==p
    while len(a)<n:
        only_a=set(a)-set(b);only_b=set(b)-set(a)
        if only_a:
            x=min(only_a);y=min(only_b)
            a.insert(a.index(x)+1,y);b.insert(b.index(y),x)
        else:
            c=min(set(range(n))-set(a)-set(b));x=min(set(a)&set(b))
            a.insert(a.index(x)+1,c);b.insert(b.index(x),c)
        assert compose(cycleperm(a,n),cycleperm(b,n))==p
    return cycleperm(a,n),cycleperm(b,n)

out={'contours':{},'class_tables':{},'factorizations':{},'identities':[]}
for n in range(2,9):
    ends=[frozenset((i,(i+1)%n)) for i in range(n)]
    orientations=[]
    for bits in product((0,1),repeat=n):
        origins=[(i+bits[i])%n for i in range(n)]
        if len(set(origins))==n:orientations.append(origins)
    assert len(orientations)==2
    autos=[]
    for vp in permutations(range(n)):
        dest=[frozenset(vp[i] for i in edge) for edge in ends]
        if n==2:
            eps=list(permutations(range(2)))
        elif all(e in ends for e in dest):
            eps=[tuple(ends.index(e) for e in dest)]
        else:continue
        for ep in eps:
            if all(dest[i]==ends[ep[i]] for i in range(n)):autos.append((vp,ep))
    assert len(autos)==2*n
    data=[]
    for vp,ep in autos:
        vtest=all(vp[i]!=i and frozenset((i,vp[i])) in ends for i in range(n))
        etest=all(ep[i]!=i and bool(ends[i]&ends[ep[i]]) for i in range(n))
        ori=orientations[0]
        preserve=all(vp[ori[i]]==ori[ep[i]] for i in range(n))
        data.append({'vertices':vp,'edges':ep,'vertex_test':vtest,
                     'edge_test':etest,'orientation_preserved':preserve})
    assert sum(d['orientation_preserved'] for d in data)==n
    assert sum(d['vertex_test'] and d['edge_test'] for d in data)==(1 if n==2 else 2)
    out['contours'][str(n)]={'automorphisms':len(autos),'orientations':2,
                            'both_tests':sum(d['vertex_test'] and d['edge_test'] for d in data)}
    if n in (2,4):out['contours'][str(n)]['full_table']=data

# Reconstruct the doublet quotient for every generator, retaining named edges.
quotients=0
for n in range(2,21):
    for k in range(1,n):
        if gcd(k,n)!=1:continue
        pairs={(t,o) for t in range(n) for o in (1,-1)};edgeclasses=[]
        while pairs:
            t,o=min(pairs);mate=((t+o*k)%n,-o)
            cl={(t,o),mate};assert len(cl)==2
            pairs-=cl;edgeclasses.append(cl)
        assert len(edgeclasses)==n
        endpoints=[]
        for cl in edgeclasses:
            vals={frozenset((t,(t+o*k)%n)) for t,o in cl}
            assert len(vals)==1
            endpoints.append(vals.pop())
        assert all(sum(t in e for e in endpoints)==2 for t in range(n))
        assert len(set(endpoints))==(1 if n==2 else n)
        quotients+=1
out['doublet_quotients']=quotients

constructed=0
for n in range(2,8):
    ps=list(permutations(range(n)));tab=Counter(ctype(p) for p in ps)
    for typ,size in tab.items():
        den=1
        for l,m in Counter(typ).items():den*=l**m*factorial(m)
        assert size==factorial(n)//den
    out['class_tables'][str(n)]={str(k):v for k,v in sorted(tab.items())}
    for p in ps:
        if sign(p)==1:
            a,b=build_even(p)
            assert ctype(a)==ctype(b)==(n,) and compose(a,b)==p
            constructed+=1
    if n<4:continue
    full=[p for p in ps if ctype(p)==(n,)]
    invfull=[inverse(p) for p in full]
    typ=tuple(sorted((n-2,2),reverse=True))
    double={p for p in ps if ctype(p)==typ}
    prefactor=Fraction(len(full)*len(double),factorial(n))
    tested=Counter()
    for p in ps:
        if sign(p)==1:continue
        count=sum(compose(a,p) in double for a in invfull)
        fixed=sum(i==p[i] for i in range(n))
        expected=prefactor*(2+Fraction(2*(fixed-1),n-1))
        assert count==expected and count>0,(n,p,count,expected)
        tested[(ctype(p),count)]+=1
    out['factorizations'][str(n)]={'odd_permutations_checked':factorial(n)//2,
                                   'C_n_size':len(full),'C_n_minus_2_2_size':len(double),
                                   'counts_by_type':{str(k):v for k,v in tested.items()}}
out['bertram_constructed_even_permutations']=constructed

# Explicit products printed in the exposition, rightmost factor first.
samples=[(5,[3,4,0],[0,1,2],[[0,1,2,3,4]]),
         (4,[3,2,1],[1,0,2],[[0,1],[2,3]]),
         (4,[0,1,2,3],[0,1,2,3],[[0,2],[1,3]]),
         (4,[0,2,1,3],[0,2,3,1],[[0,1,2]]),
         (4,[0,1,2,3],None,[[0,2]])]
for n,a,b,targetcycles in samples:
    bp=cycleperm(b,n) if b else compose(cycleperm([0,1],n),cycleperm([2,3],n))
    target=tuple(range(n))
    for c in targetcycles:target=compose(target,cycleperm(c,n))
    assert compose(cycleperm(a,n),bp)==target
    out['identities'].append(True)

# The hook characters at (n-2,2) can be cross-checked from exterior powers
# of the standard representation: det(1+t P)/(1+t).
for n in range(4,101):
    raw=[0]*(n+1)
    raw[0]=1;raw[2]-=1;raw[n-2]-=(-1)**(n-2);raw[n]+=(-1)**(n-2)
    quotient=[]
    for i in range(n):quotient.append(raw[i]-(quotient[-1] if quotient else 0))
    assert raw[n]==quotient[-1]
    assert {i for i,v in enumerate(quotient) if v}=={0,1,n-2,n-1}
    assert quotient[0]==1 and quotient[1]==-1
out['four_hook_support_degrees_checked']=[4,100]
out['status']='PASS'
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','contours':7,'doublet_quotients':quotients,
                  'bertram_constructions':constructed,'odd_degrees':[4,5,6,7],
                  'explicit_identities':len(samples),'hook_degrees':97}))
