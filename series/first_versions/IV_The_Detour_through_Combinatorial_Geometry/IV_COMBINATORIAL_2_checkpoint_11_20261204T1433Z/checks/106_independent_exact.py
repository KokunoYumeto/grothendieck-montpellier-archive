"""Independent exact audit of unit 106, authored by the non-writing reviewer.

This derives matrices from the displayed polynomials and uses fresh coordinate
bases.  It does not import the writers' certificates or treat examples as proofs.
"""
from itertools import combinations, product
from pathlib import Path
import json
import sympy as s

results = []

def zero(name, expression):
    entries = list(expression) if isinstance(expression, s.MatrixBase) else [expression]
    assert all(s.cancel(s.expand(e)) == 0 for e in entries), (name, expression)
    results.append({"check": name, "result": "PASS"})

x, y, z, a, b, t, w = s.symbols('x y z a b t w')
f = x*x + y*y - a*x*y - x-y
zero('plane: first affine reflection', f.subs({x:1-x+a*y}, simultaneous=True)-f)
zero('plane: exchange reflection', f.subs({x:y,y:x}, simultaneous=True)-f)
zero('plane: first edge scheme', f.subs({x:t,y:0})-t*(t-1))

# The source uses a non-standard column order; compute the actual determinant.
exponents = [4,0,3,1,2]
v = s.Matrix([[z**(i*j) for j in exponents] for i in [0,1,-1,2,-2]])
det = s.factor(v.det())
spectral = (z-1)**10*(z+1)**4*(z*z+1)*(z*z+z+1)**2/z**10
zero('spectral five-point determinant', det-spectral)
trace = z+1/z
zero('spectral determinant in trace coordinate', spectral-(trace-2)**5*(trace+2)**2*trace*(trace+1)**2)

# Recover the direct five-point rank conditions from an evaluation matrix.
pts=[(0,0),(1,0),(1+a,1),(a+a*a,1+a),(a**3+a*a-a,a*a+a)]
mon=[x*x-x,y*y-y,x*y]
evaluation=s.Matrix([[p.subs({x:X,y:Y}) for p in mon] for X,Y in pts])
minor_values=[s.factor(evaluation.extract(rows,[0,1,2]).det()) for rows in combinations(range(5),3)]
assert all(v==0 for v in minor_values)  # f gives one relation everywhere.
minors2=[s.factor(evaluation.extract(rows,cols).det()) for rows in combinations(range(5),2) for cols in combinations(range(3),2)]
assert s.factor(s.gcd_list(minors2)) == a*(a+1)**2
results.append({"check":"direct five-point maximal-minor gcd", "result":"PASS", "gcd":str(a*(a+1)**2)})
assert evaluation.subs(a,0).rank()==1 and evaluation.subs(a,-1).rank()==0
results.append({"check":"square and triangle interpolation rank drops", "result":"PASS"})

# Adapted homogeneous conic and its Veronese parametrization.
X,Y,Z,R,S,T,u,vv=s.symbols('X Y Z R S T u vv')
Q=X*X+Y*Y-trace*X*Y-Z*(X+Y)
adapt=s.Matrix([[1,1,0],[z,0,0],[0,1-z,1]])
new=adapt*s.Matrix([R,S,T])
zero('adapted conic polynomial',Q.subs({X:new[0],Y:new[1],Z:new[2]}, simultaneous=True)-(z*S*S-S*T-(1+z)*R*T))
zero('adapted basis determinant',adapt.det()+z)
param={R:z*u*u-u*vv,S:(1+z)*u*vv,T:(1+z)*vv*vv}
zero('parametrization lies on conic',(z*S*S-S*T-(1+z)*R*T).subs(param,simultaneous=True))

# Golden arithmetic is reduced in the integral quadratic algebra, not floats.
def gold(e):
    e=s.cancel(e)
    numerator,denominator=s.fraction(e)
    assert denominator==1 or denominator.is_Integer
    return s.rem(s.Poly(numerator,t),s.Poly(t*t+t-1,t)).as_expr()/denominator

