"""Independent algebraic controls for the planar part of unit106.

The prose carries the general proofs. These checks use raw coefficient
pullbacks, projective-point enumeration, and symbolic matrix identities.
They do not manufacture reading, treatment, or mathematical-prose rows.
"""
from itertools import product
from pathlib import Path
import json
import sympy as sp

a,z,x,y,t,r,s,w,A,B=sp.symbols("a z x y t r s w A B")
f=x*x+y*y-a*x*y-x-y
q=x*x+y*y-a*x*y
assert sp.expand(f.subs({x:1-x+a*y}, simultaneous=True)-f)==0
assert sp.expand(f.subs({x:y,y:x}, simultaneous=True)-f)==0
px,py=sp.symbols("px py")
general=px*(x*x+y*y)+py*x*y+A*(x+y)+B
raw=sp.expand(general.subs({x:1-x+a*y},simultaneous=True)-general)
assert sp.expand(raw-(1-2*x+a*y)*(px+A+(a*px+py)*y))==0

points=[(0,0),(1,0),(0,1),(1+a,1),(1,1+a)]
evaluation=sp.Matrix([[1,X,Y,X*X,X*Y,Y*Y] for X,Y in points])
minors=[sp.factor(evaluation[:,[j for j in range(6) if j!=i]].det())
        for i in range(6)]
assert sp.factor(sp.gcd_list(minors))==a*(a+1)**2
spectral=sp.Matrix([[z**(2*i),z**(-2*i),z**i,z**(-i),1]
                    for i in [0,1,-1,2,-2]])
determinant=sp.factor(spectral.det())
expected=(z-1)**10*(z+1)**4*(z*z+1)*(z*z+z+1)**2/z**10
assert sp.factor(determinant-expected)==0
assert sp.factor(determinant-((a-2)**5*(a+2)**2*a*(a+1)**2)
                 .subs(a,z+1/z))==0
polar=sp.Matrix([[2,-a],[-a,2]])
hom_polar=sp.Matrix([[2,-a,-1],[-a,2,-1],[-1,-1,0]])
assert sp.expand(polar.det()-(4-a*a))==0
assert sp.expand(hom_polar.det()+2*(a+2))==0

basis=sp.Matrix([[1,1,0],[z,0,0],[0,1-z,1]])
assert basis.det()==-z
inverse=sp.Matrix([[0,1/z,0],[1,-1/z,0],[z-1,1/z-1,1]])
assert (basis*inverse-sp.eye(3)).applyfunc(sp.simplify)==sp.zeros(3)
X,Y,Z=basis*sp.Matrix([r,s,w])
adapted=sp.expand(X*X+Y*Y-(z+1/z)*X*Y-X*Z-Y*Z)
assert sp.factor(adapted-(z*s*s-s*w-(1+z)*r*w))==0
param={r:z*A*A-A*B,s:(1+z)*A*B,w:(1+z)*B*B}
assert sp.expand(adapted.subs(param,simultaneous=True))==0
tangent=hom_polar.subs(a,z+1/z)*sp.Matrix([1,z,0])
assert all(sp.simplify(u-v)==0 for u,v in zip(
    tangent,[1-z*z,z-1/z,-1-z]))

orbit={0:(sp.Integer(0),sp.Integer(0))}
for i in range(1,10):
    X,Y=orbit[i-1];orbit[i]=(sp.expand(1+a*X-Y),X)
for i in range(-1,-6,-1):
    X,Y=orbit[i+1];orbit[i]=(Y,sp.expand(1+a*Y-X))
edge_count=0
for i in range(-5,9):
    X,Y=orbit[i];V,W=orbit[i+1]
    assert sp.expand(f.subs({x:X+t*(V-X),y:Y+t*(W-Y)},
                            simultaneous=True)-t*(t-1))==0
    edge_count+=1

u0,u1,u2,u3,v0,v1,v2,v3=sp.symbols("u0:4 v0:4")
M=sp.Matrix([[u0,u1],[u2,u3]])
N=sp.Matrix([[v0,v1],[v2,v3]])
assert sp.expand((M+N).det()-M.det()-N.det()
                 -sp.trace(M)*sp.trace(N)+sp.trace(M*N))==0
nil=sp.Matrix([[-A*B,A*A],[-B*B,A*B]])
assert nil*nil==sp.zeros(2)

class Ring:
    def __init__(self,n,kind="mod"):
        self.n,self.kind=n,kind
        self.name=f"Z/{n}" if kind=="mod" else kind
    def add(self,x,y):
        return (x+y)%self.n if self.kind=="mod" else x^y
    def neg(self,x):
        return (-x)%self.n if self.kind=="mod" else x
    def sub(self,x,y):
        return self.add(x,self.neg(y))
    def mul(self,x,y):
        if self.kind=="mod":return x*y%self.n
        out=0
        for j in range(2):
            if (y>>j)&1:out^=x<<j
        if out&4:out^=7 if self.kind=="F4" else 4
        return out
    def inv(self,x):
        return next(y for y in range(self.n) if self.mul(x,y)==1)
    def total(self,seq):
        out=0
        for x in seq:out=self.add(out,x)
        return out
    def dot(self,u,v):
        return self.total(self.mul(x,y) for x,y in zip(u,v))

