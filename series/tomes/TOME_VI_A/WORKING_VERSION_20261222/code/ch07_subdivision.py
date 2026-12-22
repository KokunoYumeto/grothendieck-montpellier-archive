# Test functor F: Delta -> Cat with F([0]) = D = [1]x[1], F([1]) = B v_B D, B = D_0 + E_0.
# Euler characteristic of a finite category without non-trivial endomorphisms = sum of entries of the inverse
# of the matrix |Hom(a,b)|. Also homology of E_0(R) by chains (composition known: all parallel composites agree).
from fractions import Fraction
import itertools
Dn=['y0','y1','y2','z']
def homD(a,b):
    if a==b: return 1
    return 1 if (a,b) in {('y0','y1'),('y0','y2'),('y0','z'),('y1','z'),('y2','z')} else 0
# E_0(R): objects ('d',x), ('w',r), ('v',r)
def E0(R): return [('d',x) for x in Dn]+[('w',r) for r in R]+[('v',r) for r in R]
def homE(a,b):
    if a==b: return 1
    if a[0]=='d' and b[0]=='d': return homD(a[1],b[1])
    if a[0]=='w' and b[0]=='d': return 2 if b[1]=='y0' else 1
    if a[0]=='d' and b[0]=='v': return 0 if a[1]=='z' else 1
    if a[0]=='w' and b[0]=='v': return 1
    return 0
def euler(ob,hom):
    n=len(ob); M=[[Fraction(hom(a,b)) for b in ob]+[Fraction(1)] for a in ob]
    for c in range(n):
        p=next(i for i in range(c,n) if M[i][c]!=0); M[c],M[p]=M[p],M[c]
        q=M[c][c]; M[c]=[x/q for x in M[c]]
        for i in range(n):
            if i!=c and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[c])]
    return sum(M[i][n] for i in range(n))
for r in range(0,5): print('chi E_0 with |R|=%d:'%r, euler(E0(range(r)),homE), 'expected',1-r*r)
# F_!(K) for a graph K: vertices P, edges (id,source,target). B_K = sum_p E_0(edges with target p);
# plus for each e: lower copy of B_e = D_0 + E_0({e}) and D_e
def FK(P,Ed):
    ob=[]
    for p in P: ob+=[('B',p,x) for x in E0([e for e,s,t in Ed if t==p])]
    src={e:s for e,s,t in Ed}; tgt={e:t for e,s,t in Ed}
    for e,s,t in Ed:
        ob+=[('L',e,0,('d',x)) for x in Dn]+[('L',e,1,x) for x in E0([e])]+[('D',e,x) for x in Dn]
    def pi(x): return x[1] if x[0]=='d' else ('y0' if x[0]=='w' else 'z')
    def hom(a,b):
        if a==b: return 1
        if a[0]=='B' and b[0]=='B': return homE(a[2],b[2]) if a[1]==b[1] else 0
        if a[0]=='L' and b[0]=='L': return homE(a[3],b[3]) if a[1:3]==b[1:3] else 0
        if a[0]=='D' and b[0]=='D': return homD(a[2],b[2]) if a[1]==b[1] else 0
        if a[0]=='L' and b[0]=='B':
            v=src[a[1]] if a[2]==0 else tgt[a[1]]
            return homE(a[3],b[2]) if b[1]==v else 0
        if a[0]=='L' and b[0]=='D': return homD(pi(a[3]),b[2]) if a[1]==b[1] else 0
        return 0
    return ob,hom
def path(n):  # Sd^n Delta^1: 2^n edges, odd vertices are targets
    m=2**n
    if n==0: return [0,1],[('e0',0,1)]
    P=list(range(m+1)); Ed=[]
    for k in range(m): Ed.append(('e%d'%k,k,k+1) if k%2==0 else ('e%d'%k,k+1,k))
    return P,Ed
for n in range(0,4):
    ob,hom=FK(*path(n)); print('Sd^%d Delta^1: objects %d, chi F_!:'%(n,len(ob)),euler(ob,hom),'expected',1 if n==0 else 1-2**n)
# homology of E_0(R) mod 2 via chains; parallel composites agree except the two arrows s,t: w->y0
def chains(ob,N):
    # arrows as (a,b,k); composition: k matters only for w->y0
    ar=[(a,b,k) for a in ob for b in ob if a!=b for k in range(homE(a,b))]
    comp=lambda f,g:(f[0],g[1],0)   # g after f, never lands in w->y0 since y0 receives only from w
    ch=[[(o,) for o in ob],[(f,) for f in ar]]
    for n in range(2,N+2): ch.append([c+(f,) for c in ch[-1] for f in ar if c[-1][1]==f[0]])
    ranks=[0]
    for n in range(1,N+2):
        idx={c:i for i,c in enumerate(ch[n-1])}; rows=[]
        for c in ch[n]:
            fs=[(c[0][1],),(c[0][0],)] if n==1 else [c[1:]]+[c[:i]+(comp(c[i],c[i+1]),)+c[i+2:] for i in range(n-1)]+[c[:-1]]
            v=0
            for f in fs: v^=1<<idx[f]
            rows.append(v)
        piv={}; r=0
        for v in rows:
            while v:
                h=v.bit_length()-1
                if h in piv: v^=piv[h]
                else: piv[h]=v; r+=1; break
        ranks.append(r)
    return [len(ch[n])-ranks[n]-ranks[n+1] for n in range(N+1)]
for r in (1,2): print('Betti mod 2 of E_0, |R|=%d:'%r, chains(E0(range(r)),4))
