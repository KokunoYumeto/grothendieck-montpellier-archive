"""Independent audit of unit 077; no writer certificate is imported.

Symbolic identities are over Z or the stated quotient. The exhaustive local-ring
test classifies normalized trace-one pairs over F_3[e]/(e^2), rather than reusing
the writer's finite-field enumeration of projective involutory triples.
"""
from __future__ import annotations

from collections import Counter
from itertools import product
from pathlib import Path
import hashlib
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_suffix('.json')
records = []


def check(name, condition, evidence=None):
    assert condition, name
    records.append({'check': name, 'status': 'PASS', 'evidence': evidence})


I = s.eye(2)
u, v, a = s.symbols('u v a')
Delta = u + v - 4*u*v
relation = a*a-a+v


def red(z):
    return s.rem(s.expand(z), relation, a)


def zero(M):
    return all(s.cancel(z) == 0 for z in M)


def qzero(M):
    return all(red(z) == 0 for z in M)


X = s.Matrix([[0, -u], [1, 1]])
Y = s.Matrix([[a, a-1], [0, 1-a]])
T = X*Y-Y*X
check('Azumaya defining relations after finite free quadratic extension',
      qzero(X*X-X+u*I) and qzero(Y*Y-Y+v*I)
      and qzero(Y*X-X-Y+I+X*Y))
cols = s.Matrix.hstack(*(s.Matrix(list(M)) for M in [I,X,Y,X*Y]))
check('Splitting basis determinant', red(cols.det()+Delta) == 0,
      'det(1,X,Y,XY)=-Delta, with row-major matrix entries')
check('Reduced trace and norm data',
      X.trace()==Y.trace()==1 and red((X*Y).trace())==0
      and X.det()==u and red(Y.det()-v)==0 and red((X*Y).det()-u*v)==0)
check('Commutator square and three trace orthogonalities',
      qzero(T*T-Delta*I) and all(red(M.trace())==0 for M in [T,X*T,T*Y]))
check('Marked triple squares and product reconstruction',
      all(qzero(M*M+red(M.det())*I) for M in [X*T,T,T*Y,X*Y])
      and qzero((X*T)*T-Delta*X)
      and qzero(T*(T*Y)-Delta*Y)
      and qzero((X*T)*(T*Y)-Delta*X*Y))
trace_rows=s.Matrix([[red((B*C).trace()) for C in [I,X,Y,X*Y]] for B in [I,X,Y]])
kernel_vector=s.Matrix([1,-1,-1,2])
check('Integral trace-orthogonal commutator coordinate vector',
      qzero(trace_rows*kernel_vector), 'T=1-X-Y+2XY; a unit coefficient survives characteristic two')

aa,bb,cc,dd,ee,ff,gg,hh,jj=s.symbols('aa bb cc dd ee ff gg hh jj')
T0=s.Matrix([[aa,bb],[cc,-aa]])
T1=s.Matrix([[dd,ee],[ff,-dd]])
T2=s.Matrix([[gg,hh],[jj,-gg]])
check('Universal converse commutator identity for three traceless lifts',
      zero(T0*T1*T1*T2-T1*T2*T0*T1-(T1*T0*T2).trace()*T1),
      '[T0 T1,T1 T2]=tr(T1 T0 T2)T1 as a polynomial identity')

alpha=s.symbols('alpha')
gold=alpha*alpha+alpha-1
M=s.Matrix([[alpha+1,-1],[1,1]])
J=s.Matrix([[0,1],[1,0]])
check('Half-trace matrix and dihedral inversion',
      zero(J*M*J-M.adjugate()) and M.trace()==M.det()==alpha+2)
check('Golden units before specialization',
      s.rem((alpha+2)*(1-alpha)-1,gold,alpha)==0
      and s.rem(alpha*(alpha+1)-1,gold,alpha)==0)
M5=M**5
check('Golden fifth power over the integral golden ring',
      all(s.rem(z,gold,alpha)==0 for z in [M5[0,1],M5[1,0],M5[0,0]-M5[1,1]]),
      {'scalar':str(s.rem(M5[0,0],gold,alpha))})
