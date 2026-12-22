# Chapter 13: checks. (1) counts for the missing product in M_J; (2) cubical subdivision: the pairs (s<=t) of non-empty faces form a semi-cubical set and the
# poset of cubes has the Betti numbers of the complex; (3) the model of the Jonsson-Tarski algebra on {0,1}^N (finite prefixes).
import itertools
from fractions import Fraction
sol=[(c1,c3,c7) for c7 in range(3) for c3 in range(10) for c1 in range(10) if c1+c3+c7==9 and c1+9*c3+49*c7==121]
print('solutions (c1,c3,c7):',sol)
def rank(M):
    M=[[Fraction(x) for x in r] for r in M]; r=0
    if not M: return 0
    for c in range(len(M[0])):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
        if r==len(M): break
    return r
def faces(maxs):
    F=set()
    for m in maxs:
        for k in range(1,len(m)+1):
            for s in itertools.combinations(sorted(m),k): F.add(s)
    return F
def betti_simp(F):
    d=max(map(len,F)); by=[sorted(f for f in F if len(f)==k+1) for k in range(d)]
    rk=[0]
    for k in range(1,d):
        ix={f:i for i,f in enumerate(by[k-1])}
        M=[[0]*len(by[k-1]) for _ in by[k]]
        for a,f in enumerate(by[k]):
            for i in range(len(f)): M[a][ix[f[:i]+f[i+1:]]]=(-1)**i
        rk.append(rank(M))
    rk.append(0)
    return [len(by[k])-rk[k]-rk[k+1] for k in range(d)]
def cubes(F):
    return [(s,t) for s in F for t in F if set(s)<=set(t)]
def d(c,i,e):
    s,t=c; v=sorted(set(t)-set(s))[i]
    return (tuple(sorted(set(s)|{v})),t) if e else (s,tuple(x for x in t if x!=v))
def betti_cub(F):
    C=cubes(F); dim=lambda c:len(c[1])-len(c[0]); m=max(map(dim,C)); by=[sorted(c for c in C if dim(c)==k) for k in range(m+1)]
    for c in C:                                   # cubical identities
        n=dim(c)
        for j in range(n):
            for i in range(j):
                for e in (0,1):
                    for f in (0,1): assert d(d(c,j,f),i,e)==d(d(c,i,e),j-1,f)
    rk=[0]
    for k in range(1,m+1):
        ix={c:i for i,c in enumerate(by[k-1])}; M=[[0]*len(by[k-1]) for _ in by[k]]
        for a,c in enumerate(by[k]):
            for i in range(k):
                M[a][ix[d(c,i,1)]]+=(-1)**i; M[a][ix[d(c,i,0)]]-=(-1)**i
        rk.append(rank(M))
    rk.append(0)
    return [len(by[k])-rk[k]-rk[k+1] for k in range(m+1)]
S2=[(0,1,2),(0,1,3),(0,2,3),(1,2,3)]
T=[(i,(i+1)%7,(i+3)%7) for i in range(7)]+[(i,(i+2)%7,(i+3)%7) for i in range(7)]
for name,m in (('S2',S2),('torus (Csaszar)',T),('circle v 2-sphere',S2+[(3,4),(4,5),(3,5)])):
    F=faces(m); print(name,'simplicial Betti',betti_simp(F),' cubical Betti',betti_cub(F))
def beta(a,b): return (1-a[0],b[0])+tuple(x for p in zip(a[1:],b[1:]) for x in p)
def p1(c): return (1-c[0],)+tuple(c[2::2])
def p2(c): return tuple(c[1::2])
ok=all(p1(beta(a,b))==a and p2(beta(a,b))==b for a in itertools.product((0,1),repeat=4) for b in itertools.product((0,1),repeat=4)) and all(beta(p1(c),p2(c))==c for c in itertools.product((0,1),repeat=8))
print('Jonsson-Tarski identities on prefixes:',ok)
