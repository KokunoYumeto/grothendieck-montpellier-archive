# The category Delta_z obtained from Delta by adding an object z, and its Lawvere object L: Betti numbers (over a large prime field) of the
# simplicial set X that L defines and of the category of elements of L.  The second has a non-zero first Betti number, so Delta_z is not a weak test category.
from test_categories_linear_algebra import *; import itertools
# L([n]) = (subcomplex K of Delta^n, T subset of vertices containing K_0); X_n
def subcomplexes(n):
    faces=[frozenset(f) for k in range(1,n+2) for f in itertools.combinations(range(n+1),k)]
    res=set([frozenset()]); 
    cur=set([frozenset()])
    for f in faces:
        add=set()
        need=[frozenset(g) for k in range(1,len(f)) for g in itertools.combinations(f,k)]
        for K in res:
            if all(g in K for g in need): add.add(K|{f})
        res|=add
    return res
def Lset(n):
    out=[]
    for K in subcomplexes(n):
        K0={min(f) for f in K if len(f)==1}
        rest=[v for v in range(n+1) if v not in K0]
        for k in range(len(rest)+1):
            for x in itertools.combinations(rest,k): out.append((K,frozenset(K0|set(x))))
    return out
def pull(x,f): # f: list, [m]->[n]
    K,T=x; m=len(f)-1
    K2=frozenset(frozenset(g) for k in range(1,m+2) for g in itertools.combinations(range(m+1),k) if frozenset(f[i] for i in g) in K)
    return (K2,frozenset(i for i in range(m+1) if f[i] in T))
N=3
X=[Lset(n) for n in range(N+1)]; print('sizes',[len(x) for x in X])
deg=[set() for _ in range(N+1)]
for n in range(1,N+1):
    for y in X[n-1]:
        for i in range(n):
            s=[j if j<=i else j-1 for j in range(n+1)]; deg[n].add(pull(y,s))
nd=[[x for x in X[n] if x not in deg[n]] for n in range(N+1)]; ix=[{x:i for i,x in enumerate(l)} for l in nd]
print('nondegenerate',[len(l) for l in nd])
def mat(n,vert=None):
    M=[]
    tgt=ix[n-1]; ncol=len(tgt) if not(vert and n==1) else len(set(vert.values()))
    for x in nd[n]:
        r=[0]*ncol
        for i in range(n+1):
            d=[j if j<i else j+1 for j in range(n)]; y=pull(x,d)
            if n==1 and vert: r[vert[y]]+=(-1)**i
            elif y in tgt: r[tgt[y]]+=(-1)**i
        M.append(r)
    return M
D=[None]+[mat(n) for n in range(1,N+1)]
rk=[0]+[rank_mod(D[n],1000003) for n in range(1,N+1)]
print('Betti numbers of X:',[len(nd[n])-rk[n]-(rk[n+1] if n<N else 0) for n in range(N)])
S={}; 
for x in X[0]: S[x]=0 if x==(frozenset(),frozenset()) else 1
D1=mat(1,S); r1=rank_mod(D1,1000003); print('Betti numbers of A/L: b0',2-r1,'b1',len(nd[1])-r1-rk[2],'b2',len(nd[2])-rk[2]-rk[3])
