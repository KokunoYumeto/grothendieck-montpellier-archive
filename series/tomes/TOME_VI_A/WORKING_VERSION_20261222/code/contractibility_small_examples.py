# Small finite computations for the chapter on contractibility.
import itertools
from fractions import Fraction
# (1) L -> Delta[1] in simplicial sets: vertices of L: empty, full; edges with ends
edges={'0':('F','E'),'1':('E','F'),'bd':('F','F'),'full':('F','F'),'empty':('E','E')}
sol=[f for f in itertools.product((0,1),repeat=2) if all(dict(zip('EF',f))[a]<=dict(zip('EF',f))[b] for a,b in edges.values())]
print('maps L->Delta[1] on vertices (E,F):',sol)
# (2) nerves of finite categories: homology by normalized chains over Q
def rank(M):
    M=[r[:] for r in M]; r=0; 
    if not M: return 0
    for c in range(len(M[0])):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; q=M[r][c]; M[r]=[x/q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    return r
def betti(ob,ar,comp,N):  # ar: name->(src,tgt) non-identities; comp[(g,f)] = g after f
    ch=[[(o,) for o in ob],[(a,) for a in ar]]
    for n in range(2,N+2): ch.append([c+(a,) for c in ch[-1] for a in ar if ar[c[-1]][1]==ar[a][0]])
    d=[]
    for n in range(1,N+2):
        idx={c:i for i,c in enumerate(ch[n-1])}; M=[]
        for c in ch[n]:
            row=[Fraction(0)]*len(ch[n-1])
            if n==1: row[idx[(ar[c[0]][1],)]]+=1; row[idx[(ar[c[0]][0],)]]-=1
            else:
                fs=[c[1:]]+[c[:i]+(comp[(c[i+1],c[i])],)+c[i+2:] for i in range(n-1)]+[c[:-1]]
                for i,f in enumerate(fs):
                    if None in f: continue
                    row[idx[f]]+=(-1)**i
            M.append(row)
        d.append(rank(M) if M and ch[n-1] else 0)
    return [len(ch[n])-(d[n-1] if n else 0)-d[n] for n in range(N+1)]
class Comp(dict):
    def __missing__(s,k): raise KeyError(k)
# Z: w =(s,t)=> y0 -> y1,y2 ; arrows w->y1, w->y2 unique
ob=['w','y0','y1','y2']; ar={'s':('w','y0'),'t':('w','y0'),'p':('y0','y1'),'q':('y0','y2'),'w1':('w','y1'),'w2':('w','y2')}
comp={('p','s'):'w1',('p','t'):'w1',('q','s'):'w2',('q','t'):'w2'}
print('Z:',betti(ob,ar,comp,3))
def add_terminal(ob,ar,comp,t):
    ob2=ob+[t]; ar2=dict(ar); c2=dict(comp)
    for o in ob: ar2[o+'>'+t]=(o,t)
    for a,(x,y) in ar.items(): c2[(y+'>'+t,a)]=x+'>'+t
    return ob2,ar2,c2
o1,a1,c1=add_terminal(ob,ar,comp,'v'); print('Z with one final object:',betti(o1,a1,c1,3))
o2,a2,c2=add_terminal(ob,ar,comp,'v')
for o in ob: a2[o+'>u']=(o,'u')
for a,(x,y) in ar.items(): c2[(y+'>u',a)]=x+'>u'
print('amalgamated sum (Z with two final objects), S^3 expected:',betti(o2+['u'],a2,c2,3))
# (3) reflexive graphs: Delta_{<=1}/([1]x[1]) ~ graph with 4 vertices, 5 nondegenerate edges
print('chi of [1]x[1] in reflexive graphs:',4-5)
# (4) injective words on n letters: reduced Euler characteristic vs derangements
from math import factorial,comb
for n in range(1,7):
    f=[comb(n,k)*factorial(k) for k in range(0,n+1)]
    D=sum((-1)**k*factorial(n)//factorial(k) for k in range(n+1))
    print(n,sum((-1)**(k-1)*f[k] for k in range(n+1))*(-1)**(n-1),D)
