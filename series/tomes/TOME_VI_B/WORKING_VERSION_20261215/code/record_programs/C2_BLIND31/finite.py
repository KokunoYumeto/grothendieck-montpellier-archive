"""Exhaust all naturally labelled posets on 1–4 elements with a top
and all pushouts, all W satisfying the two hypotheses, and every square
comparison. Python 3.10+, standard library. No input files."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import json

def subsets(items):
    for n in range(len(items)+1):
        yield from map(frozenset, combinations(items, n))

def indices(bits):
    while bits:
        t=bits & -bits
        yield t.bit_length()-1
        bits-=t

def mask(xs):
    return sum(1<<i for i in xs)

def models():
    for n in range(1,5):
        V=range(n)
        top=n-1
        identities=frozenset((x,x) for x in V)
        for extra in subsets(list(combinations(V,2))):
            L=identities | extra
            if any((x,top) not in L for x in V): continue
            triples=[(x,y,z) for x,y,z in product(V,repeat=3)
                     if (x,y) in L and (y,z) in L]
            if any((x,z) not in L for x,y,z in triples): continue
            # A pushout in a thin category is a least common upper bound.
            J={}
            for a,b in product(V,repeat=2):
                upper=[t for t in V if (a,t) in L and (b,t) in L]
                minima=[t for t in upper if all((t,u) in L for u in upper)]
                if minima: J[a,b]=minima[0]
            if any((a,b) not in J for x,a,b in product(V,repeat=3)
                   if (x,a) in L and (x,b) in L): continue
            for part in subsets(sorted(extra)):
                W=identities | part
                if any(sum([(x,y) in W,(y,z) in W,(x,z) in W])==2
                       for x,y,z in triples): continue
                # All weak arrows under s must stay weak on joining a.
                C={(s,a) for s,a in L if all((J[a,b],J[a,c]) in W
                    for b,c in W if (s,b) in L)}
                if any(not any((s,m) in C and (m,t) in W for m in V)
                       for s,t in L): continue
                yield V,L,W,C,J

span=((),(0,),(0,))
square=span+((0,1,2),)
cube=tuple(tuple(j for j in range(i) if i & j == j) for i in range(8))
discrete=((),())
cospan=((),(),(0,1))

def test(V,L,W,C,J,stats):
    top=V[-1]
    stats['models']+=1
    stats['models_no_initial']+=int(not any(all((x,y) in L for y in V) for x in V))
    stats['models_proper_C']+=int(C!=L)
    stats['models_by_size_'+str(len(V))]+=1
    def join(values):
        it=iter(values)
        v=next(it)
        for k in it: v=J[v,k]
        return v
    def asp(x): return (x,top) in W
    def rc(sh,q,b=None):
        for i,pred in enumerate(sh):
            if pred: latch=join(q[j] for j in pred)
            elif b is not None: latch=b
            else: continue
            if (latch,q[i]) not in C: return False
        return True
    def diagrams(sh,b):
        def extend(q):
            i=len(q)
            if i==len(sh): yield q; return
            for x in V:
                if b is not None and (b,x) not in L: continue
                if all((q[j],x) in L for j in sh[i]):
                    yield from extend(q+(x,))
        return list(extend(()))
    def check(sh,label,b=None):
        ds=diagrams(sh,b)
        stats[label+'_diagrams']+=len(ds)
        width=len(sh)
        r=mask(i for i,q in enumerate(ds) if rc(sh,q,b))
        stats[label+'_reedy']+=r.bit_count()
        cols=[join(q) if q else b for q in ds]
        # Pointwise naturality in a thin category.
        def related(E):
            up={(k,x):mask(i for i,q in enumerate(ds) if (x,q[k]) in E)
                for k in range(width) for x in V}
            down={(k,x):mask(i for i,q in enumerate(ds) if (q[k],x) in E)
                  for k in range(width) for x in V}
            def relations(table):
                for q in ds:
                    s=(1<<len(ds))-1
                    for k,x in enumerate(q): s &=table[k,x]
                    yield s
            return list(relations(up)),list(relations(down))
        up,down=related(W)
        goodcols={x:mask(i for i,y in enumerate(cols) if (x,y) in W) for x in V}
        for i in indices(r):
            assert not (up[i]&r&~goodcols[cols[i]])
            stats[label+'_weak_reedy_maps']+=(up[i]&r).bit_count()
        # All replacements of a common target suffice for arbitrary weak
        # end comparisons, since composition keeps a replacement weak.
        for i in range(len(ds)):
            reps=down[i]&r
            assert reps
            stats[label+'_pairs_of_replacements']+=reps.bit_count()**2
            # The union of the downsets of common receivers of Q and a
            # competing replacement must contain every competitor.
            for j in indices(reps):
                receivers=up[j]&reps
                if receivers&(1<<i): continue
                covered=0
                for k in indices(receivers):
                    covered |= down[k]
                    if reps&~covered==0: break
                assert not reps&~covered
        return ds,r,up,down,cols
    D,R,U,B,P=check(span,'span')
    repl={d:B[i]&R for i,d in enumerate(D)}
    S,RS,US,BS,PS=check(square,'square')
    h=[]
    for s in S:
        a,u,v,t=s
        values={(P[j],t) in W for j in indices(repl[s[:3]])}
        assert len(values)==1
        h.append(values.pop())
        if (a,u) in C or (a,v) in C:
            assert h[-1]==((J[u,v],t) in W)
            stats['one_leg_tests']+=1
        if (a,u) in C and (a,v) in C and J[u,v]==t:
            assert h[-1]
    # Every cube, including those whose faces are not homotopy pushouts.
    flags=dict(reverse=True,zero=True,both=True,quotient=True)
    flags['quotient']=all((a,b) in W or not asp(J[b,top]) for a,b in C)
    corrected=True
    cubes=0
    for i,x in enumerate(S):
        for k in indices(US[i]): assert h[i]==h[k]
        if h[i]:
            stats['homotopy_cocartesian_squares']+=1
            a,u,v,t=x
            if (v,t) in W and (a,u) not in W: flags['reverse']=False
            if asp(a) and asp(t): assert asp(u) and asp(v)
            if (a,u) in C and (a,v) in C and J[u,v]==t:
                if asp(u) and asp(v) and asp(t) and not asp(a): corrected=False
        for k,y in enumerate(S):
            if not all(p in L for p in zip(x,y)): continue
            cubes+=1
            if not (h[i] and h[k]): continue
            stats['maps_of_homotopy_cocartesian_squares']+=1
            a,u,v,t=[p in W for p in zip(x,y)]
            assert not (a and u and v) or t
            if u and v and t and not a: flags['zero']=False
            if a and t and not (u and v): flags['both']=False
    assert len(set(flags.values()))==1
    assert not flags['reverse'] or corrected
    stats['models_all_four_true' if flags['reverse'] else 'models_all_four_false']+=1
    D,R,U,B,P=check(cube,'cube')
    assert len(D)==cubes
    # Every coordinate direction. Colimits in cube directions are the
    # terminal faces, or the edges above the terminal corner of a face.
    for i in indices(R):
        for bit in (1,2,4):
            for side in (0,bit):
                face=tuple(D[i][v] for v in range(8) if v&bit==side)
                assert rc(square,face)
            for j in range(8):
                if not (j&bit): assert (D[i][j],D[i][j|bit]) in C
    for b in V:
        for sh,name in [((),'empty'),(discrete,'discrete'),(cospan,'cospan')]:
            check(sh,'under_'+name,b)
    # Separate fixed regression examples.
    if len(V)==2 and len(W)==2:
        assert not any(flags.values())
        assert h[S.index((0,1,1,1))]
        assert h[S.index((0,0,1,1))]
        assert h[S.index((1,1,1,1))]
        stats['control_chain_discrete_W']+=1
    if len(V)==2 and W==L:
        assert all(flags.values()) and all(h)
        stats['control_chain_total_W']+=1
    diamond={(0,1),(0,2),(0,3),(1,3),(2,3)}
    if len(V)==4 and {(x,y) for x,y in L if x!=y}==diamond and W==L-{(0,3),(1,3),(2,3)}:
        assert L-C=={(0,1),(0,2)}
        assert J[1,2]==3 and not h[S.index((0,1,2,3))]
        assert h[S.index((0,1,2,3))] != ((J[1,2],3) in W)
        stats['control_strict_pushout_wrong_without_C']+=1

if __name__=='__main__':
    stats=Counter()
    for model in models(): test(*model,stats)
    assert stats['control_chain_total_W']==stats['control_chain_discrete_W']==1
    assert stats['control_strict_pushout_wrong_without_C']==1
    print(json.dumps(dict(stats),sort_keys=True,indent=2))