coefficient_cases=0
for R in [Ring(2),Ring(3),Ring(4),Ring(4,"F4"),Ring(4,"F2eps")]:
    one=1;minus=R.neg(1);two=R.add(1,1)
    for alpha in range(R.n):
        # Raw substitution matrices on 1,x,y,x^2,xy,y^2.
        cols=[
          [1,0,0,0,0,0],[1,minus,alpha,0,0,0],
          [0,0,1,0,0,0],
          [1,R.neg(two),R.mul(two,alpha),1,
             R.neg(R.mul(two,alpha)),R.mul(alpha,alpha)],
          [0,0,1,0,minus,alpha],[0,0,0,0,0,1]]
        rows=list(zip(*cols))
        for c in product(range(R.n),repeat=6):
            strict=tuple(R.dot(row,c) for row in rows)==c and (
                c[0],c[2],c[1],c[5],c[4],c[3])==c
            scalar=c[3]
            predicted=c==(c[0],R.neg(scalar),R.neg(scalar),scalar,
                           R.neg(R.mul(alpha,scalar)),scalar)
            assert strict==predicted,(R.name,alpha,c)
            coefficient_cases+=1

def projective(R,dim):
    seen=set()
    for v in product(range(R.n),repeat=dim+1):
        if not any(v):continue
        first=next(x for x in v if x)
        inv=R.inv(first)
        seen.add(tuple(R.mul(inv,x) for x in v))
    return sorted(seen)

def Q(R,alpha,v):
    X,Y,Z=v
    return R.total([R.mul(X,X),R.mul(Y,Y),
                    R.neg(R.mul(alpha,R.mul(X,Y))),
                    R.neg(R.mul(X,Z)),R.neg(R.mul(Y,Z))])

field_models=param_models=nilpotent_models=0
for R in [Ring(p) for p in [2,3,5,7,11,13]]+[Ring(4,"F4")]:
    p1=projective(R,1);p2=projective(R,2);two=R.add(1,1)
    for alpha in range(R.n):
        conic=[v for v in p2 if Q(R,alpha,v)==0]
        singular=[]
        for X,Y,Z in conic:
            grad=[R.sub(R.sub(R.mul(two,X),R.mul(alpha,Y)),Z),
                  R.sub(R.sub(R.mul(two,Y),R.mul(alpha,X)),Z),
                  R.neg(R.add(X,Y))]
            if not any(grad):singular.append((X,Y,Z))
        assert bool(singular)==(alpha==R.neg(two))
        centers=[(X,Y) for X,Y in product(range(R.n),repeat=2)
                 if R.sub(R.mul(two,X),R.mul(alpha,Y))==1
                 and R.sub(R.mul(two,Y),R.mul(alpha,X))==1]
        if two==0:
            expected_count=0 if alpha==0 else 1
        elif alpha==two:
            expected_count=0
        elif alpha==R.neg(two):
            expected_count=R.n
        else:expected_count=1
        assert len(centers)==expected_count
        field_models+=1
    for zz in range(1,R.n):
        if R.add(1,zz)==0:continue
        alpha=R.add(zz,R.inv(zz));out=set()
        for aa,bb in p1:
            rr=R.sub(R.mul(zz,R.mul(aa,aa)),R.mul(aa,bb))
            ss=R.mul(R.add(1,zz),R.mul(aa,bb))
            tt=R.mul(R.add(1,zz),R.mul(bb,bb))
            vec=[R.add(rr,ss),R.mul(zz,rr),
                 R.add(R.mul(R.sub(1,zz),ss),tt)]
            scale=R.inv(next(x for x in vec if x))
            out.add(tuple(R.mul(scale,x) for x in vec))
        target={v for v in p2 if Q(R,alpha,v)==0}
        assert len(out)==R.n+1 and out==target
        param_models+=1
    out=set()
    for ss,tt in p1:
        vec=[R.neg(R.mul(ss,tt)),R.mul(ss,ss),R.neg(R.mul(tt,tt))]
        scale=R.inv(next(x for x in vec if x))
        out.add(tuple(R.mul(scale,x) for x in vec))
    target={v for v in p2 if R.add(R.mul(v[0],v[0]),R.mul(v[1],v[2]))==0}
    assert out==target and len(out)==R.n+1
    nilpotent_models+=1

for alpha,expected in [
 (0,[(0,0),(1,0),(1,1),(0,1)]),
 (1,[(0,0),(1,0),(2,1),(2,2),(1,2),(0,1)]),
 (2,[(0,0),(1,0),(3,1),(1,3),(0,1)])]:
    out=[];v=(0,0)
    while v not in out:
        out.append(v);v=((1+alpha*v[0]-v[1])%5,v[0])
    assert out==expected and v==(0,0)
    assert set(out)=={(X,Y) for X,Y in product(range(5),repeat=2)
                     if (X*X+Y*Y-alpha*X*Y-X-Y)%5==0}

report={
 "status":"PASS",
 "raw_coefficient_cases":coefficient_cases,
 "projective_singularity_and_center_models":field_models,
 "projective_parametrizations":param_models,
 "nilpotent_conic_fields":nilpotent_models,
 "symbolic_edge_identities":edge_count,
 "five_point_minors":[str(x) for x in minors],
 "spectral_minor":str(determinant),
 "symbolic_checks":["strict invariance factorization","five-point minor ideal",
   "spectral Vandermonde factorization and trace conversion",
   "binary and ternary polar determinants","adapted basis and inverse",
   "tangent coefficients","adapted conic and degree-two parametrization",
   "determinant polarization","rank-one nilpotent matrix square"],
 "finite_field_examples":"All three F5 orbit lists equal the entire affine conic.",
 "scope":"Controls of the written proofs; no full theorem is inferred from enumeration."
}
output=Path(__file__).with_suffix(".json")
output.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
