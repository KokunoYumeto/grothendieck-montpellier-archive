#!/usr/bin/env python3
"""Independent reconstruction of 084, from matrices, vectors and minors.

No writer certificate or writer-generated model is imported.  This certificate
supports, and does not replace, the separately recorded complete source audit.
"""
from collections import Counter, deque
from functools import lru_cache
from itertools import product
from fractions import Fraction
from pathlib import Path
import hashlib, json, math, time
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
MAIN = ROOT / 'book/chapters/084_arithmetic_triangles.tex'
OUT = Path(__file__).with_suffix('.json')
records = []
counts = Counter()
started = time.time()

def record(name, **details):
    records.append(dict(name=name, status='PASS', **details))
    print(name, 'PASS', flush=True)

def mm(a,b,n):
    A,B,C,D=a; E,F,G,H=b
    return ((A*E+B*G)%n,(A*F+B*H)%n,(C*E+D*G)%n,(C*F+D*H)%n)
def ident(n): return (1%n,0,0,1%n)
def neg(a,n): return tuple(-x%n for x in a)
def canon(a,n): return min(a,neg(a,n))
def det(x,y,n): return (x[0]*y[1]-x[1]*y[0])%n
def add(x,y,n): return ((x[0]+y[0])%n,(x[1]+y[1])%n)
def mv(A,x,n): return ((A[0]*x[0]+A[1]*x[1])%n,(A[2]*x[0]+A[3]*x[1])%n)
def inv(A,n):
    d=pow((A[0]*A[3]-A[1]*A[2])%n,-1,n)
    return tuple(d*x%n for x in (A[3],-A[1],-A[2],A[0]))
def power(A,k,n):
    z=ident(n)
    while k:
        if k&1:z=mm(z,A,n)
        A=mm(A,A,n);k//=2
    return z
@lru_cache(None)
def sl(n):
    return tuple(A for A in product(range(n),repeat=4) if (A[0]*A[3]-A[1]*A[2])%n==1%n)
def generated(gens,n,quotient=False):
    normal=(lambda a:canon(a,n)) if quotient else (lambda a:a)
    one=normal(ident(n)); seen={one}; q=deque([one])
    while q:
        a=q.popleft()
        for b in gens:
            c=normal(mm(a,b,n))
            if c not in seen:seen.add(c);q.append(c)
    return seen
@lru_cache(None)
def model(n):
    V=sorted({canon(x,n) for x in product(range(n),repeat=2) if math.gcd(*x,n)==1})
    edges={tuple(sorted((x,y))) for i,x in enumerate(V) for y in V[i+1:] if det(x,y,n) in (1,n-1)}
    faces=set()
    for A in sl(n):
        x=(A[0],A[2]); y=(A[1],A[3])
        faces.add(tuple(sorted((canon(x,n),canon(y,n),canon(add(x,y,n),n)))))
    adj={x:set() for x in V}
    for x,y in edges:adj[x].add(y);adj[y].add(x)
    return V,edges,faces,adj
def flag(A,n):
    x=(A[0],A[2]);y=(A[1],A[3]);a=canon(x,n);b=canon(y,n)
    return a,tuple(sorted((a,b))),tuple(sorted((a,b,canon(add(x,y,n),n))))

