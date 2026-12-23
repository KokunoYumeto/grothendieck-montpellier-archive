# Check, for cubical sets with faces and projections only: homology over F_2 of the products [1] x [1]^m (not aspheric for m >= 1) and N([1]) x [1]^m (expected aspheric),
# where N([1])_k is the set of the non-decreasing maps {0,1}^k -> {0,1}. Normalized cubical chains (divide by the elements that come from a projection).
import itertools,sys
def cubes(k): return list(itertools.product((0,1),repeat=k))
def mono(k):
    P=cubes(k); out=[]
    # non-decreasing functions as bit tuples over P (recursively: f0 <= f1 on the last coordinate)
    if k==0: return [(0,),(1,)]
    L=mono(k-1)
    return [tuple(v for pair in zip(f,g) for v in pair) for f in L for g in L if all(a<=b for a,b in zip(f,g))]
def boxmaps(k,m):
    # arrows [1]^k -> [1]^m: every component a constant or a projection, projections with strictly increasing indices
    out=[]
    def rec(j,last,cur):
        if j==m: out.append(tuple(cur)); return
        for c in ('0','1'): rec(j+1,last,cur+[c])
        for i in range(last+1,k): rec(j+1,i,cur+[i])
    rec(0,-1,[]); return out
def face_f(f,k,i,e):
    P=cubes(k); d=dict(zip(P,f)); Q=cubes(k-1)
    return tuple(d[q[:i]+(e,)+q[i:]] for q in Q)
def face_u(u,i,e):
    return tuple(str(e) if c==i else (c-1 if isinstance(c,int) and c>i else c) for c in u)
def dep_f(f,k,i): return face_f(f,k,i,0)!=face_f(f,k,i,1)
def dep_u(u,i): return i in u
def rank2(rows):
    piv={}; r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def homology(first,m,K):
    # first: 'N' for the nerve of [1], 'I' for the representable [1]
    cells=[]
    for k in range(K+1):
        A=mono(k) if first=='N' else boxmaps(k,1)
        U=boxmaps(k,m)
        nd=[]
        for a in A:
            da=[(dep_f(a,k,i) if first=='N' else dep_u(a,i)) for i in range(k)]
            for u in U:
                if all(da[i] or dep_u(u,i) for i in range(k)): nd.append((a,u))
        cells.append(nd)
    idx=[{c:i for i,c in enumerate(l)} for l in cells]; rk=[0]
    for k in range(1,K+1):
        rows=[]
        for a,u in cells[k]:
            v=0
            for i in range(k):
                for e in (0,1):
                    b=(face_f(a,k,i,e) if first=='N' else face_u(a,i,e),face_u(u,i,e))
                    j=idx[k-1].get(b)
                    if j is not None: v^=1<<j
            rows.append(v)
        rk.append(rank2(rows))
    return [len(c) for c in cells],[len(cells[k])-rk[k]-(rk[k+1] if k<K else 0) for k in range(K+1)]
for m in (1,2):
    print('[1] x [1]^%d'%m,homology('I',m,m+2))
for m,K in ((0,4),(1,4),(2,4)):
    print('N([1]) x [1]^%d, dimensions < %d'%(m,K),homology('N',m,K)[1][:-1])
