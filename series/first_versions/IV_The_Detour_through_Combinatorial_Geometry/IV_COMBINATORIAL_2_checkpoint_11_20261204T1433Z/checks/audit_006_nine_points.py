"""Independent exact checks for unit006, written by read_maps."""
from itertools import product, combinations
from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import json
import sympy as sp

report={}
pts=list(product(range(3),repeat=2))
idx={p:i for i,p in enumerate(pts)}
classes=[[] for _ in range(4)]
for r in range(3):
    classes[0].append(frozenset(i for i,(a,b) in enumerate(pts) if a==r))
    classes[1].append(frozenset(i for i,(a,b) in enumerate(pts) if b==r))
    classes[2].append(frozenset(i for i,(a,b) in enumerate(pts) if (b-a)%3==r))
    classes[3].append(frozenset(i for i,(a,b) in enumerate(pts) if (b+a)%3==r))
lines=set(sum(classes,[]))
assert len(lines)==12 and all(len(l)==3 for l in lines)
assert all(sum(set(p)<=l for l in lines)==1 for p in combinations(range(9),2))
assert all(sum(i in l for l in lines)==4 for i in range(9))
assert [l-{idx[(1,2)]} for l in [classes[0][1],classes[1][2],classes[2][1],classes[3][0]]]==[
    frozenset(idx[p] for p in c) for c in [[(1,0),(1,1)],[(0,2),(2,2)],[(0,1),(2,0)],[(0,0),(2,1)]]]

E=[frozenset((i,j) for j in range(3)) for i in range(4)]
D={frozenset(((0,a),(1,b),(2,(b-a)%3),(3,(b+a)%3))) for a,b in pts}
assert len(D)==9 and all(len(a&b)==1 for a,b in combinations(D,2))
for i,j in combinations(range(4),2):
    for a in E[i]:
        for b in E[j]:assert sum(a in d and b in d for d in D)==1
assert all(sum(e in d for d in D)==3 for e in set.union(*map(set,E)))
C={E[i]|{b} for i,j in combinations(range(4),2) for b in E[j]}
assert len(C)==18 and all(len(c)==4 for c in C)
for i,j in combinations(range(4),2):
    for a in E[i]:
        for b in E[j]:assert sum(a in c and b in c for c in C)==1
assert all(sorted(len(c&e) for e in E)==[0,0,1,3] for c in C)
report['affine_and_dual']='12lines;unique36point-pairs;four directions;all6transversal projections;9dual blocks and18weakened-condition blocks checked'

def norm3(v):
    a=next(x for x in v if x%3)
    return tuple(x*pow(a,-1,3)%3 for x in v)
PG={norm3(v) for v in product(range(3),repeat=3) if any(v)}
PG=list(sorted(PG));assert len(PG)==13
PL=[frozenset(i for i,p in enumerate(PG) if sum(a*b for a,b in zip(n,p))%3==0) for n in PG]
assert len(set(PL))==13 and all(len(l)==4 for l in PL)
assert all(len(a&b)==1 for a,b in combinations(PL,2))
assert all(sum(set(p)<=l for l in PL)==1 for p in combinations(range(13),2))
dualpoint={}
for i,n in enumerate([(1,0),(0,1),(-1,1),(1,1)]):
    for c in range(3):dualpoint[(i,c)]=norm3((*n,-c))
assert set(dualpoint.values())==set(PG)-{(0,0,1)}
for a,b in pts:
    d=frozenset(((0,a),(1,b),(2,(b-a)%3),(3,(b+a)%3)))
    assert {dualpoint[e] for e in d}=={p for p in PG if (a*p[0]+b*p[1]+p[2])%3==0}
report['projective_completion']='13points13lines;all78joins and78meets;coordinate dual map and missing point[0:0:1] checked'

def compose(g,h):return tuple(g[h[i]] for i in range(len(g)))
def inverse(g):return tuple(g.index(i) for i in range(len(g)))
def closure(gens,n):
    one=tuple(range(n));out={one};todo=[one]
    while todo:
        g=todo.pop()
        for h in gens:
            k=compose(g,h)
            if k not in out:out.add(k);todo.append(k)
    return out
def order(g):
    one=tuple(range(len(g)));h=g;k=1
    while h!=one:h=compose(h,g);k+=1
    return k
def cyclelengths(g):
    todo=set(range(len(g)));lens=[]
    while todo:
        i=min(todo);j=g[i];c={i}
        while j!=i:c.add(j);j=g[j]
        todo-=c;lens.append(len(c))
    return sorted(lens)