conj=-1-t
goldpoints=[s.Matrix(p) for p in [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(conj,-conj,1),(0,-conj,1)]]
offset=s.Matrix([conj,1-conj,1-conj])
goldpoints += [offset-p for p in list(goldpoints)]
Phi=x*x+y*y+z*z-t*y*z+x*y+x*z-x-y-z
for i,p in enumerate(goldpoints):
    zero(f'golden vertex {i}',gold(Phi.subs(dict(zip((x,y,z),p)),simultaneous=True)))
gm=[x*x-x,y*y-y,z*z-z,y*z,x*z,x*y]
geval=s.Matrix([[gold(q.subs(dict(zip((x,y,z),p)),simultaneous=True)) for q in gm] for p in goldpoints])
kernel=s.Matrix([1,1,1,-t,1,1])
zero('golden interpolation kernel',(geval*kernel).applyfunc(gold))
unit_witness=None
for rows in combinations(range(4,12),5):
    d=gold(geval.extract(rows,[1,2,3,4,5]).det(method='domain-ge'))
    norm=gold(d*d.subs(t,conj))
    if norm in (1,-1):
        unit_witness={"rows":list(rows),"omitted_column":"x squared minus x","determinant":str(d),"norm":str(norm)}
        break
assert unit_witness is not None
results.append({"check":"golden interpolation unit minor over the integral ring","result":"PASS",**unit_witness})

c=(a+2)*(b+2)-2
PhiAB=x*x+y*y+z*z-c*y*z-b*x*(y+z)-x-y-z
H=s.hessian(PhiAB,(x,y,z))
F=PhiAB.subs({x:x/w,y:y/w,z:z/w},simultaneous=True)*w*w
F=s.expand(F)
K=s.hessian(F,(x,y,z,w))
zero('three-dimensional direction half-discriminant',H.det()/2+(a+2)*(b+2)**2*(a+b))
zero('three-dimensional compactification discriminant',K.det()-(a+2)*(a-2)*(b+2)**2)
o=s.Matrix([a,-1,-1])/(2*(a+b))
zero('three-dimensional centre equation',H*o-s.ones(3,1))
zero('three-dimensional centre value',PhiAB.subs(dict(zip((x,y,z),o)),simultaneous=True)-(2-a)/(4*(a+b)))

# Independently derive the two dual maps from the covector basis in each rank.
def D(weights):
    if not weights:return s.Integer(2)
    previous,current=s.Integer(1),s.Integer(2)
    for weight in weights:previous,current=current,s.expand(2*current-weight*previous)
    return current

for n in range(1,5):
    bs=s.symbols(f'b0:{n}')
    cs=[s.Integer(1)]
    for bi in bs:cs.append(s.expand(cs[-1]*bi))
    beta=cs[-1]
    matrix=s.zeros(n+2)
    matrix[0,1]=matrix[1,0]=-1
    for i,ci in enumerate(cs):matrix[i+1,i+1]=2*ci
    for i in range(n):matrix[i+1,i+2]=matrix[i+2,i+1]=-cs[i+1]
    basis=s.zeros(n+2)
    for i in range(n+1):
        basis[i,i]=1
        basis[i+1,i]=-2
        if i<n:basis[i+2,i]=bs[i]
    basis[n+1,n+1]=1
    assert basis.det()==1
    dual=basis.T.inv()
    central=dual[:,n+1]
    other=dual[:,n]
    rho=D(bs)
    sigmaR=D(bs[1:])
    sigmaL=D(bs[:-1])
    gamma=s.Integer(1) if n==1 else D(bs[1:-1])
    eta=s.zeros(n+2,1);eta[0]=1
    zero(f'rank {n+1}: centre coordinate',central[0]-rho)
    zero(f'rank {n+1}: marked polar column',matrix*central+sigmaR*eta)
    zero(f'rank {n+1}: continuant identity',sigmaL*sigmaR-beta-gamma*rho)
    target=s.zeros(n+2)
    for i in range(n+1):target[i+1,i]=-s.prod(bs[i:])
    target[:,n+1]=-other
    psiPrime=target*basis.inv()
    zero(f'rank {n+1}: dual symmetry',psiPrime-psiPrime.T)
    zero(f'rank {n+1}: dual composition',psiPrime*matrix-beta*s.eye(n+2)-gamma*central*eta.T)
    theta=sigmaR*psiPrime+gamma*central*central.T
    zero(f'rank {n+1}: left cleared inverse',theta*matrix-beta*sigmaR*s.eye(n+2))
    zero(f'rank {n+1}: right cleared inverse',matrix*theta-beta*sigmaR*s.eye(n+2))
    zero(f'rank {n+1}: cleared centre marking',theta*eta+beta*central)
    facet=gamma*central-sigmaR*other
    end=s.zeros(n+2,1);end[-1]=1
    zero(f'rank {n+1}: facet polar column',matrix*facet-beta*sigmaR*end)
    zero(f'rank {n+1}: facet height',facet[0]+beta)
    zero(f'rank {n+1}: facet norm',(facet.T*matrix*facet)[0]/2-beta*sigmaR*gamma/2)
    direction=matrix[1:,1:]
    B=s.prod(cs)
    zero(f'rank {n+1}: direction determinant',direction.det()-B*rho)
    zero(f'rank {n+1}: envelope determinant',matrix.det()+B*sigmaR)

