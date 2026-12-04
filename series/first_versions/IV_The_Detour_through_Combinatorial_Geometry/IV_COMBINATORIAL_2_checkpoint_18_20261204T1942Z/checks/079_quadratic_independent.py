#!/usr/bin/env python3
"""Independent exact reconstruction for unit 079.

Written from the displayed definitions and primary proofs.  No writer/source
checker is imported.  Integer-pair arithmetic proves the universal exclusions;
finite-field examples are separate checks, not a substitute for those ideals.
"""
from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass
from fractions import Fraction
from functools import reduce
from hashlib import sha256
from itertools import combinations, product, permutations
from math import gcd
from pathlib import Path
import json


@dataclass(frozen=True, slots=True)
class Q:
    a: int | Fraction = 0
    b: int | Fraction = 0

    def __add__(self, x):
        x = lift(x)
        return Q(self.a + x.a, self.b + x.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, x):
        return self + -lift(x)

    def __rsub__(self, x):
        return lift(x) + -self

    def __mul__(self, x):
        x = lift(x)
        return Q(self.a*x.a + self.b*x.b,
                 self.a*x.b + self.b*x.a - self.b*x.b)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n >= 0
        y, x = ONE, self
        while n:
            if n & 1:
                y = y*x
            x, n = x*x, n//2
        return y

    def conjugate(self):
        return Q(self.a-self.b, -self.b)

    def norm(self):
        z = self*self.conjugate()
        assert z.b == 0
        return z.a

    def inverse(self):
        n = self.norm()
        assert n != 0
        z = self.conjugate()
        return Q(Fraction(z.a, n), Fraction(z.b, n))


def lift(x):
    return x if isinstance(x, Q) else Q(x)


ZERO, ONE, T = Q(), Q(1), Q(0, 1)
TP = -ONE-T


def dot(u, v):
    return sum((x*y for x, y in zip(u, v)), ZERO)


def sub(u, v):
    return tuple(x-y for x, y in zip(u, v))


def add(u, v):
    return tuple(x+y for x, y in zip(u, v))


def scale(c, u):
    return tuple(c*x for x in u)


def det(rows):
    n = len(rows)
    if n == 1:
        return rows[0][0]
    return sum(((-1)**j*rows[0][j]*det(
        [r[:j]+r[j+1:] for r in rows[1:]]) for j in range(n)), ZERO)


def identity(n=4):
    return tuple(ONE if i == j else ZERO for i in range(n) for j in range(n))


def mmul(a, b, n=4):
    return tuple(sum((a[n*i+k]*b[n*k+j] for k in range(n)), ZERO)
                 for i in range(n) for j in range(n))


def mpow(a, n, size=4):
    y = identity(size)
    while n:
        if n & 1:
            y = mmul(y, a, size)
        a, n = mmul(a, a, size), n//2
    return y


def col(m, j):
    return tuple(m[4*i+j] for i in range(4))


def apply(m, v):
    return tuple(dot(m[4*i:4*i+4], v) for i in range(4))


def generators(a, b):
    a, b = lift(a), lift(b)
    return tuple(tuple(lift(x) for x in row) for row in [
        [-1,a,a,1, 0,1,0,0, 0,0,1,0, 0,0,0,1],
        [0,1,-1-b,0, 1,0,1+b,0, 0,0,1,0, 0,0,0,1],
        [1,0,0,0, 0,0,1,0, 0,1,0,0, 0,0,0,1]])


def wedge2(u, v):
    return tuple(u[i]*v[j]-u[j]*v[i] for i, j in combinations(range(4),2))


def wedge3(u, v, w):
    return tuple(det([[u[i],v[i],w[i]] for i in ix])
                 for ix in combinations(range(4),3))


def plane(m):
    u, v, w = col(m,0), col(m,1), col(m,3)
    return tuple((-1)**i*det([[u[j],v[j],w[j]]
                              for j in range(4) if j != i])
                 for i in range(4))


def crossminors(u, v):
    return tuple(u[i]*v[j]-u[j]*v[i] for i,j in combinations(range(len(u)),2))


def vanishes(xs):
    return all(x == ZERO for x in xs)


def ideal_index(xs, golden):
    if not golden:
        assert all(x.b == 0 for x in xs)
        return reduce(gcd, (abs(x.a) for x in xs), 0)
    cs = [(x.a,x.b) for x in xs]+[(x.b,x.a-x.b) for x in xs]
    return reduce(gcd, (abs(a*d-b*c) for (a,b),(c,d) in combinations(cs,2)),0)


