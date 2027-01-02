# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: local calculations over F_64 for contact03, line and nonline, including det S, Q(s), rank M(s), gradients, contact coefficients and jet pivots.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_part1b.py    Needs: none (Python 3)
import sys; sys.path.insert(0,'.')
from ch10_f64 import *
G=((58,59),(0,0)); H=((mul(OMEGA,OMEGA),mul(OMEGA,OMEGA)),(1,OMEGA))
def padd(P,g): return (add(P[0],g[0]),add(P[1],g[1]))
def pneg(g): return (neg(g[0]),neg(g[1]))
def sval(s,P):
    B=(1,P[0][0],P[0][1]); D=(1,P[1][0],P[1][1]); r=0
    for i in range(3):
        for j in range(3): r^=mul(s[3*i+j],mul(B[i],D[j]))
    return r
def grad(s,P):
    x,y=P[0]; u,v=P[1]
    B=(1,x,y); D=(1,u,v); dB=(0,1,mul(x,x)); dD=(0,1,mul(u,u))
    g1=g2=0
    for i in range(3):
        for j in range(3):
            g1^=mul(s[3*i+j],mul(dB[i],D[j])); g2^=mul(s[3*i+j],mul(B[i],dD[j]))
    return (g1,g2)
def det3(M):
    a,b,c=M[0];d,e,f=M[1];g,h,i=M[2]
    return mul(a,mul(e,i)^mul(f,h))^mul(b,mul(d,i)^mul(f,g))^mul(c,mul(d,h)^mul(e,g))
def ME(a):
    a0,a1,a2=a
    return [[a1,a0,0],[a2,0,a0],[0,a2,a1]]
def Mof(s):
    M=[[0]*9 for _ in range(9)]
    for i in range(3):
        for j in range(3):
            c=s[3*i+j]
            if not c: continue
            ei=[1 if k==i else 0 for k in range(3)]; ej=[1 if k==j else 0 for k in range(3)]
            A=ME(ei); B=ME(ej)
            for r1 in range(3):
                for c1 in range(3):
                    if not A[r1][c1]: continue
                    for r2 in range(3):
                        for c2 in range(3):
                            if B[r2][c2]: M[3*r1+r2][3*c1+c2]^=c
    return M
def rank(M):
    M=[row[:] for row in M]; r=0; n=len(M); m=len(M[0]); piv=[]
    for c in range(m):
        p=None
        for i in range(r,n):
            if M[i][c]: p=i; break
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        iv=inv(M[r][c]); M[r]=[mul(iv,x) for x in M[r]]
        for i in range(n):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[M[i][k]^mul(f,M[r][k]) for k in range(m)]
        piv.append(c); r+=1
    return r,piv
def matvec(M,v): 
    out=[]
    for row in M:
        acc=0
        for a,b in zip(row,v): acc^=mul(a,b)
        out.append(acc)
    return out
def Qform(s):
    s2=[mul(c,c) for c in s]
    # J3 (x) J3 reverses index (i,j)->(2-i,2-j)
    return 0 if False else __import__('functools').reduce(lambda a,b:a^b,[mul(s2[3*i+j],s[3*(2-i)+(2-j)]) for i in range(3) for j in range(3)],0)
# power series mod t^3 over F_64: (c0,c1,c2)
def smul_(a,b): return (mul(a[0],b[0]), mul(a[0],b[1])^mul(a[1],b[0]), mul(a[0],b[2])^mul(a[1],b[1])^mul(a[2],b[0]))
def sadd(a,b): return (a[0]^b[0],a[1]^b[1],a[2]^b[2])
def sinv(a):
    i0=inv(a[0]); c1=mul(i0,mul(a[1],i0)); c2=mul(i0, mul(a[2],i0) ^ mul(a[1],c1))
    return (i0,c1,c2)
def ycurve(x0,y0,u,v):
    a=mul(mul(x0,x0),u); c=mul(mul(x0,x0),v)^mul(x0,mul(u,u))^mul(a,a)
    return (y0,a,c)
def series_add(X,Y,g):  # (X,Y) series point + affine point g=(c,d)
    c,d=g
    m=smul_(sadd(Y,(d,0,0)), sinv(sadd(X,(c,0,0))))
    x3=sadd(sadd(smul_(m,m),X),(c,0,0))
    y3=sadd(sadd(smul_(m,sadd(x3,X)),Y),(1,0,0))
    return x3,y3
def s_series(s,X1,Y1,X2,Y2):
    B=((1,0,0),X1,Y1); D=((1,0,0),X2,Y2); r=(0,0,0)
    for i in range(3):
        for j in range(3):
            r=sadd(r, smul_((s[3*i+j],0,0), smul_(B[i],D[j])))
    return r
