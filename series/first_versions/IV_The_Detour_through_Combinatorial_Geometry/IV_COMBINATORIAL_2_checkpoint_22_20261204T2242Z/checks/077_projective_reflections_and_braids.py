"""Exact witnesses for unit 077; not a substitute for its manual source audit.

Run with the workspace Python containing SymPy. All finite enumerations below
test declared, bounded claims; no source-reading or coverage verdict is inferred.
"""
from pathlib import Path
from itertools import product
from collections import defaultdict
import json
import sympy as s

results = []

def record(name, condition, evidence):
    assert condition, (name, evidence)
    results.append({'claim': name, 'outcome': 'PASS', 'evidence': evidence})

def zero(M):
    return all(s.cancel(x) == 0 for x in M)

I = s.eye(2)
u, a = s.symbols('u a')
v = a-a*a
delta = s.expand(u+v-4*u*v)
X = s.Matrix([[0,-u],[1,1]])
Y = s.Matrix([[a,a-1],[0,1-a]])
T = X*Y-Y*X
record('Azumaya defining relations', zero(X*X-X+u*I) and
       zero(Y*Y-Y+v*I) and zero(Y*X-X-Y+I+X*Y),
       'Polynomial identities in Z[u,a], v=a-a^2; no division by 2.')
flat = s.Matrix.hstack(*[s.Matrix(4,1,list(M)) for M in [I,X,Y,X*Y]])
record('Faithfully flat splitting basis', s.expand(flat.det()+delta)==0,
       'det(1,X,Y,XY)=-Delta, so the four matrices form a basis when Delta is a unit.')
record('Commutator reconstruction', zero(T*T-delta*I) and
       all(s.expand(M.trace())==0 for M in [T,X*T,T*Y]),
       'T^2=Delta and T,XT,TY all have trace zero.')
record('Marked involutions and products',
       all(zero(M*M-M.trace()*M+M.det()*I) for M in [T,X*T,T*Y,X*Y])
       and zero((X*T)*T-delta*X) and zero(T*(T*Y)-delta*Y),
       'The three lifts are involutory projectively; adjacent products recover X and Y.')
gram=s.Matrix([[(M*N).trace() for N in [I,X,Y,X*Y]] for M in [I,X,Y,X*Y]])
record('Reduced trace pairing', s.expand(gram.det()+delta**2)==0,
       'Trace Gram determinant is -Delta^2, including characteristic two.')
aa,bb,cc,dd,ee,ff,gg,hh,ii=s.symbols('aa bb cc dd ee ff gg hh ii')
A0=s.Matrix([[aa,bb],[cc,-aa]])
A1=s.Matrix([[dd,ee],[ff,-dd]])
A2=s.Matrix([[gg,hh],[ii,-gg]])
record('Converse commutator coefficient',
       zero(A0*A1*A1*A2-A1*A2*A0*A1-(A1*A0*A2).trace()*A1),
       '[T0T1,T1T2]=tr(T1T0T2)T1 for arbitrary traceless two-by-two lifts.')

x,y,t,xp,yp,tp=s.symbols('x y t xp yp tp', nonzero=True)
E=lambda z:s.Matrix([[1,z],[0,1]])
F=lambda z:s.Matrix([[1,0],[z,1]])
H=lambda z:s.diag(z,1/s.sympify(z))
N=lambda z:s.Matrix([[0,-1/s.sympify(z)],[z,0]])
B=lambda xx,tt,yy:E(xx)*H(tt)*F(yy)
D=1+x*y
record('Gauss interchange',zero(F(y)*E(x)-E(x/D)*H(1/D)*F(y/D)),
       'Equality in Z[x,y,(1+xy)^-1].')
D=1+xp*y
record('Big cell product',zero(B(x,t,y)*B(xp,tp,yp)-
       B(x+t*t*xp/D,t*tp/D,yp+tp*tp*y/D)),
       'The last parameter contains tp^2, not tp^-2.')
TT=y*tp/t
record('Other cell product',zero(B(x,t,y)*B(-1/y,tp,yp)-
       N(TT)*F(yp-tp*tp*y-TT*TT*x)),
       'D=0 formula includes the conjugation term -T^2*x.')
record('Weyl conjugation',zero(N(y).inv()*E(x)*N(y)-F(-y*y*x)),
       'The transporter is linear in x with coefficient -y^2.')