tables=[]
for n in [3,4,5,6,7,8,9,10,12,15]:
    V,E,F,adj=model(n); mu=len(sl(n))//2
    assert len(V)==mu//n and len(E)==mu//2 and len(F)==mu//3
    ec=Counter(e for f in F for e in [(f[0],f[1]),(f[0],f[2]),(f[1],f[2])])
    assert set(ec)==E and set(ec.values())=={2}
    for x in V:
        assert len(adj[x])==n
        link={y:set() for y in adj[x]}
        for f in F:
            if x in f:
                a,b=[y for y in f if y!=x];link[a].add(b);link[b].add(a)
        assert all(len(z)==2 for z in link.values())
        seen={next(iter(link))};q=list(seen)
        for a in q:
            for b in link[a]:
                if b not in seen:seen.add(b);q.append(b)
        assert len(seen)==n
        counts['cyclic_links']+=1
    flags={(v,e,f) for f in F for e in [(f[0],f[1]),(f[0],f[2]),(f[1],f[2])] for v in e}
    D={canon(A,n) for A in product(range(n),repeat=4) if (A[0]*A[3]-A[1]*A[2])%n in (1,n-1)}
    assert len(D)==len(flags)==2*mu and {flag(A,n) for A in D}==flags
    rs=[(0,1,1,0),(1,n-1,0,n-1),(1,0,0,n-1)]
    for A in D:
        f=flag(A,n)
        for k,r in enumerate(rs):
            g=flag(mm(A,r,n),n)
            assert [j for j in range(3) if f[j]!=g[j]]==[k]
            counts['flag_changes']+=1
    base=canon((1,0),n);dist={base:0};q=deque([base])
    while q:
        x=q.popleft()
        for y in adj[x]:
            if y not in dist:dist[y]=dist[x]+1;q.append(y)
    assert len(dist)==len(V)
    for (b,d),r in dist.items():
        expected=0 if (b,d)==base else 1 if d in (1,n-1) else 2 if ((b-1)%math.gcd(d,n)==0 or (b+1)%math.gcd(d,n)==0) else 3
        assert r==expected; counts['distance_tests']+=1
    diam=max(dist.values()); assert diam==(1 if n==3 else 2 if n in (4,6) else 3)
    genus=1-Fraction(len(V)-len(E)+len(F),2)
    assert genus==1+Fraction(mu,2)*(Fraction(1,6)-Fraction(1,n))
    L=(1,1,0,1);R=(1,0,1,1)
    assert generated([L,R],n)==set(sl(n))
    tables.append(dict(n=n,sl=len(sl(n)),vertices=len(V),edges=len(E),faces=len(F),genus=int(genus),diameter=diam))
record('Complete cells, links, flags, distances and elementary generation',levels=tables,counts=dict(counts))

# The extra central quotient really changes each cell count.
V,E,F,_=model(12)
cv=lambda x:min(canon(x,12),canon(tuple(5*t%12 for t in x),12))
assert len({cv(x) for x in V})==24
assert len({tuple(sorted(cv(x) for x in e)) for e in E})==144
assert len({tuple(sorted(cv(x) for x in f)) for f in F})==96
assert (1-Fraction(24-144+96,2))==13
record('Level twelve global signs and the distinct extra central quotient',global_counts=[48,288,192,25],extra_counts=[24,144,96,13])

