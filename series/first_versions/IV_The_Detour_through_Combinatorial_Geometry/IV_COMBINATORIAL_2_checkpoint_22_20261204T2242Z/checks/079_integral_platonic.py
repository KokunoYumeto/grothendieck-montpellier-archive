"""Exact arithmetic certificates for unit 079. No semantic reading verdicts.

Reconstructs the nine models from their three affine generators; no imported
orbit lists or imported certificate output. All arithmetic is integral in
Z[t]/(t*t+t-1). Finite-field checks are separate exhaustive reconstructions.
"""
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path
import json


class P(tuple):
    def __new__(cls, u=0, v=0):
        if isinstance(u, P):
            return u
        return tuple.__new__(cls, (u, v))
    def __add__(x, y):
        y = P(y)
        return P(x[0]+y[0], x[1]+y[1])
    __radd__ = __add__
    def __neg__(x): return P(-x[0], -x[1])
    def __sub__(x, y): return x+-P(y)
    def __rsub__(x, y): return P(y)+-x
    def __mul__(x, y):
        y = P(y)
        return P(x[0]*y[0]+x[1]*y[1],
                 x[0]*y[1]+x[1]*y[0]-x[1]*y[1])
    __rmul__ = __mul__
    def __truediv__(x, y):
        y = P(y)
        n = y[0]*y[0]-y[0]*y[1]-y[1]*y[1]
        z = x*P(y[0]-y[1], -y[1])
        return P(Fraction(z[0], n), Fraction(z[1], n))
    def __bool__(x): return bool(x[0] or x[1])


Z, O, T = P(), P(1), P(0, 1)
TP = -1-T
I4 = tuple(O if i//4 == i % 4 else Z for i in range(16))
records = []


def record(name, **values):
    records.append(dict(name=name, **values))


def mat(rows): return tuple(P(x) for r in rows for x in r)
def col(m, j): return tuple(m[4*i+j] for i in range(4))
def mm(a, b):
    return tuple(sum((a[4*i+k]*b[4*k+j] for k in range(4)), Z)
                 for i in range(4) for j in range(4))
def mv(a, x):
    return tuple(sum((a[4*i+k]*x[k] for k in range(4)), Z)
                 for i in range(4))
def plus(a, b): return tuple(x+y for x, y in zip(a, b))
def minus(a, b): return tuple(x-y for x, y in zip(a, b))
def scale(c, a): return tuple(c*x for x in a)
def dot(a, b): return sum((x*y for x, y in zip(a, b)), Z)
def sign(p): return (-1)**sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))
def det(rows):
    n = len(rows)
    ans = Z
    for p in permutations(range(n)):
        s = P(sign(p))
        for i in range(n): s *= rows[i][p[i]]
        ans += s
    return ans
def wedge(a, b):
    return tuple(a[i]*b[j]-a[j]*b[i] for i, j in combinations(range(len(a)), 2))
def triple(a, b, c):
    return tuple(det([[a[i], b[i], c[i]] for i in rows])
                 for rows in combinations(range(4), 3))
def normal(a, b, c):
    return tuple((-1)**i*det([[a[j], b[j], c[j]] for j in range(4) if j != i])
                 for i in range(4))
def norm(x): return x[0]*x[0]-x[0]*x[1]-x[1]*x[1]


def ideal_one(xs, golden):
    if not golden:
        assert all(x[1] == 0 for x in xs)
        g = 0
        for x in xs: g = gcd(g, x[0])
        return g == 1
    lattice = [(x[0], x[1]) for x in xs]+[(x[1], x[0]-x[1]) for x in xs]
    g = 0
    for (a, b), (c, d) in combinations(lattice, 2):
        g = gcd(g, a*d-b*c)
        if g == 1: return True
    return False


def generators(a, b):
    return (mat([[-1,a,a,1],[0,1,0,0],[0,0,1,0],[0,0,0,1]]),
            mat([[0,1,-1-b,0],[1,0,1+b,0],[0,0,1,0],[0,0,0,1]]),
            mat([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]]))


def closure(gens):
    words = {I4: ()}
    queue = deque([I4])
    while queue:
        g = queue.popleft()
        for i, s in enumerate(gens):
            h = mm(s, g)
            if h not in words:
                assert len(words) < 121, 'unexpected group growth'
                words[h] = (i,)+words[g]
                queue.append(h)
    return words


