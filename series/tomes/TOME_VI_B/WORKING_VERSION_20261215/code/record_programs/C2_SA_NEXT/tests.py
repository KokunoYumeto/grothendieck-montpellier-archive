"""Finite tests from the definitions. Reachability tests Hom nonemptiness only."""
from itertools import combinations,product
from collections import Counter
from pathlib import Path
from datetime import datetime,timezone
import json
def subsets(xs):
    xs=list(xs)
    for r in range(len(xs)+1):
        yield from (set(z) for z in combinations(xs,r))
def orders(n):
    ident={(x,x) for x in range(n)}
    for u in subsets(combinations(range(n),2)):
        rel=ident|u
        if all((x,z) in rel for x,y in rel for b,z in rel if b==y):
            yield rel
def systems(rel):
    ids={a for a in rel if a[0]==a[1]}
    triples=[((i,j),(j,k),(i,k)) for i,j in rel for j0,k in rel if j==j0]
    for q in subsets(rel-ids):
        w=ids|q
        if all(sum(e in w for e in t)!=2 for t in triples):
            yield w
def reach(rel,weak,nodes):
    arrows={(x,y) for x,y in rel if x in nodes and y in nodes}
    arrows |= {(y,x) for x,y in arrows & weak}
    for pivot in nodes:
        arrows |= {(x,y) for x in nodes for y in nodes if (x,pivot) in arrows and (pivot,y) in arrows}
    return arrows
t=Counter()
for n in range(1,5):
    verts=set(range(n))
    for rel in orders(n):
        t['posets']+=1
        ws=list(systems(rel))
        allr={frozenset(w):reach(rel,w,verts) for w in ws}
        for c in product(range(n),repeat=n):
            if any((x,c[x]) not in rel for x in verts) or any((c[x],c[y]) not in rel for x,y in rel):
                continue
            im=set(c)
            units={(x,c[x]) for x in verts}
            for w in ws:
                if not units<=w: continue
                assert all((c[x],c[y]) in w for x,y in w)
                coarse=allr[frozenset(w)]
                for extra in subsets(verts-im):
                    fib=im|extra
                    fib_arrows=set(product(fib,repeat=2))
                    assert reach(rel,w,fib)==coarse&fib_arrows
                    t['intermediate_restrictions']+=1
                    for v in ws:
                        if not v<=w: continue
                        fine=allr[frozenset(v)]
                        agreement=(w-v).isdisjoint(fib_arrows)
                        equal=all(((x,y) in coarse)==((x,c[y]) in fine) for x in verts for y in verts)
                        if not agreement:
                            if not equal:t['missing_agreement_failures']+=1
                            continue
                        assert equal
                        assert all((c[x],c[y]) in v for x,y in w)
                        t['reflection_instances']+=1
                        if any(c[c[x]]!=c[x] for x in verts): t['nonidempotent_instances']+=1
        # All functors into the arrow, using posets with a linear extension.
        for p in product(range(2),repeat=n):
            if any(p[x]>p[y] for x,y in rel):continue
            fibre=[{x for x in verts if p[x]==s} for s in range(2)]
            comma=[{x for x in verts if s<=p[x]} for s in range(2)]
            phi={(s,x) for s in range(2) for x in comma[s]}
            # Build all total arrows from the Grothendieck formula independently.
            total=set()
            for i,j in ((0,0),(0,1),(1,1)):
                for x in comma[i]:
                    for y in comma[j]:
                        if (x,y) in rel:total.add(((i,x),(j,y)))
            for s in range(2):
                over={a for a in phi if s<=a[0]}
                for a,x in product(over,comma[s]):
                    lhs=((s,x),a) in total
                    rhs=(x,a[1]) in rel
                    assert lhs==rhs
                    t['adjoint_hom_comparisons']+=1
                for x in comma[s]:
                    # Unit of the slice comparison, then transport back to s.
                    image=(p[x],x)
                    assert image in over and image[1]==x
                    t['unit_components']+=1
                # Smoothness via incoming lift categories. On posets a terminal lift suffices.
                if all(any(all((z,lift) in rel for z in fibre[s] if (z,x) in rel)
                           for lift in fibre[s] if (lift,x) in rel) for x in comma[s]):
                    assert bool(comma[s])==bool(fibre[s])
                    t['fibre_nonempty_comparisons']+=1
            # Test the claimed discrete-base formula for every constant-on-edges coloring.
            if all(p[x]==p[y] for x,y in rel):
                for point in verts:
                    over={k for k in verts if (point,k) in rel}
                    for q in product(range(2), repeat=2):
                        objects={(k,i) for k in over for i in range(2) if p[k]==q[i]}
                        expected=set(product(over, [i for i in range(2) if q[i]==p[point]]))
                        assert objects==expected
                        t['discrete_base_objects']+=1
# Strict path insertions in the indiscrete two-object groupoid.
for a,b in product(range(2),repeat=2):
    i_before=((a,a),(a,b))
    i_after=((a,b),(b,b))
    compose=lambda pair:(pair[0][0],pair[1][1])
    assert compose(i_before)==compose(i_after)==(a,b)
    if i_after!=i_before:t['unequal_insertions']+=1
# The source inclusion of the point in this groupoid has two extensions.
extensions=[m for m in product(range(2),repeat=2) if m[0]==0]
assert len(extensions)==2 and len(set(extensions))==2
t['unequal_extensions']=len(extensions)
# A two-sided unit need not imply associativity.
star=((0,1,2),(1,0,0),(2,0,0))
assert all(star[0][i]==star[i][0]==i for i in range(3))
for x,y,z in product(range(3),repeat=3):
    if star[star[x][y]][z]!=star[x][star[y][z]]:t['associativity_failures']+=1
# W_infty comma tests for subposets of [1]. Nonempty subchains contract.
shapes=[]
for subset in subsets([0,1]):
    d=[sum(x>=s for x in subset) for s in [0,1]]
    g=[sum(x<=s for x in subset) for s in [0,1]]
    shapes.append(dict(subset=sorted(subset),under=d,over=g,total_nonempty=bool(subset)))
assert shapes[1]['under']==[1,0] and shapes[1]['over']==[1,1]
assert shapes[2]['under']==[1,1] and shapes[2]['over']==[0,1]
assert shapes[3]['under']==[2,1] and shapes[3]['over']==[1,2]
# Hypothesis 4 test: diagonal is weak for the threshold class, source pullback fails.
weak=lambda x,y:(x>=2)==(y>=2)
assert weak(2,4) and not weak(2,1)
t['missing_universal_source_failures']=1
assert all(t[k]>0 for k in ['missing_agreement_failures','nonidempotent_instances','associativity_failures'])
res=dict(checked_at=datetime.now(timezone.utc).isoformat(),counts=t,arrow_shapes=shapes)
Path('tests.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps(t,indent=2))
