"""Exact writer certificate for unit 080. No manuscript text or verdict rows generated.

Finite computations supplement the all-modulus argument; they do not prove it.
Only Python integers and SymPy polynomial arithmetic are used.
"""
from collections import Counter, defaultdict
from itertools import product, combinations
from math import gcd, prod
from pathlib import Path
import json
import sympy as sp

records = []

def record(name, **data):
    records.append(dict(name=name, outcome="PASS", **data))

def mm(a,b,n,d=3):
    return tuple(sum(a[d*i+k]*b[d*k+j] for k in range(d))%n
                 for i in range(d) for j in range(d))

def mv(a,v,n):
    return tuple(sum(a[3*i+k]*v[k] for k in range(3))%n for i in range(3))

def rowv(v,a,n):
    return tuple(sum(v[k]*a[3*k+j] for k in range(3))%n for j in range(3))

def identity(d=3):
    return tuple(int(i==j) for i in range(d) for j in range(d))

def psi(g,n):
    a,b,c,d=g
    return tuple(t%n for t in (a*d+b*c,-a*c,b*d,-2*a*b,a*a,-b*b,2*c*d,-c*c,d*d))

def close(gens,n):
    seen={identity()}; todo=[identity()]
    for a in todo:
        for g in gens:
            b=mm(a,g,n)
            if b not in seen:seen.add(b);todo.append(b)
    return seen

def col_m(v,n):
    a,c=v
    return (a*c%n,-a*a%n,c*c%n)

def order(g,n):
    a=g;i=1
    while a!=identity():a=mm(a,g,n);i+=1
    return i

def scalar(g,n):
    return g[1]==g[2]==0 and g[0]==g[3]

# Universal identities in the exact polynomial ring.
a,b,c,d,x,y,z=sp.symbols('a b c d x y z')
g=sp.Matrix([[a,b],[c,d]])
v=sp.Matrix([x,y]); w=sp.Matrix([y,z]); J=sp.Matrix([[0,-1],[1,0]])
M=lambda v:v*v.T*J
assert sp.expand((M(v)*M(w)).trace()+(sp.det(sp.Matrix.hstack(v,w)))**2)==0
assert all(sp.expand(t)==0 for t in M(g*v)-g*M(v)*g.adjugate())
assert M(v)**2==sp.zeros(2)
record('universal nilpotent, trace-square and determinant covariance identities')
r=sp.Matrix([[0,-1],[1,-1]])
e1,e2=sp.eye(2)[:,0],sp.eye(2)[:,1]
W=sp.Matrix([[1,-2],[2,-1]])
assert M(e1)+M(e2)+M(-e1-e2)==W==sp.eye(2)+2*r
assert r**3==sp.eye(2) and (-r)**3==-sp.eye(2) and W**2==-3*sp.eye(2)
lam=sp.symbols('lambda')
assert (sp.eye(2)-lam*M(e1))*e2==e2+lam*e1
record('triangle orientation and parameter-dependent transvection')