def connected(nodes, edges):
    nodes = set(nodes)
    assert nodes
    seen = {next(iter(nodes))}
    while True:
        new = seen | {b for a, b in edges if a in seen} | {a for a, b in edges if b in seen}
        if new == seen: return seen == nodes
        seen = new


def model(name, a, b, expected, golden):
    gens = generators(a, b)
    assert all(mm(s, s) == I4 for s in gens)
    assert mm(gens[0], gens[2]) == mm(gens[2], gens[0])
    words = closure(gens)
    points = list(dict.fromkeys(col(g, 3) for g in words))
    pind = {p:i for i, p in enumerate(points)}
    lines, planes = {}, {}
    for g in words:
        p = col(g, 3)
        q = plus(p, col(g, 0))
        r = plus(p, col(g, 1))
        ep = frozenset((pind[p], pind[q]))
        w = wedge(p, q)
        if ep in lines:
            assert not any(wedge(lines[ep][2], w))
        else: lines[ep] = (p, q, w)
        n = normal(p, q, r)
        fp = frozenset(i for i, x in enumerate(points) if not dot(n, x))
        if fp in planes:
            assert not any(wedge(planes[fp], n))
        else: planes[fp] = n
    eset, fset = list(lines), list(planes)
    eind, find = {e:i for i,e in enumerate(eset)}, {f:i for i,f in enumerate(fset)}
    assert (len(points),len(lines),len(planes),len(words)) == expected
    counts = Counter()
    def certificate(kind, xs):
        assert any(xs)
        assert ideal_one(xs, golden), (name,kind,xs)
        counts[kind] += 1
    for p,q in combinations(points,2): certificate('VV',minus(p,q))
    for e,e2 in combinations(eset,2): certificate('EE',wedge(lines[e][2],lines[e2][2]))
    for f,f2 in combinations(fset,2): certificate('FF',wedge(planes[f],planes[f2]))
    for i,p in enumerate(points):
        for e,(u,v,w) in lines.items():
            xs=triple(p,u,v)
            if i in e: assert not any(xs)
            else: certificate('VE',xs)
        for f,n in planes.items():
            x=dot(n,p)
            if i in f: assert not x
            else: certificate('VF',[x])
    for e,(u,v,w) in lines.items():
        for f,n in planes.items():
            xs=[dot(n,u),dot(n,v)]
            if e <= f: assert not any(xs)
            else: certificate('EF',xs)
    flags={(v,eind[e],find[f]) for e in eset for f in fset if e <= f for v in e}
    p0=tuple([Z,Z,Z,O]);p1=tuple([O,Z,Z,O]);p2=tuple([Z,O,Z,O]);p3=tuple([Z,Z,O,O])
    baseface=frozenset(i for i,p in enumerate(points) if not p[2])
    baseedge=frozenset([pind[p0],pind[p1]])
    groupperms=[]
    orbit=set()
    for g in words:
        perm=tuple(pind[mv(g,p)] for p in points);groupperms.append(perm)
        ge=frozenset(perm[i] for i in baseedge)
        gf=frozenset(perm[i] for i in baseface)
        orbit.add((perm[pind[p0]],eind[ge],find[gf]))
    assert orbit == flags and len(flags) == len(words)
    assert len(set(groupperms)) == len(words)
    for e in eset:
        assert len(e) == 2 and sum(e <= f for f in fset) == 2
    for v in range(len(points)):
        es=[i for i,e in enumerate(eset) if v in e]
        fs=[j for j,f in enumerate(fset) if v in f]
        links=[(('e',i),('f',j)) for i in es for j in fs if eset[i] <= fset[j]]
        assert connected([('e',i) for i in es]+[('f',j) for j in fs],links)
        for j in fs: assert sum(eset[i] <= fset[j] for i in es) == 2
    for j,f in enumerate(fset):
        es=[i for i,e in enumerate(eset) if e <= f]
        links=[(('v',v),('e',i)) for v in f for i in es if v in eset[i]]
        assert connected([('v',v) for v in f]+[('e',i) for i in es],links)
    fedges=[(x,y) for x,y in combinations(flags,2) if sum(a!=b for a,b in zip(x,y)) == 1]
    assert connected(flags,fedges)
    subgroup_orders=[len(closure([gens[i],gens[j]])) for i,j in [(0,1),(1,2),(0,2)]]
    record(name,vertices=len(points),edges=len(lines),faces=len(planes),group=len(words),
           maximum_word_length=max(map(len,words.values())),unit_ideals=dict(counts),
           total_unit_ideals=sum(counts.values()),flags=len(flags),
           parabolic_orders=subgroup_orders,all_point_and_face_residues_connected=True)
    return dict(name=name,gens=gens,words=words,points=points,edges=eset,faces=fset)


