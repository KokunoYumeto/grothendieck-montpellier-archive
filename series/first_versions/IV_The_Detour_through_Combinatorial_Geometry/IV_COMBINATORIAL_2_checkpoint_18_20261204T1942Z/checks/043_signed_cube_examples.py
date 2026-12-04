"""Finite certificates for unit 043, independently constructed from coordinates.

These establish the enumerated finite examples and displayed identities.  The
nineteen-case rerun imports our earlier independent rational implementation,
not the preprint's program.  It does not certify its analytic inputs or Lean.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, prod, lcm, comb
from pathlib import Path
import hashlib
import importlib.util
import json
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_suffix('.json')
records = []

def record(name, **details):
    records.append(dict(name=name, status='PASS', **details))
    print(name, 'PASS', flush=True)

def signed_group(n):
    return [(p, e) for p in permutations(range(n))
            for e in product((-1, 1), repeat=n)]

def action(g, x):
    p, e = g
    y = [0]*len(x)
    for i in range(len(x)):
        y[p[i]] = e[i]*x[i]
    return tuple(y)

def multiply(g, h):
    p, e = g; q, f = h
    return tuple(p[q[i]] for i in range(len(p))), tuple(f[i]*e[q[i]] for i in range(len(p)))

def inverse(g):
    p, e = g; q = [0]*len(p); f = [0]*len(p)
    for i,j in enumerate(p): q[j]=i; f[j]=e[i]
    return tuple(q), tuple(f)

def cycle_type(g):
    p,e=g; seen=set(); pos=[]; neg=[]
    for i in range(len(p)):
        if i in seen: continue
        j=i; m=0; sign=1
        while j not in seen:
            seen.add(j); m+=1; sign*=e[j]; j=p[j]
        (pos if sign==1 else neg).append(m)
    return tuple(sorted(pos)), tuple(sorted(neg))

def poly_from_positive_cycles(cycles):
    p=[1]
    for m in cycles:
        z=p+[0]*m
        for i,a in enumerate(p): z[i+m]+=2*a
        p=z
    return p

def ray(x):
    for a in x:
        if a: return tuple(a*b for b in x)
    return tuple(x)

all_counts=[]
for n in range(1,6):
    group=signed_group(n)
    faces=list(product((-1,0,1), repeat=n))
    histogram=Counter(); face_tests=0
    for g in group:
        ty=cycle_type(g); histogram[ty]+=1
        counts=[0]*(n+1)
        for face in faces:
            if action(g,face)==face: counts[sum(x!=0 for x in face)]+=1
            face_tests+=1
        expected=poly_from_positive_cycles(ty[0]); expected += [0]*(n+1-len(expected))
        assert counts==expected
        p,e=g
        det=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*prod(e)
        assert det==(-1)**(n-len(ty[0]))
        h=(tuple(range(n)),(1,)*n); order=0
        while True:
            h=multiply(g,h); order+=1
            if h==(tuple(range(n)),(1,)*n): break
        assert order==lcm(*(ty[0]+tuple(2*m for m in ty[1])))
    for (pos,neg),number in histogram.items():
        cp,cn=Counter(pos),Counter(neg)
        denominator=prod((2*m)**(cp[m]+cn[m])*factorial(cp[m])*factorial(cn[m]) for m in set(pos+neg))
        assert number==2**n*factorial(n)//denominator
    all_counts.append(dict(n=n,elements=len(group),classes=len(histogram),face_tests=face_tests))
record('signed cycles, class sizes, orders, determinants and actual invariant faces', dimensions=all_counts)

group=signed_group(3); unseen=set(group); actual_classes=[]
while unseen:
    g=next(iter(unseen))
    orbit={multiply(multiply(h,g),inverse(h)) for h in group}
    assert len({cycle_type(k) for k in orbit})==1
    actual_classes.append((cycle_type(g),len(orbit))); unseen-=orbit
assert len(actual_classes)==10
record('actual conjugation orbits in the 48-element group', classes=sorted(actual_classes))

v=[(1,1,1),(-1,1,1),(1,-1,1),(1,1,-1)]
labels={ray(x):i for i,x in enumerate(v)}
explicit=[lambda x:(-x[1],x[0],x[2]),lambda x:(x[0],-x[1],-x[2]),lambda x:(-x[0],x[2],x[1])]
obtained=[tuple(labels[ray(f(x))] for x in v) for f in explicit]
assert obtained==[(1,3,0,2),(1,0,3,2),(1,0,2,3)]
images=set()
for g in group:
    p,e=g
    det=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))*prod(e)
    if det==1: images.add(tuple(labels[ray(action(g,x))] for x in v))
assert images==set(permutations(range(4)))
record('three named rotations and every diagonal permutation', named_permutations=obtained, rotations=len(images))

def points_in_face(face):
    return {ray(p) for p in product(*[(-1,0,1) if t==0 else (t,) for t in face])}

def contained(f,g):
    return all(y==0 or x==y for x,y in zip(f,g))

quotient_checks=[]
for n in range(2,6):
    fs=[f for f in product((-1,0,1),repeat=n) if any(f)]
    points={f:points_in_face(f) for f in fs}
    comparisons=0; intersections=Counter()
    for f in fs:
        for g in fs:
            opposite=tuple(-x for x in g)
            assert (points[f]<=points[g])==(contained(f,g) or contained(f,opposite))
            # Intersect in the original representative before projectivizing.
            pieces=[]
            for h in [g,opposite]:
                if all(not(x and y and x!=y) for x,y in zip(f,h)):
                    meet=tuple(x or y for x,y in zip(f,h))
                    pieces.append(points[meet])
            assert set.union(set(),*pieces)==points[f]&points[g]
            if len(pieces)==2: assert not(pieces[0]&pieces[1])
            comparisons+=1; intersections[len(pieces)]+=1
    quotient_checks.append(dict(n=n,comparisons=comparisons,intersection_components=dict(intersections)))
record('projective closed-face containment and disconnected intersections', checks=quotient_checks)

aut_counts=[]
for n in range(2,5):
    fs=sorted({ray(f) for f in product((-1,0,1),repeat=n) if any(f)})
    points={f:points_in_face(f) for f in fs}
    ranks={j:[f for f in fs if f.count(0)==j] for j in range(n)}
    children={g:frozenset(f for f in ranks[g.count(0)-1] if points[f]<=points[g])
              for g in fs if g.count(0)>0}
    targets={}
    for j in range(1,n):
        targets[j]=defaultdict(list)
        for g in ranks[j]: targets[j][children[g]].append(g)
    def extend(mapping,j):
        if j==n: return 1
        groups=defaultdict(list)
        for f in ranks[j]: groups[frozenset(mapping[c] for c in children[f])].append(f)
        if set(groups)!=set(targets[j]): return 0
        if any(len(a)!=len(targets[j][key]) for key,a in groups.items()): return 0
        choices=[]
        for key,a in groups.items():
            choices.append([dict(zip(a,b)) for b in permutations(targets[j][key])])
        answer=0
        for selection in product(*choices):
            enlarged=dict(mapping)
            for dct in selection: enlarged.update(dct)
            answer+=extend(enlarged,j+1)
        return answer
    number=sum(extend(dict(zip(ranks[0],p)),1) for p in permutations(ranks[0]))
    assert number==2**(n-1)*factorial(n)
    cells=Counter(f.count(0) for f in fs)
    assert all(cells[j]==2**(n-j-1)*comb(n,j) for j in range(n))
    assert sum((-1)**j*cells[j] for j in cells)==(n%2)
    aut_counts.append(dict(n=n,automorphisms=number,cells=dict(cells)))
record('independent ranked incidence-graph automorphisms', counts=aut_counts)

verts=sorted({ray(x) for x in product((-1,1),repeat=4)})
edges=set()
for x in verts:
    for i in range(4):
        y=list(x);y[i]*=-1;edges.add(frozenset((x,ray(tuple(y)))))
parts=[{x for x in verts if sum(t==-1 for t in x)%2==j} for j in (0,1)]
assert [len(x) for x in parts]==[4,4]
assert all(frozenset((x,y)) in edges for x in parts[0] for y in parts[1])
assert len(edges)==16
number=0
for p in permutations(verts):
    dct=dict(zip(verts,p))
    if all(frozenset(dct[x] for x in e) in edges for e in edges): number+=1
assert number==1152
record('folded four-cube graph loses higher incidences', graph_automorphisms=number,cell_automorphisms=192)

for n in range(3,10):
    M=sp.ones(n)-2*sp.eye(n)
    assert M.det()==(n-2)*(-2)**(n-1)
    assert M*sp.ones(n,1)/(n-2)==sp.ones(n,1)
record('vertex-ray projective frames', dimensions=list(range(3,10)),excluded_dimension_two_determinant=0)

# The seven-coordinate boxes and all integer partitions in small dimensions.
def partitions(n,k,least=1):
    if k==1:
        if n>=least: yield (n,)
    else:
        for a in range(least,n//k+1):
            for p in partitions(n-a,k-1,a): yield (a,)+p
cases=0
for n in range(1,25):
    for k in range(1,n+1):
        q,r=divmod(n,k); target=q**(k-r)*(q+1)**r
        ps=list(partitions(n,k));maximum=max(prod(p) for p in ps)
        assert maximum==target
        assert [p for p in ps if prod(p)==target]==[(q,)*(k-r)+(q+1,)*r]
        cases+=len(ps)
assert [prod(p) for p in [(2,2,3),(1,3,3),(1,2,4)]]==[12,9,8]
record('balanced integer blocks and worked Q7 sections', partitions=cases,max_ambient_dimension=24,squared_worked_volumes=[12,9,8])

z=sp.symbols('z',positive=True)
bound=z-1+sp.exp(-z)-sp.Rational(9,2)*(1-sp.exp(-z/3))**2
assert sp.simplify(sp.diff(bound,z)-(1-sp.exp(-z/3))**3)==0
assert sum(F(1,factorial(j)) for j in range(6))>F(27,10)
assert F(77,100)**2<F(3,5)
constant=F(3200,77)*(F(2,9)+F(20,81))
assert constant<20
record('scalar deficit derivative and rigorous constant below twenty', rational_upper=str(constant))

a,b,r,u,t=sp.symbols('a b r u t',real=True)
v=sp.Matrix([a,0]);w=sp.Matrix([b*r,b*u])
operator=sp.eye(2)-v*v.T-w*w.T+(v+w)*(v+w).T/(2*(1-t)**2)
h=(a*a+b*b)/2;g=a*b;L=h+g*r-g*g*u*u
pred=1-h+g*r+L*((1-t)**-2-1)
residual=sp.factor((operator.det()-pred)*(1-t)**2)
assert sp.simplify(sp.expand(residual).subs(u**2,1-r**2))==0
record('two-row replacement determinant from actual matrices', residual_before_unit_circle_reduction=str(residual))

spec=importlib.util.spec_from_file_location('earlier_independent_pairs',Path(__file__).with_name('arxiv_2611_30144_pairs.py'))
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
pair_results=[]; totals=[]
for q in (2,3,4):
    count=Counter();maxdepth=0
    for m in range(1,q+1):
        for l in range(m,q+1):
            c,depth=module.verify(q,m,l);count.update(c);maxdepth=max(maxdepth,depth)
            pair_results.append(dict(q=q,m=m,l=l,projection=c['projection'],replacement=c['replacement'],depth=depth))
    got=(count['projection'],count['replacement'],maxdepth)
    assert got=={2:(2606,531,18),3:(49,93,8),4:(28,100,6)}[q]
    totals.append(dict(q=q,projection=got[0],replacement=got[1],maximum_depth=got[2]))
record('nineteen exact rational terminal covers rerun', totals=totals,pairs=pair_results,
       reused_independent_implementation_sha256=hashlib.sha256(Path(__file__).with_name('arxiv_2611_30144_pairs.py').read_bytes()).hexdigest())

q=m=l=4;x=y=F(1,5);X=Y=F(1,4)
S=module.entropy_upper(q,m,x,X)+module.entropy_upper(q,l,y,Y)+F(1,4000)
K=F(2,9)+F(1,4)*(2-m*x-l*y)
v0=1-(1-m*x)*(1-l*y)/(m*l*x*y)
assert (v0,K,S)==(F(15,16),F(29,90),F(139,1200)+F(1,4000))
assert 3*v0*v0>5*(S*K*(15+v0))**2
assert S<F(1,8) and F(3,5)>F(17,8)**2*K*K
record('one whole-square comparison by hand constants', v0=str(v0),K=str(K),S=str(S))

stability=[]
for q in range(2,101):
    values=[F(t*t+(q-1-t)**2,q*(q-1))+F((q-t)**2+(1+t)**2,q*(q+1)) for t in range(q)]
    assert max(values)==F(2*q,q+1)
    assert 4-2*max(values)==F(4,q+1)
    stability.append(dict(q=q,maximum_overlap=str(max(values)),distance_squared=str(F(4,q+1))))
record('unbalanced two-block distance by every possible overlap size', cases=stability)

s=sp.symbols('s',positive=True)
assert sp.limit(sp.log(sp.cos(s)+sp.sin(s))/s,s,0)==1
assert sp.limit(sp.sqrt(2)*sp.sin(s)/s,s,0)==sp.sqrt(2)
for t in [F(1,j) for j in range(3,31)]:
    offsets=[t,-t,F(0)]
    left=max(-F(1,2)-z for z in offsets);right=min(F(1,2)-z for z in offsets)
    assert right-left==1-2*t
record('local line exponent and exact translated three-row block intervals', interval_cases=28)

result=dict(unit='043',status='PASS',records=records,record_count=len(records),
            limitation='Finite examples, exact algebra and scalar certificate only; no independent execution of the author Lean repository or certification of classical analytic inputs.')
OUT.write_text(json.dumps(result,indent=2)+'\n')
print('ALL',len(records),'RECORDS PASS',flush=True)
