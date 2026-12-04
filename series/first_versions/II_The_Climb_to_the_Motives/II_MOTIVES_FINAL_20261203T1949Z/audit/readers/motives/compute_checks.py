"""Exact checks of identities already printed in the supplied papers.
Finite computations verify the displayed instances; they do not prove cycle existence.
"""
from pathlib import Path
import sympy as s,itertools,json,datetime
out=[]
def record(name,ok,details):
 assert ok,name
 out.append({'name':name,'passed':bool(ok),'details':str(details)})
a,b,c,d=s.symbols('a b c d',nonzero=True)
D=a*d-b*c;A=s.Matrix([[a,b],[c,d]]);h=-(a*d+b*c)/(2*c*d);S=s.Matrix([[1,h],[0,1]])
T=s.simplify(S*A)
expected=s.Matrix([[D/(2*d),-D/(2*c)],[c,d]])
record('M015 rank-two comparison product',s.simplify(T-expected)==s.zeros(2),T)
record('M015 image quadric',s.simplify(T[0,0]*T[1,1]+T[0,1]*T[1,0])==0,0)
record('M014 rational elliptic invariants',(-16*(4*(-1)**3+27)==-368) and s.Rational(1728*4*(-1)**3,4*(-1)**3+27)==s.Rational(-6912,23),'-368; -6912/23')
x,a,b=s.symbols('x a b');xp=x+a+b/x
source=x*(x*x+a*x+b)
err=s.factor(source*(1-b/x**2)**2-(xp**3-2*a*xp**2+(a*a-4*b)*xp))
record('M016 two-isogeny identity',err==0,err)
a=s.Integer(2);b=s.Rational(1,2)+s.I
j=s.simplify(256*(a*a-3*b)**3/(b*b*(a*a-4*b)))
j=s.expand_complex(j)
record('M016 elliptic j-invariant',s.simplify(j-(-56512+38144*s.I)/25)==0,j)
record('M016 norm',s.simplify(j*s.conjugate(j)-s.Rational(929714176,125))==0,s.simplify(j*s.conjugate(j)))
x=s.symbols('x');f=x**4-x-1
record('M030 quartic discriminant',s.discriminant(f,x)==-283,s.discriminant(f,x))
record('M030 mod2 irreducibility',s.Poly(f,x, modulus=2).is_irreducible,s.factor(f,modulus=2))
record('M030 mod7 factor degrees',sorted(p.degree() for p,n in s.factor_list(s.Poly(f,x,modulus=7))[1] for _ in range(n))==[1,3],s.factor(f,modulus=7))
perms=list(itertools.permutations(range(4)));ident=tuple(range(4))
def mul(p,q):return tuple(p[q[i]] for i in range(4))
def inv(p):return tuple(p.index(i) for i in range(4))
def comm(p,q):return mul(mul(p,q),mul(inv(p),inv(q)))
def generated(gs):
 S={ident}; todo=[ident]
 while todo:
  x=todo.pop()
  for g in gs:
   y=mul(x,g)
   if y not in S:S.add(y);todo.append(y)
 return S
conj=(0,1,3,2)
N=generated([comm(g,conj) for g in perms]);DD=generated([comm(g,h) for g in N for h in N]);stabilizer=[g for g in perms if g[0]==0]
record('M030 commutator normal subgroup',len(N)==12,sorted(N))
record('M030 second commutator subgroup',len(DD)==4,sorted(DD))
record('M030 quartic intersection',len(generated(list(DD)+stabilizer))==24,'<V4,S3> has order24')
Path('work/motives/computation_results.json').write_text(json.dumps(out,indent=2))
print(json.dumps({'checks':len(out),'all_passed':True},indent=2))
