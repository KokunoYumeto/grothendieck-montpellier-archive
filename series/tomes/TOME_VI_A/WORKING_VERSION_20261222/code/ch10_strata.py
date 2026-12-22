# Direct image and strata (Grothendieck's question on scans 22-27 of cote 134-8).  f: I -> J a map of finite posets, C_x = |I_{>=x}| -> C_y = |J_{>=y}|, y=f(x).
# The fibre over an interior point of a simplex [y0<...<yn] of J_{>=y} is the union of the products |c0| x ... x |cn|,
# c_i a non-empty chain of I_{>=x} over y_i, c0<c1<...<cn.  Mod 2 Betti numbers.
# Test: (1) over [y'] and [y<y'] the Betti numbers are those of I(f,x,y'); (2) all I(f,x,y') acyclic <=> all fibres acyclic.
import random, itertools
from functools import lru_cache
def rank2(rows):
    piv={}; r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def betti(cells,dim,bd):
    # cells: list of hashables; bd(c) -> list of faces
    byd={}
    for c in cells: byd.setdefault(dim(c),[]).append(c)
    if not byd: return ()
    D=max(byd); idx={d:{c:i for i,c in enumerate(byd.get(d,[]))} for d in range(D+1)}
    rk=[0]*(D+2)
    for d in range(1,D+1):
        rows=[]
        for c in byd.get(d,[]):
            v=0
            for e in bd(c): v^=1<<idx[d-1][e]
            rows.append(v)
        rk[d]=rank2(rows)
    b=[len(byd.get(d,[]))-rk[d]-rk[d+1] for d in range(D+1)]
    while len(b)>1 and b[-1]==0: b.pop()
    return tuple(b)
def random_poset(n,p,rng):
    lt=[[False]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n):
            if rng.random()<p: lt[i][j]=True
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if lt[i][k] and lt[k][j]: lt[i][j]=True
    return lt
def chains(S,lt):
    S=sorted(S); out=[]
    def rec(c,start):
        if c: out.append(tuple(c))
        for a in S:
            if not c or lt[c[-1]][a]: rec(c+[a],0)
    rec([],0); return out
def fibre(I_set,ltI,f,ys):
    ch=[chains([a for a in I_set if f[a]==y],ltI) for y in ys]
    cells=[]
    def rec(t,i):
        if i==len(ys): cells.append(tuple(t)); return
        for c in ch[i]:
            if not t or ltI[t[-1][-1]][c[0]]: rec(t+[c],i+1)
    rec([],0)
    dim=lambda t: sum(len(c)-1 for c in t)
    def bd(t):
        out=[]
        for i,c in enumerate(t):
            if len(c)>1:
                for k in range(len(c)): out.append(t[:i]+(c[:k]+c[k+1:],)+t[i+1:])
        return out
    return betti(cells,dim,bd)
rng=random.Random(5); tests=0; both=0; neither=0; bad=0; vert=0
while tests<1500:
    n=rng.randint(3,7); m=rng.randint(2,4)
    ltI=random_poset(n,rng.choice([.3,.5,.7]),rng); ltJ=random_poset(m,rng.choice([.6,.9]),rng)
    # random monotone map
    f=None
    for _ in range(200):
        g=[rng.randrange(m) for _ in range(n)]
        if all((not ltI[a][b]) or g[a]==g[b] or ltJ[g[a]][g[b]] for a in range(n) for b in range(n)): f=g; break
    if f is None: continue
    tests+=1
    acyc13=True; acycF=True
    for x in range(n):
        up=[a for a in range(n) if a==x or ltI[x][a]]; y=f[x]
        Jup=[b for b in range(m) if b==y or ltJ[y][b]]
        s13={}
        for yp in Jup:
            if yp==y: continue
            b=fibre(up,ltI,f,(yp,)); s13[yp]=b
            if b!=(1,): acyc13=False
        for ys in chains(Jup,ltJ):
            b=fibre(up,ltI,f,ys)
            if b!=(1,): acycF=False
            if ys==(y,) and b!=(1,): bad+=1
            if len(ys)==2 and ys[0]==y:
                vert+=1
                if b!=s13[ys[1]]: bad+=1
            if len(ys)>2 and ys[0]==y and b!=fibre(up,ltI,f,ys[1:]): bad+=1
    if acyc13!=acycF: bad+=1
    both+=acyc13; neither+=(not acyc13)
print('maps',tests,'all I(f,x,y\') acyclic:',both,'not:',neither,'edges [y<y\'] compared:',vert,'disagreements:',bad)
# the example: x < a1,a2 < b1,b2 over y<y'<y''
lt=[[False]*5 for _ in range(5)]
for b in (1,2,3,4): lt[0][b]=True
for a in (1,2):
    for b in (3,4): lt[a][b]=True
f=[0,1,1,2,2]; ltJ=[[False,True,True],[False,False,True],[False]*3]
for ys in chains([0,1,2],ltJ): print(ys,fibre([0,1,2,3,4],lt,f,ys))
