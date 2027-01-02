# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: prop-p3b-product-odd-thin-extensions: rank 3m-1 and (1,0,0) not in the image.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_elliptic_products_odd_thin.py    Needs: none (Python 3)
# Odd thin systems (Prop. prop-p3b-product-odd-thin-extensions): rank 3m-1 and (1,0,0) not in the image.
# Curves over GF(2^n): supersingular y^2+y=x^3 (omega=dx) and ordinary y^2+xy=x^3+A (omega=dx/x), A=a^2.
import itertools
PRIM={1:0b11,2:0b111,3:0b1011,4:0b10011,5:0b100101,6:0b1000011,7:0b10000011,8:0b100011101}
class GF:
    def __init__(s,n): s.n=n; s.p=PRIM[n]; s.q=1<<n
    def mul(s,a,b):
        r=0
        while b:
            if b&1: r^=a
            b>>=1; a<<=1
            if a&s.q: a^=s.p
        return r
    def pw(s,a,e):
        r=1
        while e:
            if e&1: r=s.mul(r,a)
            a=s.mul(a,a); e>>=1
        return r
    def inv(s,a): return s.pw(a,s.q-2)
    def sqrt(s,a): return s.pw(a,s.q//2)   # Frobenius inverse
def rank_and_member(F,cols,target):
    # cols, target: lists of dicts index->coef ; returns rank, target in span
    rows=[dict(c) for c in cols]; piv={}
    def reduce(v):
        v=dict(v)
        changed=True
        while True:
            ks=[k for k in v if v[k] and k in piv]
            if not ks: return {k:c for k,c in v.items() if c}
            k=max(ks); pv=piv[k]; f=F.mul(v[k],F.inv(pv[k]))
            for kk,cc in pv.items(): v[kk]=v.get(kk,0)^F.mul(f,cc)
    r=0
    for c in rows:
        v=reduce(c)
        if v: piv[max(v)]=v; r+=1
    return r, (reduce(target)=={})
def basis(m): return [(i,0) for i in range(m//2+1)]+[(i,1) for i in range((m-3)//2+1)]
def fmul(F,f,g,curve,A):
    out={}
    for (i,e),c1 in f.items():
        for (j,ee),c2 in g.items():
            c=F.mul(c1,c2)
            if not c: continue
            terms=[]
            if e+ee<2: terms=[((i+j,e+ee),c)]
            elif curve=='s': terms=[((i+j,1),c),((i+j+3,0),c)]
            else: terms=[((i+j+1,1),c),((i+j+3,0),c),((i+j,0),F.mul(c,A))]
            for k,cc in terms: out[k]=out.get(k,0)^cc
    return {k:v for k,v in out.items() if v}
def cartier(F,f,curve,a):
    out={}
    for (i,e),c in f.items():
        sc=F.sqrt(c)
        if curve=='s':
            if e==0: res=[((i-1)//2,0)] if i%2 else []
            else: res=[(i//2+1,0)] if i%2==0 else [((i-1)//2,1)]
            terms=[(k,sc) for k in res]
        else:
            if e==0: terms=[((i//2,0),sc)] if i%2==0 else []
            else: terms=[((i//2+1,0),sc)] if i%2==0 else [(((i-1)//2,1),sc),(((i-1)//2,0),F.mul(sc,a))]
        for k,cc in terms: out[k]=out.get(k,0)^cc
    return {k:v for k,v in out.items() if v}
def Tmatrix(F,s,m,curve,a):
    A=F.mul(a,a); B=basis(m); idx={b:i for i,b in enumerate(B)}; n=len(B)
    cols=[]
    for comp in range(3):
        for b in B:
            t=[{},{},{}]; t[comp]={b:1}
            pairs=[(1,0,0,1),(2,0,0,2),(2,1,1,2)]   # output j: s_p t_q + s_r t_u
            col={}
            for j,(p,qq,r,u) in enumerate(pairs):
                prod={}
                for f1,f2 in ((s[p],t[qq]),(s[r],t[u])):
                    for k,v in fmul(F,f1,f2,curve,A).items(): prod[k]=prod.get(k,0)^v
                cc=cartier(F,{k:v for k,v in prod.items() if v},curve,a)
                for k,v in cc.items():
                    assert k in idx, (k,m)
                    col[j*n+idx[k]]=col.get(j*n+idx[k],0)^v
            cols.append({k:v for k,v in col.items() if v})
    return cols,n
def mono(i,e=0): return {(i,e):1}
def addf(*fs):
    out={}
    for f in fs:
        for k,v in f.items(): out[k]=out.get(k,0)^v
    return {k:v for k,v in out.items() if v}
# (1) supersingular, m=2r+1>=5
F=GF(1); ok1=True
for r in range(2,21):
    m=2*r+1
    h=mono(r//2) if r%2==0 else mono((r-3)//2,1)
    b=addf(fmul(F,h,h,'s',0),mono(1)); c=mono(r-1,1)
    s=[mono(0),b,c]
    cols,n=Tmatrix(F,s,m,'s',0)
    rk,mem=rank_and_member(F,cols,{0:1})
    ok1&=(rk==3*m-1 and not mem)
print("supersingular odd m=5..41: rank 3m-1 and (1,0,0) outside image:",ok1)
# (2) ordinary, m=2r+1, r = 3 mod 4
ok2=True; tested=0
for r in (3,7,11):
    m=2*r+1
    for nbits in (1,2,3,4,5,6):
        F=GF(nbits)
        for a in range(1,F.q):
            k=(r-1)//2
            b=addf(mono(0),mono(r)); c=fmul(F,addf(mono(r-1),mono(0)),mono(0,1),'o',F.mul(a,a))
            s=[mono(0),b,c]
            cols,n=Tmatrix(F,s,m,'o',a)
            rk,mem=rank_and_member(F,cols,{0:1})
            tested+=1
            if not (rk==3*m-1 and not mem):
                ok2=False; print("FAIL r",r,"n",nbits,"a",a,rk,mem)
print(f"ordinary m=7,15,23, every a in GF(2^n)^*, n<=6 ({tested} cases): rank 3m-1 and (1,0,0) outside image:",ok2)