comm=E(x)*F(y)*E(-x)*F(-y)
record('Root commutator',zero(comm-s.Matrix([[1+x*y+x*x*y*y,-x*x*y],[x*y*y,1-x*y]])),
       'Both diagonal equations give xy=1 and 3=0 for the anti-diagonal locus.')
record('Braid difference',zero(E(x)*F(y)*E(x)-F(y)*E(x)*F(y)-
       s.Matrix([[0,x*(1+x*y)],[-y*(1+x*y),0]])),
       'Exact annihilator equations before assuming a unit parameter.')
w=s.Matrix([[0,x],[-1/x,0]]); rho=w*E(x)
record('Weyl and order-three lifts',zero(w*w+I) and zero(rho**3-I),
       'w(x)^2=-I and rho(x)^3=I over Z[x,x^-1].')
record('External scaling',zero(s.diag(x,1)*(s.Matrix([[0,1],[-1,-1]]))*s.diag(1/x,1)-rho),
       'The order-three parameter has weight one under diag(x,1).')
record('Big cell worked examples',B(2,3,1)*B(1,2,0)==s.Matrix([[s.Rational(22,3),s.Rational(13,6)],[s.Rational(2,3),s.Rational(1,3)]]) and
       zero(B(2,3,1)*B(-1,2,0)-N(s.Rational(2,3))*F(-s.Rational(44,9))),
       'Both numerical examples in the text, over Q.')

l1,l2=s.symbols('l1 l2',nonzero=True)
A=s.Matrix([[l1,l1],[0,l2]]);B=s.Matrix([[l2,0],[-l2,l1]])
record('Tuba-Wenzl two-dimensional pair',zero(A*B*A-B*A*B) and
       zero((A*B)**3+(l1*l2)**3*I),
       'Braid relation and central scalar -(lambda1 lambda2)^3.')
vec=s.Matrix([l1,l2-l1]); wedge=s.det(s.Matrix.hstack(vec,B*vec))
record('Two-dimensional common eigenline',s.factor(wedge+l1*(l1*l1-l1*l2+l2*l2))==0,
       'The second A-eigenline is B-invariant exactly at the stated quadratic.')
A=s.diag(l1,l2);B=s.Matrix([[l1,1],[0,l2]])
record('Indecomposable extension equation',zero(A*B*A-B*A*B-
       s.Matrix([[0,-(l1*l1-l1*l2+l2*l2)],[0,0]])),
       'The normalized nonsplit extension satisfies the braid relation precisely at the primitive-sixth-root equation.')
z=s.symbols('z');psi5=z*z+z-1;psi15=z**4-z**3-4*z*z+4*z+1
record('Wild order polynomial collision',s.Poly(psi15-psi5**2,z,modulus=3).is_zero,
       'Psi15=Psi5^2 modulo 3; semisimple fifth-order points therefore falsify an unqualified order-15 test.')
record('Golden units',s.rem((z+2)*(1-z)-1,psi5,z)==0 and
       s.rem((z-1)*(-z-2)-1,psi5,z)==0,
       '(alpha+2)^-1=1-alpha and (alpha-1)^-1=-alpha-2 over Z[alpha].')
record('F19 split golden criterion',9*9%19==5 and (1+6*6)%19==18 and 18%5!=0,
       'sqrt(5)=9; -1=1^2+6^2; multiplicative group order 18 has no fifth root of unity.')
eps=s.symbols('eps')
dual=lambda p:s.Poly(s.rem(s.expand(p),eps**2,eps),eps,modulus=3)
lam=-1+eps;laminv=-1-eps
record('Infinitesimal trace counterexample',dual(lam*laminv-1).is_zero and
       dual(lam+laminv+2).is_zero and not dual(lam+1).is_zero and
       not dual(lam*lam-1).is_zero,
       'Exact arithmetic in F3[epsilon]/epsilon^2: equal invariant, distinct inverse-ratio class, and different projective squares.')
alpha=s.symbols('alpha');golden=s.groebner([a*a-a+1-alpha,alpha*alpha+alpha-1],a,alpha)
Yg=s.Matrix([[a,a-1],[0,1-a]])
Y5=Yg**5
record('Golden projective fifth order',all(golden.reduce(s.expand(p))[1]==0 for p in
       [Y5[0,1],Y5[1,0],Y5[0,0]-Y5[1,1]]),
       'Y^5 is scalar over the full integral golden algebra, before inverting any prime.')