def same_vector(u,v):
    return vanishes(crossminors(u,v))


def connected(nodes, neighbors):
    if not nodes:
        return False
    seen, queue = {next(iter(nodes))}, deque([next(iter(nodes))])
    while queue:
        for y in neighbors(queue.popleft()):
            if y not in seen:
                seen.add(y); queue.append(y)
    return seen == set(nodes)


records = []


def record(name, **details):
    records.append({'name':name,'status':'PASS',**details})
    print(name, 'PASS', flush=True)


MODELS = [
    ('tetrahedron',-1,-1,False,(4,6,4,24,6),(6,15,6,12,4,12)),
    ('cube',0,-1,False,(8,12,6,48,9),(28,66,15,72,24,48)),
    ('octahedron',-1,0,False,(6,12,8,48,9),(15,66,28,48,24,72)),
    ('icosahedron',-1,T,True,(12,30,20,120,15),(66,435,190,300,180,540)),
    ('dodecahedron',T,-1,True,(20,30,12,120,15),(190,435,66,540,180,300)),
    ('great_icosahedron',-1,TP,True,(12,30,20,120,15),(66,435,190,300,180,540)),
    ('great_stellated_dodecahedron',TP,-1,True,(20,30,12,120,15),(190,435,66,540,180,300)),
    ('great_dodecahedron',T,TP,True,(12,30,12,120,9),(66,435,66,300,84,300)),
    ('small_stellated_dodecahedron',TP,T,True,(12,30,12,120,9),(66,435,66,300,84,300))]


def integral_model(spec):
    name,a,b,golden,expected,expected_bad = spec
    gs = generators(a,b)
    assert all(mmul(s,s)==identity() for s in gs)
    assert mmul(gs[0],gs[2]) == mmul(gs[2],gs[0])
    depth = {identity():0}; queue = deque([identity()])
    while queue:
        m = queue.popleft()
        for s in gs:
            sm = mmul(s,m)
            if sm not in depth:
                depth[sm] = depth[m]+1; queue.append(sm)
            assert depth[sm]%2 != depth[m]%2
        assert len(depth) <= expected[3]
    matrices = list(depth)
    vs, ls, fs, flags = [], [], [], []
    for m in matrices:
        p, u, v, n = col(m,3), col(m,0), col(m,3), plane(m)
        if p not in vs:
            vs.append(p)
        li = next((i for i,(l,_,_) in enumerate(ls) if same_vector(l,wedge2(u,v))),None)
        if li is None:
            li = len(ls);ls.append((wedge2(u,v),u,v))
        fi = next((i for i,f in enumerate(fs) if same_vector(f,n)),None)
        if fi is None:
            fi = len(fs);fs.append(n)
        flags.append((vs.index(p),li,fi))
    got = (len(vs),len(ls),len(fs),len(matrices),max(depth.values()))
    assert got == expected, (name,got,expected)
    bad, witness = Counter(), []

    def check(cat, xs):
        z = vanishes(xs)
        if not z:
            g = ideal_index(xs,golden)
            assert g == 1,(name,cat,xs,g)
            bad[cat] += 1
            witness.append([cat,[(x.a,x.b) for x in xs]])
        return z

    for u,v in combinations(vs,2):
        assert not check('VV',sub(u,v))
    for (u,_,_),(v,_,_) in combinations(ls,2):
        assert not check('EE',crossminors(u,v))
    for u,v in combinations(fs,2):
        assert not check('FF',crossminors(u,v))
    ve = {(i,j) for i,p in enumerate(vs) for j,(_,u,v) in enumerate(ls)
          if check('VE',wedge3(p,u,v))}
    vf = {(i,j) for i,p in enumerate(vs) for j,n in enumerate(fs)
          if check('VF',(dot(n,p),))}
    ef = {(i,j) for i,(_,u,v) in enumerate(ls) for j,n in enumerate(fs)
          if check('EF',(dot(n,u),dot(n,v)))}
    cats = ('VV','EE','FF','VE','VF','EF')
    assert tuple(bad[c] for c in cats) == expected_bad
    allflags = {(v,e,f) for v,e in ve for ee,f in ef if ee==e and (v,f) in vf}
    assert len(flags)==len(set(flags))==len(allflags)==expected[3]
    assert set(flags)==allflags
    assert all(sum((i,j) in ve for i in range(len(vs)))==2 for j in range(len(ls)))
    assert all(sum((j,k) in ef for k in range(len(fs)))==2 for j in range(len(ls)))
    assert all(sum((v,e) in ve and (e,f) in ef for e in range(len(ls)))==2 for v,f in vf)
    assert len({v for v,e,f in allflags})==len(vs)
    assert len({e for v,e,f in allflags})==len(ls)
    assert len({f for v,e,f in allflags})==len(fs)
    for v in range(len(vs)):
        nodes = {('e',e) for vv,e in ve if vv==v}|{('f',f) for vv,f in vf if vv==v}
        def adj(node):
            typ,i=node
            return {('f',f) for e,f in ef if e==i and ('f',f) in nodes} if typ=='e' else {
                ('e',e) for e,f in ef if f==i and ('e',e) in nodes}
        assert connected(nodes,adj)
    for f in range(len(fs)):
        nodes = {('e',e) for e,ff in ef if ff==f}|{('v',v) for v,ff in vf if ff==f}
        def adj(node):
            typ,i=node
            return {('v',v) for v,e in ve if e==i and ('v',v) in nodes} if typ=='e' else {
                ('e',e) for v,e in ve if v==i and ('e',e) in nodes}
        assert connected(nodes,adj)
    base = flags[0]
    for rank,s in enumerate(gs):
        changed = flags[matrices.index(s)]
        assert [i for i in range(3) if base[i]!=changed[i]] == [rank]
    center = [m for m in matrices if all(mmul(m,s)==mmul(s,m) for s in gs)]
    assert len(center)==(1 if name=='tetrahedron' else 2)
    assert sum(d%2==0 for d in depth.values())==expected[3]//2
    record('integral_'+name, counts=list(got), unit_ideal_categories=dict(bad),
           unit_ideals=sum(bad.values()), flags=len(allflags),
           connected_vertex_residues=len(vs),connected_face_residues=len(fs),
           center_order=len(center),orientation_order=expected[3]//2,
           obstruction_sha256=sha256(json.dumps(witness,separators=(',',':')).encode()).hexdigest())
    return {'matrices':matrices,'depth':depth,'vertices':vs,'lines':ls,
            'planes':fs,'flags':allflags,'ve':ve,'vf':vf,'ef':ef,'generators':gs}


