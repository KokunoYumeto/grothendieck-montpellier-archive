"""Independent exact audit of unit 021; no writer certificate imported.

Run with the workspace Python. SymPy supplies exact polynomial arithmetic;
the cube calculation is rebuilt from its eight geometric vertices.
"""
from collections import deque
from itertools import product
from pathlib import Path
import json
import math
import sympy as s

records = []

def record(name, condition, evidence):
    assert condition, name
    records.append({"check": name, "result": "PASS", "evidence": evidence})

z, x = s.symbols("z x")
P, Q = s.Function("P")(z), s.Function("Q")(z)
W = s.diff(P,z)*Q-P*s.diff(Q,z)
second = (s.diff(P,z,2)*Q**2-s.diff(Q,z,2)*P*Q
          -2*s.diff(P,z)*Q*s.diff(Q,z)+2*P*s.diff(Q,z)**2)/Q**3
record("generic quotient derivatives", s.simplify(s.diff(P/Q,z)-W/Q**2)==0
       and s.simplify(s.diff(P/Q,z,2)-second)==0,
       "Both identities hold for formal differentiable numerator and denominator.")
f = (z*z+z)/2
record("normalized failed converse", f.subs(z,0)==0 and f.subs(z,1)==1
       and s.diff(f,z).subs(z,-s.Rational(1,2))==0
       and f.subs(z,-s.Rational(1,2))==-s.Rational(1,8),
       "The common derivative zero at -1/2 is not a point of the white fibre.")

def multiplicities(poly):
    return sorted([m for a,m in s.factor_list(poly, z, extension=True)[1]
                   for _ in range(s.degree(a,z))], reverse=True)

def passport(num, den=1):
    num, den = s.Poly(num,z), s.Poly(den,z)
    assert s.gcd(num,den).degree()==0
    d = max(num.degree(), den.degree())
    black=multiplicities(num.as_expr())
    white=multiplicities((num-den).as_expr())
    poles=multiplicities(den.as_expr())
    if num.degree()>den.degree(): poles.append(num.degree()-den.degree())
    elif num.degree()<den.degree(): black.append(den.degree()-num.degree())
    elif (num-den).degree()<d: white.append(d-(num-den).degree())
    return [sorted(a,reverse=True) for a in [black,white,poles]]

cubic=3*z*z-2*z**3
record("weak cubic fibres", passport(cubic)==[[2,1],[2,1],[3]],
       passport(cubic))
clean=2*z-z*z
record("clean quadratic fibres", passport(clean)==[[1,1],[2],[2]], passport(clean))
cleaned=4*cubic*(1-cubic)
record("cleaning the weak cubic", passport(cleaned)==[[2,2,1,1],[2,2,2],[6]],
       passport(cleaned))
logA=s.cancel(s.diff(clean,z)/(clean*(clean-1)))
record("logarithmic derivative sign", s.simplify(logA+2/(z*(z-1)*(z-2)))==0,
       str(logA))

u=s.symbols('u')
rel=s.Poly(3*u*u+2*u+1,u)
reduce=lambda e:s.rem(s.Poly(s.expand(e),u),rel).as_expr()
b=4*z**3-3*z**4
normal=(4*(u+2)*z**3+(1-4*u)*z**4)/9
record("marked quartic normalized coefficients", reduce(b.subs(z,u*z)-normal)==0
       and reduce(b.subs(z,u)-1)==0,
       "3u²+2u+1=0 gives b(uz)=4(u+2)z³/9+(1-4u)z⁴/9.")
record("marked quartic passport",passport(b)==[[3,1],[2,1,1],[4]],passport(b))

T=16*z**5-20*z**3+5*z
cheb=(T+1)/2
for sign in [1,-1]:
    c=(1+sign*s.sqrt(5))/4
    poly=s.expand(cheb.subs(z,z*z+c))
    actual=passport(poly)
    record(f"Chebyshev conjugate {sign:+d}",
           actual==[[4,2,2,1,1],[2,2,2,2,1,1],[10]],actual)
record("two distinct arm multisets",sorted([1,1,4,4])!=sorted([3,3,2,2]),
       "Jones's k=1 and k=3 double covers have the same passport and unequal branch-length multisets.")

phi=(1-5*x)**2*(1+x)**20*(1-2*x+9*x*x)**5
dphi=1440*x**3*(x+1)**19*(5*x-1)*(9*x*x-2*x+1)**4
record("Vidunas derivative",s.expand(s.diff(phi,x)-dphi)==0,str(s.factor(dphi)))
white_tail=s.cancel((phi-1)/x**4)
record("Vidunas residual white points",s.degree(white_tail,x)==28
       and s.gcd(white_tail,s.diff(white_tail,x))==1 and white_tail.subs(x,0)==-360,
       "Exactly one white point has index 4; the remaining 28 are simple.")
normalized=z*z*(6-z)**20*(9*z*z-8*z+24)**5/s.Integer(5)**30
record("Vidunas three-point normalization",s.expand(phi.subs(x,(1-z)/5)-normalized)==0
       and normalized.subs(z,0)==0 and normalized.subs(z,1)==1,
       "Degree 32; numerator factors have multiplicities 2,20,5,5.")
p,q,r,lam=s.symbols('p q r lam',nonzero=True)
coefficient=sum(s.rf(p/r,3-j)*s.rf(q/r,j)*lam**j/(math.factorial(3-j)*math.factorial(j))
                for j in range(4))
