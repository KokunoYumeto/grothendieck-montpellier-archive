"""Exact finite certificates for unit 063; the general proofs are in the text.

No numerical approximation, imported source checker, or proof-assistant claim.
Run from any directory with Python 3; only the standard library is needed.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from pathlib import Path
import hashlib
import json

BOOK = Path(__file__).resolve().parents[1]
records = []


def record(name, **details):
    records.append(dict(name=name, status="PASS", **details))


def profile(v):
    return tuple(sorted(v, reverse=True))


def partials(v):
    ans, total = [], 0
    for x in profile(v):
        total += x
        ans.append(total)
    return tuple(ans)


def weak(u, v):
    return all(x <= y for x, y in zip(partials(u), partials(v)))


def pairing(u, v):
    return sum(a * b for a, b in zip(profile(u), profile(v)))


def levels(v):
    return tuple(frozenset(i for i, x in enumerate(v) if x >= a)
                 for a in sorted(set(v)) if a > 0)


def chain(sets):
    return all(a <= b or b <= a for a in sets for b in sets)


def table(elements, multiply):
    ix = {x: i for i, x in enumerate(elements)}
    return tuple(tuple(ix[multiply(a, b)] for b in elements) for a in elements)


def conv(f, g, tab):
    ans = [0] * len(tab)
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g):
                if b:
                    ans[tab[i][j]] += a * b
    return tuple(ans)


def indicator(A, n):
    return tuple(int(i in A) for i in range(n))


def cyclic(n):
    return tuple(tuple((a + b) % n for b in range(n)) for a in range(n))


def core(name, G, mul, identity, L, lmul, rho, families, injection=None,
         exact=True, complete=False):
    """Check every axiom by set and coefficient computation, not a formula table."""
    ix = {g: i for i, g in enumerate(G)}
    inv = {g: next(h for h in G if mul(g, h) == identity
                  and mul(h, g) == identity) for g in G}
    tab = table(G, mul)
    product_checks = 0
    alignment_checks = 0
    for a in L:
        assert chain(families[a])
        for A in families[a]:
            assert {mul(rho(a), inv[x]) for x in A} == set(A)
        for b in L:
            assert any(chain(list(families[a]) +
                             [frozenset(mul(t, x) for x in B)
                              for B in families[b]]) for t in G)
            alignment_checks += 1
            for A in families[a]:
                for B in families[b]:
                    f = indicator({ix[x] for x in A}, len(G))
                    g = indicator({ix[x] for x in B}, len(G))
                    z = conv(f, g, tab)
                    for E in levels(z):
                        assert frozenset(G[i] for i in E) in families[lmul(a, b)]
                    product_checks += 1
    kernel = {a for a in L if rho(a) == identity}
    torsion = {g for g in G if mul(g, g) == identity}
    covariance_checks = 0
    if injection is not None:
        assert set(injection) == torsion
        assert len(set(injection.values())) == len(torsion)
        assert set(injection.values()) <= kernel
        assert (set(injection.values()) == kernel) is exact
        for t in torsion:
            for a in L:
                assert set(families[lmul(injection[t], a)]) == {
                    frozenset(mul(t, x) for x in A) for A in families[a]}
                covariance_checks += 1
    sizes = {len(A) for a in L for A in families[a]}
    if complete:
        assert set(range(1, len(G) + 1)) <= sizes
    record(name, group_order=len(G), label_order=len(L),
           generator_products=product_checks, alignments=alignment_checks,
           covariance_checks=covariance_checks, kernel_size=len(kernel),
           torsion_size=len(torsion), represented_sizes=sorted(sizes),
           exact_kernel_checked=(injection is not None and exact))
    return tab


# Rearrangement and dual testing, including every zero/tie case on this grid.
vectors = list(product(range(3), repeat=3))
for f in vectors:
    for g in vectors:
        dot = sum(x*y for x, y in zip(f, g))
        assert dot <= pairing(f, g)
        assert (dot == pairing(f, g)) == chain(levels(f) + levels(g))
        assert weak(f, g) == all(pairing(f, h) <= pairing(g, h) for h in vectors)
record("Rearrangement equality and duality on a complete three-coordinate grid",
       ordered_pairs=len(vectors)**2, dual_tests=len(vectors)**3)

f = (4, 2, 2, 0)
g, h = (3, 3, 1, 0), (1, 3, 3, 0)
assert sum(x*y for x,y in zip(f,g)) == pairing(f,g) == 20
assert sum(x*y for x,y in zip(f,h)) == 16
assert not chain(levels(f)+levels(h))
record("Worked tied-level example", optimal_pairing=20, displaced_pairing=16)
assert partials((2,0,0)) == (2,2,2) and partials((1,1,0)) == (1,2,2)
record("First partial sum cannot be omitted")
u, v = (Q(3,2),Q(1,2)), (2,1)
assert weak(u,v) and all(x <= Q(3,2) for x in u)
assert tuple(Q(x+y,2) for x,y in zip(v,reversed(v))) == (Q(3,2),Q(3,2))
record("Explicit rational convex domination", replacement=[str(x) for x in u])

# Complete C4/C8 core, independently checked through its positive levels.
G4, L8 = tuple(range(4)), tuple(range(8))
P, B, all4 = frozenset((3,0,1)), frozenset((0,1)), frozenset(range(4))
families = {}
for a in range(4):
    families[2*a] = (frozenset((a,)),frozenset((x+a)%4 for x in P),all4)
    families[2*a+1] = (frozenset((x+a)%4 for x in B),all4)
t4 = core("Every C4/C8 core axiom and exact kernel", G4,lambda a,b:(a+b)%4,0,
          L8,lambda a,b:(a+b)%8,lambda a:a%4,families,{0:0,2:4},complete=True)
assert set(a%4 for a in L8) == set(G4)
assert all(all4 in families[a] for a in L8)
record("Surjectivity, all families nonempty, and all positive cardinalities in C4")
D,U,V,J = [indicator(A,4) for A in [{0},P,B,all4]]
assert conv(D,D,t4)==D and conv(D,U,t4)==U and conv(D,V,t4)==V
assert conv(U,U,t4)==tuple(x+2 for x in D)
assert conv(U,V,t4)==tuple(x+1 for x in V)
assert conv(V,V,t4)==(1,2,1,0)
for A in (D,U,V,J): assert conv(J,A,t4)==(sum(A),)*4
record("The complete normalized C4 multiplication table")
W=indicator({0,2},4)
assert conv(W,W,t4)==(2,0,2,0)
assert conv(conv(V,V,t4),V,t4)==(1,3,3,1)
assert conv(conv(W,W,t4),W,t4)==(4,0,4,0)
assert partials(conv(V,V,t4))==(2,3,4,4)
assert partials(conv(W,W,t4))==(2,4,4,4)
record("C4 square and cube strict comparisons", pair_second_sums=[3,4],cube_peaks=[3,4])
all_subsets={k:[frozenset(c) for c in combinations(range(4),k)] for k in range(1,5)}
failed=0; comparisons=0
for a in L8:
    for b in L8:
        for A in families[a]:
            for B0 in families[b]:
                target=conv(indicator(A,4),indicator(B0,4),t4)
                ok=True
                for Aprime in all_subsets[len(A)]:
                    for Bprime in all_subsets[len(B0)]:
                        comparisons+=1
                        if not weak(conv(indicator(Aprime,4),indicator(Bprime,4),t4),target):ok=False
                failed+=not ok
assert failed==16
record("All labeled generator competitors on C4", comparisons=comparisons,
       generator_pairs_failing_concentration=failed)

# Co-singleton scratch profiles for both order-four groups, and integer counts.
for name,tab in [("C4",t4),("C2 squared",tuple(tuple(a^b for b in range(4))for a in range(4)))]:
    for a,b in product(range(4),repeat=2):
        z=conv(indicator(set(range(4))-{a},4),indicator(set(range(4))-{b},4),tab)
        assert profile(z)==(3,2,2,2)
    record("Three-by-three scratch profile on "+name, pairs=16,profile=[3,2,2,2])
    h=2 if name=="C4" else 1
    V1={0,h}; x=next(a for a in range(4) if a not in V1)
    coset={tab[x][a]for a in V1}
    z=conv(indicator(V1,4),indicator(V1|{x},4),tab)
    assert z==tuple(2*int(a in V1)+int(a in coset)for a in range(4))
    assert z==tuple(int(a in V1)+1 for a in range(4))
    assert profile(z)==(2,2,1,1)
    record("Two-by-three scratch identity on "+name,profile=[2,2,1,1])

binary3=tuple(tuple(a^b for b in range(8))for a in range(8))
V1={0,1};V2={0,1,2,3};A=V1|{2};B=V2|{4}
z=conv(indicator(A,8),indicator(B,8),binary3)
assert z==tuple(3*int(a in V2)+int(a in {4,5})+int(a==6)for a in range(8))
assert profile(z)==(3,3,3,3,1,1,1,0) and sum(z)==15
record("Nested binary three-by-five scratch identity",profile=[3,3,3,3,1,1,1],mass=15)

def integer_square(A):
    return Counter(a+b for a in A for b in A)
z=integer_square({-1,0,1})
assert sorted(z.values(),reverse=True)==[3,2,2,1,1]
record("Integer three-by-three profile", profile=[3,2,2,1,1])
z=integer_square({0,1,3,4}); w=integer_square({0,1,2,3})
assert tuple(z[i] for i in range(9))==(1,2,1,2,4,2,1,2,1)
assert tuple(w[i] for i in range(9))==(1,2,3,4,3,2,1,0,0)
assert sum(sorted(z.values(),reverse=True)[:2])==6
assert sum(sorted(w.values(),reverse=True)[:2])==7
record("Hua's attributed reflected integer example", equal_peaks=4,second_sums=[6,7])

# Common-order summation is checked for nontrivial integer weights too.
targets=sorted({profile(v) for v in vectors})
allowed={v:[u for u in vectors if weak(u,v)] for v in targets}
common_count=0
for v1,v2 in product(targets,repeat=2):
    for u1,u2 in product(allowed[v1],allowed[v2]):
        for a,b in [(1,1),(1,2),(2,1)]:
            assert weak(tuple(a*x+b*y for x,y in zip(u1,u2)),
                        tuple(a*x+b*y for x,y in zip(v1,v2)))
            common_count+=1
record("Complete common-target-order grid", weighted_sum_tests=common_count)
assert not weak((2,0),(1,1))
assert profile((1,0))==profile((0,1))
assert profile((1,1))[1] > profile((1,0))[1]+profile((0,1))[1]
record("Missing-common-order and sorted-coordinate counterexamples")

# Exact noncommutative peak/equality tests on S3, from its multiplication table.
S3=tuple(permutations(range(3)))
compose=lambda a,b:tuple(a[b[i]]for i in range(len(a)))
id3=tuple(range(3));i3=S3.index(id3);tS3=table(S3,compose)
inverses=[next(j for j in range(6)if tS3[i][j]==i3 and tS3[j][i]==i3)for i in range(6)]
test_vectors=list(product(range(2),repeat=6))
test_vectors+=list({tuple(2 if i==a else 1 if i==b else 0 for i in range(6))
                   for a in range(6)for b in range(6)if a!=b})
for f,g in product(test_vectors,repeat=2):
    z=conv(f,g,tS3);assert max(z)<=pairing(f,g)
    aligned=False
    for s in range(6):
        reflected=tuple(g[tS3[inverses[y]][s]]for y in range(6))
        assert z[s]==sum(x*y for x,y in zip(f,reflected))
        if chain(levels(f)+levels(reflected)):aligned=True
    assert (max(z)==pairing(f,g))==aligned
record("Noncommutative evaluation and exact peak criterion",group="S3",
       function_pairs=len(test_vectors)**2,evaluations=6*len(test_vectors)**2)
J6=(1,)*6
for a,b in permutations(range(6),2):
    f=tuple(3 if i==a else 2 if i==b else 0 for i in range(6))
    assert conv(f,J6,tS3)==(5,)*6
record("Nonnested singleton generator example with real cone coefficients", permutations=30)

# Rational weak competitors for the extremal C3 co-singleton and spike classes.
t3=cyclic(3)
weak_pair_tests=0
for target in [(1,1,0),(2,1,1)]:
    weak_vectors=[tuple(Q(x,2)for x in v)for v in product(range(2*max(target)+1),repeat=3)
                  if weak(tuple(Q(x,2)for x in v),target)]
    out=conv(target,target,t3)
    for f,g in product(weak_vectors,repeat=2):
        assert weak(conv(f,g,t3),out)
        weak_pair_tests+=1
    record("Rational weak replacements for "+str(target),
           competitors=len(weak_vectors),ordered_pairs=len(weak_vectors)**2)
q=(2,1,1);qn=(1,0,0)
for n in range(8):
    c=(4**n-1)//3
    assert qn==(c+1,c,c)
    if n:assert max(qn)>1 and frozenset(range(3))in levels(qn)
    qn=conv(qn,q,t3)
for m,n in product(range(8),repeat=2):
    cm,cn=(4**m-1)//3,(4**n-1)//3
    assert cm+cn+3*cm*cn==(4**(m+n)-1)//3
record("Translation-closed C3 class, powers and failure of whole-group indicator",power_cases=8,product_cases=64)

# Two nonisomorphic exact C2 extensions and the proper-kernel pullback.
G2=tuple(range(2));L4=tuple(range(4));F={0:(frozenset({0}),frozenset(G2)),
 1:(frozenset(G2),),2:(frozenset({1}),frozenset(G2)),3:(frozenset(G2),)}
core("C2 exact extension by C4",G2,lambda a,b:(a+b)%2,0,L4,
     lambda a,b:(a+b)%4,lambda a:a%2,F,{0:0,1:2},complete=True)
L22=tuple(product(range(2),repeat=2));Fm={a:((frozenset({a[1]}),frozenset(G2))
 if a[0]==0 else (frozenset(G2),))for a in L22}
add22=lambda a,b:((a[0]+b[0])%2,(a[1]+b[1])%2)
core("C2 exact split extension",G2,lambda a,b:(a+b)%2,0,L22,add22,
     lambda a:a[0],Fm,{0:(0,0),1:(0,1)},complete=True)
L42=tuple(product(range(4),range(2)));add42=lambda a,b:((a[0]+b[0])%4,(a[1]+b[1])%2)
core("Covariant C2 pullback with strictly larger kernel",G2,lambda a,b:(a+b)%2,0,
     L42,add42,lambda a:a[0]%2,{a:F[a[0]]for a in L42},
     {0:(0,0),1:(2,0)},exact=False,complete=True)
record("Extension groups have different element orders",C4_max_order=4,C2_squared_max_order=2)

# Noncentral two-torsion: A4 realizes the general sparse construction faithfully.
even=lambda p:sum(p[i]>p[j]for i in range(len(p))for j in range(i+1,len(p)))%2==0
A4=tuple(p for p in permutations(range(4))if even(p));id4=tuple(range(4))
H=tuple(g for g in A4 if compose(g,g)==id4)
assert len(H)==4 and all(compose(a,b)==compose(b,a)for a in H for b in H)
assert any(compose(a,h)!=compose(h,a)for a in A4 for h in H)
g=(1,2,0,3);ginv=(2,0,1,3)
t1=(1,0,3,2);t2=(2,3,0,1);t3=(3,2,1,0)
assert compose(compose(g,t1),ginv)==t3 and compose(t1,t2)==t3
record("Displayed noncentral A4 conjugation and singleton product",torsion_order=4,group_order=12)
LA=tuple(product(A4,H));mulLA=lambda a,b:(compose(a[0],b[0]),compose(a[1],b[1]))
FA={a:((frozenset({a[1]}),frozenset(A4))if a[0]==id4 else (frozenset(A4),))for a in LA}
core("Sparse finite exact system with noncentral torsion",A4,compose,id4,LA,mulLA,
     lambda a:a[0],FA,{h:(id4,h)for h in H})
torsionS3=[g for g in S3 if compose(g,g)==id3]
assert any(compose(a,b)not in torsionS3 for a in torsionS3 for b in torsionS3)
record("The two-torsion set need not be a subgroup",group="S3",torsion_size=len(torsionS3))
noncommuting=sum(compose(a,b)!=compose(b,a)for a in S3 for b in S3)
for a,b in product(S3,repeat=2):
    ab=compose(a,b)
    assert (compose(ab,ab)==compose(compose(a,a),compose(b,b))) == (compose(a,b)==compose(b,a))
record("Cancellation identity behind translation-forced commutativity",ordered_pairs=36,noncommuting_pairs=noncommuting)

source=BOOK/'chapters/063_convolution_chains.tex'
result=dict(status="PASS",source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
            certificate_scope="finite exact checks only; general results have written proofs",
            records=records,record_count=len(records))
out=Path(__file__).with_suffix('.json');out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(status=result['status'],records=len(records),output=str(out),
                     common_order_tests=common_count,weak_replacement_pairs=weak_pair_tests),indent=2))
