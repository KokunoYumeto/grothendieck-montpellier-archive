# Finite checks for the margin questions on scans 5 and 9 of cote 118 (posets, homology over F_2 of order complexes).
import itertools
def rank2(rows):
    piv={}
    for r in rows:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; break
    return len(piv)
def betti(P,lt):
    P=list(P)
    if not P: return 'empty'
    ch=[[(p,) for p in P]]
    while ch[-1]:
        ch.append([c+(q,) for c in ch[-1] for q in P if lt(c[-1],q)])
    ch.pop(); idx=[{c:i for i,c in enumerate(l)} for l in ch]; rk=[0]
    for n in range(1,len(ch)):
        rk.append(rank2([sum(1<<idx[n-1][c[:i]+c[i+1:]] for i in range(n+1)) for c in ch[n]]))
    rk.append(0)
    return tuple(len(ch[n])-rk[n]-rk[n+1] for n in range(len(ch)))
con=lambda b: b!='empty' and b[0]==1 and not any(b[1:])
# (1) circle over Delta_2 with contractible fibers and contractible restrictions to all edges
rel={('x0','u'),('x0','x2'),('d','u'),('d','x2')}; lt=lambda a,b:(a,b) in rel
f={'x0':0,'d':1,'u':1,'x2':2}
print('order preserving',all(f[a]<=f[b] for a,b in rel))
for S in [(0,),(1,),(2,),(0,1),(1,2),(0,2),(0,1,2)]: print(S,betti([x for x in f if f[x] in S],lt))
# (2) f aspheric, g opfibration with contractible fibers, base change not aspheric
# X = x0 * {p,q} over {0<1}; Y' = {a} over 0, {b0<b1} over 1, a<b1
X={'x0':0,'p':1,'q':1}; ltX=lambda a,b: a=='x0' and b!='x0'
Y={'a':0,'b0':1,'b1':1}; relY={('a','b1'),('b0','b1')}; leY=lambda a,b: a==b or (a,b) in relY
leX=lambda a,b: a==b or ltX(a,b)
XX=[(x,y) for x in X for y in Y if X[x]==Y[y]]
l2=lambda s,t: s!=t and leX(s[0],t[0]) and leY(s[1],t[1])
for y in Y: print('X\'/',y,betti([s for s in XX if leY(s[1],y)],l2))
print('X/0',betti(['x0'],ltX),'X/1',betti(list(X),ltX))
# (3) totally aspheric functors of posets are stable under base change by opfibrations: random test
import random
random.seed(5)
def closure(n,rel):
    M=[[i==j or (i,j) in rel for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n): M[i][j]=M[i][j] or (M[i][k] and M[k][j])
    return M
cnt=0; bad=0; tries=0
while cnt<1000:
    tries+=1
    m=3; Yl=[[i<=j for j in range(m)] for i in range(m)]          # Y = {0<1<2}
    n=random.randint(4,7); lev=sorted(random.randrange(m) for _ in range(n))
    M=closure(n,{(i,j) for i in range(n) for j in range(i+1,n) if random.random()<.5 and lev[i]<=lev[j]})
    lt1=lambda a,b: a!=b and M[a][b]
    ok=all(con(betti([x for x in range(n) if i<=lev[x]<=j],lt1)) for i in range(m) for j in range(i,m))
    if not ok or all(sum(1 for x in range(n) if lev[x]==i)==1 for i in range(m)): continue
    cnt+=1
    # opfibration over Y with fibers chains/antichains given by monotone maps
    F=[random.randint(1,3) for _ in range(m)]; kind=[random.random()<.6 for _ in range(m)]
    le=lambda i,a,b: a==b or (kind[i] and a<=b)
    def mono(i):
        while True:
            t=[random.randrange(F[i+1]) for _ in range(F[i])]
            if all(le(i+1,t[a],t[b]) for a in range(F[i]) for b in range(F[i]) if le(i,a,b)): return t
    T=[mono(0),mono(1)]
    def push(i,j,a):
        while i<j: a=T[i][a]; i+=1
        return a
    leYp=lambda s,t: s[0]<=t[0] and le(t[0],push(s[0],t[0],s[1]),t[1])
    Yp=[(i,a) for i in range(m) for a in range(F[i])]
    XP=[(x,y) for x in range(n) for y in Yp if lev[x]==y[0]]
    ltp=lambda s,t: s!=t and M[s[0]][t[0]] and leYp(s[1],t[1])
    for y0 in Yp:
        for y1 in Yp:
            if leYp(y0,y1) and not con(betti([s for s in XP if leYp(y0,s[1]) and leYp(s[1],y1)],ltp)): bad+=1
print('totally aspheric examples',cnt,'of',tries,'counterexamples to stability',bad)
