"""Exact definition-level certificates for unit 084; no audit verdict generation."""
from itertools import product, combinations
from collections import Counter, deque
from math import gcd, prod
from pathlib import Path
import json
import sympy as sp
RESULTS=[]
def record(name, **data):
    RESULTS.append(dict(name=name, **data))
def primes(n):
    return list(sp.factorint(n))
def neg(v,n):return tuple(-x%n for x in v)
def canon(v,n):
    v=tuple(x%n for x in v)
    return min(v,neg(v,n))
def det(x,y,n):return (x[0]*y[1]-x[1]*y[0])%n
def add(x,y,n):return tuple((a+b)%n for a,b in zip(x,y))
def mm(a,b,n):
    return ((a[0]*b[0]+a[1]*b[2])%n,(a[0]*b[1]+a[1]*b[3])%n,(a[2]*b[0]+a[3]*b[2])%n,(a[2]*b[1]+a[3]*b[3])%n)
def mv(a,v,n):return ((a[0]*v[0]+a[1]*v[1])%n,(a[2]*v[0]+a[3]*v[1])%n)
def matcanon(a,n):return canon(a,n)
def detmat(a,n):return (a[0]*a[3]-a[1]*a[2])%n
def invert(a,n):return tuple(x%n for x in (a[3],-a[1],-a[2],a[0]))
def generated(n):
    I=matcanon((1,0,0,1),n);S=(0,1,-1%n,0);T=(1,1,0,1)
    seen={I};q=deque([I])
    while q:
        a=q.popleft()
        for g in [S,T]:
            b=matcanon(mm(a,g,n),n)
            if b not in seen:seen.add(b);q.append(b)
    return seen
MODELS={}
for n in [3,4,5,6,7,8,9,10,12,15,16]:
    prim=[x for x in product(range(n),repeat=2) if gcd(*x,n)==1]
    V=sorted({canon(x,n) for x in prim})
    E={tuple(sorted((x,y))) for x,y in combinations(V,2) if det(x,y,n) in {1,n-1}}
    SL=[(x[0],y[0],x[1],y[1]) for x in prim for y in prim if det(x,y,n)==1]
    G={matcanon(a,n) for a in SL}
    F={tuple(sorted((canon((a[0],a[2]),n),canon((a[1],a[3]),n),canon((a[0]+a[1],a[2]+a[3]),n)))) for a in SL}
    J=n*n*prod(1-sp.Rational(1,p*p) for p in primes(n));N=n*J;mu=N//2
    assert len(prim)==J and len(SL)==N and len(G)==mu
    assert len(V)==mu//n and len(E)==mu//2 and len(F)==mu//3
    inc=Counter(e for f in F for e in combinations(f,2));assert set(inc)==E and set(inc.values())=={2}
    adj={v:set() for v in V}
    for x,y in E:adj[x].add(y);adj[y].add(x)
    assert {len(s) for s in adj.values()}=={n}
    for x in V:
        link={v:set() for v in adj[x]}
        for f in F:
            if x in f:
                y,z=[v for v in f if v!=x];link[y].add(z);link[z].add(y)
        assert {len(s) for s in link.values()}=={2}
        seen={next(iter(link))};q=deque(seen)
        while q:
            for z in link[q.popleft()]:
                if z not in seen:seen.add(z);q.append(z)
        assert len(seen)==n
    # Every full flag is represented once by a determinant +/-1 basis modulo one global sign.
    D={matcanon((x[0],y[0],x[1],y[1]),n) for x in prim for y in prim if det(x,y,n) in {1,n-1}}
    flags={(x,tuple(sorted((x,y))),f) for f in F for x in f for y in f if y!=x}
    images=[]
    for a in D:
        x=canon((a[0],a[2]),n);y=canon((a[1],a[3]),n);z=canon((a[0]+a[1],a[2]+a[3]),n)
        images.append((x,tuple(sorted((x,y))),tuple(sorted((x,y,z)))))
    assert set(images)==flags and len(images)==len(flags)==2*mu
    assert generated(n)==G
    base=canon((1,0),n);dist={base:0};q=deque([base])
    while q:
        a=q.popleft()
        for b in adj[a]:
            if b not in dist:dist[b]=dist[a]+1;q.append(b)
    assert len(dist)==len(V)
    for v in V:
        if v==base:continue
        b,d=v
        expected=1 if d in {1,n-1} else 2 if (b-1)%gcd(d,n)==0 or (b+1)%gcd(d,n)==0 else 3
        assert dist[v]==expected
    expecteddiam=1 if n==3 else 2 if n in [4,6] else 3
    assert max(dist.values())==expecteddiam
    genus=1-(len(V)-len(E)+len(F))//2
    assert genus==1+mu*sp.Rational(1,2)*(sp.Rational(1,6)-sp.Rational(1,n))
    MODELS[n]=dict(V=V,E=E,F=F,SL=SL,G=G,adj=adj,mu=mu)
    record('full_arithmetic_complex',modulus=n,primitive_columns=len(prim),SL2=len(SL),global_sign_group=len(G),vertices=len(V),edges=len(E),faces=len(F),full_flags=len(flags),genus=int(genus),diameter=max(dist.values()),distance_partition=dict(Counter(dist.values())))
