# The classifying complex of a category of shapes of a regular family (Chapter 14, cote 104, scan 12).
# For the family of type (p_1,p_2,...) the realization |M| has one n-cell for every n, and the boundary of the n-cell is a_n times the
# (n-1)-cell. The program builds the ordered sets J_0,...,J_N with compatible identifications u_xi, checks (P1) and (P2), computes the signs
# eps_xi from the condition that the boundary of a boundary is zero, and the numbers a_n = sum of eps_xi.
# It compares "a_n = +-1 for all even n, for some choice" with the condition on the p_i in the proposition.
import itertools, math
# A block is a list of generators; its ordered sets are given by vertex sets (simplices, cubes, cross-polytopes, polygons).
def simplex_block(m):            # type 3,...,3 with m entries: J'_0..J'_{m+1}; faces of the k-simplex = nonempty subsets of range(k+1)
    def J(k): return [frozenset(c) for r in range(1,k+2) for c in itertools.combinations(range(k+1),r)]
    def u(k,xi):                 # J'_{len(xi)-1} -> J'_k
        v=sorted(xi); return lambda eta: frozenset(v[i] for i in eta)
    return J,u,(lambda x: len(x)-1)
def cube_block():                # type 4,3,3,...
    def J(k): return list(itertools.product((0,1,2),repeat=k))        # 2 = free place
    def u(k,xi):
        free=[i for i,c in enumerate(xi) if c==2]
        def f(eta):
            x=list(xi)
            for i,c in zip(free,eta): x[i]=c
            return tuple(x)
        return f
    return J,u,(lambda x: sum(c==2 for c in x))
def polygon_block(q,orient):     # type q; orient[i]=+1: edge i -> i+1, -1: i+1 -> i
    J0,u0,t0=simplex_block(1)
    def J(k):
        if k<2: return J0(k)
        return [frozenset([i]) for i in range(q)]+[('e',i) for i in range(q)]+['top']
    def u(k,xi):
        if k<2: return u0(k,xi)
        if xi=='top': return lambda e: e
        if isinstance(xi,frozenset): return lambda e: xi
        i=xi[1]; a,b=(i,(i+1)%q) if orient[i]==1 else ((i+1)%q,i)
        return lambda e: xi if len(e)==2 else frozenset([a if e==frozenset([0]) else b])
    def t(x): return 2 if x=='top' else (1 if isinstance(x,tuple) else len(x)-1)
    return J,u,t
def cross_block(m):              # type 3,...,3,4 with m entries: J'_k simplices for k<=m, J'_{m+1} the cross-polytope of dimension m+1
    J0,u0,t0=simplex_block(m)
    F=[frozenset((i,s) for i,s in zip(c,e)) for r in range(1,m+2) for c in itertools.combinations(range(m+1),r) for e in itertools.product((0,1),repeat=r)]
    def J(k): return J0(k) if k<=m else F+['top']
    def u(k,xi):
        if k<=m: return u0(k,xi)
        if xi=='top': return lambda e: e
        v=sorted(xi); return lambda eta: frozenset(v[i] for i in eta)
    def t(x): return m+1 if x=='top' else len(x)-1
    return J,u,t
def point_block():               # a single generator: two incomparable elements
    def J(k): return ['top'] if k==0 else ['+','-','top']
    def u(k,xi): return (lambda e: e) if xi=='top' or k==0 else (lambda e: xi)
    def t(x): return None
    return J,u,t
def family(blocks,N):
    # blocks: list of (number of generators g, J, u, t); the family has generators r_0,r_1,...; J_n uses the first n generators
    out=[]
    for n in range(N+1):
        # elements of J_n^*: (b, x) with x a proper face in block b; top = 'T'
        left=n; els={}; b=0; start=0; parts=[]
        while left>0:
            g,J,u,t=blocks[b]; k=min(g,left); parts.append((b,k,start)); left-=k; start+=k; b+=1
        for b,k,st in parts:
            g,J,u,t=blocks[b]
            for x in J(k):
                if g==1:
                    if x=='top': continue
                    els[(b,x)]=st
                else:
                    if t(x)==k: continue
                    els[(b,x)]=st+t(x)
        out.append((els,parts))
    return out
