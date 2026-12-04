"""Exact finite examples for unit006, with independent coordinate constructions.

These are ordinary mathematical computations, not proof-assistant certificates.
The accompanying chapter supplies the incidence, group and geometric arguments.
"""
from itertools import product, combinations
from collections import deque
from fractions import Fraction as Q
from pathlib import Path
import json
import sympy as sp

P=list(product(range(3),repeat=2)); pos={v:i for i,v in enumerate(P)}
lines=[]
for kind in range(4):
    for t in range(3):
        lines.append(frozenset(i for i,(a,b) in enumerate(P)
            if (a,b,b-a,b+a)[kind]%3==t))
assert len(set(lines))==12 and all(len(L)==3 for L in lines)
assert all(sum({a,b}<=L for L in lines)==1 for a,b in combinations(range(9),2))
assert all(sum(a in L for L in lines)==4 for a in range(9))
dual=[frozenset((j,t) for j in range(4) for t in range(3)
                 if i in lines[3*j+t]) for i in range(9)]
assert all(len(D)==4 for D in dual)
assert all(len(A&B)==1 for A,B in combinations(dual,2))
classes=[frozenset((i,t) for t in range(3)) for i in range(4)]
crosspairs=[frozenset((a,b)) for i,j in combinations(range(4),2)
            for a in classes[i] for b in classes[j]]
assert len(crosspairs)==54
assert all(sum(pair<=D for D in dual)==1 for pair in crosspairs)
counter=[classes[i]|{b} for i,j in combinations(range(4),2) for b in classes[j]]
assert len(set(counter))==18 and all(len(C)==4 for C in counter)
assert all(sum(pair<=C for C in counter)==1 for pair in crosspairs)
inf=('infinity',0)
projpoints=[(i,t) for i in range(4) for t in range(3)]+[inf]
projlines=dual+[C|{inf} for C in classes]
assert len(projlines)==len(projpoints)==13
assert all(len(L)==4 for L in projlines)
assert all(len(A&B)==1 for A,B in combinations(projlines,2))
assert all(sum({a,b}<=L for L in projlines)==1 for a,b in combinations(projpoints,2))

def norm3(v):
    a=next(x for x in v if x%3)
    return tuple((x*pow(a,-1,3))%3 for x in v)
dirs=sorted({norm3(v) for v in P if v!=(0,0)})
dm={v:i for i,v in enumerate(dirs)}
GL=[(a,b,c,d) for a,b,c,d in product(range(3),repeat=4) if (a*d-b*c)%3]
assert len(GL)==48
def act(A,v):
    a,b,c,d=A; x,y=v
    return ((a*x+b*y)%3,(c*x+d*y)%3)
def comp(p,q):return tuple(p[q[i]] for i in range(len(p)))
def order(p):
    v=tuple(range(len(p)))
    for n in range(1,1000):
        v=comp(p,v)
        if v==tuple(range(len(p))):return n
    raise AssertionError('Order limit')
aff=[]; direction_images=set(); kernel=[]; double_lifts=[]
for A in GL:
    di=tuple(dm[norm3(act(A,v))] for v in dirs)
    direction_images.add(di)
    for w in P:
        per=tuple(pos[tuple((r+s)%3 for r,s in zip(act(A,v),w))] for v in P)
        assert {frozenset(per[i] for i in L) for L in lines}==set(lines)
        aff.append(per)
        if di==tuple(range(4)):kernel.append(per)
        if order(di)==2 and all(di[i]!=i for i in range(4)):
            double_lifts.append(per); assert order(per)==4
assert len(set(aff))==432 and len(direction_images)==24 and len(kernel)==18
assert len(double_lifts)==54
squares=[frozenset((frozenset((0,j)),frozenset(set(range(4))-{0,j}))) for j in (1,2,3)]
assert all(sum(frozenset(frozenset(g[i] for i in pair) for pair in sq)==sq
               for g in direction_images)==8 for sq in squares)

