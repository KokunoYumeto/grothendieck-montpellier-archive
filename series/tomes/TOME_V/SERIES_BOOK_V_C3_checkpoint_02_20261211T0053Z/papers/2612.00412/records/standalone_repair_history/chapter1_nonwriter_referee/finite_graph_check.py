"""Direct adjacency-matrix enumeration; written after reading chapter proofs.
This is a finite referee control, not an independent proof of the all-genus theorem.
Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; chapter1_nonwriter_referee.
"""
import itertools as it
import json
import time
from functools import lru_cache
from pathlib import Path

def compositions(n, k):
    if k == 0:
        if n == 0:
            yield ()
        return
    if k == 1:
        yield (n,)
        return
    for a in range(n + 1):
        for tail in compositions(n - a, k - 1):
            yield (a,) + tail

@lru_cache(None)
def pairs(v):
    return tuple((i,j) for i in range(v) for j in range(i,v))

@lru_cache(None)
def permutations(v):
    return tuple(it.permutations(range(v)))

@lru_cache(None)
def canonical(v, weights, legs, edges):
    positions = {p:i for i,p in enumerate(pairs(v))}
    best = None
    for p in permutations(v):
        w = [0] * v
        for i, x in enumerate(weights):
            w[p[i]] = x
        l = tuple(p[i] for i in legs)
        e = [0] * len(edges)
        for (i,j), x in zip(pairs(v), edges):
            a,b = sorted((p[i],p[j]))
            e[positions[(a,b)]] = x
        cand = (v, tuple(w), l, tuple(e))
        if best is None or cand < best:
            best = cand
    return best

def connected(v, edges):
    reach = {0}
    while True:
        old = len(reach)
        for (i,j), n in zip(pairs(v), edges):
            if n and (i in reach or j in reach):
                reach.update((i,j))
        if len(reach) == old:
            return len(reach) == v

def all_graphs(g,m):
    found = set()
    for v in range(1, 2*g-2+m+1):
        for en in range(v-1, 3*g-3+m+1):
            weight_sum = g-en+v-1
            if weight_sum < 0:
                continue
            for edges in compositions(en, len(pairs(v))):
                if not connected(v, edges):
                    continue
                val = [0]*v
                for (i,j), n in zip(pairs(v), edges):
                    val[i] += n
                    val[j] += n
                for legs in it.product(range(v), repeat=m):
                    degree = val[:]
                    for i in legs:
                        degree[i] += 1
                    for w in compositions(weight_sum,v):
                        if all(2*w[i]-2+degree[i] > 0 for i in range(v)):
                            found.add(canonical(v,w,legs,edges))
    return found

def children(graph):
    v,w,l,e = graph
    for ix, ((a,b), multiplicity) in enumerate(zip(pairs(v),e)):
        if not multiplicity:
            continue
        ee = list(e)
        ee[ix] -= 1
        if a == b:
            ww = list(w)
            ww[a] += 1
            yield canonical(v,tuple(ww),l,tuple(ee))
        else:
            mp = {i: (a if i==b else i) for i in range(v)}
            survivors = sorted(set(mp.values()))
            ren = {old:new for new,old in enumerate(survivors)}
            mp = {i:ren[j] for i,j in mp.items()}
            ww = [0]*(v-1)
            for i,x in enumerate(w):
                ww[mp[i]] += x
            positions = {p:i for i,p in enumerate(pairs(v-1))}
            newe = [0]*len(positions)
            for (i,j),x in zip(pairs(v),ee):
                u,z = sorted((mp[i],mp[j]))
                newe[positions[(u,z)]] += x
            yield canonical(v-1,tuple(ww),tuple(mp[i] for i in l),tuple(newe))

def check(g,m):
    start=time.time()
    graphs=all_graphs(g,m)
    closures={}
    for graph in sorted(graphs,key=lambda h:sum(h[3])):
        cc={graph}
        for child in children(graph):
            assert child in graphs
            cc.update(closures[child])
        closures[graph]=cc
    refined_by={a:{r for r,c in closures.items() if a in c} for a in graphs}
    incomparable_with_common=0
    bad=[]
    for a,b in it.combinations(sorted(graphs),2):
        if a in closures[b] or b in closures[a]:
            continue
        common=refined_by[a] & refined_by[b]
        if not common:
            continue
        incomparable_with_common += 1
        minimal=[r for r in common if not ((closures[r]-{r}) & common)]
        if len(minimal) != 1:
            bad.append({'A':a,'B':b,'coarsest_common_refinements':minimal})
    return {'g':g,'m':m,'graphs':len(graphs),
            'incomparable_pairs_with_common_refinement':incomparable_with_common,
            'pairs_without_meet':len(bad),
            'first_obstruction':bad[0] if bad else None,
            'seconds':round(time.time()-start,4)}

if __name__ == '__main__':
    output=[]
    for g,m in [(0,3),(0,4),(0,5),(1,1),(1,2),(1,3),(1,4),(2,0),(2,1),(3,0)]:
        row=check(g,m)
        output.append(row)
        print(json.dumps(row),flush=True)
    Path(__file__).with_name('finite_graph_results.json').write_text(json.dumps(output,indent=2)+'\n')