# Exhaustive geometric points of the small-characteristic plane models.
finite=[]
for p in (2,3,5,7):
    projective=[]
    for vec in product(range(p),repeat=3):
        if vec==(0,0,0):continue
        first=next(v for v in vec if v)
        if first==1:projective.append(vec)
    for alpha in range(p):
        singular=[]
        for xx,yy,zz in projective:
            q=(xx*xx+yy*yy-alpha*xx*yy-zz*(xx+yy))%p
            grad=((2*xx-alpha*yy-zz)%p,(2*yy-alpha*xx-zz)%p,(-xx-yy)%p)
            if q==0 and grad==(0,0,0):singular.append((xx,yy,zz))
        centres=[(xx,yy) for xx,yy in product(range(p),repeat=2) if (2*xx-alpha*yy-1)%p==0 and (2*yy-alpha*xx-1)%p==0]
        assert bool(singular)==((alpha+2)%p==0)
        detH=(4-alpha*alpha)%p
        if detH:assert len(centres)==1
        elif p!=2 and (alpha+2)%p==0:assert len(centres)==p
        else:assert not centres
        finite.append({"prime":p,"alpha":alpha,"singular_projective_points":len(singular),"centres":len(centres)})
results.append({"check":"plane projective singularity and centre census","result":"PASS","models":len(finite)})

# A concrete orthogonal basis checks the scalar retained in the class formula.
b0,b1=s.symbols('b0 b1')
HQ=s.Matrix([[2,-b0,0],[-b0,2*b0,-b0*b1],[0,-b0*b1,2*b0*b1]])
change=s.Matrix([[1,0,b0],[0,0,2],[0,1,1]])
zero('ternary orthogonal diagonalization',change.T*HQ*change-2*s.diag(1,b0*b1,b0*(4-b0-b1)))
zero('ternary basis determinant',change.det()+2)

# Tame tilings over a ring with zero divisors, generated by unimodular paths.
def path(seq,mod):
    out=[(1,0),(0,1)]
    for e in seq:
        out.append(tuple((e*out[-1][j]-out[-2][j])%mod for j in (0,1)))
    return out
def det2(u,v,mod):return (u[0]*v[1]-u[1]*v[0])%mod
tiling_count=0
for seq1,seq2 in [([0,2,0,3,1],[2,0,2,0,3]),([1,1,1,1,1],[3,2,1,0,2])]:
    U,V=path(seq1,4),path(seq2,4)
    M=s.Matrix([[det2(u,v,4) for v in V] for u in U])
    for i in range(M.rows-1):
        for j in range(M.cols-1):assert M[i:i+2,j:j+2].det()%4==1;tiling_count+=1
    for i in range(M.rows-2):
        for j in range(M.cols-2):assert M[i:i+3,j:j+3].det()%4==0;tiling_count+=1
results.append({"check":"determinant tilings over Z/4","result":"PASS","checked_minors":tiling_count})

report={"unit":"106","auditor":"root, different from all three contributing writers","status":"PASS","checks":results,"finite_models":finite}
destination=Path(__file__).with_suffix('.json')
destination.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({"status":"PASS","checks":len(results),"finite_models":len(finite),"tiling_minors":tiling_count,"report":str(destination)}))