def ident(blocks,fam,n,xi):      # u_xi: J_{type xi} -> J_n for xi in J_n^*
    els,parts=fam[n]; b,x=xi; k=[k for bb,k,_ in parts if bb==b][0]; g,J,u,t=blocks[b]; m=els[xi]
    def f(eta):
        if eta=='T': return xi
        c,y=eta
        if c<b: return eta
        assert c==b
        return (b,u(k,x)(y))
    return m,f
def signs(blocks,N,check=True):
    fam=family(blocks,N); eps=[{}]; a=[None]
    for n in range(1,N+1):
        els,parts=fam[n]; U={xi:ident(blocks,fam,n,xi) for xi in els}
        if check and len(els)<=60:
            for xi,(m,f) in U.items():
                for eta in fam[m][0]:
                    z=f(eta); assert els[z]==fam[m][0][eta]                    # types
                    m2,h=ident(blocks,fam,m,eta); _,w=U[z]
                    for th in list(fam[m2][0])+['T']: assert f(h(th))==w(th)   # (P2)
        top=[xi for xi in els if els[xi]==n-1]
        if n==1: e={top[0]:1,top[1]:-1}; assert len(top)==2
        else:
            inc={}
            for xi in top:
                for eta,s in eps[n-1].items(): inc.setdefault(U[xi][1](eta),[]).append((xi,s))
            assert all(len(v)==2 for v in inc.values())
            adj={}
            for (x,s),(y,r) in inc.values(): adj.setdefault(x,[]).append((y,-s*r)); adj.setdefault(y,[]).append((x,-s*r))
            e={top[0]:1}; st=[top[0]]
            while st:
                x=st.pop()
                for y,c in adj[x]:
                    if y in e: assert e[y]==e[x]*c
                    else: e[y]=e[x]*c; st.append(y)
            assert len(e)==len(top)
        eps.append(e); a.append(sum(e.values()))
    return a
def split(p):                    # blocks of generators for the entries p (cut at 2)
    out=[[]]
    for x in p:
        if x==2: out.append([])
        else: out[-1].append(x)
    return out
def choices(b):
    m=len(b)
    if m==0: yield (1,)+point_block(); return
    if m==1:
        for o in itertools.product((1,-1),repeat=b[0]-1): yield (2,)+polygon_block(b[0],(1,)+o)
        return
    if all(x==3 for x in b): yield (m+1,)+simplex_block(m); return
    if b[0]==4 and all(x==3 for x in b[1:]): yield (m+1,)+cube_block(); return
    if b[-1]==4 and all(x==3 for x in b[:-1]): yield (m+1,)+cross_block(m); return
    raise ValueError(b)
def condition(p):                # p of odd length; the condition on the entries p_1,...,p_len
    odd=p[0::2]; even=p[1::2]
    return all(x%2 for x in odd) and all(x in (2,3) for x in even) and all(p[i-1]==3 and p[i+1]==3 for i in range(1,len(p)-1,2) if p[i]==3)
if __name__=='__main__':
    L=5; tested=0; good=[]
    for p in itertools.product((2,3,4,5),repeat=L):
        try: ch=[list(choices(b)) for b in split(p)]
        except ValueError: continue
        found=False
        for c in itertools.product(*ch):
            a=signs(list(c),L+1,check=(c==tuple(x[0] for x in ch)))
            assert a[1]==0 and all(a[i]*a[i-1]==0 for i in range(2,L+2))
            if all(abs(a[n])==1 for n in range(2,L+2,2)): found=True; break
        assert found==condition(p),(p,found)
        tested+=1
        if found: good.append(p)
    print(tested,'types with five entries from 2, 3, 4, 5 (blocks: polygons, simplices, cubes, cross-polytopes); condition of the proposition confirmed for all of them')
    print('acyclic in degrees at most 5 for a suitable choice:',good)
    a=signs([(7,)+cube_block()],7); print('cubes: a_1,...,a_7 =',a[1:])
    a=signs([(1,)+point_block() for _ in range(7)],7); print('hemispheres: a_1,...,a_7 =',a[1:])
    a=signs([(8,)+simplex_block(7)],7); print('simplices: a_1,...,a_7 =',a[1:])
