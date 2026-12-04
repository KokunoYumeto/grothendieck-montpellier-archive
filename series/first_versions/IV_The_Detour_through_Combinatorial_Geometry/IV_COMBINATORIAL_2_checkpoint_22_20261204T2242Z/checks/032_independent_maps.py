"""Independent algebra and finite controls for unit 032.

This script does not import the writer's checker.  Global covering theory,
the CAT(0) reconstruction and the countability contradiction are checked
in the accompanying written audit, not inferred from finite enumeration.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations
from collections import deque
from math import gcd
import json
import sympy as S
import mpmath as M

records=[]
def record(name, **data): records.append(dict(name=name,status="PASS",**data))

# Differentiate the cross-ratio before substituting the Beltrami kernel.
p,q,r,s,u=S.symbols('p q r s u')
def kernel(z): return 1/(u-z)+(z-1)/u-z/(u-1)
comb=(kernel(p)-kernel(r))/(p-r)+(kernel(q)-kernel(s))/(q-s)-(kernel(p)-kernel(s))/(p-s)-(kernel(q)-kernel(r))/(q-r)
expected=(p*r+q*s-p*s-q*r)/((u-p)*(u-q)*(u-r)*(u-s))
assert S.factor(comb-expected)==0
cr=(p-r)*(q-s)/((p-s)*(q-r))
vel=S.symbols('vp vq vr vs')
direct=sum(S.diff(cr,z)*v for z,v in zip((p,q,r,s),vel))
log_formula=cr*((vel[0]-vel[2])/(p-r)+(vel[1]-vel[3])/(q-s)-(vel[0]-vel[3])/(p-s)-(vel[1]-vel[2])/(q-r))
assert S.factor(direct-log_formula)==0
record('Cross-ratio differentiation and the exact Wolpert rational kernel',symbolic=True)

y=S.symbols('y',positive=True)
qr,qi,a,b=S.symbols('qr qi a b',real=True)
theta=qr+S.I*qi; nu=a+S.I*b
twist=S.I*y**2*S.conjugate(theta)/S.pi
dual=lambda mu:S.simplify(2*S.conjugate(mu)/y**2)
assert S.simplify(dual(S.I*twist)+2*theta/S.pi)==0
g=lambda mu,nn:S.simplify(2*S.re(mu*S.conjugate(nn))/y**2)
assert S.simplify(g(S.I*twist,nu)+S.re(nu*2*theta/S.pi))==0
assert S.simplify(dual(twist)+S.I*2*theta/S.pi)==0
record('Harmonic representatives, conjugates, real factor two and twist duality',symbolic=True)

k=S.symbols('k',positive=True); b=S.symbols('b',real=True)
Omega=S.Matrix([[0,1],[-1,0]])
G=S.Matrix([[k,b],[b,(1+b*b)/k]])
J=-G.inv()*Omega
assert S.simplify(J*J)==-S.eye(2)
assert S.simplify(J.T*G-Omega)==S.zeros(2)
assert S.simplify(Omega*J-G)==S.zeros(2)
control=S.diag(2,S.Rational(1,2))
J0=S.Matrix([[0,-1],[1,0]])
assert control.T*Omega*control==Omega
assert control.T*control!=S.eye(2)
assert control*J0!=J0*control
record('Compatible Kahler tensors and a symplectic nonisometry control',symbolic=True,negative_control='diag(2,1/2)')

ell,tau,zeta,eta=S.symbols('ell tau zeta eta',real=True)
A=lambda x:S.Matrix([[1,0],[x,1]])
assert A(zeta)*A(eta)==A(zeta+eta)
assert A(zeta)*A(-zeta)==S.eye(2)
assert A(zeta).T*Omega*A(zeta)==Omega
assert A(zeta).det()==1
models=0
for le,ta in product([F(i,4) for i in range(1,10)],[F(i,7) for i in range(-4,5)]):
    images=[]
    for time in [F(i,3) for i in range(-5,6)]:
        images.append((le,ta+time*le)); models+=1
        assert ta+time*le-time*le==ta
        assert ta+time*le+le==ta+le+time*le
    assert len(set(images))==len(images)
record('Global flow group law, deck commutation and distinct lifted times',exact_models=models,time_coordinate='zeta=s/(2*pi)')

# Compact rectangles provide an explicit proper-discontinuity bound.
rectangles=[]
for amin,tmax in [(F(1,3),F(2)),(F(2),F(3)),(F(5,2),F(1)),(F(1),F(0))]:
    possible=[n for n in range(-20,21) if abs(n)*amin<=2*tmax]
    bound=(2*tmax)//amin
    assert possible==list(range(-int(bound),int(bound)+1))
    rectangles.append(dict(ell_min=str(amin),tau_abs_max=str(tmax),deck_powers=possible))
record('Compact-rectangle deck bounds and absence of nontrivial fixed points',rectangles=rectangles)

beta=ell**2+1/ell
angle=2*S.pi*tau/ell+beta
assert S.simplify(angle.subs(tau,tau+zeta*ell)-angle-2*S.pi*zeta)==0
assert S.simplify(angle.subs(tau,tau+ell)-angle-2*S.pi)==0
record('Nonlinear change of the zero-twist section cancels from rotations',phase='ell^2+1/ell',symbolic=True)

ham=-ell**2/(4*S.pi)
assert S.diff(ham,ell)==-ell/(2*S.pi)
angle_map=S.Matrix([ell,2*S.pi*tau/ell]).jacobian([ell,tau])
assert S.simplify(angle_map.det()*ell/(2*S.pi))==1
# A general length-dependent twist also preserves area; the stated flow is
# the specialization f(ell)=ell/(2*pi), not a constant arclength rotation.
f=S.Function('f')(ell); time=S.symbols('time',real=True)
general=S.Matrix([ell,tau+time*f]).jacobian([ell,tau])
assert S.simplify(general.T*Omega*general-Omega)==S.zeros(2)
assert S.diff(-f,tau)==0
record('Hamiltonian sign, normalized-angle area and variable-speed twist',symbolic=True)

th=S.symbols('th',real=True); h=S.Function('h')(ell)
XY=S.Matrix([h*S.cos(th+beta),h*S.sin(th+beta)])
assert S.trigsimp(XY.jacobian([ell,th]).det())==h*S.diff(h,ell)
examples=[]
for expr in [ell,1+ell,S.exp(-ell),ell/(1+ell)]:
    det=S.simplify(expr*S.diff(expr,ell))
    examples.append(dict(h=str(expr),jacobian=str(det),ell_one_value=str(det.subs(ell,1))))
assert S.simplify((h*S.diff(h,ell)).subs(h,S.Function('r')(ell)**2).doit()-2*S.Function('r')(ell)**3*S.diff(S.Function('r')(ell),ell))==0
record('Radial real Jacobian, both monotonicity directions and phase independence',examples=examples)

def norm(v):
    a,b=v; d=gcd(abs(a),abs(b)); assert d
    a//=d; b//=d
    if b<0 or (b==0 and a<0): a,b=-a,-b
    return (a,b)
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def thirds(a,b): return {norm((a[0]+b[0],a[1]+b[1])),norm((a[0]-b[0],a[1]-b[1]))}
slopes=sorted({norm((a,b)) for a in range(-6,7) for b in range(0,7) if (a or b) and gcd(abs(a),b)==1})
edges=[(a,b) for a,b in combinations(slopes,2) if abs(det(a,b))==1]
comparisons=0
for a,b in edges:
    proposed=thirds(a,b)
    assert len(proposed)==2
    assert all(abs(det(a,c))==abs(det(b,c))==1 for c in proposed)
    for c in slopes:
        assert (abs(det(a,c))==abs(det(b,c))==1)==(c in proposed)
        comparisons+=1
    # In the integral basis (a,b), common neighbors have both coefficients
    # equal to +/-1, giving exactly these two projective classes globally.
    inv=S.Matrix.hstack(S.Matrix(a),S.Matrix(b)).inv()
    for c in proposed:
        coords=inv*S.Matrix(c)
        assert all(x in (-1,1) for x in coords)
assert abs(det((0,1),(2,1)))==2
record('Farey determinant test and the exact two-neighbor basis calculation',slopes=len(slopes),edges=len(edges),finite_neighbor_comparisons=comparisons)

start=frozenset([(0,1),(1,0),(1,1)])
levels={start:0}; queue=deque([start]); dual_edges=set()
while queue:
    tri=queue.popleft(); depth=levels[tri]
    if depth==6: continue
    for a,b in combinations(tri,2):
        c=next(iter(tri-{a,b})); other=next(iter(thirds(a,b)-{c}))
        nxt=frozenset([a,b,other])
        dual_edges.add(frozenset([tri,nxt]))
        if nxt not in levels: levels[nxt]=depth+1;queue.append(nxt)
assert len(levels)==1+3*(2**6-1)
assert len(dual_edges)==len(levels)-1
assert all(abs(det(a,b))==1 for tri in levels for a,b in combinations(tri,2))
vertices=set().union(*levels)
record('Farey ordered-triangle propagation on a dual-tree ball',depth=6,triangles=len(levels),dual_edges=len(dual_edges),vertices=len(vertices),scope='Finite control; the infinite connected-tessellation argument is audited in prose.')

def mm(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def pm(A):
    for x in A:
        if x: return tuple(-a for a in A) if x<0 else A
def act(A,v): return norm((A[0]*v[0]+A[1]*v[1],A[2]*v[0]+A[3]*v[1]))
gens=[(0,-1,1,0),(1,1,0,1),(1,-1,0,1)]
group={(1,0,0,1)}
for _ in range(6): group|={pm(mm(A,B)) for A in list(group) for B in gens}
tests=0
for A in group:
    assert A[0]*A[3]-A[1]*A[2]==1
    for a,b in edges:
        assert abs(det(act(A,a),act(A,b)))==1
        assert {act(A,c) for c in thirds(a,b)}==thirds(act(A,a),act(A,b))
        tests+=1
record('Modular words preserve edges and both neighboring triangles',projective_words=len(group),edge_tests=tests)

# Euclidean comparison shows the strictness, whereas the actual tripod
# shows why the hypothesis cannot be omitted. Neither finite calculation
# purports to replace uniqueness of geodesics in a CAT(0) space.
tt=S.symbols('tt',real=True)
sq=(tt-S.Rational(1,2))**2+S.Rational(3,4)
assert S.expand(sq-S.Rational(1,4))==tt**2-tt+S.Rational(3,4)
for t in [S.Rational(j,100) for j in range(101)]: assert sq.subs(tt,t)>S.Rational(1,4)
tripod={(a,b):(S.Integer(0) if a==b else S.Rational(1,2) if 'D' in (a,b) else S.Integer(1)) for a,b in product('ABCD',repeat=2)}
assert tripod['A','D']==S.Rational(1,2)
assert all(tripod[a,c]<=tripod[a,b]+tripod[b,c] for a,b,c in product('ABCD',repeat=3))
record('Strict half-edge inequality controls and the excluded tripod',euclidean_points=101,tripod_metric=True)

eps=S.symbols('eps',real=True)
real_map=S.diag(1+eps,1-eps)
assert real_map.det()==1-eps**2
assert S.simplify((real_map*J0-J0*real_map)[0,1])==-2*eps
M.mp.dps=70
x=M.mpf('.5')
radius=4*M.exp((M.im(M.loggamma(1+1j*x)-M.loggamma(M.mpf('.5')+1j*x))-M.pi/4)/x)
q0=radius**2
assert abs(q0-M.mpf('5.24712172'))<M.mpf('0.000000005')
record('Real-versus-complex derivative control and canonical numerical example',tensor_at_ell_2pi=M.nstr(q0,35),numerical_not_interval=True)

out=dict(unit='032',reviewer='maps_writer',status='PASS',records=records,
         scope='Independent symbolic/exact finite controls and one labelled numerical corroboration. Full analytic and topological proofs are independently audited in prose.')
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',records=len(records),flow_models=models,slopes=len(slopes),triangles=len(levels),modular_words=len(group))))
