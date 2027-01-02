# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: the Cartier matrices on E x E for E: y^2+y=x^3 over F_2.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_elliptic_products_supersingular.py    Needs: none (Python 3)
# Cartier matrices on E x E, E: y^2+y=x^3 over F_2, omega = dx ^ dz. Fresh code.
from collections import defaultdict
def mul1(a,b):
    out=defaultdict(int)
    for (i,e),c1 in a.items():
        for (j,f),c2 in b.items():
            if not (c1 and c2): continue
            if e+f<2: out[(i+j,e+f)]^=1
            else:
                out[(i+j,1)]^=1; out[(i+j+3,0)]^=1
    return {k:v for k,v in out.items() if v}
def C1(i,e):
    if e==0: return (( (i-1)//2,0) if i%2 else None)
    return ((i//2+1,0) if i%2==0 else ((i-1)//2,1))
def basis(m):
    B=[(i,0) for i in range(0,m//2+1)]+[(i,1) for i in range(0,(m-3)//2+1)]
    return B
def prodmul(S,U):
    # S,U: dict {((i,e),(j,f)):1}
    out=defaultdict(int)
    for (a1,b1),c1 in S.items():
        for (a2,b2),c2 in U.items():
            fa=mul1({a1:1},{a2:1}); fb=mul1({b1:1},{b2:1})
            for ka in fa:
                for kb in fb: out[(ka,kb)]^=1
    return {k:v for k,v in out.items() if v}
def cartier_matrix(S,m,n,B1=None,B2=None):
    B1=B1 or basis(m); B2=B2 or basis(n)
    idx={(a,b):len(B2)*i+j for i,a in enumerate(B1) for j,b in enumerate(B2)}
    cols=[]
    for a in B1:
        for b in B2:
            prod=prodmul(S,{(a,b):1})
            v=0
            for (ka,kb),_ in prod.items():
                ca=C1(*ka); cb=C1(*kb)
                if ca is None or cb is None: continue
                v^=1<<idx[(ca,cb)]
            cols.append(v)
    return cols,B1,B2
def rank(vs):
    vs=list(vs); r=0; piv=[]
    basisv=[]
    for v in vs:
        for b in basisv:
            v=min(v,v^b)
        if v: basisv.append(v); basisv.sort(reverse=True)
    return len(basisv)
def apply(cols,v):
    out=0;i=0
    while v:
        if v&1: out^=cols[i]
        v>>=1;i+=1
    return out
def square_cols(cols):
    return [apply(cols,c) for c in cols]
def parse(terms):
    # terms: list of ((i,e),(j,f))
    S=defaultdict(int)
    for t in terms: S[t]^=1
    return {k:v for k,v in S.items() if v}
# s = z + x w + x^2 + x^2 w + x^3 + y z + x y z ; bases (1,x,x^2,x^3,y,xy) and (1,z,w)
one=(0,0); X=(1,0); X2=(2,0); X3=(3,0); Y=(0,1); XY=(1,1)
Z=(1,0); W=(0,1)
S=parse([(one,Z),(X,W),(X2,one),(X2,W),(X3,one),(Y,Z),(XY,Z)])
B1=[one,X,X2,X3,Y,XY]; B2=[one,Z,W]
cols,_,_=cartier_matrix(S,6,3,B1,B2)
printed=[4106,12,16432,4177,40,16660,32848,96,131456,33416,320,133280,12424,49472,82080,65664,164608,66560]
print("columns equal printed:",cols==printed)
sq=square_cols(cols)
print("rank T:",rank(cols),"rank T^2:",rank(sq))
def add(*fs):
    out=defaultdict(int)
    for f in fs:
        for k,v in f.items(): out[k]^=v
    return {k:v for k,v in out.items() if v}
def mon(i,e=0): return {(i,e):1}
one2=(0,0); Z=(1,0); W=(0,1)
for q in (6,12,18,24,30):
    P=mon(q-3)
    A=add(mon(1), mul1(P, add(mon(2), mul1(add(mon(0),mon(1)),mon(0,1)))))
    Bf=add(mon(1), mul1(P, mul1(mon(0,1),mon(0,1))))
    Cf=add(mon(0), mul1(P, mon(0,1)))
    S=defaultdict(int)
    for f,b in ((A,one2),(Bf,Z),(Cf,W)):
        for k in f: S[(k,b)]^=1
    S={k:v for k,v in S.items() if v}
    m=2*q
    # pole orders: x^i y^e has pole 2i+3e
    po=lambda f: max(2*i+3*e for (i,e) in f)
    cols,B1,B2=cartier_matrix(S,m,3)
    r1=rank(cols); r2=rank(square_cols(cols))
    print(f"q={q}: pole orders A,B,C = {po(A)},{po(Bf)},{po(Cf)}; dim={len(cols)}; rank T={r1}, rank T^2={r2}; expected {6*q-2}")
def add(*fs):
    out=defaultdict(int)
    for f in fs:
        for k,v in f.items(): out[k]^=v
    return {k:v for k,v in out.items() if v}
def mon(i,e=0): return {(i,e):1}
def mul(*fs):
    out={(0,0):1}
    for f in fs: out=mul1(out,f)
    return out
def der(f):
    out=defaultdict(int)
    for (i,e) in f:
        if i%2==1: out[(i-1,e)]^=1
        if e==1: out[(i+2,0)]^=1
    return {k:v for k,v in out.items() if v}
one2=(0,0); Z=(1,0); W=(0,1)
allok=True
for t in range(3,31):
    m=2*t
    f=mon(t//2) if t%2==0 else mon((t-3)//2,1)
    a=add(mon(1),mul(f,f)); c=mon(t-2,1)
    if t%2==0: g=mon(t//2); h=mon((t-2)//2,1)
    else: g=mon((t-3)//2,1); h=mon((t+1)//2)
    H=add(mul(f,g),h)
    x=mon(1)
    ids=[ add(c, mul(h,h), mul(x,g,g))=={},
          der(a)=={(0,0):1},
          add(der(c),mul(g,g))=={},
          add(mul(a,g,g),c,mul(H,H))=={} ]
    e1=add(mul(H,H,H,H),mul(c,c),mul(x,x,g,g),mul(f,f,h,h))
    e2=add(mul(x,H,H),mul(a,a,g,g,g,g),mul(a,c))
    e3=add(mul(f,f,f,f,g,g,g,g),mul(x,x,g,g,g,g),mul(x,x,g,g),mul(f,f,h,h))
    ids.append(e1==e2==e3)
    S=defaultdict(int)
    for fn,b in ((a,one2),({(0,0):1},Z),(c,W)):
        for k in fn: S[(k,b)]^=1
    S={k:v for k,v in S.items() if v}
    po=lambda fn: max(2*i+3*e for (i,e) in fn)
    cols,B1,B2=cartier_matrix(S,m,3)
    r1=rank(cols); r2=rank(square_cols(cols))
    ok=all(ids) and r1==r2==3*m-2 and (po(a),po(c),po(H))==(m,m-1,m)
    allok&=ok
    if t<=6 or not ok: print(f"m={m}: identities {ids}; poles a,c,H={po(a)},{po(c)},{po(H)}; rank T={r1}, T^2={r2}, expected {3*m-2}")
print("all m=6..60 even:",allok)
