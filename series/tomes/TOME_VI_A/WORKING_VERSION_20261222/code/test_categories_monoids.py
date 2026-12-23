# Theorem on totally aspheric categories, for categories with one object: all monoids of order n (multiplication tables with unit 0).
# M x M acyclic in degrees at most 2 (coefficients mod 2 and mod 3) is compared with: M is cofiltered.  Arguments: the orders (default 2 3 4).
import itertools,sys
from test_categories_linear_algebra import rank_mod
if len(sys.argv)!=2:
    import subprocess
    for k in sys.argv[1:] or ['2','3','4']: print(subprocess.run([sys.executable,__file__,k],capture_output=True,text=True).stdout,end='')
    sys.exit()
n=int(sys.argv[1])
def monoids(n):
    T=[[None]*n for _ in range(n)]
    for i in range(n): T[0][i]=i; T[i][0]=i
    cells=[(i,j) for i in range(1,n) for j in range(1,n)]
    def ok():
        for a in range(1,n):
            for b in range(1,n):
                ab=T[a][b]
                if ab is None: continue
                for c in range(1,n):
                    bc=T[b][c]
                    if bc is None: continue
                    x=T[ab][c]; y=T[a][bc]
                    if x is not None and y is not None and x!=y: return False
        return True
    def rec(k):
        if k==len(cells): yield [r[:] for r in T]; return
        i,j=cells[k]
        for v in range(n):
            T[i][j]=v
            if ok(): yield from rec(k+1)
        T[i][j]=None
    yield from rec(0)
def canon(T):
    n=len(T); best=None
    for p in itertools.permutations(range(1,n)):
        q=(0,)+p; inv=[0]*n
        for i,x in enumerate(q): inv[x]=i
        t=tuple(q[T[inv[i]][inv[j]]] for i in range(n) for j in range(n))
        if best is None or t<best: best=t
    return best
seen=set(); cnt=0; conn=0; tot=0; cof=0; viol=[]
def cofiltered(T):
    return all(any(T[f][k]==T[g][k] for k in range(n)) for f in range(n) for g in range(n)) and all(any(T[f][k]==T[g][l] for k in range(n) for l in range(n)) for f in range(n) for g in range(n))
def betti(T,p,maxd=2):
    # right M-set MxM, category of elements: objects (a,b); simplices ((a,b);m1..md) with faces: act by m1, multiply, drop last
    pts=[(a,b) for a in range(n) for b in range(n)]
    S=[]; 
    for d in range(maxd+2): S.append([(x,)+ms for x in pts for ms in itertools.product(range(1,n),repeat=d)])
    ix=[{s:i for i,s in enumerate(l)} for l in S]; rk=[0]*(maxd+3)
    for d in range(1,maxd+2):
        M=[]
        for s in S[d]:
            r=[0]*len(S[d-1]); x=s[0]; ms=s[1:]
            y=(T[x[0]][ms[0]],T[x[1]][ms[0]]); r[ix[d-1][(y,)+ms[1:]]]+=1
            for i in range(1,d):
                m=T[ms[i-1]][ms[i]]
                if m!=0: r[ix[d-1][(x,)+ms[:i-1]+(m,)+ms[i+1:]]]+=(-1)**i
            r[ix[d-1][(x,)+ms[:-1]]]+=(-1)**d
            M.append(r)
        rk[d]=rank_mod(M,p)
    return [len(S[d])-rk[d]-rk[d+1] for d in range(maxd+1)]
for T in monoids(n):
    c=canon(T)
    if c in seen: continue
    seen.add(c); cnt+=1; cf=cofiltered(T); cof+=cf
    b=betti(T,2)
    ac=(b[0]==1 and not any(b[1:]))
    if ac:
        b3=betti(T,3); ac=(b3[0]==1 and not any(b3[1:]))
    if ac: tot+=1
    if ac!=cf: viol.append((c,b,cf))
print('order',n,'monoids',cnt,'cofiltered',cof,'MxM acyclic in degrees<=2 mod 2,3:',tot,'mismatches',len(viol),viol[:3])