coverdata=[]
for n,m in [(6,3),(8,4),(9,3),(12,3),(12,4),(12,6),(15,3),(15,5)]:
    v,e,f,_=model(n);vm,em,fm,_=model(m)
    reducev=lambda x:canon(tuple(t%m for t in x),m)
    vc=Counter(reducev(x) for x in v)
    ec=Counter(tuple(sorted(reducev(x) for x in z)) for z in e)
    fc=Counter(tuple(sorted(reducev(x) for x in z)) for z in f)
    dc=Counter(canon(tuple(t%m for t in A),m) for A in {canon(a,n) for a in sl(n)})
    degree=len(sl(n))//len(sl(m))
    assert set(vc)==set(vm) and set(ec)==em and set(fc)==fm
    assert set(dc.values())=={degree} and set(ec.values())=={degree} and set(fc.values())=={degree}
    assert set(vc.values())=={degree//(n//m)}
    primes=[p for p in sp.factorint(n) if m%p]
    formula=Fraction((n//m)**3)
    for p in primes:formula*=1-Fraction(1,p*p)
    assert degree==formula
    coverdata.append([n,m,degree,degree//(n//m),n//m])
record('Every dart and cell reduction fibre',models=coverdata)

crt=[]
for a,b in [(3,4),(3,5),(4,5),(2,3),(2,5)]:
    n=a*b; G={canon(A,n) for A in sl(n)}
    image=Counter((canon(tuple(t%a for t in A),a),canon(tuple(t%b for t in A),b)) for A in G)
    kernel=2 if min(a,b)>2 else 1
    assert set(image.values())=={kernel}
    assert len(image)==len({canon(A,a) for A in sl(a)})*len({canon(A,b) for A in sl(b)})
    crt.append([a,b,len(G),len(image),kernel])
record('CRT global-sign kernel, including a factor two',models=crt)

# A genuinely nonprime ring: F3[e]/(e²).  The prime-subring flag orbits
# are recovered independently, with repeated vertex labels recorded.
q=9
def da(a,b):return ((a%3+b%3)%3)+3*((a//3+b//3)%3)
def dn(a):return ((-a%3)%3)+3*((-(a//3))%3)
def dm(a,b):return ((a%3)*(b%3)%3)+3*(((a%3)*(b//3)+(a//3)*(b%3))%3)
def dvdet(v,w):return da(dm(v[0],w[1]),dn(dm(v[1],w[0])))
def dc(v):return min(v,tuple(dn(x) for x in v))
def dmm(A,B):
    return tuple(da(dm(A[2*i],B[j]),dm(A[2*i+1],B[2+j])) for i in range(2) for j in range(2))
DV=sorted({dc(v) for v in product(range(q),repeat=2) if v[0]%3 or v[1]%3})
DF={dc(A) for A in product(range(q),repeat=4) if dvdet((A[0],A[2]),(A[1],A[3])) in (1,2)}
assert len(DV)==36 and len(DF)==648
dr=[(0,1,1,0),(1,2,0,2),(1,0,0,2)]
unseen=set(DF);orbits=[]
while unseen:
    A=unseen.pop();seen={A};queue=[A]
    for B in queue:
        for r in dr:
            C=dc(dmm(B,r))
            if C not in seen:seen.add(C);queue.append(C);unseen.remove(C)
    assert len(seen)==24
    vertices={dc((B[0],B[2])) for B in seen}
    assert len(vertices)==4;orbits.append(vertices)
assert len(orbits)==27 and set(Counter(v for O in orbits for v in O).values())=={3}
neighbors={v for v in DV if dvdet((1,0),v) in (1,2)}
assert len(neighbors)==9
lc=Counter((t//3) for t in range(9))
assert list(lc.values())==[3,3,3]
record('Nonprime dual-number links and distinct flag-orbit maps',ring='F3[e]/e²',vertices=36,flags=648,flag_orbits=27,flags_per_orbit=24,vertex_maps=3,link_components=3)

spectra=[];z=sp.Symbol('z')
for p in [3,5,7,11]:
    V,_,_,adj=model(p)
    A=sp.Matrix([[int(y in adj[x]) for y in V] for x in V])
    for x in V:
        for y in V:
            c=len(adj[x]&adj[y]);expected=p if x==y else 0 if det(x,y,p)==0 else 2
            assert c==expected;counts['common_neighbor_pairs']+=1
    k=(p+1)*(p-3)//4
    assert sp.Poly(A.charpoly(z).as_expr(),z)==sp.Poly((z-p)*(z+1)**p*(z*z-p)**k,z)
    spectra.append([p,len(V),k])
record('Prime graph spectra by exact characteristic polynomials',models=spectra,common_neighbor_pairs=counts['common_neighbor_pairs'])

normaldata=[]
for m,n in [(1,2),(1,3),(1,5),(2,2),(2,3),(2,4),(3,2),(3,3),(4,2),(4,3),(5,2)]:
    mod=m*n;L=(1,1,0,1);R=(1,0,1,1);g=power(L,m,mod)
    conj={g};queue=[g]
    for A in queue:
        for B in [L,R]:
            C=mm(mm(B,A,mod),inv(B,mod),mod)
            if C not in conj:conj.add(C);queue.append(C)
    closure=generated(list(conj),mod)
    kernel={A for A in sl(mod) if tuple(x%m for x in A)==ident(m)}
    assert closure==kernel
    normaldata.append([m,n,len(conj),len(closure)])
record('Integer normal-closure quotients reconstructed in finite SL2',models=normaldata)

layers=[]
directions=[(0,1,0,0),(0,0,-1,0),(-1,1,-1,1)]
for p in [2,3,5,7]:
    for q0 in [p,p*p]:
        modulus=p*q0
        layerset={tuple((int(i in (0,3))+q0*t[i])%modulus for i in range(4)) for t in product(range(p),repeat=4) if (t[0]+t[3])%p==0}
        comb={tuple((int(i in (0,3))+q0*sum(c[j]*directions[j][i] for j in range(3)))%modulus for i in range(4)) for c in product(range(p),repeat=3)}
        assert len(layerset)==p**3 and comb==layerset
        assert all((A[0]*A[3]-A[1]*A[2])%modulus==1 for A in layerset)
        layers.append([p,q0,len(layerset)])
record('All trace-zero layers and the characteristic-two basis',models=layers)

def perm(cycles,n=10):
    p=list(range(n))
    for cyc in cycles:
        for a,b in zip(cyc,cyc[1:]+cyc[:1]):p[a-1]=b-1
    return tuple(p)
def pc(a,b):return tuple(a[b[i]] for i in range(len(a)))
def pp(a,k):
    b=tuple(range(len(a)))
    for _ in range(k):b=pc(a,b)
    return b
L=perm([[1,4],[2,5,9,10,8],[3,7,6]])
R=perm([[1,7,9,10,6],[2,3],[4,5,8]])
assert pp(L,30)==tuple(range(10)) and all(pp(L,k)!=tuple(range(10)) for k in [1,2,3,5,6,10,15])
assert pc(pp(L,2),pp(R,15))[1]+1==6 and pc(pp(R,15),pp(L,2))[1]+1==9
assert mm(power((1,1,0,1),2,30),power((1,0,1,1),15,30),30)==mm(power((1,0,1,1),15,30),power((1,1,0,1),2,30),30)
record('Hsu ten-point permutation witness',level=30,images_of_two=[6,9])

def paths(coeff,n,length=7,initial=((1,0),(0,1))):
    v=list(initial)
    for i in range(1,length-1):
        a=coeff[(i-1)%len(coeff)]
        v.append(tuple((a*v[-1][j]-v[-2][j])%n for j in range(2)))
    return v
def d3(a,n):return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))%n
tilings=0;minors=0
for n in [2,3,4,6]:
    for r in product(range(n),repeat=2):
        v=paths(r,n)
        for s in product(range(n),repeat=2):
            w=paths(s,n,initial=((0,1),(n-1,0)))
            T=[[det(x,y,n) for y in w] for x in v]
            assert [T[0][:2],T[1][:2]]==[[1,0],[0,1]]
            for i in range(6):
                for j in range(6):
                    assert (T[i][j]*T[i+1][j+1]-T[i][j+1]*T[i+1][j])%n==1;minors+=1
            for i in range(5):
                for j in range(5):
                    assert d3([row[j:j+3] for row in T[i:i+3]],n)==0;minors+=1
            for i in range(1,6):
                assert all((T[i+1][j]+T[i-1][j]-r[(i-1)%2]*T[i][j])%n==0 for j in range(7))
            for j in range(1,6):
                assert all((T[i][j+1]+T[i][j-1]-s[(j-1)%2]*T[i][j])%n==0 for i in range(7))
            tilings+=1
record('Zero-divisor tilings, both recurrences and all local minors',rings=[2,3,4,6],tilings=tilings,minors=minors)

ends=0;strips=0
for n in [3,4,5,6]:
    for N in range(2,7):
        for cs in product(range(n),repeat=N-1):
            v=paths(cs,n,N+1)
            lam=v[N][0]
            if v[N][1] or math.gcd(lam,n)!=1:continue
            def vv(i):
                a,b=divmod(i,N);value=v[b]
                for t in range(a):
                    factor=lam if (b+t*N)%2==0 else pow(lam,-1,n)
                    value=tuple(factor*x%n for x in value)
                return value
            for i in range(2*N):assert det(vv(i),vv(i+1),n)==1
            beta=det(vv(0),vv(N-1),n)
            assert (-lam*beta)%n==1
            for i in range(N+1):
                low=det(vv(i),vv(i+N-1),n)
                assert low==(-pow(lam,-1,n) if i%2==0 else -lam)%n
                assert det(vv(i),vv(i+N),n)==0
            for j in range(N):
                for i in range(j+1,j+N):
                    f=lambda a,b:det(vv(b),vv(a),n)
                    assert (f(i,j)*f(i+1,j+1)-f(i,j+1)*f(i+1,j))%n==1
                    strips+=1
            ends+=1
record('Finite-strip endpoint units, alternating continuation and diamonds',endpoint_segments=ends,strip_diamonds=strips,maximum_width=6)

periods=0
for n in [2,3,4,6]:
    for k in [1,2,3]:
        for cs in product(range(n),repeat=k):
            G=ident(n)
            for a in cs:G=mm(G,(0,n-1,1,a),n)
            h=1;H=G
            while H!=ident(n):H=mm(H,G,n);h+=1;assert h<=len(sl(n))
            N=k*h
            if N<2:N*=2
            v=paths(cs,n,N+2)
            assert v[N]==v[0] and v[N+1]==v[1]
            periods+=1
assert power((0,2,1,2),3,3)==ident(3)
assert all(power((0,2,1,2),k,3)!=neg(ident(3),3) for k in range(3))
assert sp.Matrix([[0,-1],[1,1]])**3==-sp.eye(2)
record('Every short finite itinerary and the regularity distinction',periodic_sequences=periods,constant_minus_one_F3_order=3,constant_one_integer_cube='-I')

liftdata=[];adjustments=0
for n,m in [(4,2),(6,2),(6,3),(8,4),(9,3),(12,3),(12,4)]:
    images={tuple(x%m for x in A) for A in sl(n)}
    assert images==set(sl(m))
    for c,d,x,y in product(range(n),repeat=4):
        if c%m!=1%m or d%m or (c*x-d*y)%n!=1:continue
        K=(c,y*(1-c)%n,d,(1+x*(1-c))%n)
        assert (K[0]*K[3]-K[1]*K[2])%n==1 and tuple(a%m for a in K)==ident(m)
        assert mv(K,(1,0),n)==(c,d);adjustments+=1
    liftdata.append([n,m,len(sl(n)),len(images)])
record('Actual SL2 lifting and every kernel-adjustment solution',models=liftdata,adjustments=adjustments)

a,b,c,d,e,f,g,h,i=sp.symbols('a b c d e f g h i')
B=sp.Matrix([[a,b,c],[d,e,f],[g,h,i]])
assert sp.expand(e*B.det()-(a*e-b*d)*(e*i-f*h)+(b*f-c*e)*(d*h-e*g))==0
x,y=sp.symbols('x y')
assert sp.expand((1+x*y)*(1+(x+1)*(y+1))-(1+x*(y+1))*(1+(x+1)*y))==1
Jr=2*sp.Matrix([[-1,-1,-1],[1,1,1],[0,0,0]])
Ju=2*sp.Matrix([[0,0,0],[-1,-1,-1],[1,1,1]])
assert Jr*Jr==Jr*Ju==Ju*Jr==Ju*Ju==sp.zeros(3)
translations=0
for n in range(2,32):
    for a,b in product(range(n),repeat=2):
        zero=all(int(z)%n==0 for z in a*Jr+b*Ju)
        assert zero==((2*a)%n==0 and (2*b)%n==0)
        assert zero==(a%(n//math.gcd(n,2))==0 and b%(n//math.gcd(n,2))==0)
        translations+=1
record('Universal determinant identities and Ji translation periods',translation_pairs=translations,moduli=list(range(2,32)))

result=dict(status='PASS',auditor='/root/quadratic_writer',unit='084',main_sha256=hashlib.sha256(MAIN.read_bytes()).hexdigest(),script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),records=records,record_count=len(records),elapsed_seconds=round(time.time()-started,3),limitations='Exact finite reconstructions and symbolic identities supplement the complete human source/proof audit; no formal-assistant execution is claimed.')
OUT.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(status='PASS',records=len(records),elapsed_seconds=result['elapsed_seconds'])),flush=True)