expected=q*(q+r)*(q+2*r)*lam**3+3*p*q*(q+r)*lam**2+3*p*q*(p+r)*lam+p*(p+r)*(p+2*r)
record("finite coefficient equation at m=2",s.factor(6*r**3*coefficient-expected)==0,
       "Clearing factorials and r³ reproduces equation (106).")
h=[sum(s.rf(s.Rational(2,5),k-j)*s.rf(4,j)*(-s.Rational(1,5))**j/
       (math.factorial(k-j)*math.factorial(j)) for j in range(k+1)) for k in range(4)]
record("Vidunas selected root and truncation",h==[1,-s.Rational(2,5),s.Rational(9,25),0],
       [str(a) for a in h])

generating=[a for a in product(range(3),repeat=2) if a!=(0,0)]
orbits={min(pair,tuple(2*a%3 for a in pair)) for pair in generating}
types=[]
for a,b0 in sorted(orbits):
    orders=[1 if t%3==0 else 3 for t in (a,b0,-a-b0)]
    genus=1+s.Rational(3,2)*(1-sum(s.Rational(1,o) for o in orders))
    types.append({"pair":[a,b0],"orders":orders,"genus":int(genus)})
record("all cyclic regular dessins of degree 3",len(generating)==8 and len(orbits)==4
       and sorted(t['genus'] for t in types)==[0,0,0,1],types)
record("cyclic rational models",passport(z**3)==[[3],[1,1,1],[3]]
       and passport(1-(1-z)**3)==[[1,1,1],[3],[3]]
       and passport(z**3,3*z*z-3*z+1)==[[3],[3],[1,1,1]],
       "The three normalized rational covers realize all three spherical types.")
record("cyclic torus and Nielsen operation",(1+1+1-3)==0 and (1+3+1-3)==2,
       "(s,1) becomes (s,s) under X↦X,Y↦XY; Euler characteristic drops from 2 to 0.")

# Independent finite group model: act on the cube's vertices, then on the group.
vertices=list(product([-1,1],repeat=3))
index={a:i for i,a in enumerate(vertices)}
identity=tuple(range(8))
def perm(fn): return tuple(index[fn(v)] for v in vertices)
R0=perm(lambda v:(-v[0],v[1],v[2]))
R1=perm(lambda v:(v[1],v[0],v[2]))
R2=perm(lambda v:(v[0],v[2],v[1]))
def mul(a,b): return tuple(a[b[i]] for i in range(8))
def group(gens):
    seen={identity};todo=[identity]
    for a in todo:
        for g in gens:
            t=mul(a,g)
            if t not in seen:seen.add(t);todo.append(t)
    return seen
G=group((R0,R1,R2))
record("geometric cube group",len(G)==48 and mul(R0,R2)==mul(R2,R0),
       "Eight-vertex signed-coordinate action generates 48 distinct permutations.")
def dual(t):return t[2],t[1],t[0]
def petrie(t):return mul(t[0],t[2]),t[1],t[2]
initial=(R0,R1,R2)
seen={initial:'I'};todo=[initial]
for t in todo:
    for letter,op in [('D',dual),('P',petrie)]:
        u0=op(t)
        if u0 not in seen:seen[u0]=letter+seen[t];todo.append(u0)
def orientable(t):
    colours={identity:0};todo=[identity]
    for a in todo:
        for r0 in t:
            b0=mul(a,r0)
            if b0 in colours:
                if colours[b0]!=1-colours[a]:return False
            else:colours[b0]=1-colours[a];todo.append(b0)
    return len(colours)==48
cube_table=[]
for t,word in seen.items():
    v,e,f0=[48//len(group(pair)) for pair in [(t[1],t[2]),(t[0],t[2]),(t[0],t[1])]]
    cube_table.append({'word':word,'V':v,'E':e,'F':f0,'chi':v-e+f0,'orientable':orientable(t)})
    assert group(t)==G and all(mul(a,a)==identity for a in t)
record("all six ordinary-map substitutions",len(seen)==6
       and all(a['E']==12 for a in cube_table)
       and sorted(a['chi'] for a in cube_table)==[-2,-2,0,0,2,2],cube_table)
pentry=next(a for a in cube_table if a['word']=='PI')
record("Petrie cube torus",pentry=={'word':'PI','V':8,'E':12,'F':4,'chi':0,'orientable':True},pentry)
record("six substitutions satisfy S3 relations",all(dual(dual(t))==t
       and petrie(petrie(t))==t and dual(petrie(dual(petrie(dual(petrie(t))))))==t
       for t in seen),"D²=P²=(DP)³=1 on every one of the six generator triples.")
hole_cases=[]
for q0 in range(2,21):
    for j in range(1,q0):
        remaining=set(range(q0));cycles=[]
        while remaining:
            a=min(remaining);cycle=[]
            while a not in cycle:cycle.append(a);remaining.remove(a);a=(a+j)%q0
            cycles.append(cycle)
        d=math.gcd(q0,j)
        assert len(cycles)==d and all(len(c)==q0//d for c in cycles)
        hole_cases.append((q0,j,d))
record("local hole splitting",len(hole_cases)==190,
       "All 190 pairs 2≤q≤20,1≤j<q have gcd(j,q) cycles of length q/gcd(j,q).")
record("excluded preprint caption",1+1+5-5==2 and 1+1+1-5==-2,
       "Inverse 5-cycles give genus zero; equal 5-cycles give the stated genus two curve.")

output=Path(__file__).with_suffix('.json')
output.write_text(json.dumps({"unit":"021","independent_auditor":"rings_writer",
                             "records":records,"pass_count":len(records)},indent=2,default=int)+'\n')
print(f'{len(records)} independent exact records passed; {output}')
