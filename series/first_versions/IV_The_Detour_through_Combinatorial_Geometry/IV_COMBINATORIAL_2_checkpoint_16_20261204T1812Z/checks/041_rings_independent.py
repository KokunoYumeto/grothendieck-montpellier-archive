"""Independent exact examples for Unit 041; no semantic coverage rows are generated."""
from itertools import product, combinations
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import json
import sympy as s

records = []
def checked(name, condition, **detail):
    assert condition, (name, detail)
    records.append(dict(name=name, outcome="PASS", **detail))

def simplex(n):
    vertices = tuple(range(n + 1))
    faces = [frozenset(c) for r in range(n + 2) for c in combinations(vertices, r)]
    return faces, {f: len(f)-1 for f in faces}

def cube(n):
    vertices = list(product((-1, 1), repeat=n))
    ranks = {frozenset(): -1}
    for pattern in product((-1, 0, 1), repeat=n):
        face = frozenset(i for i,v in enumerate(vertices)
                         if all(a == 0 or a == b for a,b in zip(pattern,v)))
        ranks[face] = pattern.count(0)
    return list(ranks), ranks

def chain_data(objects, ranks, leq):
    above = {a: [b for b in objects if ranks[b] == ranks[a]+1 and leq(a,b)] for a in objects}
    @lru_cache(None)
    def chains(a,b):
        if a == b: return ((a,),)
        return tuple((a,)+rest for c in above[a] if leq(c,b) for rest in chains(c,b))
    sections = diamonds = 0
    for a in objects:
        for b in objects:
            if not leq(a,b): continue
            sections += 1
            paths = chains(a,b)
            assert paths and all(len(p)==ranks[b]-ranks[a]+1 for p in paths)
            if ranks[b]-ranks[a] == 2:
                assert len(paths) == 2
                diamonds += 1
            # Adjacent flags differ at exactly one interior rank; check every section.
            buckets = defaultdict(list)
            for i,p in enumerate(paths):
                for j in range(1,len(p)-1): buckets[p[:j]+p[j+1:]].append(i)
            graph = [set() for _ in paths]
            for ids in buckets.values():
                for i in ids: graph[i].update(ids)
            seen, todo = {0}, [0]
            while todo:
                for j in graph[todo.pop()]-seen: seen.add(j); todo.append(j)
            assert len(seen) == len(paths)
    return chains, sections, diamonds

models = [('triangle',simplex(2),[8,12,6,1],48),
          ('square',cube(2),[10,16,8,1],64),
          ('tetrahedron',simplex(3),[16,32,24,8,1],384),
          ('cube',cube(3),[28,62,48,14,1],768)]
for name,(L,r),expected,flag_count in models:
    bottom=min(L,key=r.get); top=max(L,key=r.get); d=r[top]
    old_chains, old_sections, _ = chain_data(L,r,lambda a,b:a<=b)
    intervals=[(a,b) for a in L for b in L if a<=b]
    I=[None]+intervals
    ir={None:-1,**{(a,b):r[b]-r[a] for a,b in intervals}}
    leq=lambda x,y: x is None or (y is not None and y[0]<=x[0] and x[1]<=y[1])
    chains,section_count,diamonds=chain_data(I,ir,leq)
    fvector=[sum(ir[x]==j for x in I) for j in range(d+2)]
    checked(name+'_interval_faces',fvector==expected,fvector=fvector)
    checked(name+'_all_sections',True,sections=section_count,diamonds=diamonds)
    flags=set(chains(None,(bottom,top)))
    reconstructed=set()
    for c in old_chains(bottom,top):
        for word in product((0,1),repeat=d+1):
            # Start at the singleton indexed by the number of lower-end moves.
            low=high=sum(word); path=[None,(c[low],c[high])]
            for move in word:
                if move: low-=1
                else: high+=1
                path.append((c[low],c[high]))
            reconstructed.add(tuple(path))
    checked(name+'_binary_flags',reconstructed==flags and len(flags)==flag_count,
            flags=len(flags),original_flags=len(old_chains(bottom,top)))
    # Pole axioms on the full finite model, and every facet's expected vertex set.
    north=[frozenset(z for z in L if a<=z) for a in L]
    south=[frozenset(z for z in L if z<=b) for b in L]
    for fixed,other in [(a,north) for a in south]+[(a,south) for a in north]:
        meet=[x for x in other if fixed & x]
        assert all(fixed & x & y for x in meet for y in meet)
    facets=[x for x in intervals if ir[x]==d]
    facet_vertices={frozenset(z for z in L if a<=z<=b) for a,b in facets}
    expected_facets={frozenset(z for z in L if a<=z) for a in L if r[a]==0}
    expected_facets|={frozenset(z for z in L if z<=b) for b in L if r[b]==d-1}
    checked(name+'_pole_recovery',facet_vertices==expected_facets and
            all((bottom in f)+(top in f)==1 for f in facet_vertices),facets=len(facets))

