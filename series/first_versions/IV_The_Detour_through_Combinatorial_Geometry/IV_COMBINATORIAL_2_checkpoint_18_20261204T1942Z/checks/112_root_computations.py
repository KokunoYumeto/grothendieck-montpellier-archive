#!/usr/bin/env python3
"""Independent exact audit of selected unit-112 deductions.
No original verification program is imported or rerun. Input polynomials are read
from the pinned author's repository; their construction is not certified here.
"""
from pathlib import Path
from math import gcd,isqrt
import json, hashlib, sys
import sympy as sp
ROOT=Path(__file__).resolve().parents[2]
REPO=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'external_sources/quadratic/isolated_sporadic-88bc530a6709934bf9fab7fc81063304eb06fe95'
out=[]
def check(name, actual, expected):
    assert actual==expected,(name,actual,expected)
    out.append(dict(check=name,actual=actual,expected=expected,status='PASS'))
def trim(a):
    while a and a[-1]==0:a.pop()
    return a

def rem(a,b,p):
    a=trim([x%p for x in a]); b=trim([x%p for x in b])
    while len(a)>=len(b):
        c=a[-1]*pow(b[-1],-1,p)%p;k=len(a)-len(b)
        for i,v in enumerate(b):a[k+i]=(a[k+i]-c*v)%p
        trim(a)
    return a

def mul(a,b,f,p):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
    return rem(c,f,p)

def power(a,n,f,p):
    r=[1]
    while n:
        if n&1:r=mul(r,a,f,p)
        a=mul(a,a,f,p);n//=2
    return r

def sub(a,b,p):
    r=[0]*max(len(a),len(b))
    for i,x in enumerate(a):r[i]=(r[i]+x)%p
    for i,x in enumerate(b):r[i]=(r[i]-x)%p
    return trim(r)

def pgcd(a,b,p):
    while b:a,b=b,rem(a,b,p)
    return [v*pow(a[-1],-1,p)%p for v in a] if a else []

def irreducible(coeff,p):
    f=trim([v%p for v in coeff]);n=len(f)-1;x=[0,1];xp=x
    primes=list(sp.factorint(n)); tests={n//r for r in primes}
    for k in range(1,n+1):
        xp=power(xp,p,f,p)
        if k in tests and len(pgcd(f,sub(xp,x,p),p))!=1:return False
    return sub(xp,x,p)==[]

inp=REPO/'level-83/records/minima-all.json'
data=json.loads(inp.read_text()); x=sp.symbols('x')
for i,(c,p,lc,nc,deg2) in enumerate(zip(data['x_norms'],[11,29],[3319**2,167**2],[-1101379019,-95955529],[[9,48],[9,15,33]]),1):
    check(f'83 norm {i}: degree and leading coefficients',[len(c)-1,c[-1],c[-2]],[57,lc,nc])
    check(f'83 norm {i}: independent Rabin irreducibility mod {p}',irreducible(c,p),True)
    F=sp.Poly(sum(v*x**j for j,v in enumerate(c)),x,modulus=2)
    factors=sp.factor_list(F)[1]
    check(f'83 norm {i}: squarefree splitting degrees at 2',sorted([f.degree() for f,e in factors for _ in range(e)]),deg2)
    check(f'83 norm {i}: unramified factor exponents',[e for f,e in factors],[1]*len(factors))

# Enumerate reduced primitive positive definite forms. Boundary sign convention
# counts each SL2(Z)-class once; the discriminants here are fundamental.
def forms(D):
    r=[]
    for a in range(1,isqrt(abs(D)//3)+2):
        for b in range(-a,a+1):
            if (b*b-D)%(4*a):continue
            c=(b*b-D)//(4*a)
            if a>c or gcd(gcd(a,abs(b)),c)!=1:continue
            if (abs(b)==a or a==c) and b<0:continue
            r.append([a,b,c])
    return r
for D,h in [(-24,2),(-83,3),(-131,5),(-7,1)]:
    check(f'primitive reduced class number {D}',len(forms(D)),h)

# Exact counts on E83 over F2 and F4, using bit-polynomial arithmetic.
def fm(a,b):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
        if a&4:a^=7
    return r
for q,want in [(2,4),(4,8)]:
    pts=[(a,b) for a in range(q) for b in range(q)
         if fm(b,b)^fm(a,b)^b^fm(fm(a,a),a)^fm(a,a)^a==0]
    check(f'E83 F{q} point count including infinity',len(pts)+1,want)
# The zeros of x(x+1)y are the five displayed points. Their local orders:
# at (0,0), x and y both order 1; at (0,1), x order 1;
# at (1,1), x+1 order 2; at the two remaining y=0 roots, y order 1.
zeros=[(a,b) for a in range(4) for b in range(4)
       if fm(b,b)^fm(a,b)^b^fm(fm(a,a),a)^fm(a,a)^a==0 and fm(fm(a,a^1),b)==0]
check('E83 norm zeros over F4',sorted(zeros),[(0,0),(0,1),(1,1),(2,0),(3,0)])
check('E83 split-node count',(2+1+2)*41,205)
check('E83 minimal translate inequality',[b for b in range(0,59) if b<=5*b-205][0],52)

# Exact integer endpoint obstruction in the two-component symmetric-power proof.
for s,r,last in [(480,49,265),(850,71,461)]:
    feasible=[d for d in range(last+1) if s+r<=d+2*(d//2)]
    check(f'symmetric node inequality surviving d <= {last}',feasible,[last])
    B=(last-1)//2;nu=s-1
    check(f'forced final node at degree {last}',[2*B+s-nu,nu+r],[last,4*B])

# Enumeration behind the F5 base-36 gonality certificate, without its jet inputs.
# Degree seven divisors containing at least three distinct rational points.
# Exactly k distinct rational places support total rational multiplicity m:
# choose(15,k)*choose(m-1,k-1).
def rational_divisors(m):
    return sum(int(sp.binomial(15,k)*sp.binomial(m-1,k-1)) for k in range(3,min(15,m)+1))
check('base36 rational-only divisor count',rational_divisors(7),115635)
check('base36 nonrational degree 2 count',5*rational_divisors(5),55965)
check('base36 nonrational degree 3 count',49*rational_divisors(4),133770)
check('base36 nonrational degree 4 count',(144+int(sp.binomial(5+1,2)))*rational_divisors(3),72345)

# Exact maximal determinant descent degree and Kummer ramification consistency.
vals=[120*r-50*r*(r-1)//2 for r in range(1,12)]
check('121 maximal determinant degree',[max(vals),vals.index(max(vals))+1,max(vals)//11],[210,3,19])
check('121 ramification count',(2*526-2-11*(2*26-2))//10,50)
check('121 Kummer genus',1+(11*(2*1-2)+5*(11-1))//2,26)

report=dict(auditor='root',source_input=str(inp.relative_to(ROOT)),source_sha256=hashlib.sha256(inp.read_bytes()).hexdigest(),checks=out,number=len(out),status='PASS',limitations='The norm polynomials are source inputs: their q-expansion construction is not rerun. Large differential-jet and modular-symbol computations are not certified by these finite checks.')
target=ROOT/'book/checks/112_root_computations.json';target.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(dict(status='PASS',checks=len(out),report=str(target))))