# Complete reduction fibres and the source's two assigned examples.
for n,m,expected in [(15,3,120),(8,4,8),(12,3,48),(12,4,24),(16,8,8),(9,3,27)]:
    a,b=MODELS[n],MODELS[m]
    fibres=Counter(matcanon(tuple(x%m for x in g),m) for g in a['G'])
    assert set(fibres)==b['G'] and set(fibres.values())=={expected}
    vf=Counter(canon(tuple(x%m for x in v),m) for v in a['V'])
    assert set(vf)==set(b['V']) and set(vf.values())=={expected//(n//m)}
    for v in a['V']:
        near=Counter(canon(tuple(x%m for x in w),m) for w in a['adj'][v])
        assert set(near.values())=={n//m}
    record('covering_fibres',upper=n,lower=m,dart_degree=expected,vertex_fibre=expected//(n//m),vertex_ramification=n//m)
G2=generated(2);assert len(G2)==6
f=Counter(matcanon(tuple(x%2 for x in g),2) for g in MODELS[4]['G']);assert set(f)==G2 and set(f.values())=={4}
record('level_two_sign_collapse',upper=4,lower=2,dart_degree=4)
for n,l,m in [(15,3,5),(12,3,4),(6,2,3)]:
    gs=MODELS[n]['G'];gl=G2 if l==2 else MODELS[l]['G'];gm=MODELS[m]['G']
    f=Counter((matcanon(tuple(x%l for x in g),l),matcanon(tuple(x%m for x in g),m)) for g in gs)
    degree=1 if l==2 or m==2 else 2
    assert len(f)==len(gl)*len(gm) and set(f.values())=={degree}
    record('CRT_single_global_sign',modulus=n,factors=[l,m],source_group=len(gs),product_groups=len(f),degree=degree)
assert MODELS[12]['mu']==576 and len(MODELS[12]['V'])==48
assert matcanon((4,0,0,4),15)!=matcanon((1,0,0,1),15)
assert mm((4,0,0,4),(4,0,0,4),15)==(1,0,0,1)
# An actual link and the octahedral failure of a neighbor-set detector.
n=8;x=(1,2);ys=[canon((k%8,(1+2*k)%8),8) for k in range(8)]
assert set(ys)==MODELS[8]['adj'][canon(x,8)] and len(set(ys))==8
assert all(tuple(sorted((canon(x,8),ys[i],ys[(i+1)%8]))) in MODELS[8]['F'] for i in range(8))
x=canon((1,0),4);z=canon((1,2),4);assert x!=z and MODELS[4]['adj'][x]==MODELS[4]['adj'][z]
record('explicit_links_and_twin_neighbors',level8_link=ys,level4_twins=[x,z],common_neighbors=sorted(MODELS[4]['adj'][x]))
# Prime projective-line blocks, closed stars and all adjacency-square identities.
for p in [3,5,7,11]:
    V=MODELS[p]['V'] if p in MODELS else sorted({canon(v,p) for v in product(range(p),repeat=2) if v!=(0,0)})
    index={v:i for i,v in enumerate(V)};A=sp.zeros(len(V))
    for x,y in combinations(V,2):
        if det(x,y,p) in {1,p-1}:A[index[x],index[y]]=A[index[y],index[x]]=1
    def line(v):return p if v[1]==0 else v[0]*pow(v[1],-1,p)%p
    fibres={l:[v for v in V if line(v)==l] for l in range(p+1)}
    assert {len(x) for x in fibres.values()}=={(p-1)//2}
    for v in V:
        lc=Counter(line(w) for w in V if A[index[v],index[w]])
        assert lc==Counter({l:1 for l in fibres if l!=line(v)})
    AA=A*A
    for x in V:
        for y in V:
            assert AA[index[x],index[y]]==(p if x==y else 0 if line(x)==line(y) else 2)
    stars=[]
    for k in range(1,(p-1)//2+1):
        x=canon((k,0),p);stars.append({x}|{v for v in V if A[index[x],index[v]]})
    assert all(len(s)==p+1 for s in stars) and len(set.union(*stars))==len(V) and sum(map(len,stars))==len(V)
    X=sp.symbols('X');m=(p-3)*(p+1)//4
    assert A.charpoly(X).as_expr().expand()==sp.expand((X-p)*(X+1)**p*(X*X-p)**m)
    record('prime_graph_and_spectrum',prime=p,vertices=len(V),projective_fibre=(p-1)//2,closed_star_blocks=len(stars),pm_sqrt_multiplicity=m)
# Integral reflections, products, elliptic lifts and the central relation.
r0=sp.Matrix([[0,1],[1,0]]);r1=sp.Matrix([[-1,1],[0,1]]);ri=sp.diag(-1,1);I=sp.eye(2)
l0=ri*r1;l1=r0*ri;li=r1*r0
assert all(r*r==I and r.det()==-1 for r in [r0,r1,ri])
assert li*l1*l0==I and l1*l1==-I and li**3==-I
assert (-li)**3==I
geometric=[r0,-r1,-ri]
assert geometric[2]*geometric[1]==l0 and geometric[0]*geometric[2]==-l1 and geometric[1]*geometric[0]==-li
liftchoices=[]
for signs in product([-1,1],repeat=3):
    z=[s*r for s,r in zip(signs,[r0,r1,ri])]
    products=[z[2]*z[1],z[0]*z[2],z[1]*z[0]]
    liftchoices.append(tuple(1 if a==b else -1 for a,b in zip(products,[l0,l1,li])))
assert set(liftchoices)=={s for s in product([-1,1],repeat=3) if prod(s)==1}
assert Counter(liftchoices)==Counter({s:2 for s in set(liftchoices)})
record('integral_flag_matrices',rotation_matrices=[list(a) for a in [l0,l1,li]],rotation_sign_choices=len(set(liftchoices)),involution_lifts_per_choice=2)
# Hsu's ten-point permutation example, using ordinary right-to-left composition.
def perm(cycles,n=10):
    a=list(range(n))
    for cyc in cycles:
        for x,y in zip(cyc,cyc[1:]+cyc[:1]):a[x-1]=y-1
    return tuple(a)
def pc(a,b):return tuple(a[b[i]] for i in range(len(a)))
def pp(a,k):
    z=tuple(range(len(a)))
    for _ in range(k):z=pc(z,a)
    return z
L=perm([[1,4],[2,5,9,10,8],[3,7,6]])
R=perm([[1,7,9,10,6],[2,3],[4,5,8]])
assert pp(L,30)==pp(R,30)==tuple(range(10)) and all(pp(L,k)!=tuple(range(10)) for k in [1,2,3,5,6,10,15])
E=pc(pc(L,pp(R,29)),L);V=pc(pp(R,29),L)
assert pp(E,2)==pp(V,3)==tuple(range(10)) and E!=tuple(range(10)) and V!=tuple(range(10))
seen={0};queue=deque([0])
while queue:
    x=queue.popleft()
    for g in [L,R]:
        y=g[x]
        if y not in seen:seen.add(y);queue.append(y)
assert len(seen)==10
A=pp(L,2);B=pp(R,15);assert pc(A,B)!=pc(B,A)
assert pc(A,B)[1]+1==6 and pc(B,A)[1]+1==9
assert mm((1,2,0,1),(1,0,15,1),30)==mm((1,0,15,1),(1,2,0,1),30)
record('Hsu_index_ten',level=30,L2_R15_on_2=pc(A,B)[1]+1,R15_L2_on_2=pc(B,A)[1]+1)
# Three conjugates generate every repeated-prime congruence layer, including p=2.
for p in [2,3,5,7]:
    for q in [p,p*p]:
        n=p*q;U=(1,q,0,1);S=(0,1,n-1,0);T=(1,1,0,1)
        conjs=[U,mm(mm(S,U,n),invert(S,n),n),mm(mm(mm(T,S,n),U,n),invert(mm(T,S,n),n),n)]
        gen={tuple(x%n for x in (1,0,0,1))};queue=deque(gen)
        while queue:
            a=queue.popleft()
            for b in conjs:
                c=mm(a,b,n)
                if c not in gen:gen.add(c);queue.append(c)
        assert len(gen)==p**3
        assert all(detmat(a,n)==1 and tuple(x%q for x in a)==(1%q,0,0,1%q) for a in gen)
record('Wohlfahrt_repeated_prime_layers',primes=[2,3,5,7],levels=8)
# A nilpotent finite ring: R=F3[epsilon]/epsilon^2. The link has three cycles.
def ra(a,b):return ((a[0]+b[0])%3,(a[1]+b[1])%3)
def rn(a):return (-a[0]%3,-a[1]%3)
def rm(a,b):return (a[0]*b[0]%3,(a[0]*b[1]+a[1]*b[0])%3)
RR=list(product(range(3),repeat=2));one=(1,0);zero=(0,0)
cycles=[]
for b in range(3):
    c=[(a,b) for a in range(3)];assert [ra(v,one) for v in c]==c[1:]+c[:1];cycles.append(c)
record('nonprime_ring_link',ring='F3[epsilon]/epsilon^2',link_vertices=9,cycles=cycles)
# Universal tiling and recurrence identities over Z, hence every quotient ring.
i,j=sp.symbols('i j',integer=True)
f=lambda a,b:1+a*b
assert sp.expand(f(i,j)*f(i+1,j+1)-f(i,j+1)*f(i+1,j))==1
assert sp.Matrix([[f(i+a,j+b) for b in range(3)] for a in range(3)]).det()==0
assert sp.expand(f(i-1,j)+f(i+1,j)-2*f(i,j))==0
block=[[f(a,b)%6 for b in range(4)] for a in range(3)]
record('tame_tiling_over_nonfield',modulus=6,block=block,all_contiguous_2_minors=1,all_contiguous_3_minors=0)
# Every coefficient word of lengths 1..4 over Z/4 has a finite transfer period.
counts=[]
for k in range(1,5):
    total=0;orders=Counter()
    for es in product(range(4),repeat=k):
        G=(1,0,0,1)
        for e in es:G=mm(G,(0,3,1,e),4)
        H=G;o=1
        while H!=(1,0,0,1):H=mm(H,G,4);o+=1;assert o<=48
        orders[o]+=1;total+=1
    counts.append({'word_length':k,'coefficient_words':total,'transfer_orders':dict(orders)})
record('finite_ring_semiregular_quiddities',modulus=4,enumerations=counts)
C=sp.Matrix([[0,-1],[1,1]])
assert C**3==-I
G=(0,2,1,2);assert mm(mm(G,G,3),G,3)==(1,0,0,1)
assert all(a!=(2,0,0,2) for a in [(1,0,0,1),G,mm(G,G,3)])
record('regular_and_semiregular_widths',regular_integer_width=3,regular_constant_itinerary=1,F3_semiregular_constant_itinerary=2,F3_transfer_order=3,F3_no_negative_identity=True)
# The fibre-adjustment matrix in the actual Lemma 12.2 proof uses a plus sign.
c,d,x,y=sp.symbols('c d x y')
K=sp.Matrix([[c,y*(1-c)],[d,1+x*(1-c)]])
assert sp.expand(K.det()-1-(1-c)*(c*x-d*y-1))==0
assert K*sp.Matrix([1,0])==sp.Matrix([c,d])
record('unimodular_fibre_adjustment',determinant_identity='det(K)-1=(1-c)(cx-dy-1)',first_column=['c','d'])
# Ji's translation matrices agree in supplied TeX and actual PDF: period n/gcd(n,2), separate from Farey levels.
RJ=sp.Matrix([[-2,-2,-2],[2,2,2],[0,0,0]])
UJ=sp.Matrix([[0,0,0],[-2,-2,-2],[2,2,2]])
assert RJ*RJ==UJ*UJ==RJ*UJ==UJ*RJ==sp.zeros(3)
for n in range(2,17):
    p=n//gcd(n,2)
    assert all(int(x*p)%n==0 for x in list(RJ)+list(UJ))
    assert all(any(int(x*k)%n!=0 for x in RJ) for k in range(1,p))
record('Ji_square_grid_translation_scope',levels=list(range(2,17)),period_formula='n/gcd(n,2)')
# The current source's explicit kernel formula control; existing qualification only.
assert detmat((4,0,0,13),15)==7
record('registered_covering_formula_control',modulus=15,lower=3,proposed_linear_kernel_det=7)
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'unit':'084','records':RESULTS,'record_count':len(RESULTS),'all_assertions_passed':True},indent=2,default=int)+'\n')
print(json.dumps({'records':len(RESULTS),'all_assertions_passed':True,'output':str(out)}))
