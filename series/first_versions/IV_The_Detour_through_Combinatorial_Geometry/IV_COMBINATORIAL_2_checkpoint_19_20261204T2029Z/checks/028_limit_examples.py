"""Exact ancillary checks for the fully written 028 argument.

These computations verify explicit normalizations and worked models. They
do not purport to prove compactness, the extremal theorem or CAP-B.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import hashlib
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
u, v, z, w, t = s.symbols('u v z w t')
A, B = s.symbols('A B', real=True)
records = []

def same(a, b):
    assert s.simplify(a-b) == 0, (a, b)

def record(name, **details):
    records.append(dict(name=name, outcome='PASS', **details))

f = 4*u/(1+u)**2
same(f-f.subs(u,v), 4*(u-v)*(1-u*v)/((1+u)**2*(1+v)**2))
same(s.diff(f,u).subs(u,0),4)
record('slit map derivative and injectivity factor', derivative=4,
       factor='4(u-v)(1-uv)/((1+u)^2(1+v)^2); |uv|<1 excludes zero')

q1=1/(z*z*(z-1))
q2=-1/(z*z*(z-1)**2)
q3=-(z*z-z+1)/(z*z*(z-1)**2)
same(q1.subs(z,f)*s.diff(f,u)**2,-1/u**2)
record('slit quadratic differential pullback', coefficient='-1/u^2')

f0=u/(1+u)
f1=1+u/(1-u)
for m in (f0,f1):
    same(s.diff(m,u).subs(u,0),1)
    same(q2.subs(z,m)*s.diff(m,u)**2,-1/u**2)
record('both half-plane map derivatives and pullbacks', maps=2)

same(s.re(f0.subs(u,A+s.I*B))-s.Rational(1,2),
     (A*A+B*B-1)/(2*((1+A)**2+B*B)))
same(s.re(f1.subs(u,A+s.I*B))-s.Rational(1,2),
     (1-A*A-B*B)/(2*((1-A)**2+B*B)))
record('half-plane image inequalities',
       left='Re f0-1/2=(|u|^2-1)/(2|1+u|^2)',
       right='Re f1-1/2=(1-|u|^2)/(2|1-u|^2)')

for q, coeff in ((q1,(-1,0,0)),(q2,(-1,-1,0)),(q3,(-1,-1,-1))):
    actual=(s.limit(z*z*q,z,0),s.limit((z-1)**2*q,z,1),
            s.limit(w*w*q.subs(z,1/w)/w**4,w,0))
    assert actual==coeff,(actual,coeff)
record('all three models at all three marked points', coefficient_checks=9)
same(q2.subs(z,1/w)/w**4,-1/(1-w)**2)
record('zero-weight infinity can be regular', value_at_infinity=-1)

alpha=(1+s.I*s.sqrt(3))/2
beta=s.conjugate(alpha)
same(alpha*alpha-alpha+1,0)
same(beta*beta-beta+1,0)
M=(z-alpha)/(z-beta)
same(s.Abs(M.subs(z,0)),1)
same(s.Abs(s.diff(M,z).subs(z,0)),s.sqrt(3))
same(2/(s.Rational(3,2)*s.sqrt(3)),4/(3*s.sqrt(3)))
record('orange zeros, Mobius derivative and sector radius',
       zeros='(1+-i sqrt(3))/2', radius='4/(3 sqrt(3))')

normalizations=0
rescalings=0
for L in product(range(9),repeat=3):
    P=sum(L)
    if not P: continue
    b=tuple(F(n,P) for n in L)
    q=sum(c*c for c in b)
    total=sum(n*n for n in L)
    weights=tuple(c*c/q for c in b)
    assert weights==tuple(F(n*n,total) for n in L)
    assert F(P*P)*q==total and sum(weights)==1
    normalizations+=1
    for scale in range(1,10):
        scaled=tuple(scale*n for n in L)
        assert tuple(F(n*n,sum(m*m for m in scaled)) for n in scaled)==weights
        rescalings+=1
record('perimeter and squared-length conversions including all zero faces',
       nonzero_integer_triples=normalizations, scale_checks=rescalings)
assert tuple(F(n*n,14) for n in (1,2,3))==(F(1,14),F(2,7),F(9,14))
record('ordinary length ratio 1:2:3', weights=['1/14','4/14','9/14'])

seqs=[((t,1,1),(1,0,0)),((t*t,t,1),(1,0,0)),
      ((t,t,1),(s.Rational(1,2),s.Rational(1,2),0)),
      ((t,t,t),(s.Rational(1,3),)*3)]
for xs,expected in seqs:
    actual=tuple(s.limit(x/s.Add(*xs),t,s.oo) for x in xs)
    assert actual==expected,(actual,expected)
assert s.limit(2*s.pi*s.sqrt(t),t,s.oo)==s.oo
record('all four displayed degenerating families', sequences=4,
       growing_zero_weight_length='2*pi*sqrt(t) tends to infinity')

x=s.symbols('x',positive=True)
# d arg w = (dw/w - dbarw/barw)/(2i); the square's (2,0) term.
same(x/(2*s.I)**2,-x/4)
record('Hopf factor four from angular projection', coefficient='-x/4')

q=s.symbols('q',positive=True)
N=s.symbols('N',positive=True)
phi=s.symbols('phi')
T=N*N*q/(4*s.pi**2)
same((N*N/T)*phi,4*s.pi**2*phi/q)
record('Hopf and Schwarzian perimeter conversion',
       multiplier='P^2/T=4*pi^2/q')

alpha0=s.symbols('alpha0',positive=True)
Q=s.symbols('Q')
dlogw=-s.I*s.sqrt(Q)/alpha0
same(-alpha0*alpha0*dlogw*dlogw,Q)
record('WKB exponential differential identity',
       identity='-alpha^2 (dlog w)^2=Q')

# Check the algebraic form of the discarded-cost argument in rational
# finite models, including a zero coefficient with an unbounded cost.
models=0
for m in range(2,80):
    am=(F(m,m+1),F(1,m+1))
    costs=(F(3,2),F(m,3))
    total=sum(a*b for a,b in zip(am,costs))
    assert am[0]*costs[0]<=total
    assert F(0)<=am[1]*costs[1]
    # A coefficient tends to zero, but its contribution need not vanish.
    assert am[1]*costs[1]==F(m,3*(m+1))
    models+=1
record('nonnegative discarding versus unjustified zero-weight erasure',
       exact_models=models, persistent_cost_limit='1/3')

F0,F1,F2,c0,c1,c2,b0,b1,b2=s.symbols('F0 F1 F2 c0 c1 c2 b0 b1 b2')
same(sum(b*(f+c) for b,f,c in zip((b0,b1,b2),(F0,F1,F2),(c0,c1,c2))),
     sum(b*f for b,f in zip((b0,b1,b2),(F0,F1,F2)))+
     sum(b*c for b,c in zip((b0,b1,b2),(c0,c1,c2))))
record('frame covariance of recession slope', dimensions=3)

assert s.log(1)+s.log(1)==0
same(3*s.log(4/(3*s.sqrt(3))),s.log((4/(3*s.sqrt(3)))**3))
record('explicit support values', slopes=['log(4)','0','3 log(4/(3 sqrt(3)))'])

source=ROOT/'chapters/028_large_lengths_and_strebel_disks.tex'
report=dict(status='PASS',date='2026-12-04',records=records,
            record_count=len(records),source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
            scope='exact ancillary examples and normalizations only; not a computational proof of analytic existence or convergence')
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(dict(status='PASS',records=len(records),normalizations=normalizations,
                     rescalings=rescalings,nonnegative_models=models)))