models=[]
for data in [
    ('tetrahedron',-1,-1,(4,6,4,24),False),
    ('cube',0,-1,(8,12,6,48),False),
    ('octahedron',-1,0,(6,12,8,48),False),
    ('icosahedron',-1,T,(12,30,20,120),True),
    ('dodecahedron',T,-1,(20,30,12,120),True),
    ('great_icosahedron',-1,TP,(12,30,20,120),True),
    ('great_stellated_dodecahedron',TP,-1,(20,30,12,120),True),
    ('great_dodecahedron',T,TP,(12,30,12,120),True),
    ('small_stellated_dodecahedron',TP,T,(12,30,12,120),True)]:
    models.append(model(*data))
assert sum(r['total_unit_ideals'] for r in records) == 9907
record('nine_model_total',unit_ideals=9907)


ico=models[3]
b=(TP,1-TP,1-TP)
six=[(Z,Z,Z),(O,Z,Z),(Z,O,Z),(Z,Z,O),(TP,-TP,O),(Z,-TP,O)]
vs=six+[minus(b,p) for p in six]
assert set(tuple(p[:3]) for p in ico['points']) == set(vs)
def q0(p):
    x,y,z=p
    return x*x+y*y+z*z-T*y*z+x*(y+z)
edges={frozenset((i,j)) for i,j in combinations(range(12),2) if q0(minus(vs[i],vs[j])) == O}
coedges={frozenset((i,j)) for i,j in combinations(range(12),2) if q0(minus(vs[i],vs[j])) == T+2}
assert len(edges)==len(coedges)==30
faces={frozenset(c) for c in combinations(range(12),3) if all(frozenset(e) in edges for e in combinations(c,2))}
cofaces={frozenset(c) for c in combinations(range(12),3) if all(frozenset(e) in coedges for e in combinations(c,2))}
assert len(faces)==len(cofaces)==20
perms=[]
for g in ico['gens']:
    perms.append([vs.index(mv(g,p+(O,))[:3]) for p in vs])
noncollinear=0
for i,j,k in combinations(range(12),3):
    assert ideal_one(wedge(minus(vs[j],vs[i]),minus(vs[k],vs[i])),True)
    noncollinear+=1
record('icosahedral_vertices_and_permutations',vertices=vs,generator_permutations=perms,
       noncollinear_triples=noncollinear,face_z_units=[vs[i][2] for i in range(3,12)])
Delta={minus(vs[i],vs[j]) for e in edges for i,j in permutations(e)}
DeltaC={minus(vs[i],vs[j]) for e in coedges for i,j in permutations(e)}
M={minus(plus(vs[i],vs[j]),b) for i,j in map(tuple,edges)}
MC={minus(plus(vs[i],vs[j]),b) for i,j in map(tuple,coedges)}
F={minus(scale(2,tuple(sum((vs[i][j] for i in f),Z) for j in range(3))),scale(3,b)) for f in faces}
FC={minus(scale(2,tuple(sum((vs[i][j] for i in f),Z) for j in range(3))),scale(3,b)) for f in cofaces}
assert Delta==MC and DeltaC==M and DeltaC=={scale(TP,v) for v in Delta}
assert FC=={scale(2*T-1,v) for v in F}
S={minus(scale(2,p),b) for p in vs}
Sigma=set()
for i in range(12):
    neighbors=[j for j in range(12) if frozenset((i,j)) in edges]
    Sigma.add(minus(scale(2,tuple(sum((vs[j][k] for j in neighbors),Z) for k in range(3))),scale(5,b)))
assert Sigma=={scale(1+2*T,s) for s in S}
record('distinguished_vector_families',edge_vectors=len(Delta),coedge_vectors=len(DeltaC),
       face_vectors=len(F),coface_vectors=len(FC),pentagon_vectors=len(Sigma),
       lambda_norm=norm(2*T-1),mu_square=(1+2*T)*(1+2*T),mu_norm=norm(1+2*T))

