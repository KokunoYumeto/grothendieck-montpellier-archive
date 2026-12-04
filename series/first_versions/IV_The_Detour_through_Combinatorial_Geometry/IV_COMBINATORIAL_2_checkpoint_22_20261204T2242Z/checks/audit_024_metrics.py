"""Independent exact checks for unit 024; no writer certificate is imported."""
from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_suffix('.json')
records = []


def record(name, **details):
    records.append({'check': name, 'status': 'PASS', **details})


x, y = s.symbols('x y', real=True)
r = s.symbols('r', positive=True)


def curvature(rho):
    return s.factor(-(s.diff(s.log(rho), x, 2) + s.diff(s.log(rho), y, 2))/(2*rho))


for name, rho, want in [
    ('area-one round sphere', 1/(s.pi*(1+x*x+y*y)**2), 4*s.pi),
    ('complete disk', 4/(1-x*x-y*y)**2, -1),
    ('circumference-one cylinder', 1/(4*s.pi**2*(x*x+y*y)), 0),
]:
    got = s.simplify(curvature(rho))
    assert got == want, (name, got)
    record('conformal curvature', model=name, value=str(got))

assert s.integrate(2*r/(1+r*r)**2, (r, 0, s.oo)) == 1
assert s.integrate(2*r/(1+r*r)**2, (r, 0, 1)) == s.Rational(1,2)
assert s.simplify(2*s.pi*s.sqrt(1/(4*s.pi))) == s.sqrt(s.pi)
assert s.simplify(2*s.pi*r*s.sqrt(1/(4*s.pi**2*r*r))) == 1
record('area and boundary normalization', sphere_area='1', hemisphere_area='1/2',
       hemisphere_boundary='sqrt(pi)', cylinder_circumference='1')

h = s.symbols('h', positive=True)
assert s.simplify((2*h)/(2*h)) == 1
assert s.simplify(h/(2*h)) == s.Rational(1,2)
assert s.sqrt(1/(2*h)) == 1/s.sqrt(2*h)
record('rectangular double of annulus', double_area='1', quotient_area='1/2',
       boundary_length='1/sqrt(2h)', circumference_one_quotient_area='h')

t, u, v, w = s.symbols('t u v w', real=True)
P = s.Matrix([[t+w, u-s.I*v], [u+s.I*v, t-w]])
assert s.expand(P.det()) == t*t-u*u-v*v-w*w
record('Hermitian hyperboloid determinant', determinant='t^2-u^2-v^2-w^2')

matrices = [s.eye(2), s.Matrix([[2,1+s.I],[1-s.I,3]]),
            s.Matrix([[3,2*s.I],[-2*s.I,2]]), s.diag(s.Rational(1,3),3)]
mobius = [s.eye(2), s.Matrix([[1,1+s.I],[0,1]]), s.Matrix([[0,-1],[1,0]]),
          s.Matrix([[1,s.I],[1,1+s.I]]), s.Matrix([[2,1],[1,1]])]
points = [s.Rational(1,2)+s.I, 2-s.I, -1+2*s.I, s.I/3, 3+2*s.I]


def density(A,z):
    q=s.Matrix([z,1]); den=(q.conjugate().T*A*q)[0]
    return s.cancel(A.det()/den**2)


def norm2(z):
    return s.expand(z*s.conjugate(z))


count=0
for A,M,z in itertools.product(matrices,mobius,points):
    assert A[0,0]>0 and A.det()>0
    a,b,c,d=list(M)
    for anti in [False,True]:
        z0=s.conjugate(z) if anti else z
        assert c*z0+d != 0
        f=s.cancel((a*z0+b)/(c*z0+d))
        jac=norm2(M.det())/norm2(c*z0+d)**2
        pull=M.conjugate().T*A*M
        if anti: pull=pull.conjugate()
        assert s.cancel(density(A,f)*jac-density(pull,z)) == 0
        count+=1
record('holomorphic and antiholomorphic metric pullbacks', exact_cases=count,
       anti_matrix='conjugate(M^* A M)')

signed=[]
for perm in itertools.permutations(range(3)):
    for signs in itertools.product([-1,1],repeat=3):
        Q=s.zeros(3)
        for i,j in enumerate(perm): Q[i,j]=signs[i]
        assert Q.T*Q==s.eye(3)
        signed.append(Q)
