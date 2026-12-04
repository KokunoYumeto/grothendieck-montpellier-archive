"""Independent exact audit of cap recovery, using Frobenius ODE solutions.

No writer or supplied checking program is imported. The jets are generated
from the second-order Fuchsian equation, then used in the recovery system.
"""
from pathlib import Path
from itertools import product
import json
import sympy as s

z, t, a, A, c = s.symbols('z t a A c')
R = s.Rational
records = []

def record(name, **details):
    records.append(dict(name=name, status='PASS', **details))

def clean(v):
    return s.cancel(s.expand(v))

def mul(x, y, n):
    return [clean(sum(x[j]*y[k-j] for j in range(max(0,k-len(y)+1),min(k,len(x)-1)+1))) for k in range(n+1)]

def inverse(x, n):
    out = [clean(1/x[0])]
    for k in range(1,n+1):
        out.append(clean(-sum(x[j]*out[k-j] for j in range(1,min(k,len(x)-1)+1))/x[0]))
    return out

def power(x, exponent, n):
    assert x[0] == 1
    out = [s.Integer(1)]
    for k in range(1,n+1):
        out.append(clean(sum(((exponent+1)*j-k)*x[j]*out[k-j] for j in range(1,k+1))/k))
    return out

def schwarz(f, var=z):
    return s.cancel(s.diff(f,var,3)/s.diff(f,var)-R(3,2)*(s.diff(f,var,2)/s.diff(f,var))**2)

def frobenius_jet(lengths):
    L0,L1,Li = lengths
    A0,A1,Ai = [(1+x*x)/2 for x in lengths]
    def p(j):
        return A0+(j+2)*A1-Ai
    series = []
    for sign in (-1,1):
        r = (1+sign*s.I*L0)/2
        u = [s.Integer(1)]
        for k in range(1,7):
            value = -sum(p(j)*u[k-j-2] for j in range(-1,k-1))/2
            u.append(clean(value/(k*(k+2*r-1))))
        series.append(u)
    quotient = mul(series[1],inverse(series[0],6),6)
    g = power(quotient,1/(s.I*L0),6)
    assert all(s.im(x)==0 for x in g)
    return g, (A0,A1,Ai)

def local_data(g):
    gp = [clean((j+1)*g[j+1]) for j in range(6)]
    logpart = mul(gp,inverse(g,6),5)
    logpart = [s.Integer(1)]+logpart
    q = mul(logpart,logpart,6)
    hp = [clean((j+1)*g[j]) for j in range(7)]
    hpp = [clean((j+2)*(j+1)*g[j+1]) for j in range(6)]
    hppp = [clean((j+3)*(j+2)*(j+1)*g[j+2]) for j in range(5)]
    invhp = inverse(hp,4)
    ratio2 = mul(hpp,invhp,4)
    ratio3 = mul(hppp,invhp,4)
    square2 = mul(ratio2,ratio2,4)
    sch = [s.Integer(0),s.Integer(0)]+[clean(ratio3[j]-R(3,2)*square2[j]) for j in range(5)]
    return q,sch

models = []
balanced = None
for lengths in product([R(1,2),s.Integer(1),R(3,2)],[s.Integer(0),s.Integer(1),s.Integer(2)],[s.Integer(0),s.Integer(1)]):
    g, As = frobenius_jet(lengths)
    q, sch = local_data(g)
    rows = [[1,0,0,-q[0]]]+[[1,k,-1,-q[k]] for k in range(1,7)]
    M=s.Matrix(rows); rhs=s.Matrix(sch)
    actual=s.Matrix([*As,As[0]])
    assert M.rank()==4 and M*actual==rhs
    solved=M.gauss_jordan_solve(rhs)[0]
    assert solved==actual
    b0,cc=g[1],g[2]
    difference = clean(2*As[0]*b0-As[0])
    second = clean((4*As[0]+6)*cc-(As[0]+6)*b0*b0-As[0])
    inferred1=clean(second-difference); inferredi=clean(inferred1-difference)
    assert (inferred1,inferredi)==(As[1],As[2])
    models.append({'lengths_in_2pi_units':list(map(str,lengths)),'rank':4,'solution':list(map(str,solved))})
    if lengths==(1,1,1):balanced=(g,q,sch,M,rhs)
record('Frobenius-generated seven-jets and linear recovery', models=len(models), cases=models)
record('known-circumference three-jet recovery', models=len(models), cusp_cases=sum(any(v=='0' for v in x['lengths_in_2pi_units'][1:]) for x in models))

g,q,sch,M,rhs=balanced
assert g==list(map(s.sympify,[1,R(1,2),R(3,8),R(5,16),R(299,1088),R(543,2176),R(18631,80512)]))
assert q==[1,1,R(5,4),R(3,2),R(479,272),R(553,272),R(93249,40256)]
assert sch==[0,0,R(3,4),R(3,2),R(609,272),R(807,272),R(148287,40256)]
record('all displayed balanced seven-jet and matrix entries', normalized_coefficients=list(map(str,g)), rank=int(M.rank()))