# Q(epsilon), epsilon^2+epsilon+1=0, represented as ordered rational pairs.
def e(a,b=0):return (Q(a),Q(b))
Z=e(0); one=e(1); eps=e(0,1); eps2=e(-1,-1)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def mul(a,b):
    x,y=a;u,v=b
    return (x*u-y*v,x*v+y*u-y*v)
def inv(a):
    x,y=a; n=x*x-x*y+y*y
    assert n
    return ((x-y)/n,-y/n)
def esum(xs):
    r=Z
    for v in xs:r=add(r,v)
    return r
def normalize(v):
    a=next(x for x in v if x!=Z)
    return tuple(mul(x,inv(a)) for x in v)
def mv(A,v):return normalize(tuple(esum(mul(a,b) for a,b in zip(row,v)) for row in A))
def det3(A):
    terms=[]
    for cols,sgn in [((0,1,2),1),((1,2,0),1),((2,0,1),1),
                     ((2,1,0),-1),((1,0,2),-1),((0,2,1),-1)]:
        t=mul(mul(A[0][cols[0]],A[1][cols[1]]),A[2][cols[2]])
        terms.append(t if sgn==1 else neg(t))
    return esum(terms)
B=[]
for t in (one,eps,eps2):
    B.extend([normalize((Z,one,neg(t))),normalize((one,Z,neg(t))),normalize((one,neg(t),Z))])
assert len(set(B))==9
complex_lines=[frozenset(c) for c in combinations(range(9),3) if det3([B[i] for i in c])==Z]
assert len(complex_lines)==12
assert all(sum({a,b}<=L for L in complex_lines)==1 for a,b in combinations(range(9),2))
pmat=((Z,one,Z),(Z,Z,one),(one,Z,Z))
dmat=((one,Z,Z),(Z,eps,Z),(Z,Z,eps2))
qmat=((one,Z,Z),(Z,eps,Z),(Z,Z,eps))
fmat=((one,one,one),(one,eps,eps2),(one,eps2,eps))
gens=[tuple(B.index(mv(A,v)) for v in B) for A in (pmat,dmat,qmat,fmat)]
assert all({frozenset(g[i] for i in L) for L in complex_lines}==set(complex_lines) for g in gens)
ident=tuple(range(9)); group={ident}; todo=deque([ident])
while todo:
    h=todo.popleft()
    for g in gens:
        k=comp(g,h)
        if k not in group:group.add(k);todo.append(k)
assert len(group)==216
O=B.index(normalize((Z,one,e(-1))))
assert gens[2][O]==gens[3][O]==O
assert sum(g[O]==O for g in group)==24
def ppow(p,n):
    r=ident
    for _ in range(n):r=comp(p,r)
    return r
p,d,q,f=gens
coords={(a,b):comp(ppow(p,a),ppow(d,b))[O] for a,b in P}
assert len(set(coords.values()))==9
assert all(f[coords[a,b]]==coords[b%3,(-a)%3] for a,b in P)
assert all(q[coords[a,b]]==coords[a,(a+b)%3] for a,b in P)

x,y,z,t,u=sp.symbols('x y z t u')
F=x**3+y**3+z**3-3*t*x*y*z
hess=sp.det(sp.hessian(F,(x,y,z)))
assert sp.expand(hess-54*((4-t**3)*x*y*z-t**2*(x**3+y**3+z**3)))==0
factor=(x+y+z)*(x+u*y+u**2*z)*(x+u**2*y+u*z)
assert sp.rem(sp.expand(factor-(x**3+y**3+z**3-3*x*y*z)),u**2+u+1,u)==0
report=dict(affine_points=9,affine_lines=12,point_pairs=36,cross_class_pairs=54,
 transversal_blocks=len(dual),counterexample_blocks=len(counter),projective_points=13,
 projective_lines=13,affine_automorphisms=432,direction_image=24,direction_kernel=18,
 double_transposition_lifts_of_order_four=54,square_stabilizer=144,
 complex_collinear_triples=12,projective_hessian_group=len(group),
 hessian_point_stabilizer=24,conjugation_generators_verified=True,
 hessian_determinant_verified=True,cubic_factorization_verified=True)
out=Path(__file__).with_suffix('.json');out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
