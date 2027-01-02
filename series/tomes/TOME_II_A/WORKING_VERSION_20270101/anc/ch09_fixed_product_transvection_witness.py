# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: prop-p3a-fixed-product-witness: the data over F_8.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_fixed_product_transvection_witness.py    Needs: none (Python 3)
# prop-p3a-fixed-product-witness data over F_8 (a^3+a+1), digits n0+2n1+4n2; fresh code.
def gmul(a,b):
    r=0
    for k in range(3):
        if b>>k&1: r^=a<<k
    for k in (4,3):
        if r>>k&1: r^=0b1011<<(k-3)
    return r
SQ=[gmul(a,a) for a in range(8)]; SQRT=[SQ.index(a) for a in range(8)]
INV=[0]+[next(b for b in range(1,8) if gmul(a,b)==1) for a in range(1,8)]
c={(0,1,0),(1,0,0),(0,2,1),(2,0,1),(1,2,2),(2,1,2)}
def M(s):
    out=[[0]*9 for _ in range(9)]
    for (i,j,r) in c:
        for (k,l,t) in c:
            out[3*r+t][3*j+l]^=s[3*i+k]
    return out
def T(A): return [list(r) for r in zip(*A)]
def mv(A,v):
    out=[]
    for r in A:
        acc=0
        for x,y in zip(r,v): acc^=gmul(x,y)
        out.append(acc)
    return out
def det3(S):
    (a,b,cc),(d,e,f),(g,h,i)=S
    t=lambda *xs: __import__('functools').reduce(gmul,xs)
    return t(a,e,i)^t(a,f,h)^t(b,d,i)^t(b,f,g)^t(cc,d,h)^t(cc,e,g)
J=lambda v: v[::-1]
def Q(s): 
    acc=0
    for k in range(9): acc^=gmul(SQ[s[k]],s[8-k])
    return acc
def rank(A):
    A=[r[:] for r in A]; n=len(A); m=len(A[0]); rk=0
    for col in range(m):
        piv=next((i for i in range(rk,n) if A[i][col]),None)
        if piv is None: continue
        A[rk],A[piv]=A[piv],A[rk]; iv=INV[A[rk][col]]; A[rk]=[gmul(iv,x) for x in A[rk]]
        for i in range(n):
            if i!=rk and A[i][col]:
                f=A[i][col]; A[i]=[x^gmul(f,y) for x,y in zip(A[i],A[rk])]
        rk+=1
    return rk
def matmul(A,B):
    return [[__import__('functools').reduce(lambda x,y:x^y,[gmul(A[i][k],B[k][j]) for k in range(len(B))],0) for j in range(len(B[0]))] for i in range(len(A))]
s0=[0,6,4,5,5,5,3,3,4]; delta=[1,0,0,0,0,0,0,0,0]
print("D(s0) =",det3([s0[0:3],s0[3:6],s0[6:9]]),"(text 2); Q(s0) =",Q(s0),"(text 0)")
# dQ_{s0}(delta): Q(s0+t delta) linear coefficient; grad Q = J s^[2] in char 2
grad=J([SQ[x] for x in s0]); dQ=0
for g,dl in zip(grad,delta): dQ^=gmul(g,dl)
print("dQ_{s0}(delta) =",dQ,"(text 6)")
Ms=M(s0); MT=T(Ms)
print("rank M(s0)^t =",rank(MT),"(text 8)")
# semilinear iterates F(v)=M^t v^[2]; k-th iterate linearization L_k = M^t (M^t)^[2] ... ; rank of image
def frobm(A): return [[SQ[x] for x in r] for r in A]
L=MT; ranks=[rank(L)]
A=MT
for k in range(2,6):
    A=frobm(A); L=matmul(L,A) if False else matmul(MT, frobm(L)) ; ranks.append(rank(L))
print("ranks of iterates:",ranks,"(text 8 then 7)")
u=[2,7,7,3,3,3,2,4,0]
Js=J(s0); print("u == (J s0)^[1/2]:",u==[SQRT[x] for x in Js])
su=0
for a,b in zip(s0,u): su^=gmul(a,b)
print("s0^t u =",su)
# semilinear kernel: M(s0)^t u^[2] = 0
print("M(s0)^t u^[2] =",mv(MT,[SQ[x] for x in u]))
v=mv(T(M(delta)),[SQ[x] for x in u]); print("v = M(delta)^t u^[2] =",v,"(text 0,0,0,0,4,3,0,5,5)")
print("u,v independent:",rank([u,v])==2)
