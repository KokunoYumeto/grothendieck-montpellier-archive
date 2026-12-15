"""Definition-based exact controls, C8/root, GPT-6 Astra Pro mode.

Written after the two fixed derivations and after reading the worker's result
summary, without importing or reading its control implementation.
"""
from itertools import combinations, permutations, product
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json

def utc():
    return datetime.now(timezone.utc).isoformat()

start = utc()

def pairs(V):
    return {frozenset(x) for x in combinations(V, 2)}

def graph(n, mask):
    V = tuple(range(n))
    P = list(combinations(V, 2))
    return V, {frozenset(p) for i,p in enumerate(P) if mask >> i & 1}

def comp(G):
    return G[0], pairs(G[0]) - G[1]

def operation(G, H, diamond=False):
    V = tuple(product(G[0], H[0]))
    edges = set()
    for x, y in combinations(V, 2):
        da, db = x[0] != y[0], x[1] != y[1]
        edge_a = frozenset((x[0], y[0])) in G[1]
        edge_b = frozenset((x[1], y[1])) in H[1]
        adjacent = ((da and not db and edge_a) or
                    (db and not da and edge_b) or
                    (diamond and da and db))
        if adjacent:
            edges.add(frozenset((x,y)))
    return V, edges

def image_edges(edges, f):
    return {frozenset(f(x) for x in e) for e in edges}

small = [graph(n,m) for n in range(4)
         for m in range(1 << (n*(n-1)//2))]
instances = 0
for G,H,K in product(small, repeat=3):
    for diamond in (False, True):
        left = operation(operation(G,H,diamond),K,diamond)
        right = operation(G,operation(H,K,diamond),diamond)
        a = image_edges(left[1], lambda t:(t[0][0],t[0][1],t[1]))
        b = image_edges(right[1], lambda t:(t[0],t[1][0],t[1][1]))
        assert a == b
        instances += 1

complement_fixed = []
for n in range(5):
    fixed = 0
    for m in range(1 << (n*(n-1)//2)):
        G=graph(n,m)
        assert comp(comp(G)) == G
        fixed += comp(G) == G
    complement_fixed.append(fixed)
assert complement_fixed == [1,1,0,0,0]

E2,K2=graph(2,0),graph(2,1)
table={}
for key,G,H in [('EE',E2,E2),('EK',E2,K2),('KE',K2,E2),('KK',K2,K2)]:
    for diamond in (False,True):
        name=('diamond' if diamond else 'cart')+key
        P=operation(G,H,diamond)
        table[name]=len(P[1])
        if diamond:
            assert P == comp(operation(comp(G),comp(H)))
assert table == {'cartEE':0,'diamondEE':2,'cartEK':2,'diamondEK':4,
                 'cartKE':2,'diamondKE':4,'cartKK':4,'diamondKK':6}
rook=operation(graph(3,7),graph(3,7))
F=lambda x:((x[0]+x[1])%3,(x[0]-x[1])%3)
assert len({F(x) for x in rook[0]})==9
assert image_edges(rook[1],F)==comp(rook)[1]
crowns=[]
for n in range(7):
    P=operation(graph(n,0),E2,True)
    assert P[1] == {frozenset((x,y)) for x,y in combinations(P[0],2)
                   if x[0]!=y[0] and x[1]!=y[1]}
    crowns.append(len(P[1]))

V=tuple(range(4))
all_pairs=pairs(V)
matchings={frozenset((frozenset((0,a)),frozenset(set(V)-{0,a})))
           for a in (1,2,3)}
squares=[all_pairs-set(m) for m in matchings]
def diagonals(C):
    return frozenset(all_pairs-C)
def opposite_edge_pairs(C):
    return frozenset(frozenset((e,f)) for e in C for f in C if not e&f)
def oriented(C):
    out=[]
    for p in permutations(V):
        if not all(frozenset((x,p[x])) in C for x in V): continue
        a=0;orbit=[]
        while a not in orbit:
            orbit.append(a);a=p[a]
        if len(orbit)==4:out.append(p)
    assert len(out)==2
    return out
def torsor_image(C,u):
    D=diagonals(C)
    return frozenset((frozenset(frozenset((x,u[x])) for x in A), A) for A in D)
def inverse_orientation(C,q,A):
    B=set(V)-set(A)
    other=C-set(q)
    ans=[]
    for x in V:
        relevant=q if x in A else other
        e=next(e for e in relevant if x in e)
        ans.append(next(iter(e-{x})))
    return tuple(ans)
def transport_u(u,p):
    r=[None]*4
    for x in V:r[p[x]]=p[u[x]]
    return tuple(r)
def transport_class(k,p):
    return frozenset((frozenset(frozenset(p[x] for x in e) for e in q),
                      frozenset(p[x] for x in A)) for q,A in k)

natural=0;inverses=0;characters=0
for C in squares:
    D=diagonals(C);Ds=opposite_edge_pairs(C)
    assert len(D)==len(Ds)==2
    for u in oriented(C):
        k=torsor_image(C,u)
        assert len(k)==2
        for q,A in k:
            assert q in Ds and A in D
            assert inverse_orientation(C,q,A)==u
            inverses+=1
        for p in permutations(V):
            Cp=image_edges(C,lambda x:p[x])
            up=transport_u(u,p)
            assert torsor_image(Cp,up)==transport_class(k,p)
            natural+=1
    u=oriented(C)[0]
    A=next(iter(D));q=next(iter(Ds))
    for p in permutations(V):
        if image_edges(C,lambda x:p[x])!=C:continue
        a=(frozenset(p[x] for x in A)!=A)
        b=(frozenset(frozenset(p[x] for x in e) for e in q)!=q)
        c=(transport_u(u,p)!=u)
        assert c==(a^b)
        characters+=1
assert (natural,inverses,characters)==(144,12,24)
# A Cartesian projection collapses an edge and is not a strict graph map.
square=operation(K2,K2)
assert any(len({x[0] for x in e})==1 for e in square[1])

report={'started_at_utc':start,'finished_at_utc':utc(),
        'small_associativity_cases':instances,
        'complement_fixed_counts_n0_to4':complement_fixed,
        'two_set_product_edge_table':table,'crown_edge_counts_n0_to6':crowns,
        'labelled_square_structures':len(squares),
        'orientation_naturality_instances':natural,
        'explicit_inverse_instances':inverses,'orientation_character_checks':characters,
        'grid_anti_isomorphism':True,'collapsed_projection_negative_control':True,
        'result':'all assertions passed',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
