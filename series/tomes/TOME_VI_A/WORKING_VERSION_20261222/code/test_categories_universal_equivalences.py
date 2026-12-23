# Check of the example behind the proposition on universal weak equivalences: B_N = {(S,k): k in S, S a non-empty proper subset of {0..N}},
# (S,k) <= (T,l) iff S subset of T and k <= l, over the ordered set [N] by (S,k) -> k. Integral homology (ranks over Q and F_2) of the order complexes
# of B_N and of its fibre products with [m] for m < N. Expected: B_N has the homology of the sphere of dimension N-1, all fibre products are acyclic.
import itertools,sys
def rank(rows,p):
    piv={}; r=0
    for v in rows:
        v={k:(x%p) for k,x in v.items() if x%p}
        while v:
            k=max(v)
            if k in piv:
                w=piv[k]; c=v[k]*pow(w[k],-1,p)%p
                for a,x in w.items():
                    y=(v.get(a,0)-c*x)%p
                    if y: v[a]=y
                    else: v.pop(a,None)
            else: piv[k]=v; r+=1; break
    return r
def betti(P,le,p):
    P=list(P); up={x:[y for y in P if y!=x and le(x,y)] for x in P}
    ch=[[(x,) for x in P]]
    while ch[-1]:
        ch.append([c+(y,) for c in ch[-1] for y in up[c[-1]]])
    ch.pop(); idx=[{c:i for i,c in enumerate(l)} for l in ch]; rk=[0]
    for d in range(1,len(ch)): rk.append(rank([{idx[d-1][c[:i]+c[i+1:]]:(-1)**i for i in range(d+1)} for c in ch[d]],p))
    rk.append(0)
    return [len(ch[d])-rk[d]-rk[d+1] for d in range(len(ch))]
for N in (1,2,3):
    L=range(N+1); S=[frozenset(s) for r in range(1,N+1) for s in itertools.combinations(L,r)]
    B=[(s,k) for s in S for k in s]; le=lambda x,y: x[0]<=y[0] and x[1]<=y[1]
    for p in (2,10007):
        print('N',N,'elements',len(B),'mod',p,'betti',betti(B,le,p))
    bad=0; tot=0
    for m in range(N):
        for f in itertools.combinations_with_replacement(L,m+1):
            E=[(s,j) for s in S for j in range(m+1) if f[j] in s]; tot+=1
            b=betti(E,le,2)
            if b[0]!=1 or any(b[1:]): bad+=1
    print('  fibre products with [m], m<N:',tot,'not acyclic:',bad)
