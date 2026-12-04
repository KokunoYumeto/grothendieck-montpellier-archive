"""Independent exact certificate for unit005, authored by read_maps.

The enumeration is reconstructed from definitions, not the writer's script.
"""
from itertools import combinations, permutations, product
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json
import sympy as sp

report = {}
S = tuple(range(6))
duads = tuple(map(frozenset, combinations(S, 2)))
matchings = tuple(frozenset(c) for c in combinations(duads, 3)
                 if len(set().union(*c)) == 6)
assert len(matchings) == 15
pentads = tuple(frozenset(c) for c in combinations(matchings, 5)
                if len(set().union(*c)) == 15)
assert len(pentads) == 6

letters = ['12/34/56','12/35/46','12/36/45',
           '13/24/56','13/25/46','13/26/45',
           '14/23/56','14/25/36','14/26/35',
           '15/23/46','15/24/36','15/26/34',
           '16/23/45','16/24/35','16/25/34']
M = {chr(65+i):frozenset(frozenset(int(a)-1 for a in d)
                       for d in t.split('/')) for i,t in enumerate(letters)}
P = [frozenset(M[a] for a in row) for row in
     ['AEIKM','AFHJN','BDHLM','BFGKO','CDIJO','CEGLN']]
assert set(M.values()) == set(matchings) and set(P) == set(pentads)
assert all(len(a & b) == 1 for a,b in combinations(P,2))
assert all(sum(m in p for p in P) == 2 for m in matchings)

def am(g,m):
    return frozenset(frozenset(g[i] for i in d) for d in m)
def ap(g,p):
    return frozenset(am(g,m) for m in p)
def cycleperm(*cycles):
    g=list(S)
    for c in cycles:
        for i,j in zip(c,c[1:]+c[:1]):g[i]=j
    return tuple(g)
perms=list(permutations(S))
rho={g:tuple(P.index(ap(g,p)) for p in P) for g in perms}
assert len(set(rho.values())) == 720
assert rho[cycleperm((0,1))] == cycleperm((0,1),(2,3),(4,5))
assert rho[cycleperm((0,1,2))] == cycleperm((0,3,4),(1,5,2))
assert rho[cycleperm((3,4,5))] == cycleperm((0,3,4),(1,2,5))
assert [am(cycleperm((0,1)),M[a]) for a in 'EIKM'] == [M[a] for a in 'JNHF']
report['pentads']={'duads':15,'synthemes':15,'pentads':6,'distinct_induced_actions':720,
                   'printed_transposition_and_two_three_cycles':'PASS'}

dual_duad={m:frozenset(i for i,p in enumerate(P) if m in p) for m in matchings}
dual_matching={d:frozenset(dual_duad[m] for m in matchings if d in m) for d in duads}
assert set(dual_matching.values()) == set(matchings)
double={s:frozenset(dual_matching[d] for d in duads if s in d) for s in S}
assert set(double.values()) == set(pentads)
for s in S:
    for pi,p in enumerate(P):
        out={}
        for t in S:
            if s==t:continue
            m=next(m for m in p if frozenset((s,t)) in m)
            q=next(i for i in dual_duad[m] if i!=pi)
            out[t]=q
        assert set(out.values())==set(S)-{pi}
        if s==0 and pi==0:assert out=={1:1,2:5,3:4,4:3,5:2}
report['dual_geometry']='All15duad-to-matching maps, six double-dual pentads, and all36 pointed five-set bijections pass'

partitions={frozenset((frozenset(a),frozenset(set(S)-set(a))))
            for a in combinations(S,3)}
def dual_partition(part):
    a,b=[tuple(sorted(c)) for c in part]
    gs=(rho[cycleperm(a)],rho[cycleperm(b)])
    todo=set(S);orbits=[]
    while todo:
        orbit={min(todo)}
        while True:
            new=orbit|{g[i] for g in gs for i in orbit}
            if new==orbit:break
            orbit=new
        orbits.append(frozenset(orbit));todo-=orbit
    assert sorted(map(len,orbits))==[3,3]
    return frozenset(orbits)
dp={p:dual_partition(p) for p in partitions}
assert len(set(dp.values()))==10
def apart(g,p):return frozenset(frozenset(g[i] for i in c) for c in p)
for g in perms:
    for p in partitions:assert dp[apart(g,p)]==apart(rho[g],dp[p])
assert sum(apart(g,next(iter(partitions)))==next(iter(partitions)) for g in perms)==72
assert sum(frozenset(g[i] for i in (0,1))==frozenset((0,1)) for g in perms)==48
assert sum(am(g,M['A'])==M['A'] for g in perms)==48
report['marked_partitions']='All10 three-plus-three partitions form an equivariant self-dual family; stabilizer orders72,48,48'

# Construct the icosahedron directly from golden-ratio coordinates.
phi=(1+sp.sqrt(5))/2
V=[]
for a,b in product((-1,1),repeat=2):
    V.extend([(0,a,b*phi),(b*phi,0,a),(a,b*phi,0)])
edges={frozenset((i,j)) for i,j in combinations(range(12),2)
       if sp.simplify(sum((V[i][k]-V[j][k])**2 for k in range(3))-4)==0}
faces=[c for c in combinations(range(12),3)
       if all(frozenset(e) in edges for e in combinations(c,2))]
assert len(edges)==30 and len(faces)==20
axis={}
for i,v in enumerate(V):
    if i in axis:continue
    j=V.index(tuple(-x for x in v));label=len(axis)//2
    axis[i]=axis[j]=label