# The three ordered-pair orbits used in the original line argument.
ico_perms={tuple(vs.index(mv(g,p+(O,))[:3]) for p in vs) for g in ico['words']}
pair_orbits=[{(p[i],p[j]) for p in ico_perms} for i,j in [(0,1),(0,5),(0,6)]]
assert list(map(len,pair_orbits)) == [60,60,12]
assert set.union(*pair_orbits) == set(permutations(range(12),2))
unit_witnesses={}
for j in [1,5,6]:
    witnesses=[]
    for k in range(12):
        if k in [0,j]:continue
        minors=wedge(vs[j],vs[k])
        index=next(i for i,x in enumerate(minors) if abs(norm(x))==1)
        witnesses.append(dict(vertex=k,minor=index,value=minors[index]))
    unit_witnesses[j]=witnesses
assert [i for i,p in enumerate(vs) if p[1]==p[2]] == [0,1,6,7]
record('three_pair_orbits_and_unselected_plane',pair_orbit_sizes=[60,60,12],
       representatives=[[0,1],[0,5],[0,6]],unit_witnesses=unit_witnesses,
       plane_y_equals_z_vertices=[0,1,6,7])

# Three neighboring face planes meet at the outer-dodecahedral point.
adjacent_faces=[frozenset([0,2,4]),frozenset([1,2,5]),frozenset([0,1,3])]
assert all(f in faces for f in adjacent_faces)
outer=((3+T)/5,Z,-(1+2*T)/5)
assert outer[0]+(1+T)*outer[2]==Z
assert outer[0]+outer[1]-T*outer[2]==O
assert outer[1]==Z
normal_determinant=det([[O,Z,1+T],[O,O,-T],[Z,O,Z]])
assert normal_determinant==(1+2*T) and norm(normal_determinant)==-5
Fbase=minus(scale(2,plus(vs[1],vs[2])),scale(3,b))
assert minus(scale(10,outer),scale(5,b)) == scale(1+2*T,Fbase)
outer_prime=(-(3+T)/5,(4+3*T)/5,(6+2*T)/5)
coface_base=frozenset([0,5,7])
coface_adjacent=[frozenset([0,7,10]),frozenset([0,5,8]),frozenset([3,5,7])]
assert coface_base in cofaces and all(f in cofaces for f in coface_adjacent)
coface_normals=[normal(*(vs[i]+(O,) for i in sorted(f))) for f in coface_adjacent]
assert all(dot(n,outer_prime+(O,))==Z for n in coface_normals)
assert norm(det([n[:3] for n in coface_normals]))==-5
Fprime=minus(scale(2,tuple(sum((vs[i][j] for i in coface_base),Z) for j in range(3))),scale(3,b))
assert Fprime==(T-1,T,-T)
assert minus(scale(10,outer_prime),scale(5,b)) == scale(1+2*TP,Fprime)
record('outer_dodecahedral_intersection',point=outer,
       normal_determinant=normal_determinant,determinant_norm=-5,
       cleared_centered_identity='10*p-5*b=(1+2*t)*F_base',
       coface_point=outer_prime,coface_cleared_identity='10*p_prime-5*b=(1+2*t_prime)*F_prime')


# Independent arithmetic for F4 = F2[eta]/(eta^2+eta+1), eta=2.
def fmul(x,y):
    z=0
    while y:
        if y&1:z^=x
        y >>= 1;x <<= 1
        if x&4:x ^= 7
    return z
def finv(x):
    assert x
    return fmul(x,x)
def fm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (fmul(a,e)^fmul(b,g),fmul(a,f)^fmul(b,h),
            fmul(c,e)^fmul(d,g),fmul(c,f)^fmul(d,h))
def ftr(A):return A[0]^A[3]
def fdet(A):return fmul(A[0],A[3])^fmul(A[1],A[2])
def fi(A):
    c=finv(fdet(A))
    return tuple(fmul(c,x) for x in (A[3],A[1],A[2],A[0]))
def fc(A,U):return fm(fm(A,U),fi(A))
def fa(A,B):return tuple(x^y for x,y in zip(A,B))
def fs(c,A):return tuple(fmul(c,x) for x in A)
Id=(1,0,0,1)
alltrace=[A for A in product(range(4),repeat=4) if ftr(A)==1]
fibers={d:{A for A in alltrace if fdet(A)==d} for d in range(4)}
assert [len(fibers[d]) for d in range(4)] == [20,20,12,12]
U=(0,1,2,1); V=(1,2,1,0)
pentagon=[V]
for _ in range(4):pentagon.append(fc(U,pentagon[-1]))
ordered=[U]+pentagon+[fa(U,Id)]+[fa(V,Id) for V in pentagon]
assert set(ordered)==fibers[2] and len(set(ordered))==12
def trpair(A,B):return ftr(fm(A,B))
for A in ordered:
    assert Counter(trpair(A,B) for B in ordered)=={0:1,1:1,2:5,3:5}
    for B in ordered: assert fdet(fa(A,B)) == (1^trpair(A,B))