def scalar_and_order_checks():
    import sympy as sp
    b,X,a = sp.symbols('b X a')
    R = sp.Matrix([[0,-1-b,1],[1,1+b,0],[0,1,0]])
    e = sp.Matrix([1,0,0])
    assert sp.det(sp.Matrix.hstack(e,R*e,R**2*e))==1
    chi=(X-1)*(X**2-b*X+1)
    assert sp.expand(R.charpoly(X).as_expr()-chi)==0
    assert sp.expand(sp.rem(sum(X**i for i in range(5)),X**2-b*X+1,X)
                     -(b*b+b-1)*(b*X-1))==0
    beta0,beta1 = a+2,b+2
    H=sp.Matrix([[2,-beta0,0],[-beta0,2*beta0,-beta0*beta1],
                 [0,-beta0*beta1,2*beta0*beta1]])
    assert sp.expand(H[:2,:2].det()-beta0*(4-beta0))==0
    assert sp.expand(H.det()+2*beta0**2*beta1*(a+b))==0
    chosen=[]
    values=[-ONE,ZERO,T,TP]
    def positive(q):
        return sp.sign(q.a+q.b*(sp.sqrt(5)-1)/2)==1
    for u,v in product(values,repeat=2):
        if positive(-u-v) and positive((-u-v).conjugate()):
            chosen.append((u,v))
    assert set(chosen)=={(lift(s[1]),lift(s[2])) for s in MODELS}
    record('cyclic_block_and_gram_minors',all_real_embedding_pairs=len(chosen))
    for x,y in [(T,1+T),(2+T,1-T),(3+2*T,2*T-1)]:
        assert x*y==ONE
    assert (2*T-1)*(2*TP-1)==-ONE
    assert (T-2)**2==5*(1-T)
    assert (1+2*T)**2==Q(5)
    assert (1+2*T).norm()==-5
    record('golden_units_and_bad_prime_factors',identities=7)


