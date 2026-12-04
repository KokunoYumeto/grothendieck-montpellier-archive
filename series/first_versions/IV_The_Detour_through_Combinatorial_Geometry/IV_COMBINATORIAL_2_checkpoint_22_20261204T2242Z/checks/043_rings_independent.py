"""Independent exact calculations for unit 043, from the formulas and sources.

No writer certificate is imported. These bounded calculations do not certify
the analytic inputs to Ky's attributed preprint, or any semantic reading row.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import factorial, prod, lcm
from pathlib import Path
import json
import sympy as S

OUT = Path(__file__).with_suffix('.json')
records = []

def record(name, **data):
    records.append(dict(name=name, status='PASS', **data))
    print(name, flush=True)

def signed_group(n):
    return [(p, e) for p in permutations(range(n))
            for e in product((-1, 1), repeat=n)]

def act(g, x):
    p, e = g
    y = [0] * len(p)
    for i, j in enumerate(p):
        y[j] = e[i] * x[i]
    return tuple(y)

def mul(g, h):
    p, e = g
    q, d = h
    return tuple(p[q[i]] for i in range(len(p))), tuple(d[i]*e[q[i]] for i in range(len(p)))

def inv(g):
    p, e = g
    q = [0]*len(p)
    d = [0]*len(p)
    for i,j in enumerate(p):
        q[j],d[j]=i,e[i]
    return tuple(q),tuple(d)

def cycle_data(g):
    p, e = g
    unseen=set(range(len(p)))
    plus, minus = [], []
    while unseen:
        i=min(unseen); j=i; length=0; sign=1
        while j in unseen:
            unseen.remove(j); length += 1; sign *= e[j]; j=p[j]
        (plus if sign==1 else minus).append(length)
    return tuple(sorted(plus)),tuple(sorted(minus))

def neg(x):
    return tuple(-t for t in x)

def canon(x):
    return min(x, neg(x))

def contains(f, g):
    """Whether the closed face f is contained in the closed face g."""
    return all(y == 0 or x == y for x,y in zip(f,g))

def determinant(g):
    p,e=g
    inversions=sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
    return (-1)**inversions * prod(e)

def predicted_polynomial(plus,n):
    a=[1]+[0]*n
    for length in plus:
        a=[a[j]+(2*a[j-length] if j>=length else 0) for j in range(n+1)]
    return a

def graph_automorphism_count(vertices, neighbours, colours):
    """Exhaustive colour-preserving bijections, with incidence pruning."""
    classes=defaultdict(list)
    for v in vertices:
        classes[(colours[v],len(neighbours[v]))].append(v)
    domains={v:classes[(colours[v],len(neighbours[v]))] for v in vertices}
    mapped={}; used=set()
    def search():
        if len(mapped)==len(vertices):return 1
        best=None; possibilities=None
        for v in vertices:
            if v in mapped:continue
            options=[w for w in domains[v] if w not in used and all(
                (u in neighbours[v])==(image in neighbours[w]) for u,image in mapped.items())]
            if not options:return 0
            if possibilities is None or len(options)<len(possibilities):
                best,possibilities=v,options
                if len(options)==1:break
        total=0
        for w in possibilities:
            mapped[best]=w;used.add(w)
            total+=search()
            used.remove(w);del mapped[best]
        return total
    return search()

groups = {}
for n in range(1,6):
    group=groups[n]=signed_group(n)
    faces=list(product((-1,0,1), repeat=n))
    by_type=Counter()
    for g in group:
        plus,minus=cycle_data(g); by_type[(plus,minus)]+=1
        counts=[0]*(n+1)
        for f in faces:
            if act(g,f)==f:
                counts[sum(t!=0 for t in f)]+=1
        assert counts==predicted_polynomial(plus,n)
        assert sum(counts)==3**len(plus)
        assert determinant(g)==(-1)**(n-len(plus))
        identity=(tuple(range(n)),(1,)*n)
        power=g; order=1
        while power!=identity:
            power=mul(g,power); order+=1
            assert order<=120
        assert order==lcm(*(list(plus)+[2*m for m in minus]))
        flipped=(g[0],tuple(-e for e in g[1]))
        cp,cm=cycle_data(flipped)
        assert cp==tuple(sorted([m for m in plus if m%2==0]+[m for m in minus if m%2]))
        assert cm==tuple(sorted([m for m in minus if m%2==0]+[m for m in plus if m%2]))
    for (plus,minus),number in by_type.items():
        den=prod((2*m)**a*factorial(a) for m,a in Counter(plus).items())
        den*=prod((2*m)**a*factorial(a) for m,a in Counter(minus).items())
        assert number==2**n*factorial(n)//den
    record('signed cycles and all actual invariant faces', dimension=n,
           group_order=len(group), face_action_tests=len(group)*len(faces), classes=len(by_type))

g3=groups[3]
remaining=set(g3); conjugacy=[]
while remaining:
    representative=min(remaining)
    orbit={mul(mul(g,representative),inv(g)) for g in g3}
    assert len({cycle_data(g) for g in orbit})==1
    conjugacy.append(dict(positive=cycle_data(representative)[0],negative=cycle_data(representative)[1],size=len(orbit)))
    remaining-=orbit
assert len(conjugacy)==10 and sorted(x['size'] for x in conjugacy)==[1,1,3,3,6,6,6,6,8,8]
record('all three-cube actual conjugation orbits', classes=conjugacy)

v0=(1,1,1)
diagonals=[v0]+[tuple(1-2*(i==j) for i in range(3)) for j in range(3)]
def ray_index(x):
    return next(i for i,v in enumerate(diagonals) if x==v or x==neg(v))
quarter=lambda x:(-x[1],x[0],x[2])
coordinate=lambda x:(x[0],-x[1],-x[2])
edge=lambda x:(-x[0],x[2],x[1])
assert tuple(map(ray_index,map(quarter,diagonals)))==(1,3,0,2)
assert tuple(map(ray_index,map(coordinate,diagonals)))==(1,0,3,2)
assert tuple(map(ray_index,map(edge,diagonals)))==(1,0,2,3)
perms={tuple(ray_index(act(g,v)) for v in diagonals) for g in g3 if determinant(g)==1}
assert len(perms)==24
record('three named rotations and every diagonal permutation', rotations=3, orientation_preserving_permutations=len(perms))

for n in range(2,6):
    faces=[f for f in product((-1,0,1),repeat=n) if any(f)]
    grid=faces
    point_sets={f:{canon(x) for x in grid if contains(x,f)} for f in faces}
    comparisons=0
    for f in faces:
        for g in faces:
            assert (point_sets[f]<=point_sets[g]) == (contains(f,g) or contains(f,neg(g)))
            same={canon(x) for x in grid if contains(x,f) and contains(x,g)}
            opposite={canon(x) for x in grid if contains(x,f) and contains(x,neg(g))}
            assert same.isdisjoint(opposite)
            assert point_sets[f]&point_sets[g]==same|opposite
            comparisons+=1
    quotient=sorted({canon(f) for f in faces})
    cell_counts=Counter(f.count(0) for f in quotient)
    for j in range(n):
        assert cell_counts[j]==2**(n-j-1)*S.binomial(n,j)
    assert sum((-1)**j*cell_counts[j] for j in range(n))==n%2
    base=tuple(tuple(0 if i<j else 1 for i in range(n)) for j in range(n))
    lifted=Counter(tuple(canon(act(g,f)) for f in base) for g in groups[n])
    assert set(lifted.values())=={2}
    flags=list(lifted)
    assert len(flags)==2**(n-1)*factorial(n)
    buckets=defaultdict(list)
    for number,flag in enumerate(flags):
        for rank in range(n):
            buckets[(rank,flag[:rank]+flag[rank+1:])].append(number)
    assert all(len(v)==2 for v in buckets.values())
    adjacency=defaultdict(set)
    for a,b in buckets.values():
        adjacency[a].add(b);adjacency[b].add(a)
    seen={0}; queue=deque([0])
    while queue:
        for v in adjacency[queue.popleft()]:
            if v not in seen:
                seen.add(v);queue.append(v)
    assert len(seen)==len(flags)
    record('projective containment intersections cells and complete flag lifting', dimension=n,
           ordered_face_pairs=comparisons, cells=dict(cell_counts), quotient_flags=len(flags),
           rank_adjacency_pairs=len(buckets), lifts_per_flag=2)
    if n<=4:
        neighbours={f:set() for f in quotient}
        for f in quotient:
            for g in quotient:
                if g.count(0)==f.count(0)+1 and (contains(f,g) or contains(f,neg(g))):
                    neighbours[f].add(g);neighbours[g].add(f)
        aut_count=graph_automorphism_count(quotient,neighbours,{f:f.count(0) for f in quotient})
        assert aut_count==2**(n-1)*factorial(n)
        record('direct ranked incidence-graph automorphisms',dimension=n, automorphisms=aut_count)

verts=sorted({canon(v) for v in product((-1,1),repeat=4)})
folded={v:set() for v in verts}
for a,b in combinations(verts,2):
    d=sum(x!=y for x,y in zip(a,b))
    if min(d,4-d)==1:folded[a].add(b);folded[b].add(a)
parity={v:sum(t<0 for t in v)%2 for v in verts}
assert Counter(parity.values())=={0:4,1:4}
assert all((b in folded[a])==(parity[a]!=parity[b]) for a in verts for b in verts)
assert graph_automorphism_count(verts,folded,{v:0 for v in verts})==1152
record('folded four-cube graph comparison',vertices=8,edges=16,graph_automorphisms=1152,full_cell_automorphisms=192)

for n in range(3,10):
    M=S.ones(n)-2*S.eye(n)
    assert M.det()==(n-2)*(-2)**(n-1)
    assert M*S.ones(n,1)==(n-2)*S.ones(n,1)
    all_vectors=[S.ones(n,1)]+[M[:,j] for j in range(n)]
    assert all(S.Matrix.hstack(*cols).det()!=0 for cols in combinations(all_vectors,n))
record('projective-frame determinants and every maximal minor',dimensions=list(range(3,10)))

def partitions(n,k,minimum=1):
    if k==1:
        if n>=minimum:yield (n,)
    else:
        for a in range(minimum,n//k+1):
            for rest in partitions(n-a,k-1,a):yield (a,)+rest

total=0
for n in range(1,19):
    for k in range(1,n+1):
        ps=list(partitions(n,k));total+=len(ps)
        q,r=divmod(n,k); target=q**(k-r)*(q+1)**r
        assert max(map(prod,ps))==target
        assert [p for p in ps if prod(p)==target]==[(q,)*(k-r)+(q+1,)*r]
record('all integer block-product maxima',ambient_dimensions=[1,18],partitions=total)

a,b,c,d,t=S.symbols('a b c d t',real=True)
v=S.Matrix([a,b]);w=S.Matrix([c,d]);dot=(v.T*w)[0]
cv=(v.T*v)[0];cw=(w.T*w)[0]
M=S.eye(2)-v*v.T+w*w.T
assert S.expand(M.det()-(1+cw-cv-cv*cw+dot**2))==0
M=S.eye(2)-v*v.T-w*w.T+(v+w)*(v+w).T/(2*(1-t)**2)
h=(cv+cw)/2;gap=(a*d-b*c)**2;L=h+dot-gap
assert S.factor(M.det()-(1-h+dot+L*((1-t)**-2-1)))==0
record('both exact row-replacement determinant identities',symbolic_identities=2)

def curvature(q,z):
    aa=F(1,q+1)
    return aa/2*(1+(aa+z)/3+(aa*aa+aa*z+z*z)/(6*(1-aa)))

def entropy_upper(q,m,left,right):
    middle=F(1) if m==q else (1-q*left)/(1-m*left)
    return curvature(q,1-q*left)*middle*(q+1-1/right)/2

def certify_pair(q,m,ell):
    lo,hi=F(1,q+1),F(1,q)
    pending=[(lo,hi,lo,hi,0)]; accepted=[0,0]; max_depth=0
    nodes=0;area=F(0); smallest_margin=None
    while pending:
        x,X,y,Y,depth=pending.pop();nodes+=1
        assert depth<=24
        threshold=entropy_upper(q,m,x,X)+entropy_upper(q,ell,y,Y)+F(1,4000)
        denom=F(2,9)+(2-m*x-ell*y)/4
        assert threshold>=0 and denom>0
        def margin(v):return 3*v*v-5*(threshold*denom*(15+v))**2
        v0=max(F(0),1-(1-m*x)*(1-ell*y)/(m*ell*x*y))
        assert 0<=v0<=1
        if margin(v0)>0:
            kind=0;delta=margin(v0)
        else:
            top=F(1)
            if margin(F(1))>0:
                bottom=F(0)
                for _ in range(10):
                    mid=(bottom+top)/2
                    sine=2*mid/(1+mid*mid)
                    if margin(sine*sine)>0:top=mid
                    else:bottom=mid
                assert margin((2*bottom/(1+bottom*bottom))**2)<=0
                assert margin((2*top/(1+top*top))**2)>0
            u=2*top/(1+top*top);rho=(1-top*top)/(1+top*top)
            gm=min(x,y); lm=(x+y)/2+gm*rho-X*Y*u*u
            j,i=divmod(2*q-m-ell,2)
            rp=F(1,q)*(1+F(1,q))**j*(1+F(1,2*q))**i
            eta=lm*gm/(2*rp)
            assert lm>0 and 0<=eta<=F(1,2)
            delta=lm*lm-2*rp*top*(1+X*Y*u*u/4)*(1-eta*u)**2
            if delta>0:kind=1
            else:
                if X-x>=Y-y:
                    mid=(x+X)/2
                    pending.extend([(x,mid,y,Y,depth+1),(mid,X,y,Y,depth+1)])
                else:
                    mid=(y+Y)/2
                    pending.extend([(x,X,y,mid,depth+1),(x,X,mid,Y,depth+1)])
                continue
        accepted[kind]+=1;max_depth=max(max_depth,depth)
        area+=(X-x)*(Y-y)
        if smallest_margin is None or delta<smallest_margin:smallest_margin=delta
    assert area==(hi-lo)**2
    assert nodes==2*sum(accepted)-1
    return dict(q=q,m=m,ell=ell,projection=accepted[0],replacement=accepted[1],depth=max_depth,
                exact_covered_area=str(area),positive_minimum_margin=str(smallest_margin))

certificate=[]
for q in (2,3,4):
    for m in range(1,q+1):
        for ell in range(m,q+1):
            certificate.append(certify_pair(q,m,ell))
summary={}
for q,expected in [(2,(2606,531,18)),(3,(49,93,8)),(4,(28,100,6))]:
    rows=[row for row in certificate if row['q']==q]
    value=(sum(r['projection'] for r in rows),sum(r['replacement'] for r in rows),max(r['depth'] for r in rows))
    assert value==expected
    summary[q]=dict(projection=value[0],replacement=value[1],maximum_depth=value[2])
record('fresh fraction-only complete nineteen-pair cover',pairs=certificate,summary=summary,
       scope='Only the exact scalar inequalities and rectangle coverage, not the analytic lemmas.')

q=m=ell=4;x=y=F(1,5);X=Y=F(1,4)
th=entropy_upper(q,m,x,X)+entropy_upper(q,ell,y,Y)+F(1,4000)
assert th==F(139,1200)+F(1,4000) and th<F(1,8)
K=F(2,9)+(2-m*x-ell*y)/4
assert K==F(29,90)
assert F(3,4)/(17*K)>F(1,8)
record('complete unbisected multiplicity-four example',threshold=str(th),denominator=str(K),v0='15/16')

overlaps=0
for q in range(2,151):
    traces=[]
    for t0 in range(q):
        tr=F(t0*t0+(q-1-t0)**2,q*(q-1))+F((q-t0)**2+(1+t0)**2,q*(q+1))
        traces.append(tr);overlaps+=1
    assert max(traces)==F(2*q,q+1)
    assert 4-2*max(traces)==F(4,q+1)
record('all feasible block-overlap sizes in the dimension-dependent example',quotients=[2,150],overlaps=overlaps)

s=S.symbols('s',positive=True)
line_deficit=S.log(1+s)-S.log(1+s*s)/2
assert S.limit(line_deficit/s,s,0,dir='+')==1
distance_squared=2*s*s/(1+s*s)
assert S.limit(distance_squared/s**2,s,0,dir='+')==2
translation_deficit=-S.log(1-2*s)
assert S.limit(translation_deficit/s,s,0,dir='+')==2
z=S.symbols('z',real=True)
phi=z-1+S.exp(-z)-S.Rational(9,2)*(1-S.exp(-z/3))**2
assert S.simplify(S.diff(phi,z)-(1-S.exp(-z/3))**3)==0
record('first-order line and translation losses and scalar remainder',symbolic_checks=4)

OUT.write_text(json.dumps(dict(status='PASS',independent=True,records=records),indent=2)+'\n')
print(f'{len(records)} exact records saved to {OUT}',flush=True)