for i,j in product(range(5),repeat=2):
    assert trpair(pentagon[i],pentagon[j]) == (1 if i==j else 2 if (i-j)%5 in [1,4] else 3)
gl=[A for A in product(range(4),repeat=4) if fdet(A)]
pgl={fs(finv(next(x for x in A if x)),A) for A in gl}
assert len(pgl)==60
conjugations={tuple(ordered.index(fc(A,B)) for B in ordered) for A in pgl}
assert len(conjugations)==60
antipode=tuple(ordered.index(fa(A,Id)) for A in ordered)
assert antipode not in conjugations
full=conjugations|{tuple(antipode[p[i]] for i in range(12)) for p in conjugations}
assert len(full)==120
triangles={d:[c for c in combinations(range(12),3)
              if all(trpair(ordered[i],ordered[j])==d for i,j in combinations(c,2))] for d in [2,3]}
for d,target in [(2,1),(3,0)]:
    sums={fa(fa(ordered[i],ordered[j]),ordered[k]) for i,j,k in triangles[d]}
    assert sums==fibers[target]
frob=lambda A:fa(tuple(fmul(x,x) for x in A),fs(2,Id))
assert {frob(A) for A in ordered}==set(ordered)
assert all(frob(frob(A))==fa(A,Id) for A in ordered)
assert all(trpair(frob(A),frob(B))==fmul(trpair(A,B),trpair(A,B)) for A in ordered for B in ordered)
# PGL2(F4) embeds in A5 via its faithful action on the five projective lines.
lines=[(1,0)]+[(x,1) for x in range(4)]
def fline(v):
    c=finv(v[1] if v[1] else v[0]);return tuple(fmul(c,x) for x in v)
p5=[]
for a,b,c,d in pgl:
    p=tuple(lines.index(fline((fmul(a,x)^fmul(b,y),fmul(c,x)^fmul(d,y)))) for x,y in lines)
    assert sign(p)==1;p5.append(p)
assert len(set(p5))==60
# Compare the universal affine frame with U,V_0,V_1,V_4. Here t=eta^2=3.
frame=[U,pentagon[0],pentagon[1],pentagon[4]]
frame_columns=[fa(A,U)[:3] for A in frame[1:]]
frame_det=0
for pp in permutations(range(3)):
    term=1
    for i in range(3):term=fmul(term,frame_columns[pp[i]][i])
    frame_det ^= term
assert frame_det==1
def eval4(x):return (x[0]%2)^fmul(x[1]%2,3)
def phi(p):
    z=frame[0]
    for i in range(3):z=fa(z,fs(p[i],fa(frame[i+1],frame[0])))
    return z
images=[phi(tuple(eval4(x) for x in p)) for p in vs]
assert len(set(images))==12 and set(images)==fibers[2]
assert all((frozenset((i,j)) in edges)==(trpair(images[i],images[j])==2)
           for i,j in combinations(range(12),2))
index_map=[ordered.index(A) for A in images]
universal_ordered={tuple(index_map[p[index_map.index(j)]] for j in range(12)) for p in ico_perms}
assert universal_ordered==full
even_ordered=set()
for g,word in ico['words'].items():
    p=tuple(vs.index(mv(g,v+(O,))[:3]) for v in vs)
    transported=tuple(index_map[p[index_map.index(j)]] for j in range(12))
    if len(word)%2==0:even_ordered.add(transported)
assert even_ordered==conjugations
triangle_counts=Counter()
for c in combinations(range(12),3):
    values=[trpair(ordered[i],ordered[j]) for i,j in combinations(c,2)]
    triangle_counts['antipodal' if 0 in values else str(values.count(2))]+=1
assert triangle_counts=={'antipodal':60,'0':20,'1':60,'2':60,'3':20}
record('F4_trace_model',trace_one_fibers=[len(fibers[d]) for d in range(4)],
       vertices=ordered,pentagon=pentagon,trace_row=[trpair(U,B) for B in ordered],
       group_order=60,full_flag_group_order=120,faces=[len(triangles[d]) for d in [2,3]],
       universal_parameter=3,universal_vertices_as_matrix_indices=[ordered.index(A) for A in images],
       affine_frame_determinant=frame_det,
       universal_full_group_equals_conjugations_times_antipode=True,
       universal_even_group_equals_conjugations=True,triangle_types=dict(triangle_counts))