F=frozenset(frozenset(axis[i] for i in c) for c in faces)
assert len(F)==10
triples=frozenset(map(frozenset,combinations(S,3)))
def at(g,f):return frozenset(frozenset(g[i] for i in t) for t in f)
systems={at(g,F) for g in perms}
assert len(systems)==12 and all(triples-f in systems for f in systems)
pairs={frozenset((f,triples-f)) for f in systems}
assert len(pairs)==6
correspondence={}
for pair in pairs:
    stab=[g for g in perms if frozenset(at(g,f) for f in pair)==pair]
    assert len(stab)==120
    fixed=[i for i,p in enumerate(P) if all(ap(g,p)==p for g in stab)]
    assert len(fixed)==1
    correspondence[pair]=fixed[0]
assert len(set(correspondence.values()))==6
report['icosahedral_model']='Golden-ratio graph:12vertices30edges20faces;12 labeled face systems;6 complementary pairs; unique equivariant pentad identification by stabilizers'

# Independently check the signed six-coordinate cubic identity from face systems.
def canon(f):return tuple(sorted(tuple(sorted(t)) for t in f))
pair_list=sorted(pairs,key=lambda pair:sorted(canon(f) for f in pair))
chosen=[min(pair,key=canon) for pair in pair_list]
T=sorted(triples,key=lambda t:tuple(sorted(t)))
C=sp.Matrix([[1 if t in f else -1 for f in chosen] for t in T])
ker=C.nullspace();assert C.rank()==5 and len(ker)==1
signs=list(ker[0]);assert all(abs(s)==1 for s in signs)
C=C*sp.diag(*signs)
assert C*sp.ones(6,1)==sp.zeros(20,1)
def addexp(a,b):return tuple(x+y for x,y in zip(a,b))
exps=[tuple(int(i in t) for i in S) for t in T]
total=Counter()
for j in S:
    u={e:int(C[i,j]) for i,e in enumerate(exps)}
    square=Counter()
    for e,a in u.items():
        for f,b in u.items():square[addexp(e,f)]+=a*b
    for e,a in square.items():
        for f,b in u.items():total[addexp(e,f)]+=a*b
assert not any(total.values())
x=sp.symbols('x0:6')
bracket=[]
for m in matchings:
    expr=sp.prod(x[min(d)]-x[max(d)] for d in m)
    poly=sp.Poly(sp.expand(expr),*x)
    bracket.append([poly.coeff_monomial(e) for e in exps])
B=sp.Matrix.hstack(*[sp.Matrix(c) for c in bracket])
assert B.rank()==5 and B.row_join(C).rank()==5
report['joubert_coordinates']='Six signed face-system coordinates have rank5, sum0 and identically zero sum of cubes; their span equals the rank5 matching-bracket span'

z=list(map(Q,[-6,-3,-2,1,5,5]))
assert sum(z)==0 and sum(a**3 for a in z)==0
p2=sum(a*a for a in z);assert p2==100
w=[a*a-p2/6 for a in z]
assert w==[Q(a,3) for a in [58,-23,-38,-47,25,25]]
q2=sum(a*a for a in w);assert q2==Q(2932,3)
assert q2*q2==4*sum(a**4 for a in w)
g=[q2*a-4*a**3+Q(2,3)*sum(b**3 for b in w) for a in w]
assert g==[1440*a for a in z]
report['polar_example']='All printed rational values and reverse-polar scalar1440 pass'

# The repaired open condition is sufficient, unlike rank4 alone.
A=sp.Matrix([[t**j for t in range(6)] for j in range(4)])
assert all(A[:,list(c)].det()!=0 for c in combinations(S,4))
K=sp.Matrix.hstack(*A.nullspace()).T
assert K.shape==(2,6) and A*K.T==sp.zeros(4,2)
assert all(K[:,list(c)].det()!=0 for c in combinations(S,2))
bad=sp.Matrix([[1,0,0,1,1,0],[0,1,0,1,2,0],[0,0,1,1,3,0],[0,0,0,0,0,1]])
assert bad.rank()==4 and all(v[5]==0 for v in bad.nullspace())
report['gale_hypothesis']='All15 four-column minors and all15 complementary kernel minors pass on a Vandermonde example; rank4-only counterexample has a zero kernel column'

plane=sp.Matrix([[0,0,0,1,1,1],[0,1,1,0,0,-1],[1,0,-1,0,-1,0]])
minors={''.join(str(i+1) for i in c):int(plane[:,list(c)].det()) for c in combinations(S,3)}
zeros={k for k,v in minors.items() if not v}
assert zeros=={'123','145','246','356'}
assert all(len(set(a)&set(b))==1 for a,b in combinations(zeros,2))
def pairing(a,b):return a[0]*b[0]-sum(x*y for x,y in zip(a[1:],b[1:]))
Kclass=(-3,1,1,1,1,1,1)
roots=[(2,-1,-1,-1,-1,-1,-1)]
roots += [tuple([1]+[-int(i in c) for i in S]) for c in combinations(S,3)]
roots += [tuple([0]+[int(k==i)-int(k==j) for k in S]) for i,j in combinations(S,2)]
assert len(roots)==36 and all(pairing(r,r)==-2 and pairing(r,Kclass)==0 for r in roots)
assert all(not all(len(a&b)==1 for a,b in combinations(family,2))
           for family in combinations(triples,5))
report['four_node_example']={'all_twenty_minors':minors,'root_pairs':36,
                             'maximum_pairwise_one_intersection_family':4}

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'status':'PASS','checks':report},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':report},indent=2))