Q=s.Rational
# Exact square interval realization, using all independent triples of eight inequalities.
inequalities=[s.Matrix([[i,j,-1]]) for i,j in product((-1,1),repeat=2)]
inequalities += [s.Matrix([[i,0,1]]) for i in (-1,1)]
inequalities += [s.Matrix([[0,j,1]]) for j in (-1,1)]
vertices=set()
for triple in combinations(inequalities,3):
    A=s.Matrix.vstack(*triple)
    if not A.det(): continue
    v=A.inv()*s.ones(3,1)
    if all((a*v)[0]<=1 for a in inequalities): vertices.add(tuple(v))
expected={(0,0,1),(0,0,-1),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0)}
expected|={(Q(2,3)*i,Q(2,3)*j,Q(1,3)) for i,j in product((-1,1),repeat=2)}
checked('square_realization_vertices',vertices==expected,vertices=sorted(map(str,vertices)))
facetsets=[frozenset(v for v in vertices if (a*s.Matrix(v))[0]==1) for a in inequalities]
faces={frozenset(vertices),frozenset()}
for k in range(1,9):
    faces.update(frozenset.intersection(*c) for c in combinations(facetsets,k))
counts=Counter(len(f) for f in faces)
checked('square_realization_complete_incidence',counts=={0:1,1:10,2:16,4:8,10:1},
        face_size_counts=dict(counts))
L,r=cube(2); original=list(product((-1,1),repeat=2)); index={}
for f in L:
    if not f: v=(0,0,1)
    elif len(f)==4:v=(0,0,-1)
    elif len(f)==1:
        i,j=original[next(iter(f))];v=(Q(2,3)*i,Q(2,3)*j,Q(1,3))
    else:
        v=(Q(sum(original[k][0] for k in f),2),Q(sum(original[k][1] for k in f),2),0)
    index[f]=v
expected_facets={frozenset(index[z] for z in L if z<=f) for f in L if r[f]==1}
expected_facets|={frozenset(index[z] for z in L if f<=z) for f in L if r[f]==0}
checked('square_realization_labels',set(facetsets)==expected_facets)

# The eight D4 conjugates and the positive left-kernel certificate, independently generated.
a,b,c,d,st,tt=s.symbols('a b c d s t'); unknowns=(a,b,c,d,st,tt)
A=s.Matrix([[a,b],[c,d]]); shift=s.Matrix([st,tt]); p=s.Matrix([2,1])
group=[]
for swap in (False,True):
    for i,j in product((-1,1),repeat=2):
        R=s.diag(i,j)
        if swap:R=R*s.Matrix([[0,1],[1,0]])
        group.append(R)
forms=[]
for R in group:
    v=R.inv()*(A*R*p+shift)
    forms.append(s.expand(-5*v[0]+8*v[1]))
M=s.Matrix([[f.coeff(x) for x in unknowns] for f in forms]+[[1,0,0,0,0,0],[0,0,0,1,0,0]])
checked('D4_positive_kernel',s.ones(1,8)*M[:8,:]+8*M[8:9,:]+8*M[9:10,:]==s.zeros(1,6),
        rows=M.tolist(),weights=[1]*8+[8,8])
checked('D4_average_obstruction',s.expand(sum(forms))==-8*(a+d))
G=set()
for x,y in [(8,5),(7,7)]:
    for R in group:G.add(tuple(R*s.Matrix([x,y])))
polar=set()
for u,v in combinations(G,2):
    B=s.Matrix([u,v])
    if not B.det():continue
    w=B.inv()*s.ones(2,1)
    if all(s.Matrix([z]).dot(w)<=1 for z in G):polar.add(tuple(w))
target={tuple(R*s.Matrix(v)) for R in group for v in [(Q(1,8),0),(Q(2,21),Q(1,21))]}
checked('twelve_gon_full_polar',len(G)==12 and polar==target,vertices=len(G),polar_vertices=len(polar))

# Bounded candidates: these certificates do not introduce them into the chapter.
O=s.Matrix([0,Q(1,4)]); triangle=[s.Matrix([0,0]),s.Matrix([1,0]),s.Matrix([-1,1])]
feet=[]
for i,j in [(0,1),(0,2),(1,2)]:
    x,y=triangle[i],triangle[j];v=y-x;t=s.factor((O-x).dot(v)/v.dot(v))
    feet.append(tuple(x+t*v));assert 0<=t<=1
checked('findings_only_Pavlik_feet',feet==[(0,0),(-Q(1,8),Q(1,8)),(Q(1,10),Q(9,20))],feet=list(map(str,feet)))
checked('findings_only_Pavlik_wrong_incidence',triangle[0]-O==s.Matrix([0,-Q(1,4)]))
checked('findings_only_cube_slice',s.Matrix([0,0,Q(1,2)])==(s.Matrix([0,0,0])+s.Matrix([0,0,1]))/2)
x=s.symbols('x');p=x*x+x-1
checked('findings_only_Dobbins_constant_term',s.rem(-x*x-x,p,x)==-1 and s.rem(-x*x-x+1,p,x)==0)

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'reviewer':'rings_writer; GPT-6 Astra Pro; inherited effort',
                          'records':records,'record_count':len(records)},indent=2,default=str)+'\n')
print(f'{len(records)} exact independent records PASS; {out}')