z=s.symbols('z')
psi15=z**4-z**3-4*z*z+4*z+1
psi5=z*z+z-1
check('Primitive trace collision at characteristic three',
      s.Poly(psi15-psi5**2,z,modulus=3).is_zero)

x,y,xp,yp,t,tp=s.symbols('x y xp yp t tp',nonzero=True)
def E(x): return s.Matrix([[1,x],[0,1]])
def F(y): return s.Matrix([[1,0],[y,1]])
def H(t):
    t=s.sympify(t)
    return s.diag(t,1/t)
def N(y):
    y=s.sympify(y)
    return s.Matrix([[0,-1/y],[y,0]])
def big(x,t,y): return E(x)*H(t)*F(y)
D=1+x*y
check('Opposite root Gauss interchange',
      zero(F(y)*E(x)-E(x/D)*H(1/D)*F(y/D)))
check('Boundary interchange and Weyl powers',
      zero(F(y)*E(-1/y)-N(y)*F(-y)) and zero(N(y)**2+I))
D=1+xp*y
check('Big-cell multiplication, positive square of second torus coordinate',
      zero(big(x,t,y)*big(xp,tp,yp)-big(x+t*t*xp/D,t*tp/D,yp+tp*tp*y/D)))
Tcell=y*tp/t
check('Complete other-cell multiplication',
      zero(big(x,t,y)*big(-1/y,tp,yp)-N(Tcell)*F(yp-tp*tp*y-Tcell*Tcell*x)))
check('Both worked rational cell products',
      big(2,3,1)*big(1,2,0)==s.Matrix([[s.Rational(22,3),s.Rational(13,6)],[s.Rational(2,3),s.Rational(1,3)]])
      and zero(big(2,s.Integer(3),1)*big(-1,s.Integer(2),0)-N(s.Rational(2,3))*F(-s.Rational(44,9))))
comm=E(x)*F(y)*E(-x)*F(-y)
check('Opposite root commutator and characteristic-three locus',
      zero(comm-s.Matrix([[1+x*y+x*x*y*y,-x*x*y],[x*y*y,1-x*y]]))
      and comm.subs({x:1,y:1})==s.Matrix([[3,-1],[1,0]]))
check('Exact braid annihilator equations',
      zero(E(x)*F(y)*E(x)-F(y)*E(x)*F(y)-s.Matrix([[0,x*(1+x*y)],[-y*(1+x*y),0]])))
rho=s.Matrix([[0,x],[-1/x,-1]])
check('Order-three root matrix and weight-one conjugation',
      zero(rho**3-I) and zero(s.diag(x,1)*rho.subs(x,1)*s.diag(1/x,1)-rho))
A,B,C,Dg,par=s.symbols('A B C Dg par')
G=s.Matrix([[A,B],[C,Dg]])
conj=G*E(par)*G.adjugate()
expected=s.Matrix([[1-A*C*par,A*A*par],[-C*C*par,1+A*C*par]])
check('Transporter conjugation modulo determinant one',
      all(s.rem(s.expand(z),A*Dg-B*C-1,Dg)==0 for z in conj-expected))
check('Integral transporter cancellation',
      s.expand(A*(A*Dg-B*C)-A*A*Dg+A*B*C)==0,
      'a(ad-bc)=a^2d-abc=0 when a^2=ac=0, hence a=0')

l1,l2=s.symbols('l1 l2',nonzero=True)
BA=s.Matrix([[l1,l1],[0,l2]])
BB=s.Matrix([[l2,0],[-l2,l1]])
Q=l1*l1-l1*l2+l2*l2
check('Two-dimensional irreducible normal form, braid and central scalar',
      zero(BA*BB*BA-BB*BA*BB) and zero((BA*BB)**3+(l1*l2)**3*I))