def contact_coeff(s,P,g):
    s1,s2=grad(s,P); tau=(s2,s1)
    (x1,y1),(x2,y2)=P
    def build(v1,v2):
        X1=(x1,tau[0],v1); Y1=ycurve(x1,y1,tau[0],v1)
        X2=(x2,tau[1],v2); Y2=ycurve(x2,y2,tau[1],v2)
        return X1,Y1,X2,Y2
    base=s_series(s,*build(0,0))
    assert base[0]==0 and base[1]==0
    # t^2 coefficient is linear in v1,v2: coefficient of v1 is s1, of v2 is s2
    if s1: v1,v2=div(base[2],s1),0
    else: v1,v2=0,div(base[2],s2)
    X1,Y1,X2,Y2=build(v1,v2)
    assert s_series(s,X1,Y1,X2,Y2)==(0,0,0)
    A1=series_add(X1,Y1,g[0]); A2=series_add(X2,Y2,g[1])
    return s_series(s,A1[0],A1[1],A2[0],A2[1])
def jet_rows(P):
    x,y=P[0]; u,v=P[1]
    B=(1,x,y); D=(1,u,v); dB=(0,1,mul(x,x)); dD=(0,1,mul(u,u))
    r0=[mul(B[i],D[j]) for i in range(3) for j in range(3)]
    r1=[mul(dB[i],D[j]) for i in range(3) for j in range(3)]
    r2=[mul(B[i],dD[j]) for i in range(3) for j in range(3)]
    return r0,r1,r2
curves={
 "contact03":((38,14,10,47,47,43,30,4,8),((17,52),(8,53)),((18,35),(19,10)),None),
 "line":((24,2,49,5,40,45,54,16,46),((24,23),(56,26)),((51,23),(23,34)),((57,25),(55,21))),
 "nonline":((37,55,55,1,1,2,61,1,5),((3,44),(14,44)),((18,34),(50,30)),((12,26),(25,53))),
}
for name,(s,P,Q,R) in curves.items():
    S=[list(s[0:3]),list(s[3:6]),list(s[6:9])]
    D=det3(S); Qv=Qform(s); M=Mof(s); rk,_=rank(M)
    print(f"== {name}: det S={D}, Q(s)={Qv}, rank M(s)={rk}")
    print("   points on E^2:",all(on(T[0]) and on(T[1]) for T in [P,Q]+([R] if R else [])))
    print("   s(P),s(Q)",sval(s,P),sval(s,Q),("s(R) %d"%sval(s,R)) if R else "")
    print("   Q-P==G:",padd(P,G)==Q)
    gP=grad(s,P); gQ=grad(s,Q)
    print("   ds(P)=",gP,"ds(Q)=",gQ)
    if gP[0]: c=div(gQ[0],gP[0])
    else: c=div(gQ[1],gP[1])
    print("   c with ds(Q)=c ds(P):",c, "consistent:", (mul(c,gP[0]),mul(c,gP[1]))==gQ)
    cc=contact_coeff(s,P,G)
    print("   s(gamma(t)+G) mod t^3 =",cc)
    rows0=jet_rows(P); rowsQ=jet_rows(Q)
    rk6,piv6=rank([rows0[0],rows0[1],rows0[2],rowsQ[0],rowsQ[1],rowsQ[2]])
    print("   six jet rows at P,Q: rank",rk6,"pivots",[p+1 for p in piv6])
    if R:
        print("   R relation:", "R=P-G" if padd(P,pneg(G))==R else ("R=P+H" if padd(P,H)==R else "??"))
        gR=grad(s,R)
        dPR=mul(gP[0],gR[1])^mul(gP[1],gR[0])
        print("   det(ds(P),ds(R))=",dPR)
        tau=(gP[1],gP[0])
        dirP=[mul(tau[0],a)^mul(tau[1],b) for a,b in zip(rows0[1],rows0[2])]
        dirQ=[mul(tau[0],a)^mul(tau[1],b) for a,b in zip(rowsQ[1],rowsQ[2])]
        rowsR=jet_rows(R)
        rk5,piv5=rank([rows0[0],rowsQ[0],dirP,dirQ,rowsR[0]])
        print("   triple rows rank",rk5,"pivots",[p+1 for p in piv5])
    if name=="contact03":
        u=(3,5,56,20,4,38,38,12,0)
        s2=[mul(c,c) for c in s]
        print("   M(s)u = s^[2]:",matvec(M,list(u))==s2, "; M(s)s=0:", matvec(M,list(s))==[0]*9)
        print("   u(P)+u(Q)=",sval(u,P)^sval(u,Q))