dirs=[(1,0),(0,1),(1,1),(1,2)]
GL=[a for a in product(range(3),repeat=4) if (a[0]*a[3]-a[1]*a[2])%3]
assert len(GL)==48
aff={};direction={}
for a,b,c,d in GL:
    dg=tuple(dirs.index(norm3((a*x+b*y,c*x+d*y))) for x,y in dirs)
    for u,v in pts:
        g=tuple(idx[((a*x+b*y+u)%3,(c*x+d*y+v)%3)] for x,y in pts)
        aff[g]=(a,b,c,d,u,v);direction[g]=dg
        assert {frozenset(g[i] for i in l) for l in lines}==lines
assert len(aff)==432 and len(set(direction.values()))==24
kernel={g for g in aff if direction[g]==tuple(range(4))}
assert len(kernel)==18
lifts=[g for g in aff if cyclelengths(direction[g])==[2,2]]
assert len(lifts)==54 and all(order(g)==4 for g in lifts)
partitions={frozenset((frozenset(a),frozenset(set(range(4))-set(a)))) for a in combinations(range(4),2)}
translations={g for g,A in aff.items() if A[:4]==(1,0,0,1)}
assert len(translations)==9
for p in partitions:
    H={g for g in aff if frozenset(frozenset(direction[g][i] for i in a) for a in p)==p}
    assert len(H)==144 and translations<=H
    assert {g for g in H if order(g)==3}==translations-{tuple(range(9))}
report['affine_group']='48linear parts;432affine symmetries;24direction permutations;kernel18;all54double-transposition lifts have order4;three square stabilizers144 with common unique Sylow3 group9'