class Field:
    def __init__(self,q):self.q=q
    def add(self,a,b):
        if self.q==4:return a^b
        if self.q==9:return (a%3+b%3)%3+3*((a//3+b//3)%3)
        return (a+b)%self.q
    def neg(self,a):
        if self.q==4:return a
        if self.q==9:return (-a%3)%3+3*((-(a//3))%3)
        return -a%self.q
    def sub(self,a,b):return self.add(a,self.neg(b))
    def mul(self,a,b):
        if self.q==9:
            a0,a1=a%3,a//3;b0,b1=b%3,b//3
            return (a0*b0+a1*b1)%3+3*((a0*b1+a1*b0+2*a1*b1)%3)
        if self.q!=4:return a*b%self.q
        out=0
        while b:
            if b&1:out^=a
            b>>=1;a<<=1
            if a&4:a^=7
        return out
    def inv(self,a):
        assert a
        return next(b for b in range(1,self.q) if self.mul(a,b)==1)

def finite_triples(q):
    f=Field(q);add=f.add;mul=f.mul;sub=f.sub
    ident=(1,0,0,1)
    def det(m):return sub(mul(m[0],m[3]),mul(m[1],m[2]))
    def norm(m):
        c=f.inv(next(x for x in m if x));return tuple(mul(c,x) for x in m)
    def mm(m,n):
        a,b,c,d=m;e,ff,g,h=n
        return norm((add(mul(a,e),mul(b,g)),add(mul(a,ff),mul(b,h)),
                     add(mul(c,e),mul(d,g)),add(mul(c,ff),mul(d,h))))
    group=sorted({norm(m) for m in product(range(q),repeat=4) if det(m)})
    idx={m:i for i,m in enumerate(group)};one=idx[ident]
    table=[[idx[mm(m,n)] for n in group] for m in group]
    inv=[next(j for j in range(len(group)) if table[i][j]==one) for i in range(len(group))]
    invol=[i for i in range(len(group)) if i!=one and table[i][i]==one]
    alpha=[]
    two=add(1,1)
    for m in group:
        tr=add(m[0],m[3]);alpha.append(sub(mul(mul(tr,tr),f.inv(det(m))),two))
    classes=defaultdict(set)
    for i,k in product(invol,repeat=2):
        if table[i][k]!=table[k][i]:continue
        for j in invol:
            r0=table[i][j];r1=table[j][k]
            if table[r0][r0]==one or table[r1][r1]==one or table[r0][r1]==table[r1][r0]:continue
            classes[alpha[r0],alpha[r1]].add((i,j,k))
    params={(a,b) for a,b in product(range(q),repeat=2)
            if add(a,two) and add(b,two) and add(a,b)}
    assert set(classes)==params
    for key,triples in classes.items():
        t0=next(iter(triples)); orbit={tuple(table[table[g][h]][inv[g]] for h in t0) for g in range(len(group))}
        assert orbit==triples and len(orbit)==len(group)
    record(f'Complete PGL2(F{q}) triple orbit test',True,
           {'group_order':len(group),'involutions':len(invol),'parameter_pairs':len(params),
            'nondegenerate_triples':sum(map(len,classes.values())),
            'conclusion':'One free conjugacy orbit for each prescribed unit-locus parameter pair; every involutory triple examined.'})

for q in [2,3,4,5,7]:finite_triples(q)

f=Field(9);add=f.add;mul=f.mul
def norm9(m):
    c=f.inv(next(x for x in m if x));return tuple(mul(c,x) for x in m)
def mm9(m,n):
    a,b,c,d=m;e,ff,g,h=n
    return norm9((add(mul(a,e),mul(b,g)),add(mul(a,ff),mul(b,h)),
                  add(mul(c,e),mul(d,g)),add(mul(c,ff),mul(d,h))))
one=(1,0,0,1);M=norm9((4,2,1,1));T=norm9((2,0,0,1))
def order9(m):
    v=one
    for n in range(1,721):
        v=mm9(v,m)
        if v==one:return n
seen={one};front=[one]
while front:
    v=front.pop()
    for gen in [M,T]:
        w=mm9(v,gen)
        if w not in seen:seen.add(w);front.append(w)
record('Characteristic-three golden A5 model',
       (order9(M),order9(T),order9(mm9(T,M)),len(seen))==(5,2,3,60),
       'Over F9=F3[alpha]/(alpha^2+alpha+2), the displayed M,T generate 60 projectivities with orders 5,2 and TM of order 3.')

report={'unit':'077','scope':'Exact symbolic identities and declared finite tests; manual mathematical and source audit remains separate.',
        'results':results,'count':len(results)}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'count':len(results),'outcomes':{r['outcome'] for r in results}},default=list))
