# Presheaves on the category of hemispheres have the homotopy types of disjoint unions of wedges of spheres; so their homology is torsion free.
# Test on 1500 random finite reflexive globular sets (normalized chain complex, all invariant factors must be 1).
import random,sys; from test_categories_linear_algebra import *
random.seed(7); bad=0; tot=0; tors=0
for trial in range(1500):
    # random reflexive globular set: nondegenerate cells by dimension; a cell of dim n+1 has parallel source/target among all n-cells (incl. degenerate)
    V=random.randint(1,4); cells=[[('v',i) for i in range(V)]]; bd={}   # bd[cell]=(s,t)
    allc=[cells[0][:]]
    nd=[cells[0][:]]
    for n in range(1,5):
        prev=allc[-1]
        # parallel pairs
        def par(a,b): return n==1 or bd[a]==bd[b]
        pairs=[(a,b) for a in prev for b in prev if par(a,b)]
        k=random.randint(0,5)
        new=[]
        for i in range(k):
            a,b=random.choice(pairs); c=('c',n,i); bd[c]=(a,b); new.append(c)
        deg=[]
        for a in prev:
            d=('k',a); bd[d]=(a,a); deg.append(d)
        allc.append(deg+new); nd.append(new)
    idx=[{c:i for i,c in enumerate(l)} for l in nd]
    mats=[]
    for n in range(1,5):
        M=[]
        for c in nd[n]:
            r=[0]*len(nd[n-1]); s,t=bd[c]
            if t in idx[n-1]: r[idx[n-1][t]]+=1
            if s in idx[n-1]: r[idx[n-1][s]]-=1
            M.append(r)
        mats.append(M)
    for n in range(1,4):
        # d d = 0
        A,B=mats[n],mats[n-1]
        for r in A:
            if any(sum(r[i]*B[i][j] for i in range(len(B))) for j in range(len(B[0]) if B else 0)): bad+=1
    for M in mats:
        inv=snf_invariants(M) if M and M[0] else []
        tot+=len(inv); tors+=sum(1 for x in inv if x!=1)
print('hemispheres: random sets 1500, dd!=0:',bad,'invariant factors',tot,'different from 1:',tors)
