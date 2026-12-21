# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: lem-p3b-prime-eleven-cover, lem-p3b-prime-thirteen-cover: every displayed field element.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_phase_covers_11_13.py    Needs: none (Python 3)
# Degree-11 and degree-13 phase covers (lem-p3b-prime-eleven-cover, lem-p3b-prime-thirteen-cover):
# recompute every displayed field element in the bracket encoding <m> = sum eps_i zeta^i, zeta a root of Phi_ell.
import itertools
def mk(ell):
    n=ell-1; mod=(1<<ell)-1          # Phi_ell = 1+X+...+X^(ell-1), binary all ones (ell bits)
    def mul(a,b):
        r=0
        while b:
            if b&1: r^=a
            b>>=1; a<<=1
            if a>>n&1: a^=mod
        return r
    return mul
def det(M,mul):
    # Gaussian elimination over GF(2^n) with inverse by exponentiation
    n=len(M); M=[r[:] for r in M]; d=1
    for j in range(n):
        p=next((i for i in range(j,n) if M[i][j]),None)
        if p is None: return 0
        M[j],M[p]=M[p],M[j]; d=mul(d,M[j][j]); iv=inv(M[j][j],mul)
        for i in range(j+1,n):
            if M[i][j]:
                f=mul(M[i][j],iv); M[i]=[x^mul(f,y) for x,y in zip(M[i],M[j])]
    return d
def pw(a,e,mul):
    r=1
    while e:
        if e&1: r=mul(r,a)
        a=mul(a,a); e>>=1
    return r
INVC={}
def inv(a,mul):
    k=(a,id(mul))
    if k not in INVC: INVC[k]=pw(a,FIELDSIZE[id(mul)]-2,mul)
    return INVC[k]
FIELDSIZE={}
def permdet(M,mul):
    n=len(M); tot=0
    for s in itertools.permutations(range(n)):
        p=1
        for i in range(n): p=mul(p,M[i][s[i]])
        tot^=p
    return tot
def rows(ell,B,R,T,mul):
    z=2  # zeta = X
    zp=lambda e: pw(z,e%ell,mul)
    return {(b,r):[mul(zp(2*b*t*t), zp(2*r*t)^zp(-2*r*t)) for t in range(1,T+1)] for b in range(B) for r in range(1,R+1)}
def apply(row,v,mul):
    s=0
    for x,y in zip(row,v): s^=mul(x,y)
    return s
# ---------- degree 11
mul=mk(11); FIELDSIZE[id(mul)]=1<<10
assert all(pw(2,11,mul)==1 for _ in [0]) and pw(2,1,mul)!=1
L=rows(11,5,5,4,mul)
rho=(4,5,5,4)
P={}
for a in range(1,6):
    for b in range(1,6):
        p=1
        for r2 in range(1,6):
            for r3 in range(1,6):
                if (a,b,r2,r3)==rho: continue
                M=[L[(0,a)],L[(1,b)],L[(2,r2)],L[(3,r3)]]
                d=det(M,mul); assert d==permdet(M,mul)
                p=mul(p,d)
        P[(a,b)]=p
T11=[[492,448,292,570,779],[713,629,183,741,745],[129,288,587,126,260],[412,560,786,359,553],[565,194,671,440,397]]
print("deg 11: P table as printed:",all(P[(a,b)]==T11[a-1][b-1] for a in range(1,6) for b in range(1,6)))
tot=1
for v in P.values(): tot=mul(tot,v)
print("deg 11: product of the 25 entries =",tot,"(printed 514)")
Bx=[L[(0,4)],L[(1,5)],L[(2,5)],L[(3,4)]]
print("deg 11: exceptional determinant =",det(Bx,mul))
vs=[5,73,561,1]
print("deg 11: B v_* =",[apply(r,vs,mul) for r in Bx])
print("deg 11: leading 3x3 minor =",det([r[:3] for r in Bx[:3]],mul),"(printed 46)")
print("deg 11: last-row values =",[apply(L[(4,r)],vs,mul) for r in range(1,6)],"(printed 244 887 613 505 533)")
# ---------- degree 13
mul=mk(13); FIELDSIZE[id(mul)]=1<<12
L=rows(13,6,6,5,mul)
ex=[(3,5,2,5,3),(4,2,5,2,4),(5,5,1,5,5),(6,6,3,6,6)]
P={}; allprod=1; ndet=0
for a in range(1,7):
    for b in range(1,7):
        p=1
        for r2,r3,r4 in itertools.product(range(1,7),repeat=3):
            if (a,b,r2,r3,r4) in ex: continue
            d=det([L[(0,a)],L[(1,b)],L[(2,r2)],L[(3,r3)],L[(4,r4)]],mul)
            p=mul(p,d); ndet+=1
        P[(a,b)]=p; allprod=mul(allprod,p)
T13=[[3997,3565,3932,1593,452,2881],[1251,3802,681,979,3930,3971],[3418,2838,2155,1950,1983,222],[2083,1979,2791,2359,3970,229],[3334,3228,3420,3529,2623,55],[1293,3732,2588,3473,497,3341]]
print("deg 13: P table as printed:",all(P[(a,b)]==T13[a-1][b-1] for a in range(1,7) for b in range(1,7)),"; determinants counted",ndet,"; product",allprod,"(printed 4042)")
V=[[1317,2570,144,189,1],[1755,3574,1902,2584,1],[1967,1708,504,3584,1],[476,336,3591,2755,1]]
mins=[]; ok=True; lastv=[]
for rh,v in zip(ex,V):
    B=[L[(k,rh[k])] for k in range(5)]
    ok&= det(B,mul)==0 and all(apply(r,v,mul)==0 for r in B)
    m4=[r[1:] for r in B[1:]]
    mins.append(det(m4,mul)); assert det(m4,mul)==permdet(m4,mul)
    lastv.append([apply(L[(5,r)],v,mul) for r in range(1,7)])
print("deg 13: exceptional determinants zero and B v_j = 0:",ok)
print("deg 13: minors",mins,"(printed 1789 1629 3033 2241)")
print("deg 13: last values",lastv)
print("deg 13: last values as printed:",lastv==[[933,3192,1391,247,472,189],[3213,658,433,1550,184,1002],[229,3144,3955,424,3582,297],[1141,1799,88,104,3789,1066]])
