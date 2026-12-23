# The two complexes of the chapter on Gr-categories and an example of a braided category. Exact arithmetic only.
from itertools import product, permutations
from math import gcd
import sys

# --- integer matrices mod nothing: homology through Smith normal form (small sizes) ---
def snf_invariants(A):
    A=[r[:] for r in A]; m=len(A); n=len(A[0]) if m else 0; inv=[]; r=0; c=0
    while r<m and c<n:
        piv=None
        for i in range(r,m):
            for j in range(c,n):
                if A[i][j] and (piv is None or abs(A[i][j])<abs(A[piv[0]][piv[1]])): piv=(i,j)
        if piv is None: break
        i,j=piv; A[r],A[i]=A[i],A[r]
        for row in A: row[c],row[j]=row[j],row[c]
        done=True
        for i in range(r+1,m):
            q=A[i][c]//A[r][c]
            if q:
                for k in range(c,n): A[i][k]-=q*A[r][k]
            if A[i][c]: done=False
        for j in range(c+1,n):
            q=A[r][j]//A[r][c]
            if q:
                for i in range(r,m): A[i][j]-=q*A[i][c]
            if A[r][j]: done=False
        if done:
            bad=None
            for i in range(r+1,m):
                for j in range(c+1,n):
                    if A[i][j]%A[r][c]: bad=(i,j); break
                if bad: break
            if bad:
                for k in range(c,n): A[r][k]+=A[bad[0]][k]
            else:
                inv.append(abs(A[r][c])); r+=1; c+=1
    return inv

def group(orders):
    els=list(product(*[range(o) for o in orders]))
    add=lambda x,y: tuple((a+b)%o for a,b,o in zip(x,y,orders))
    return els,add

def complexes(orders,strict):
    M,add=group(orders)
    L0=[('0',x) for x in M]
    L1=[('1',x,y) for x in M for y in M]
    L2=[('2a',x,y,z) for x in M for y in M for z in M]+[('2b',x,y) for x in M for y in M]
    L3=[('3a',)+t for t in product(M,repeat=4)]+[('3b',)+t for t in product(M,repeat=3)]+[('3c',)+t for t in product(M,repeat=2)]
    if strict: L3+= [('3d',x) for x in M]
    def d(g):
        k=g[0]; r={}
        def a(c,b): r[b]=r.get(b,0)+c
        if k=='1': x,y=g[1:]; a(1,('0',y)); a(-1,('0',add(x,y))); a(1,('0',x))
        if k=='2a': x,y,z=g[1:]; a(1,('1',y,z)); a(-1,('1',add(x,y),z)); a(1,('1',x,add(y,z))); a(-1,('1',x,y))
        if k=='2b': x,y=g[1:]; a(1,('1',x,y)); a(-1,('1',y,x))
        if k=='3a':
            x,y,z,t=g[1:]; a(1,('2a',y,z,t)); a(-1,('2a',add(x,y),z,t)); a(1,('2a',x,add(y,z),t)); a(-1,('2a',x,y,add(z,t))); a(1,('2a',x,y,z))
        if k=='3b':
            x,y,z=g[1:]; a(1,('2a',x,y,z)); a(-1,('2a',x,z,y)); a(1,('2a',z,x,y)); a(-1,('2b',y,z)); a(1,('2b',add(x,y),z)); a(-1,('2b',x,z))
        if k=='3c': x,y=g[1:]; a(1,('2b',x,y)); a(1,('2b',y,x))
        if k=='3d': x,=g[1:]; a(1,('2b',x,x))
        return {b:c for b,c in r.items() if c}
    # d d = 0
    for g in L2+L3:
        s={}
        for b,c in d(g).items():
            for b2,c2 in d(b).items(): s[b2]=s.get(b2,0)+c*c2
        assert not any(s.values()),(g,s)
    def mat(S,T):
        idx={b:i for i,b in enumerate(T)}; A=[]
        for g in S:
            row=[0]*len(T)
            for b,c in d(g).items(): row[idx[b]]=c
            A.append(row)
        return A
    i1=snf_invariants(mat(L1,L0)); i2=snf_invariants(mat(L2,L1)); i3=snf_invariants(mat(L3,L2))
    H=lambda dim,inn,out: (dim-len(out)-len(inn),[t for t in inn if t>1])
    return H(len(L0),i1,[]),H(len(L1),i2,i1),H(len(L2),i3,i2)

for o in ((2,),(3,),(4,),(2,2)):
    if o in((4,),(2,2)) and len(sys.argv)<2: continue
    print('M =',o,"(rank, orders of the cyclic factors) of H0, H1, H2; first complex:",complexes(o,False),'; with the additional summand:',complexes(o,True))

# --- braided example: M=Z/2, N=Z/4, c(1,1)=1; which f with trivial action satisfy pentagon and both hexagons? (normalized) ---
sol=[]
for f in range(4):
    F=lambda a,b,c: f if (a,b,c)==(1,1,1) else 0
    C=lambda a,b: 1 if (a,b)==(1,1) else 0
    ok=True
    for a,b,c,d_ in product(range(2),repeat=4):
        if (F(b,c,d_)-F((a+b)%2,c,d_)+F(a,(b+c)%2,d_)-F(a,b,(c+d_)%2)+F(a,b,c))%4: ok=False
    for a,b,c in product(range(2),repeat=3):
        # hexagon 1: a_{bca} c_{a,bc} a_{abc} = (1 c_{ac}) a_{bac} (c_{ab} 1);  hexagon 2 with inverse associativities
        if (F(b,c,a)+C(a,(b+c)%2)+F(a,b,c)-C(a,c)-F(b,a,c)-C(a,b))%4: ok=False
        if (-F(c,a,b)+C((a+b)%2,c)-F(a,b,c)-C(a,c)+F(a,c,b)-C(b,c))%4: ok=False
    if ok: sol.append(f)
print('braided example: f(1,1,1) in',sol)
# coboundaries of normalized 2-cochains b with values in Z/4, trivial action: value at (1,1,1)
cob={ (g*0 + (b11 - 0 + 0 - b11))%4 for g in range(1) for b11 in range(4)}
print('coboundaries at (1,1,1):',cob)
