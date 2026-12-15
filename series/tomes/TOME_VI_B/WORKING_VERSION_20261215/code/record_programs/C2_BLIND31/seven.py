"""Independent seven-object check, enumerating arbitrary edge subsets."""
from itertools import product
from collections import Counter
from finite import subsets
import json
V=range(1,8)
L={(a,b) for a,b in product(V,repeat=2) if a|b==b}
I={(x,x) for x in V}
triples=[(x,y,z) for x,y in L for z in V if (y,z) in L]
D=sorted((a,b,c) for a,b in L for c in V if (a,c) in L)
S=[d+(t,) for d in D for t in V if (d[1]|d[2],t) in L]
stats=Counter()
def marked_by_partition(W):
    # Connected components in the undirected marked graph must induce
    # no extra marked comparable pair. This is needed and sufficient.
    conn={x:{x} for x in V}
    for x,y in W:
        block=conn[x]|conn[y]
        for z in block: conn[z]=block
    return all(y not in conn[x] for x,y in L-W)
for extra in subsets(sorted(L-I)):
    W=I|set(extra)
    stats['markings']+=1
    if any(sum([(x,y) in W,(y,z) in W,(x,z) in W])==2 for x,y,z in triples): continue
    stats['two_of_three']+=1
    stats['from_partitions']+=marked_by_partition(W)
    C={(a,b) for a,b in L if all((b|x,b|y) in W for x,y in W if (a,x) in L)}
    if any(not any((a,k) in C and (k,b) in W for k in V) for a,b in L):
        continue
    stats['with_factorizations']+=1
    stats['nonpartition_with_factorizations']+=not marked_by_partition(W)
    def wmap(x,y): return all(p in W for p in zip(x,y))
    def hom(x,y): return all(p in L for p in zip(x,y))
    def rc(d): return (d[0],d[1]) in C and (d[0],d[2]) in C
    R=[d for d in D if rc(d)]
    reps={d:[q for q in R if wmap(q,d)] for d in D}
    for d in D:
        assert reps[d]
        for p in reps[d]:
            for q in reps[d]:
                assert any(wmap(p,r) and wmap(q,r) for r in reps[d])
                stats['common_receiver_pairs']+=1
        for e in D:
            if not wmap(d,e): continue
            x,y,z=d; t,u,v=e
            stats['all_weak_span_maps']+=1
            if (y|z,u|v) in W: stats['all_weak_span_maps_weak_on_pushouts']+=1
            if ((x,y) in C or (x,z) in C) and ((t,u) in C or (t,v) in C):
                stats['gluing_some_leg_each']+=1
                assert (y|z,u|v) in W
            if (x,y) in C and (t,u) in C:
                assert (y|z,u|v) in W
                stats['gluing_fixed_leg']+=1
            if ((x,y) in C and (t,u) in C) or ((x,z) in C and (t,v) in C):
                assert (y|z,u|v) in W
                stats['gluing_either_leg']+=1
            if rc(d) and rc(e):
                stats['gluing_both_legs']+=1
    H=[]
    for s in S:
        a,b,c,t=s
        verdicts={(x|y,t) in W for o,x,y in reps[s[:3]]}
        assert len(verdicts)==1
        result=verdicts.pop()
        if result: H.append(s)
        if (a,b) in C or (a,c) in C: assert result==((b|c,t) in W)
        if b|c==t and not result: stats['strict_pushouts_failing']+=1
        if result!=((b|c,t) in W): stats['wrong_ordinary_verdicts']+=1
    stats['homotopy_cocartesian']+=len(H)
    for x in H:
        for y in S:
            if (x[1],x[3])==(y[0],y[2]):
                stats['left_hoco_rectangles']+=1
                outer=(x[0],y[1],x[2],y[3])
                assert ((y in H)==(outer in H))
                if y in H: stats['pastes']+=1
            if wmap(x,y): assert y in H
            if wmap(y,x): assert y in H
    conditions=[True,True,True,True]
    conditions[0]=all((a,b) in W or (b|7,7) not in W for a,b in C)
    for x in H:
        a,b,c,t=x
        if (c,t) in W and (a,b) not in W: conditions[1]=False
        if (a,7) in W and (t,7) in W: assert (b,7) in W and (c,7) in W
        for y in H:
            if not hom(x,y): continue
            stats['cubes']+=1
            p,q,r,s=[e in W for e in zip(x,y)]
            if p and q and r:
                stats["forward_gluing_cubes"]+=1
                assert s
            if q and r and s and not p: conditions[2]=False
            if p and s and not(q and r): conditions[3]=False
    assert len(set(conditions))==1
    stats['equivalent_all_true' if conditions[0] else 'equivalent_all_false']+=1
print(json.dumps(dict(stats),sort_keys=True,indent=2))