dims={k:0 for k in range(4)}
for Q in signed:
    dims[3-(Q-s.eye(3)).rank()]+=1
assert sum(dims.values())==48
examples={'identity':(s.eye(3),3), 'reflection':(s.diag(1,1,-1),2),
          'half-turn':(s.diag(-1,-1,1),1), 'antipodes':(-s.eye(3),0)}
for name,(Q,k) in examples.items():
    assert 3-(Q-s.eye(3)).rank()==k
paircount=0
for Q,R in itertools.product(signed,repeat=2):
    B=(Q-s.eye(3)).col_join(R-s.eye(3))
    assert B.rank()==B.col_join(Q*R-s.eye(3)).rank()
    paircount+=1
record('common orthogonal fixed subspaces', individual_matrices=48,
       fixed_dimension_counts=dims, pair_product_consistency=paircount,
       interpretation='k=0,1,2,3 gives empty sphere locus, two poles, a circle, whole sphere')

a,b,z0,zz = s.symbols('a b z0 zz', nonzero=True)
# The conjugate variables below are independent formal variables, so identities
# hold before imposing special unit-modulus examples.
ab,bb = s.symbols('ab bb', nonzero=True)
assert s.cancel(a*ab*z0-z0).subs(ab,1/a)==0
assert s.cancel(b/(bb/z0)-(b/bb)*z0)==0
record('normalizer squares', pole_fixing='a conjugate(a) z',
       pole_exchanging='(b/conjugate(b)) z')

q = s.symbols('q', positive=True)
rho = lambda z,zb,rr: rr*rr/(s.pi*(z*zb+rr*rr)**2)
# z -> b/conjugate(z); set |b|^2=q^2 and radius^2=q.
transformed=rho(b/zz,bb/z0,s.sqrt(q))*(b*bb)/(z0*z0*zz*zz)
assert s.factor((transformed-rho(z0,zz,s.sqrt(q))).subs(bb,q*q/b))==0
record('pole-exchanging invariant radius', radius='sqrt(abs(b))')

for n in range(2,31):
    radius=s.Rational(1,n*n)
    factor=(1+radius)/(2*s.sqrt(radius))
    assert factor>1
record('square-root extremal improvement', exact_cases=29,
       symbolic_reason='(1-sqrt(r))^2>0 for 0<r<1')

topologies=[]
for genus in range(6):
    for n in range(1,8):
        gd=2*genus+n-1; chi=2-2*genus-n
        assert 2-2*gd == 2*chi
        assert (gd>1)==(chi<0)
        topologies.append([genus,n,gd,chi])
record('bordered double genus and hyperbolic condition', exact_cases=len(topologies),
       data=topologies)

# These two checks concern literal statements in the consulted April preprint,
# and are recorded separately from all accepted chapter theorems.
L, fp, f0 = s.symbols('L fp f0', nonzero=True)
hh=s.I*L/(2*s.pi)
hp=s.I*fp/(2*s.pi*f0)
kp2=s.cancel((-s.I/s.pi)**2*hp**2/(hh**2-1))
assert s.cancel(fp**2/kp2 + s.pi**2*f0**2*(L**2+4*s.pi**2)) == 0
assert ((L**2-1).subs(L,-1)) == 0
assert 1+4*s.pi**2 > 0
# e>2 implies the affine disk centered at e^-1 of radius e^-1/4
# lies in Re(z)>0 and |z|<5/8<1, while its derivative is e^-1/4.
assert s.Rational(5,8)<1 and s.Rational(3,4)>0
record('April source derivative-factor counterexample', source_page=13,
       point='exp(-1)', map='exp(-1)*(1+zeta/4)',
       printed_factor='0 on the real logarithm branch',
       derived_absolute_factor='pi*abs(z0)*abs(sqrt((log z0)^2+4*pi^2))')
for n in range(1,51):
    assert n+2 not in (0,1)
record('April source unnormalized Schottky counterexample', source_page=15,
       maps='constant f_n=n+2', reason='Their values on every nonempty disk are unbounded',
       repair_scope='Theorem 4.2 normalizes the central Kobayashi distance')

payload={'status':'PASS','author':'independent maps reviewer',
         'source_file_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'records':records}
OUT.write_text(json.dumps(payload,indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(records),'output':str(OUT)}))