R0=(0,1,1,0);R1=(-1,1,0,1);R2=(-1,0,0,1)
level_data=[]
for n in (3,5,7,9,11,15,21):
    roots={u for u in range(n) if (u*u-1)%n==0}
    idem={u for u in range(n) if (u*u-u)%n==0}
    primitive=[v for v in product(range(n),repeat=2) if gcd(*v,n)==1]
    fibres=defaultdict(set)
    for v in primitive:fibres[col_m(v,n)].add(v)
    for point,vs in fibres.items():
        v=next(iter(vs))
        assert vs=={tuple(u*t%n for t in v) for u in roots}
    s=len(roots);J2=len(primitive)
    assert s==len(idem)==2**len(sp.factorint(n))
    record(f'level {n}: exact primitive-column fibres',primitive_columns=J2,
           scalar_roots=sorted(roots),nilpotent_vertices=len(fibres))

    T=[psi(g,n) for g in (R0,R1,R2)]
    H=close(T,n)
    full=Counter()
    kernel=[]
    for q in product(range(n),repeat=4):
        if (q[0]*q[3]-q[1]*q[2])%n not in {1,n-1}:continue
        h=psi(q,n);full[h]+=1
        if h==identity():kernel.append(q)
    assert set(full)==H and set(full.values())=={s}
    assert set(kernel)=={(u,0,0,u) for u in roots}
    assert len(H)==2*n*J2//s
    assert [order(mm(T[i],T[j],n),n) for i,j in ((0,1),(1,2),(0,2))]==[3,n,2]
    record(f'level {n}: full signed group and kernel',group_order=len(H),
           lift_count=sum(full.values()),kernel_size=len(kernel))

    P=[close([T[j] for j in range(3) if j!=i],n) for i in range(3)]
    assert list(map(len,P))==[2*n,4,6]
    v0=(0,n-1,0);v1=(0,0,1);v2=(1,n-1,1)
    direction=(0,1,1);ell=(n-1,n-1,1)
    vertices={mv(h,v0,n) for h in H}
    assert vertices==set(fibres)
    line=lambda v:v[0]==0 and (v[2]-v[1])%n==1
    plane=lambda v:sum(a*b for a,b in zip(ell,v))%n==1
    line_vertices={v for v in vertices if line(v)}
    plane_vertices={v for v in vertices if plane(v)}
    K0={h for h in H if mv(h,v0,n)==v0}
    K1=set()
    for h in H:
        q=mv(h,direction,n)
        if line(mv(h,v0,n)) and q[0]==0 and q[1]==q[2] and gcd(q[2],n)==1:K1.add(h)
    K2={h for h in H if rowv(ell,h,n)==ell}
    norms=[(r,t) for r,t in product(range(n),repeat=2) if (r*r+3*t*t-1)%n==0]
    C=len(norms)
    assert [len(K0),len(K1),len(K2)]==[2*n,2*s,2*C//s]
    assert K0==P[0]
    assert K0&K1=={identity(),T[2]}
    assert K0&K2=={identity(),T[1]}
    assert K1&K2=={identity(),T[0]}
    assert P[0]&P[2]=={identity(),T[1]}
    assert K0&K1&K2=={identity()}
    assert line_vertices=={(0,(e-1)%n,e) for e in idem}
    assert plane_vertices=={col_m(v,n) for v in primitive if (v[0]**2-v[0]*v[1]+v[1]**2-1)%n==0}
    assert len(line_vertices)==s and len(plane_vertices)==C//s
    record(f'level {n}: literal supports and intersections',
           support_stabilizers=[len(K0),len(K1),len(K2)],
           line_points=len(line_vertices),plane_points=len(plane_vertices))
    edge_parts={frozenset((mv(h,v0,n),mv(h,v1,n))) for h in K1}
    face_parts={frozenset((mv(h,v0,n),mv(h,v1,n),mv(h,v2,n))) for h in K2}
    assert len(edge_parts)==s//2 and all(len(a)==2 for a in edge_parts)
    assert len(face_parts)==C//(3*s) and all(len(a)==3 for a in face_parts)
    assert Counter(p for a in edge_parts for p in a)==Counter({v:1 for v in line_vertices})
    assert Counter(p for a in face_parts for p in a)==Counter({v:1 for v in plane_vertices})
    record(f'level {n}: complete support partitions',edge_fibre=len(edge_parts),face_fibre=len(face_parts))
    row=dict(N=n,H=len(H),V=len(vertices),E=len(H)//4,F=len(H)//6,
             lines=len(H)//len(K1),planes=len(H)//len(K2),
             edge_fibre=len(edge_parts),face_fibre=len(face_parts),norm=C)
    level_data.append(row)
    if n==9:
        gg=(4,3,6,7);gg2=mm(gg,gg,n,2)
        actcol=lambda g,v:((g[0]*v[0]+g[1]*v[1])%n,(g[2]*v[0]+g[3]*v[1])%n)
        triangles=[]
        for g2 in (identity(2),gg,gg2):
            triangles.append([col_m(actcol(g2,v),n) for v in ((1,0),(0,1),(1,1))])
        assert {frozenset(t) for t in triangles}==face_parts
        record('level 9: three explicit triangles in one plane',triangles=triangles)
    if n==5:
        q=mm(mm(T[0],T[1],5),T[2],5);q5=identity()
        for _ in range(5):q5=mm(q5,q,5)
        assert q5==tuple((-u)%5 for u in identity())
        record('level 5: Coxeter word for antipodism',word='(T0 T1 T2)^5 = -I3')

# Exact local norm counts beyond the small full-group examples, including 3^k.
for n in (3,9,27,81,5,25,125,7,49,11,121,13,169,17,19,23,29,31,45,63,75,105):
    actual=sum((r*r+3*s*s-1)%n==0 for r,s in product(range(n),repeat=2))
    factors=sp.factorint(n)
    formula=prod(2*3**k if p==3 else int(p**(k-1)*(p-sp.legendre_symbol(-3,p))) for p,k in factors.items())
    assert actual==formula
record('prime-power and CRT norm counts',moduli=22)

# The two F5 graphs and their exact matrix automorphisms.
n=5
signrep=lambda v:min(tuple(t%5 for t in v),tuple(-t%5 for t in v))
V=sorted({signrep(v) for v in product(range(5),repeat=2) if v!=(0,0)})
det=lambda v,w:(v[0]*w[1]-v[1]*w[0])%5
edges=[{frozenset((v,w)) for v,w in combinations(V,2) if det(v,w) in D} for D in ({1,4},{2,3})]
faces=[{frozenset(t) for t in combinations(V,3) if all(frozenset(e) in E for e in combinations(t,2))} for E in edges]
assert [len(E) for E in edges]==[30,30] and [len(F) for F in faces]==[20,20]
ant={v:signrep(tuple(2*t for t in v)) for v in V}
assert all(ant[ant[v]]==v and ant[v]!=v for v in V)
assert all((frozenset((v,w)) in edges[0])==(frozenset((v,ant[w])) in edges[1]) for v,w in combinations(V,2))
project=lambda v:min(tuple(u*t%5 for t in v) for u in (1,2,3,4))
S={project(v) for v in V}
base_faces=[{frozenset(project(v) for v in t) for t in F} for F in faces]
assert len(S)==6 and list(map(len,base_faces))==[10,10]
assert not base_faces[0]&base_faces[1] and base_faces[0]|base_faces[1]=={frozenset(t) for t in combinations(S,3)}
assert {frozenset(S-t) for t in base_faces[0]}==base_faces[1]
perms={};dets=Counter()
for g in product(range(5),repeat=4):
    delta=(g[0]*g[3]-g[1]*g[2])%5
    if not delta:continue
    perm=tuple(V.index(signrep((g[0]*v[0]+g[1]*v[1],g[2]*v[0]+g[3]*v[1]))) for v in V)
    perms.setdefault(perm,g);dets[delta]+=1
    target=0 if delta in {1,4} else 1
    assert {frozenset(V[perm[V.index(v)]] for v in E) for E in edges[0]}==edges[target]
assert len(perms)==240 and set(dets.values())=={120}
record('F5 complementary icosahedra and order-240 action',vertices=12,edges=[30,30],faces=[20,20],projective_faces=[10,10])

# The published predecessor is exactly the supplied Hexagon field source.
p=Path(__file__).resolve().parents[2]
old=p/'source/ours/E_IVB_POLYHEDRA/src/paper.tex'
field=p/'source/field/hexagon/2612.00011v1/counterexamples_and_integral_models_for_grothendiecks_regular_polyhedron_axioms.tex'
assert old.read_bytes()==field.read_bytes()
record('posted predecessor and assigned field source are byte-identical')

out=dict(records=records,level_table=level_data,total=len(records))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'total':len(records),'outcomes':dict(Counter(r['outcome'] for r in records)), 'level_table':level_data},indent=2))