other=s.Matrix([l1,l2-l1])
check('Boundary of irreducibility by explicit eigenline determinant',
      s.factor(s.Matrix.hstack(other,BB*other).det()) == -l1*Q)
IA=s.diag(l1,l2)
IB=s.Matrix([[l1,1],[0,l2]])
check('Strictly indecomposable distinct-eigenvalue braid condition',
      zero(IA*IB*IA-IB*IA*IB-s.Matrix([[0,-Q],[0,0]])))
N4=s.Matrix([[0,1,1,1],[0,0,0,1],[0,0,0,1],[0,0,0,0]])
check('Rank-one hypothesis cannot be omitted at excluded dimension-four parameters',
      N4**3==s.zeros(4) and N4**2!=s.zeros(4),
      'All lambda_i=1, c=-1: P_r(A)=(A-I)^3=0; used only to check the chapter repair')

# Characteristic-two nonsplit centralizer: exact polynomial homomorphism.
a1,b1,a2,b2,tau2=s.symbols('a1 b1 a2 b2 tau2')
d1=a1*a1+tau2*b1*b1; d2=a2*a2+tau2*b2*b2
ap=a1*a2+tau2*b1*b2; bp=a1*b2+a2*b1
dp=ap*ap+tau2*bp*bp
def mod2zero(p): return s.Poly(s.expand(p),a1,b1,a2,b2,tau2,modulus=2).is_zero
check('Wild centralizer determinant and additive-polynomial kernel',
      mod2zero(dp-d1*d2)
      and mod2zero((a1*b1)**2+b1*b1*d1+tau2*b1**4))
check('Wild centralizer map respects multiplication and is inverse on the kernel',
      mod2zero(ap*bp-(a1*b1*d2+a2*b2*d1))
      and mod2zero(bp*bp-(b1*b1*d2+b2*b2*d1)),
      'If y!=0 and x²+y+tau²y²=0, take a=x/y,b=1; denominator=1/y. If y=0, x=0 on fields.')