@dataclass(frozen=True)
class Eisenstein:
    a:Fraction=Fraction(0)
    b:Fraction=Fraction(0)
    def __post_init__(self):
        object.__setattr__(self,'a',Fraction(self.a));object.__setattr__(self,'b',Fraction(self.b))
    @staticmethod
    def coerce(x):return x if isinstance(x,Eisenstein) else Eisenstein(x)
    def __add__(self,o):
        o=self.coerce(o);return Eisenstein(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return Eisenstein(-self.a,-self.b)
    def __sub__(self,o):return self+-self.coerce(o)
    def __rsub__(self,o):return self.coerce(o)+-self
    def __mul__(self,o):
        o=self.coerce(o)
        return Eisenstein(self.a*o.a-self.b*o.b,self.a*o.b+self.b*o.a-self.b*o.b)
    __rmul__=__mul__
    def inv(self):
        n=self.a*self.a-self.a*self.b+self.b*self.b
        assert n
        return Eisenstein((self.a-self.b)/n,-self.b/n)
    def __truediv__(self,o):return self*self.coerce(o).inv()
    def __pow__(self,n):
        out=Eisenstein(1)
        for _ in range(n):out=out*self
        return out
    def __bool__(self):return bool(self.a or self.b)

F=Eisenstein;eps=F(0,1)
def pn(v):
    v=tuple(map(F.coerce,v));a=next(x for x in v if x)
    return tuple(x/a for x in v)
base=[pn(v) for j in range(3) for v in [(0,1,-eps**j),(1,0,-eps**j),(1,-eps**j,0)]]
assert len(set(base))==9
matp=((0,1,0),(0,0,1),(1,0,0))
matd=((1,0,0),(0,eps,0),(0,0,eps**2))
matq=((1,0,0),(0,eps,0),(0,0,eps))
matf=((1,1,1),(1,eps,eps**2),(1,eps**2,eps))
def act(A,v):return pn(tuple(sum(a*x for a,x in zip(row,v)) for row in A))
def permutation(A):return tuple(base.index(act(A,v)) for v in base)
p,d,q,f=map(permutation,[matp,matd,matq,matf])
N=closure([p,d],9);H=closure([q,f],9);G=closure([p,d,q,f],9)
assert len(N)==9 and len(H)==24 and len(G)==216
assert q[0]==0 and f[0]==0 and len({g[0] for g in N})==9
def power(g,n):
    out=tuple(range(len(g)))
    for _ in range(n):out=compose(out,g)
    return out
translation={(a,b):compose(power(p,a),power(d,b)) for a,b in pts}
for a,b in pts:
    assert compose(compose(f,translation[(a,b)]),inverse(f))==translation[(b,(-a)%3)]
    assert compose(compose(q,translation[(a,b)]),inverse(q))==translation[(a,(a+b)%3)]
assert compose(f,f)==permutation(((1,0,0),(0,0,1),(0,1,0)))
coord={g[0]:ab for ab,g in translation.items()}
assert len(coord)==9
for g in G:
    u,v=coord[g[0]]
    x,y=coord[g[translation[(1,0)][0]]]
    z,w=coord[g[translation[(0,1)][0]]]
    assert ((x-u)*(w-v)-(z-u)*(y-v))%3==1

complex_classes=[]
complex_classes.append([pn(v) for v in [(1,0,0),(0,1,0),(0,0,1)]])
for k in range(3):
    complex_classes.append([pn((1,eps**j,eps**((2*j+k)%3))) for j in range(3)])
# The k-twisted third coefficient is the substitution z -> eps^k z.
clines=[frozenset(i for i,v in enumerate(base) if not sum(a*x for a,x in zip(n,v)))
        for ns in complex_classes for n in ns]
assert len(set(clines))==12 and all(len(l)==3 for l in clines)
assert all(sum(set(pair)<=l for l in clines)==1 for pair in combinations(range(9),2))
identified={frozenset(idx[coord[i]] for i in l) for l in clines}
assert identified==lines
cclasses=[frozenset(clines[3*i:3*i+3]) for i in range(4)]
pencil={g:tuple(cclasses.index(frozenset(frozenset(g[j] for j in l) for l in c)) for c in cclasses) for g in G}
assert len(set(pencil.values()))==12
assert sum(v==tuple(range(4)) for v in pencil.values())==18
assert cyclelengths(pencil[q])==[1,3] and cyclelengths(pencil[f])==[2,2]
report['hesse_exact_actions']='Q(eps)matrix action:9base points;12lines;four triangles;N9,H24,G216;both conjugation formulas and f²pass;all216linear parts have determinant1;12pencil permutations with kernel18'

def fieldrank(rows):
    rows=[list(map(F.coerce,row)) for row in rows];r=0
    for c in range(len(rows[0])):
        piv=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if piv is None:continue
        rows[r],rows[piv]=rows[piv],rows[r]
        a=rows[r][c];rows[r]=[x/a for x in rows[r]]
        for i in range(len(rows)):
            if i==r:continue
            a=rows[i][c];rows[i]=[x-a*y for x,y in zip(rows[i],rows[r])]
        r+=1
    return r
exps=[(a,b,3-a-b) for a in range(4) for b in range(4-a)]
evals=[[v[0]**a*v[1]**b*v[2]**c for a,b,c in exps] for v in base]
assert fieldrank(evals)==8
assert all(sum(v[i]**3 for i in range(3))==F(0) and v[0]*v[1]*v[2]==F(0) for v in base)
report['pencil_dimension']='Evaluation of10cubic monomials on9base points has rank8;the vanishing cubic space is exactly the2dimensional pencil spanned by S,P'

x,y,z,t,e=sp.symbols('x y z t e')
S=x**3+y**3+z**3;P=x*y*z;Ft=S-3*t*P
def red(expr):return sp.Poly(sp.expand(expr),e).rem(sp.Poly(e**2+e+1,e)).as_expr().expand()
for k in range(3):
    factors=sp.prod(x+e**j*y+e**(2*j+k)*z for j in range(3))
    assert red(factors-(S-3*e**k*P))==0
hess=sp.det(sp.hessian(Ft,(x,y,z)))
assert sp.expand(hess-54*((4-t**3)*P-t**2*S))==0
assert sp.expand(hess-216*(1-t**3)*P+54*t**2*Ft)==0
qv=(x,e*y,e*z)
fv=(x+y+z,x+e*y+e**2*z,x+e**2*y+e*z)
qS=sum(a**3 for a in qv);qP=sp.prod(qv)
fS=sum(a**3 for a in fv);fP=sp.prod(fv)
assert red(qS-S)==0 and red(qP-e**2*P)==0
assert red(qS-3*e*t*qP-Ft)==0
assert red(fS-3*S-18*P)==0 and red(fP-S+3*P)==0
assert red((t-1)*fS-3*(t+2)*fP+9*Ft)==0
lam=(eps**2-F(1))/(eps-F(1))
assert lam*lam-lam+F(1)==F(0)
report['hesse_polynomials']='All3triangle factorizations;Hessian determinant and restriction;fiber actions q:t→eps*t and f:t→(t+2)/(t−1);equianharmonic cross-ratio relation pass'

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'status':'PASS','checks':report},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':report},indent=2))