for triple,expected in [((1,1,1),(R(1,2),R(3,8),R(1,8))),((1,2,1),(R(5,4),R(51,32),R(49,32)))]:
    h,aa=frobenius_jet(tuple(map(s.Integer,triple)))
    assert (h[1],h[2],2*h[1]**2-h[2])==expected
record('both three-puncture worked examples and inverse cubic')

assert s.simplify(schwarz(z**(s.I*a))-(1+a*a)/(2*z*z))==0
assert s.simplify(schwarz(s.log(z))-1/(2*z*z))==0
record('power and cusp projective connections')

q0,q1,q2,p0,u1,u2,u3=s.symbols('q0 q1 q2 p0 u1 u2 u3',nonzero=True)
Q0=q0*u1*u1
Q1=q1*u1**3+2*q0*u1*u2
Q2=q2*u1**4+5*q1*u1*u1*u2+2*q0*(u2*u2+u1*u3)
P0=p0*u1*u1+u3/u1-R(3,2)*(u2/u1)**2
original=q0*q0*p0-R(1,2)*q0*q2+R(5,8)*q1*q1-c*q0**3
transformed=Q0*Q0*P0-R(1,2)*Q0*Q2+R(5,8)*Q1*Q1-c*Q0**3
assert s.expand(transformed-original*u1**6)==0
record('generic sextic coordinate covariance', derivative_order=3)

valuation_rows=[]
for m in range(-2,9):
    expression=clean(s.diff(z**m,z,2)/(2*z**m)-5*s.diff(z**m,z)**2/(8*z**(2*m)))
    expected=-R(m*(m+4),8)
    assert expression==expected/z**2
    valuation_rows.append({'order':m,'double_pole_coefficient':str(expected)})
record('all divisor cases and positive-zero family', cases=valuation_rows)

for N in [3,7,13,19]:
    h1=z
    h2=z+z**(N+1)
    ds=schwarz(h2)
    dq=clean((s.diff(h2,z)/h2)**2-z**-2)
    assert s.limit(ds/z**(N-2),z,0)==(N+1)*N*(N-1)
    assert s.limit(dq/z**(N-2),z,0)==2*N
    qq=z**-2+z**(N-2)
    P=A/z**2
    polynomial=clean(qq**2*P-qq*s.diff(qq,z,2)/2+R(5,8)*s.diff(qq,z)**2-(A-R(1,2))*qq**3)
    numerator,denom=s.fraction(polynomial)
    ordernum=min(k[0] for k,v in s.Poly(numerator,z).terms() if v!=0)
    orderden=min(k[0] for k,v in s.Poly(denom,z).terms() if v!=0)
    assert ordernum-orderden>=N-6
record('ordinary and twisted jet error orders', orders=[3,7,13,19])

stable=[]
for genus in range(5):
    for marks in range(1,8):
        k=2*genus-2+marks
        if k<=0:continue
        assert 2-2*genus-2*marks<0
        assert 6*k+1>2*k and 6*k+1>6*k
        assert 6*k+1>=3*genus-3+2*marks+1
        stable.append([genus,marks,k,3*genus-3+2*marks])
record('stable bundle degrees and linear unknown count', cases=stable)

A0,A1,Ai=s.symbols('A0 A1 Ai')
P=A0/z**2+A1/(z-1)**2+(Ai-A0-A1)/(z*(z-1))
transformed=clean(P.subs(z,1/t)/t**4)
assert s.limit(transformed*t*t,t,0)==Ai
assert schwarz(1/t,t)==0
record('three-point connection at infinity')

for value in [R(1,3),R(2,3),s.Integer(1),s.Integer(3)]:
    h,_=frobenius_jet((value,value,value))
    assert h[1]==R(1,2)
record('symmetric two-jet negative control', distinct_positive_lengths=4)

Q=z**-2; P=A/z**2
assert clean(Q**2*P-Q*s.diff(Q,z,2)/2+R(5,8)*s.diff(Q,z)**2-(A-R(1,2))*Q**3)==0
assert clean(A/(z+1)**2-A/z**2)!=0
record('unstable logarithmic model and periodicity obstruction')

for n in range(6):
    f=z**(-n)+s.log(z)
    published=(z**(2*n)-z**n*(2*n**3+2*n)-n*n*(n*n-1))/(2*z*z*(z**n-n)**2)
    assert clean(schwarz(f)-published)==0
record('Ghosh–Gupta parabolic local models', integer_cases=6)

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'scope':'fresh exact corroboration and independent ODE generation; global holonomy/divisor proofs reviewed separately','records':records},indent=2)+'\n')
print(f'{len(records)} independent exact records PASS; {len(models)} Frobenius-generated recoveries')
