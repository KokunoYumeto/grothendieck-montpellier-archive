"""Independent exact checks of the finite computations used in section 5.
No external data or numerical approximation is used.
"""
from itertools import permutations, combinations
from collections import Counter
from math import gcd
import json
from pathlib import Path

def mul(a,b):
    return tuple(a[b[i]] for i in range(len(a)))
def inv(a):
    q=[0]*len(a)
    for i,j in enumerate(a): q[j]=i
    return tuple(q)
def power(a,k):
    q=tuple(range(len(a)))
    for _ in range(k): q=mul(q,a)
    return q
def cyc(a):
    unseen=set(range(len(a)));out=[]
    while unseen:
        i=min(unseen);j=i;n=0
        while j in unseen: unseen.remove(j);n+=1;j=a[j]
        out.append(n)
    return tuple(sorted(out))
def conj(a,p):return mul(mul(p,a),inv(p))

c=tuple(list(range(1,7))+[0])
triples=[]
for a in permutations(range(7)):
    if cyc(a)!=(2,2,3):continue
    b=mul(inv(a),inv(c))
    if cyc(b)==(1,1,1,2,2):triples.append((a,b))
remaining=set(triples);classes=[]
while remaining:
    a,b=min(remaining)
    orbit={(conj(a,power(c,k)),conj(b,power(c,k))) for k in range(7)}
    assert len(orbit)==7
    classes.append((a,b));remaining-=orbit
assert len(triples)==14 and len(classes)==2
powering=[]
for a,b in classes:
    row=[]
    for j in range(42):
        if gcd(j,42)!=1:continue
        aj,bj=power(a,j),power(b,j)
        witness=next((p for p in permutations(range(7)) if conj(a,p)==aj and conj(b,p)==bj),None)
        assert witness is not None
        row.append(j)
    powering.append(row)

# T_l=F_2^l/<all ones>, represented in the basis e_1,...,e_{l-1}.
def plane(a,b):return tuple(sorted((a,b,a^b)))
def quotient_counts(l):
    e=[(1<<(l-1))-1]+[1<<(i-1) for i in range(1,l)]
    def linear(v,images):
        out=0
        for i in range(l-1):
            if v>>i&1:out^=images[i]
        return out
    def shift(v,j):return linear(v,[e[(i-j)%l] for i in range(1,l)])
    def mult(v,k):return linear(v,[e[(k*i)%l] for i in range(1,l)])
    def shifted(H,j):return tuple(sorted(shift(v,j) for v in H))
    def multiplied(H,k):return tuple(sorted(mult(v,k) for v in H))
    planes={plane(a,b) for a,b in combinations(range(1,1<<(l-1)),2)}
    classes={min(shifted(H,j) for j in range(l)) for H in planes}
    sizes=Counter();rgen=Counter()
    for H in classes:
        orbit={shifted(H,j) for j in range(l)}
        assert len(orbit)==l
        stabilizer=[k for k in range(1,l) if multiplied(H,k) in orbit]
        sizes[len(stabilizer)]+=1
        r=sum(v in H for v in e)
        q=1<<(l-3)
        g=1+q*(l-r-4)//4
        rgen[(r,g)]+=1
    return {'planes':len(planes),'cyclic_classes':len(classes),'stabilizer_distribution':dict(sizes),'inertia_genus_distribution':{str(k):v for k,v in sorted(rgen.items())}}

results={'degree7':{'labelled_triples':len(triples),'classes':len(classes),'units_fixing_each_class':powering},'ell5':quotient_counts(5),'ell7':quotient_counts(7)}
assert results['ell5']['planes']==35 and results['ell5']['cyclic_classes']==7
assert results['ell5']['stabilizer_distribution']=={2:6,4:1}
assert results['ell7']['stabilizer_distribution']=={6:2,3:4,2:33,1:54}
try:
    import sympy as s
    x,a=s.symbols('x a');F=x**3*(x*x-2*x+a)**2
    q=7*x*x-10*x+3*a;amin=49*a*a-476*a+400
    rem=s.rem(F,q,x)
    A=s.factor(s.expand(rem).coeff(x));B=s.factor(s.expand(rem).coeff(x,0))
    assert s.rem(s.together(A),amin,a)==0
    V=s.factor(s.rem(B,amin,a))
    assert s.rem(s.diff(F,x)-x*x*(x*x-2*x+a)*q,amin,a)==0
    results['degree7']['critical_linear_coefficient']=str(A)
    results['degree7']['normalized_critical_value']=str(V)
except ImportError:
    results['degree7']['polynomial_check']='sympy unavailable'
Path('deliverables/VERIFICATION/dessins_checks.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