def golden_points():
    B=(TP,1-TP,1-TP)
    P=[(ZERO,ZERO,ZERO),(ONE,ZERO,ZERO),(ZERO,ONE,ZERO),
       (ZERO,ZERO,ONE),(TP,-TP,ONE),(ZERO,-TP,ONE)]
    return P+[sub(B,p) for p in P],B


def q0(p):
    x,y,z=p
    return x*x+y*y+z*z-T*y*z+x*(y+z)


def affine_plane(points):
    u,v,w=[p+(ONE,) for p in points]
    return tuple((-1)**i*det([[u[j],v[j],w[j]] for j in range(4) if j!=i])
                 for i in range(4))


def solve_planes(ns):
    rows=[list(n[:3]) for n in ns]
    d=det(rows)
    assert d!=ZERO
    out=[]
    for j in range(3):
        r=[[(-ns[i][3] if k==j else rows[i][k]) for k in range(3)] for i in range(3)]
        out.append(det(r)*d.inverse())
    return tuple(out)


def golden_checks(model):
    P,B=golden_points()
    assert set(p+(ONE,) for p in P)==set(model['vertices'])
    assert all(q0(p)-sum(p,ZERO)==ZERO for p in P)
    edges={frozenset((i,j)) for i,j in combinations(range(12),2) if q0(sub(P[i],P[j]))==ONE}
    coedges={frozenset((i,j)) for i,j in combinations(range(12),2) if q0(sub(P[i],P[j]))==T+2}
    antipodes={frozenset((i,i+6)) for i in range(6)}
    assert len(edges)==len(coedges)==30
    assert len(edges|coedges|antipodes)==66
    faces={frozenset(ix) for ix in combinations(range(12),3)
           if all(frozenset(ab) in edges for ab in combinations(ix,2))}
    cofaces={frozenset(ix) for ix in combinations(range(12),3)
             if all(frozenset(ab) in coedges for ab in combinations(ix,2))}
    assert len(faces)==len(cofaces)==20
    perms=[]
    for m in model['matrices']:
        perms.append(tuple(P.index(apply(m,p+(ONE,))[:3]) for p in P))
    assert len(set(perms))==120
    expected=[(1,0,2,3,5,4,7,6,8,9,11,10),
              (0,2,1,4,3,5,6,8,7,10,9,11),
              (0,1,3,2,11,10,6,7,9,8,5,4)]
    for s,want in zip(model['generators'],expected):
        assert tuple(P.index(apply(s,p+(ONE,))[:3]) for p in P)==want
    orbits=[{(g[0],g[j]) for g in perms} for j in [1,5,6]]
    assert [len(o) for o in orbits]==[60,60,12]
    assert len(set.union(*orbits))==132
    selected_minors=[]
    for j in [1,5,6]:
        for k in range(12):
            if k not in [0,j]:
                xs=crossminors(P[j],P[k])
                assert any(abs(x.norm())==1 for x in xs)
                selected_minors.append(xs)
    for i,j,k in combinations(range(12),3):
        assert ideal_index(crossminors(sub(P[j],P[i]),sub(P[k],P[i])),True)==1
    assert Counter(p[2] for p in P[3:])==Counter({ONE:3,1+T:3,2+T:3})
    assert all(P[i][1]==P[i][2] for i in [0,1,6,7])
    record('golden_source_coordinates_and_incidence',pair_orbits=[60,60,12],
           representative_unit_minors=30,noncollinear_triples=220,faces=20,cofaces=20)
    delta={sub(P[j],P[i]) for ab in edges for i,j in permutations(ab)}
    delta2={sub(P[j],P[i]) for ab in coedges for i,j in permutations(ab)}
    mids={sub(add(P[i],P[j]),B) for i,j in map(tuple,edges)}
    mids2={sub(add(P[i],P[j]),B) for i,j in map(tuple,coedges)}
    assert len(delta)==len(delta2)==len(mids)==len(mids2)==30
    assert delta==mids2 and delta2==mids
    assert delta2=={scale(TP,v) for v in delta}
    def cleared(f):
        return sub(scale(2,tuple(sum((P[i][j] for i in f),ZERO) for j in range(3))),scale(3,B))
    F={cleared(f) for f in faces};F2={cleared(f) for f in cofaces}
    assert len(F)==len(F2)==20
    assert F2=={scale(2*T-1,v) for v in F}
    for i,p in enumerate(P):
        nn=[j for j in range(12) if frozenset((i,j)) in edges]
        assert len(nn)==5
        lhs=sub(scale(2,tuple(sum((P[j][k] for j in nn),ZERO) for k in range(3))),scale(5,B))
        assert lhs==scale(1+2*T,sub(scale(2,p),B))
    record('all_golden_vector_family_homotheties',edge_vectors=30,coedge_vectors=30,
           face_vectors=20,coface_vectors=20,pentagon_identities=12)
    outer=[]
    for ff in [faces,cofaces]:
        data={}
        for f in ff:
            neighbors=[g for g in ff if len(f&g)==2]
            assert len(neighbors)==3
            data[f]=solve_planes([affine_plane([P[i] for i in g]) for g in neighbors])
        outer.append(data)
    pstar=tuple(Q(Fraction(1,5))*x for x in (3+T,ZERO,-1-2*T))
    pstar2=tuple(Q(Fraction(1,5))*x for x in (-3-T,4+3*T,6+2*T))
    assert outer[0][frozenset((0,1,2))]==pstar
    assert outer[1][frozenset((0,5,7))]==pstar2
    psi={sub(scale(10,p),scale(5,B)) for p in outer[0].values()}
    psi2={sub(scale(10,p),scale(5,B)) for p in outer[1].values()}
    assert psi=={scale(1+2*T,v) for v in F}
    assert psi2=={scale(1+2*TP,v) for v in F2}
    assert psi2=={scale(-(2*T-1),v) for v in psi}
    assert len(psi)==len(psi2)==20
    normals=[[ONE,ZERO,1+T],[ONE,ONE,-T],[ZERO,ONE,ZERO]]
    assert det(normals)==1+2*T
    record('both_outer_dodecahedra',computed_intersections=40,normalized_orbits=[20,20],
           determinant_norm=-5)
    return P,B,edges,coedges,faces,cofaces