# The reduced and nonreduced characteristic-five bases.
def eval5(x):return (x[0]+2*x[1])%5
v5=[tuple(eval5(x) for x in p) for p in vs]
c5=(1,2,2)
centered=[tuple((p[j]-c5[j])%5 for j in range(3)) for p in v5]
def q5(p):
    x,y,z=p;return (x*x+y*y+z*z-2*y*z+x*y+x*z)%5
def pol5(u,v):return (q5(tuple((x+y)%5 for x,y in zip(u,v)))-q5(u)-q5(v))%5
def project5(p):
    c=pow(next(x for x in p if x),-1,5);return tuple(c*x%5 for x in p)
vertexdirs={project5(p) for p in centered}
edgedirs={project5(tuple((v5[i][k]-v5[j][k])%5 for k in range(3))) for i,j in map(tuple,edges)}
facedirs={project5(tuple(sum(centered[i][k] for i in f)%5 for k in range(3))) for f in faces}
assert len(vertexdirs)==6 and len(edgedirs)==15 and len(facedirs)==10
assert len(vertexdirs|edgedirs|facedirs)==31
qcounts=Counter(q5(p) for p in product(range(5),repeat=3))
assert qcounts=={0:25,1:30,4:30,2:20,3:20}
assert {tuple(2*x%5 for x in p) for p in centered}.isdisjoint(centered)
assert all(q5(p)==0 for p in centered)
assert {p for p in product(range(5),repeat=3) if p!=(0,0,0) and q5(p)==0} == set(centered)|{tuple(2*x%5 for x in p) for p in centered}
assert all(sum(pol5(s,d)==0 for s in vertexdirs)==2 for d in edgedirs)
assert all(sum(pol5(s,d)==0 for s in vertexdirs)==0 for d in facedirs)
for p in product(range(5),repeat=3):
    x,y,z=p;a=(y-z)%5;bb=x;cc=(x+y+z)%5
    assert (a*a+bb*cc)%5 == q5(p)
record('F5_conic_directions',center=c5,vertex_directions=sorted(vertexdirs),
       direction_counts=[6,15,10],quadratic_value_counts=dict(qcounts),
       isotropic_vectors=24,split_vectors=60,nonsplit_vectors=40,
       edge_tangents=2,face_tangents=0)
for m in models[3:]:
    reduced={tuple(eval5(x) for x in g) for g in m['words']}
    dual={tuple(((x[0]+2*x[1])%5,x[1]%5) for x in g) for g in m['words']}
    assert len(reduced)==len(dual)==120
record('nonreduced_golden_base',base='F5[epsilon]/epsilon^2',t=[2,1],t_conjugate=[2,4],
       golden_model_group_orders_reduced_and_nonreduced=[120,120],
       twice_t_plus_one=[0,2],twice_t_plus_one_squared=[0,0])
cube2={tuple(x[0]%2 for x in g) for g in models[1]['words']}
assert len(cube2)==48
cube_orientation2={tuple(x[0]%2 for x in g) for g,w in models[1]['words'].items() if len(w)%2==0}
assert len(cube_orientation2)==24
def m3(A,B):return tuple(sum(A[3*i+k]*B[3*k+j] for k in range(3))%2 for i in range(3) for j in range(3))
ji_gens=[(1,1,1,0,1,1,0,1,0),(1,1,0,0,1,0,0,1,1)]
ji_group={(1,0,0,0,1,0,0,0,1)};queue=list(ji_group)
for g in queue:
    for s in ji_gens:
        h=m3(s,g)
        if h not in ji_group:ji_group.add(h);queue.append(h)
assert len(ji_group)==6
record('cube_integral_and_Ji_normalizations',integral_affine_group_order_mod2=48,
       integral_orientation_group_order_mod2=24,
       Ji_orientation_matrix_group_order_mod2=6)


def clean(x):
    if isinstance(x,Fraction):return int(x) if x.denominator==1 else str(x)
    if isinstance(x,(tuple,list)):return [clean(v) for v in x]
    if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
    return x
output={'arithmetic':'exact integers, golden quadratic ring, finite fields and dual numbers',
        'records':clean(records),'all_assertions_passed':True}
Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({'records':len(records),'unit_ideals':9907,'all_assertions_passed':True}))