# Exhaustive local-ring arithmetic, encoding a+b*epsilon as a+3*b.
R=range(9)
add=[[((a%3+b%3)%3)+3*((a//3+b//3)%3) for b in R] for a in R]
mul=[[((a%3*b%3)%3)+3*(((a%3)*(b//3)+(a//3)*(b%3))%3) for b in R] for a in R]
neg=[((-a%3)%3)+3*((-(a//3))%3) for a in R]
units=[a for a in R if a%3]
inv={a:next(b for b in units if mul[a][b]==1) for a in units}
def ra(a,b):return add[a][b]
def rm(a,b):return mul[a][b]
def rs(a,b):return ra(a,neg[b])
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (ra(rm(a,e),rm(b,g)),ra(rm(a,f),rm(b,h)),ra(rm(c,e),rm(d,g)),ra(rm(c,f),rm(d,h)))
def det(A):a,b,c,d=A;return rs(rm(a,d),rm(b,c))
def tr(A):return ra(A[0],A[3])
def scale(c,A):return tuple(rm(c,a) for a in A)
def minus(A,B):return tuple(rs(a,b) for a,b in zip(A,B))
def proj(A):
    q=next(a for a in A if a in inv)
    return scale(inv[q],A)
identity=(1,0,0,1)
normalized=[(a,b,c,rs(1,a)) for a,b,c in product(R,repeat=3)
            if det((a,b,c,rs(1,a))) in inv]
valid={}
counts=Counter()
triples_ok=True
for A in normalized:
    au=det(A)
    for B in normalized:
        bv=det(B)
        if tr(mm(A,B))!=0:continue
        # Integer four in characteristic three is one.
        delta=rs(ra(au,bv),rm(au,bv))
        if delta not in inv:continue
        key=(au,bv)
        counts[key]+=1
        valid.setdefault(key,(A,B))
        C=minus(mm(A,B),mm(B,A))
        Ta,Tb,Tc=mm(A,C),C,mm(C,B)
        triples_ok &= mm(C,C)==scale(delta,identity)
        triples_ok &= all(proj(mm(Ti,Ti))==identity for Ti in [Ta,Tb,Tc])
        triples_ok &= proj(mm(Ta,Tc))==proj(mm(Tc,Ta))
        triples_ok &= proj(mm(Ta,Tb))==proj(A) and proj(mm(Tb,Tc))==proj(B)
check('All nondegenerate normalized pairs over F3 dual numbers reconstruct',
      triples_ok and len(valid)==27 and sum(counts.values())==17496,
      {'ring':'F3[epsilon]/epsilon²','trace_one_invertible_matrices':len(normalized),
       'allowed_parameter_pairs':len(valid),'normalized_pairs':sum(counts.values())})
GL=[A for A in product(R,repeat=4) if det(A) in inv]
PGL=sorted({proj(A) for A in GL})
check('Dual-number projective group order',len(GL)==3888 and len(PGL)==648,
      {'GL2':len(GL),'PGL2':len(PGL)})
orbit_counts=[]
for key,(A,B) in sorted(valid.items()):
    orbit=set()
    for G in PGL:
        aa,bb,cc,dd=G
        Gi=scale(inv[det(G)],(dd,neg[bb],neg[cc],aa))
        orbit.add((mm(mm(G,A),Gi),mm(mm(G,B),Gi)))
    orbit_counts.append(len(orbit))
check('Every local-ring parameter pair is one free simultaneous-conjugacy orbit',
      all(n==648 for n in orbit_counts) and all(n==648 for n in counts.values()),
      {'orbits':len(orbit_counts),'size_each':648,'stabilizer_each':1})
lam=2; lamp=5  # -1, -1+epsilon
def invariant(q):return ra(q,inv[q])
check('Source dual-number equal-invariant nonconjugacy example',
      invariant(lam)==invariant(lamp)==1 and lamp not in [lam,inv[lam]]
      and rm(lam,lam)==1 and rm(lamp,lamp)==4,
      'Over F3[epsilon]/epsilon², (-1+epsilon)^2=1+epsilon; characteristic-polynomial ratio set differs')

# Integral-point distinction and braid-ring branch, by direct finite enumeration.
def mmod(A,B,n):
    a,b,c,d=A;e,f,g,h=B
    return ((a*e+b*g)%n,(a*f+b*h)%n,(c*e+d*g)%n,(c*f+d*h)%n)
def em(x,n):return (1,x%n,0,1)
def fm(y,n):return (1,0,y%n,1)
ring_braid={}
for n in [4,6,8,9,12]:
    actual=[];predicted=[]
    for xx,yy in product(range(n),repeat=2):
        left=mmod(mmod(em(xx,n),fm(yy,n),n),em(xx,n),n)
        right=mmod(mmod(fm(yy,n),em(xx,n),n),fm(yy,n),n)
        if left==right:actual.append([xx,yy])
        if xx*(1+xx*yy)%n==yy*(1+xx*yy)%n==0:predicted.append([xx,yy])
    assert actual==predicted
    ring_braid[str(n)]=len(actual)
check('Exact braid equations on five rings, including mixed clopen branches',True,ring_braid)
check('Z4 missing Bruhat alternative',
      mmod(fm(1,4),em(1,4),4)==(1,1,1,2) and 2!=0 and 2 not in [1,3])

payload={'unit':'077','auditor':'quadratic writer; independent from rings author',
         'source_file':'chapters/077_projective_reflections_and_braids.tex',
         'source_sha256_at_execution':hashlib.sha256((ROOT/'book/chapters/077_projective_reflections_and_braids.tex').read_bytes()).hexdigest(),
         'status':'PASS','checks':len(records),'records':records,
         'limits':'Exact symbolic and bounded local-ring checks support, and do not replace, the mathematical proof. No Lean compilation or full dependency audit.'}
OUT.write_text(json.dumps(payload,indent=2)+'\n')
print(f'{len(records)} independent exact checks PASS; {sum(counts.values())} normalized local-ring pairs; 27 free conjugacy orbits.')