class Residue:
    """Prime fields or Z[t]/(t²+t−1,p); no field assumption for p=5."""
    def __init__(self,p,degree=1):
        self.p,self.degree,self.q=p,degree,p**degree
    def add(self,a,b):
        p=self.p
        return ((a%p+b%p)%p)+p*((a//p+b//p)%p) if self.degree==2 else (a+b)%p
    def neg(self,a):
        p=self.p
        return (-a%p)+p*((-(a//p))%p) if self.degree==2 else -a%p
    def sub(self,a,b):return self.add(a,self.neg(b))
    def mul(self,a,b):
        p=self.p
        if self.degree==1:return a*b%p
        x,y,u,v=a%p,a//p,b%p,b//p
        return (x*u+y*v)%p+p*((x*v+y*u-y*v)%p)
    def inv(self,a):
        return next(b for b in range(self.q) if self.mul(a,b)==1)
    def power(self,a,n):
        r=1
        for _ in range(n):r=self.mul(r,a)
        return r
    def integer(self,n):return n%self.p
    def evaluate(self,a,t=None):
        t=self.p if t is None else t
        assert isinstance(a.a,int) and isinstance(a.b,int)
        return self.add(a.a%self.p,self.mul(a.b%self.p,t))


def fsum(K,xs):return reduce(K.add,xs,0)
def fidentity(n):return tuple(int(i==j) for i in range(n) for j in range(n))
def fmul(K,a,b,n=2):
    return tuple(fsum(K,(K.mul(a[n*i+k],b[n*k+j]) for k in range(n)))
                 for i in range(n) for j in range(n))
def fpow(K,a,n,size=2):
    r=fidentity(size)
    for _ in range(n):r=fmul(K,r,a,size)
    return r
def fdet(K,m):return K.sub(K.mul(m[0],m[3]),K.mul(m[1],m[2]))
def finv(K,m):
    d=K.inv(fdet(K,m))
    return tuple(K.mul(d,x) for x in (m[3],K.neg(m[1]),K.neg(m[2]),m[0]))
def fadd(K,m,n):return tuple(K.add(a,b) for a,b in zip(m,n))
def fsub(K,m,n):return tuple(K.sub(a,b) for a,b in zip(m,n))
def fscale(K,c,m):return tuple(K.mul(c,a) for a in m)
def ftrace(K,m):return K.add(m[0],m[3])
def projective(K,v):
    z=K.inv(next(a for a in v if a))
    return fscale(K,z,v)
def fclosure(K,gs,n):
    seen={fidentity(n)};q=deque(seen)
    while q:
        m=q.popleft()
        for g in gs:
            h=fmul(K,g,m,n)
            if h not in seen:seen.add(h);q.append(h)
    return seen


def four_field_checks(model,P):
    K=Residue(2,2);eta,etap=2,3;I=fidentity(2)
    H=[m for m in product(range(4),repeat=4) if ftrace(K,m)==1]
    assert len(H)==64 and Counter(fdet(K,m) for m in H)=={0:20,1:20,2:12,3:12}
    S=[m for m in H if fdet(K,m)==eta]
    GL=[m for m in product(range(4),repeat=4) if fdet(K,m)]
    PG={projective(K,m) for m in GL}
    assert len(GL)==180 and len(PG)==60
    U=(0,1,eta,1)
    assert fpow(K,U,2)==fadd(K,U,fscale(K,eta,I))
    assert fpow(K,U,4)==fadd(K,U,I)
    assert fpow(K,U,5)==fscale(K,eta,I)
    assert next(n for n in range(1,16) if fpow(K,U,n)==I)==15
    assert sum(fmul(K,g,U)==fmul(K,U,g) for g in GL)==15
    assert {m for m in S if fmul(K,m,U)==fmul(K,U,m)}=={U,fadd(K,U,I)}
    V=[(1,eta,1,0),(etap,etap,1,eta),(1,etap,etap,0),
       (eta,eta,eta,etap),(eta,1,etap,etap)]
    for i in range(5):
        ui=fpow(K,U,i)
        assert V[i]==fmul(K,fmul(K,ui,V[0]),finv(K,ui))
    listed=[U]+V+[fadd(K,U,I)]+[fadd(K,v,I) for v in V]
    assert len(set(listed))==12 and set(listed)==set(S)
    for i,j in product(range(5),repeat=2):
        expected=1 if i==j else eta if (i-j)%5 in [1,4] else etap
        assert ftrace(K,fmul(K,V[i],V[j]))==expected
    edges={frozenset((i,j)) for i,j in combinations(range(12),2)
           if ftrace(K,fmul(K,listed[i],listed[j]))==eta}
    coedges={frozenset((i,j)) for i,j in combinations(range(12),2)
             if ftrace(K,fmul(K,listed[i],listed[j]))==etap}
    antipodes={frozenset((i,i+6)) for i in range(6)}
    assert len(edges)==len(coedges)==30 and len(edges|coedges|antipodes)==66
    for a,b in product(S,repeat=2):
        assert fdet(K,fsub(K,a,b))==K.add(1,ftrace(K,fmul(K,a,b)))
    classes=Counter();faces=[];cofaces=[]
    for ix in combinations(range(12),3):
        pairs={frozenset(ab) for ab in combinations(ix,2)}
        if pairs&antipodes:classes['antipodal']+=1
        else:
            n=len(pairs&edges);classes[n]+=1
            if n==3:faces.append(ix)
            if n==0:cofaces.append(ix)
    assert classes=={'antipodal':60,0:20,1:60,2:60,3:20}
    sums=[]
    for triangles,d in [(faces,1),(cofaces,0)]:
        ss={reduce(lambda a,b:fadd(K,a,b),(listed[i] for i in ix),(0,0,0,0)) for ix in triangles}
        assert len(ss)==20 and ss=={m for m in H if fdet(K,m)==d}
        sums.append(ss)
    assert fadd(K,fadd(K,U,V[0]),V[1])==(eta,0,eta,etap)
    assert fadd(K,fadd(K,U,fadd(K,V[0],I)),fadd(K,V[2],I))==(0,0,0,1)
    record('F4_trace_fibres_and_pentagons',trace_one_points=64,determinant_fibres=[20,20,12,12],
           GL2_order=180,projective_order=60,matrix_order=15,centralizer=15,
           triangle_classes={str(k):v for k,v in classes.items()},face_coface_bijections=[20,20])
    conjugations={tuple(listed.index(fmul(K,fmul(K,g,m),finv(K,g))) for m in listed) for g in PG}
    J=tuple((i+6)%12 for i in range(12))
    assert len(conjugations)==60 and J not in conjugations
    full=conjugations|{tuple(J[g[i]] for i in range(12)) for g in conjugations}
    assert len(full)==120
    ordered_edge_orbit={(g[0],g[1]) for g in conjugations}
    assert len(ordered_edge_orbit)==60
    d=[fsub(K,V[i],U) for i in [0,1,4]]
    cols=[[x[0],x[1],x[2]] for x in d]
    fdet3=0
    for perm in permutations(range(3)):
        parity=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))%2
        term=1
        for i,j in enumerate(perm):term=K.mul(term,cols[j][i])
        fdet3=K.sub(fdet3,term) if parity else K.add(fdet3,term)
    assert fdet3==1
    def Phi(p):
        v=U
        for c,dd in zip(p,d):v=fadd(K,v,fscale(K,K.evaluate(c,t=etap),dd))
        return v
    mapping=[listed.index(Phi(p)) for p in P]
    assert mapping==[0,1,2,5,3,10,6,7,8,11,9,4]
    for s in model['generators']:
        pp=tuple(P.index(apply(s,p+(ONE,))[:3]) for p in P)
        transported=[0]*12
        for i in range(12):transported[mapping[i]]=mapping[pp[i]]
        assert tuple(transported) in full-conjugations
    exchange=lambda m:fadd(K,tuple(K.mul(x,x) for x in m),fscale(K,eta,I))
    assert all(exchange(m) in S and exchange(exchange(m))==fadd(K,m,I) for m in S)
    assert all(ftrace(K,fmul(K,exchange(a),exchange(b)))==K.power(ftrace(K,fmul(K,a,b)),2)
               for a,b in product(S,repeat=2))
    assert {fadd(K,m,fscale(K,eta,I)) for m in S}=={m for m in H if fdet(K,m)==etap}
    record('F4_full_group_and_integral_frame',full_order=120,oriented_edges=60,
           frame_determinant=1,parameter='t=eta-prime',point_correspondence=mapping,
           semilinear_order=4,semilinear_square='antipodism')
    return K


def five_field_checks(P,edges,faces):
    K=Residue(5)
    points=[tuple(K.evaluate(x,t=2) for x in p) for p in P]
    c=(1,2,2)
    centered=[tuple((x-y)%5 for x,y in zip(p,c)) for p in points]
    def matrix(v):
        x,y,z=v
        return ((y-z)%5,x,(x+y+z)%5,(z-y)%5)
    S={matrix(v) for v in centered}
    nil={m for m in product(range(5),repeat=4) if ftrace(K,m)==0 and fdet(K,m)==0 and any(m)}
    assert len(S)==12 and len(nil)==24 and S|{fscale(K,2,m) for m in S}==nil
    assert not S&{fscale(K,2,m) for m in S}
    counts=Counter((a*a+b*d)%5 for a,b,d in product(range(5),repeat=3))
    assert counts=={0:25,1:30,2:20,3:20,4:30}
    dirs={projective(K,v) for v in product(range(5),repeat=3) if any(v)}
    classify=lambda v:0 if (v[0]*v[0]+v[1]*v[2])%5==0 else 1 if (v[0]*v[0]+v[1]*v[2])%5 in [1,4] else 2
    assert Counter(classify(v) for v in dirs)=={0:6,1:15,2:10}
    vertexdirs={projective(K,v) for v in centered}
    assert vertexdirs=={(0,1,1),(1,1,2),(1,1,4),(1,2,1),(1,2,2),(1,4,1)}
    ed={projective(K,tuple((points[i][j]-points[k][j])%5 for j in range(3))) for i,k in map(tuple,edges)}
    fd={projective(K,tuple(sum(centered[i][j] for i in f)%5 for j in range(3))) for f in faces}
    assert (len(vertexdirs),len(ed),len(fd))==(6,15,10)
    assert len(vertexdirs|ed|fd)==31
    conic={projective(K,((r*s)%5,-r*r%5,s*s%5)) for r,s in [(a,1) for a in range(5)]+[(1,0)]}
    assert len(conic)==6 and conic=={v for v in dirs if classify(v)==0}
    tangents={}
    for v in dirs:
        a,b,d=v
        tangents[v]=sum((2*r*s*a+s*s*b-r*r*d)%5==0 for r,s in [(a,1) for a in range(5)]+[(1,0)])
        assert tangents[v]=={0:1,1:2,2:0}[classify(v)]
    record('F5_conic_directions_and_tangents',vectors=125,nonzero_nilpotents=24,
           q_fibres=dict(counts),projective_directions=[6,15,10],
           tangent_counts={'isotropic':1,'square':2,'nonsquare':0})
    SL=[m for m in product(range(5),repeat=4) if fdet(K,m)==1]
    assert len(SL)==120
    N=(0,1,0,0)
    orbit={fmul(K,fmul(K,g,N),finv(K,g)) for g in SL}
    assert len(orbit)==12
    assert sum(fmul(K,g,N)==fmul(K,N,g) for g in SL)==10
    assert orbit in [S,{fscale(K,2,m) for m in S}]
    assert {fscale(K,4,m) for m in orbit}==orbit
    s,h=(1,1,0,1),(0,4,1,0)
    generated=fclosure(K,[s,h],2)
    assert len(generated)==120 and {projective(K,g) for g in generated}=={projective(K,g) for g in SL}
    assert len({projective(K,g) for g in SL})==60
    for a in range(5):
        t=(a,(-a*a-1)%5,1,-a%5)
        z=(1,-a%5,0,1)
        assert fmul(K,fmul(K,z,t),finv(K,z))==h
        assert ftrace(K,fmul(K,s,t))**2%5==fdet(K,fmul(K,s,t))
    record('F5_nilpotent_orbits_and_Faber_normalization',SL2_order=120,PSL2_order=60,
           nilpotent_orbit=12,centralizer=10,normalization_parameters=5)


def remaining_base_checks(models):
    for p in [2,3,5]:
        K=Residue(p,2)
        for name in [s[0] for s in MODELS if s[3]]:
            reduced={tuple(K.evaluate(x) for x in m) for m in models[name]['matrices']}
            assert len(reduced)==120
        record('golden_base_change_mod_'+str(p),ring_order=p*p,groups=6,each_group_order=120,
               nonreduced=(p==5))
    K=Residue(5,2);mu=K.evaluate(1+2*T)
    assert mu and K.mul(mu,mu)==0
    assert K.evaluate(T)!=K.evaluate(TP)
    assert K.evaluate((T+2)*(1-T))==1
    record('ramified_dual_number_parameters',mu_nonzero=True,mu_square=0,
           distinct_conjugate_parameters=True)
    F2=Residue(2)
    A=(1,1,1,0,1,1,0,1,0);B=(1,1,0,0,1,0,0,1,1)
    assert len(fclosure(F2,[A,B],3))==6
    cube=models['cube']
    mats={tuple(F2.evaluate(x,t=0) for x in m) for m in cube['matrices']}
    evens={tuple(F2.evaluate(x,t=0) for x in m) for m in cube['matrices'] if cube['depth'][m]%2==0}
    assert len(mats)==48 and len(evens)==24
    record('Ji_cube_comparison',angular_orientation_order=6,integral_orientation_order=24,
           integral_full_order=48,point_set_affine_group_order=8*(8-1)*(8-2)*(8-4))
    tested=0
    for p in [2,3,5,7,11,13]:
        K=Residue(p)
        for a in range(p):
            R=(0,(-1-a)%p,1,1,(1+a)%p,0,0,1,0)
            C=(0,-1%p,1,a)
            order=next(n for n in range(1,2*p*(p+1)+1) if fpow(K,R,n,3)==fidentity(3))
            if a==2%p:
                assert order==(4 if p==2 else p)
            elif a==(-2)%p:
                assert order==2*p
            else:
                corder=next(n for n in range(1,p+2) if fpow(K,C,n)==fidentity(2))
                assert order==corder
            tested+=1
    record('all_affine_rotation_order_branches',prime_fields=[2,3,5,7,11,13],parameters=tested)


def main():
    models={s[0]:integral_model(s) for s in MODELS}
    assert sum(r['unit_ideals'] for r in records)==9907
    record('all_nine_unit_ideal_total',unit_ideals=9907)
    scalar_and_order_checks()
    P,B,edges,coedges,faces,cofaces=golden_checks(models['icosahedron'])
    four_field_checks(models['icosahedron'],P)
    five_field_checks(P,edges,faces)
    remaining_base_checks(models)
    out={'independent':True,'writer_checker_imported':False,'records':records,
         'status':'PASS','record_count':len(records)}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    return models


if __name__=='__main__':
    main()
