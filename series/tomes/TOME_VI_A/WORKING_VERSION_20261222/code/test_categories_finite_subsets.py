# Non-empty subsets of a finite set, ordered by inclusion, and the presheaf of the functors from the subsets to [1]:
# Betti numbers of the category of elements.  They vanish in positive degrees below the top dimension, which moves away as the set grows.
from test_categories_linear_algebra import *; import itertools
def run(m,p=1000003):
    S=range(m); J=[frozenset(c) for k in range(1,m+1) for c in itertools.combinations(S,k)]
    def low(T):
        subs=[frozenset(c) for k in range(1,len(T)+1) for c in itertools.combinations(sorted(T),k)]
        res=[frozenset()]
        for f in subs:
            need=[frozenset(g) for k in range(1,len(f)) for g in itertools.combinations(sorted(f),k)]
            res+= [K|{f} for K in res if all(g in K for g in need)]
        return res
    # F(T)= lower sets of nonempty subsets of T = functors to [1]; coloured Delta-complex: cells (T,K), faces by restriction
    cells=[[] for _ in range(m)]
    for T in J:
        for K in low(T): cells[len(T)-1].append((T,K))
    ix=[{c:i for i,c in enumerate(l)} for l in cells]
    rk=[0]*(m+1)
    for n in range(1,m):
        M=[]
        for T,K in cells[n]:
            r=[0]*len(cells[n-1])
            for i,v in enumerate(sorted(T)):
                T2=T-{v}; r[ix[n-1][(T2,frozenset(f for f in K if v not in f))]]+=(-1)**i
            M.append(r)
        rk[n]=rank_mod(M,p)
    print('subsets of',m,'elements: cells',[len(c) for c in cells],'Betti',[len(cells[n])-rk[n]-rk[n+1] for n in range(m)])
run(2); run(3); run(4)
