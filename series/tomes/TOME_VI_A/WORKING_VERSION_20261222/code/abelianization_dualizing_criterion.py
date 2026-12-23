# Check of the criterion for p^!(k) to be a dualizing complex on a finite poset I, over F_p.
#  (i)  biduality of the simple objects, computed directly from D(F)(y) = dual of RGamma_I(F tensor k[h_y])
#  (ii) for all x<y the poset {z>x, z not<=y} is acyclic
#  (iii) all I_{>x} are Gorenstein* : every I_{>x} and every open interval (x,y) has the homology of a sphere of its dimension
import random, itertools, sys, time
def rank(M,p):
    M=[r[:] for r in M]; r=0
    if not M: return 0
    n=len(M[0])
    for c in range(n):
        piv=next((i for i in range(r,len(M)) if M[i][c]%p),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],-1,p); M[r]=[(v*inv)%p for v in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        r+=1
        if r==len(M): break
    return r
def chains(S,lt):
    out=[[()]]; cur=[()]
    S=list(S); lev=[(s,) for s in S]; res=[lev] if S else []
    while lev:
        nxt=[c+(s,) for c in lev for s in S if lt[c[-1]][s]]
        if nxt: res.append(nxt)
        lev=nxt
    return res
def redhom(S,lt,p):
    # reduced homology dimensions, starting in degree -1
    ch=chains(S,lt); dims=[1]+[len(c) for c in ch]; rk=[0]
    for k,c in enumerate(ch):
        if k==0: rk.append(1 if c else 0); continue
        idx={s:i for i,s in enumerate(ch[k-1])}; M=[]
        for s in c:
            row=[0]*len(ch[k-1])
            for j in range(len(s)): row[idx[s[:j]+s[j+1:]]]=(row[idx[s[:j]+s[j+1:]]]+(-1)**j)%p
            M.append(row)
        rk.append(rank(M,p))
    rk.append(0)
    return [dims[i]-rk[i]-rk[i+1] for i in range(len(dims))]
def supp_coh(I,lt,T,p):
    # RGamma_I of the presheaf k_T (constant k on the convex subset T, 0 elsewhere): cochains on chains x0<..<xn with x0 in T... 
    # (presheaf: restriction F(b)->F(a) for a<b; RGamma = Hom(bar resolution, F): product over x0<...<xn of F(x0))
    ch=chains(I,lt); lev=[[c for c in l if c[0] in T] for l in ch]
    dims=[len(l) for l in lev]; rk=[0]
    for k in range(1,len(lev)):
        idx={s:i for i,s in enumerate(lev[k-1])}; M=[]
        for s in lev[k]:
            row=[0]*max(1,len(lev[k-1]))
            for j in range(len(s)):
                f=s[:j]+s[j+1:]
                if f in idx:
                    # removing x0 uses the restriction map F(x1)->F(x0), which is the identity if both lie in T, else 0
                    row[idx[f]]=(row[idx[f]]+(-1)**j)%p
            M.append(row)
        rk.append(rank(M,p) if M else 0)
    rk.append(0)
    return [dims[i]-rk[i]-rk[i+1] for i in range(len(dims))]
def test(n,q,p,rng):
    lt=[[False]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n): lt[i][j]=rng.random()<q
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if lt[i][k] and lt[k][j]: lt[i][j]=True
    I=range(n); le=lambda a,b:a==b or lt[a][b]
    # (i) from D(s_!k)=e_s*(V_s), V_s dual of RGamma(s_!k); DD(s_!k)(t)= (RGamma(k_[s,t]))^dual tensor V_s^dual ; at t=s need V_s one-dimensional
    one=True
    for s in I:
        V=supp_coh(I,lt,{s},p)
        if sum(V)!=1: one=False;break
        for t in I:
            if lt[s][t]:
                T={z for z in I if le(s,z) and le(z,t)}
                if sum(supp_coh(I,lt,T,p))!=0: one=False;break
        if not one: break
    two=all(sum(redhom([z for z in I if lt[x][z] and not le(z,y)],lt,p))==0 for x in I for y in I if lt[x][y])
    def sphere(S):
        h=redhom(S,lt,p); return sum(h)==1 and h[-1]==1
    three=all(sphere([z for z in I if lt[x][z]]) for x in I) and all(sphere([z for z in I if lt[x][z] and lt[z][y]]) for x in I for y in I if lt[x][y])
    return one,two,three,lt
if __name__=='__main__':
    rng=random.Random(5); cnt={}; bad=0; N=0
    while N<20000:
        n=rng.randint(1,7); a=test(n,rng.choice([.2,.35,.5,.7]),rng.choice([2,3]),rng); N+=1
        cnt[a[:3]]=cnt.get(a[:3],0)+1
        if len(set(a[:3]))>1: bad+=1; print('DISAGREE',a)
        if bad>3: break
    print(N,'posets; (biduality, first criterion, second criterion): number of posets',cnt)
    # face posets, reversed: tripod, square boundary, two triangles glued, and a non-regular example
    def face(maxsimp):
        F=set()
        for m in maxsimp:
            for r in range(1,len(m)+1):
                for c in itertools.combinations(sorted(m),r): F.add(c)
        F=sorted(F,key=lambda c:(-len(c),c)); n=len(F); return F,[[set(F[j])<set(F[i]) for j in range(n)] for i in range(n)]
    for name,ms in (('tripod',[(0,1),(0,2),(0,3)]),('square',[(0,1),(1,2),(2,3),(0,3)]),('two triangles',[(0,1,2),(1,2,3)]),('triangle and edge',[(0,1,2),(2,3)])):
        F,lt=face(ms); I=range(len(F)); le=lambda a,b:a==b or lt[a][b]
        two=all(sum(redhom([z for z in I if lt[x][z] and not le(z,y)],lt,2))==0 for x in I for y in I if lt[x][y]); print('face poset, reversed:',name,len(F),'elements; dualizing:',two)
