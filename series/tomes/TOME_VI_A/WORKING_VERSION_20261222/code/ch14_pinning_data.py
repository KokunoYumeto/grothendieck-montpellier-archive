# The data printed in the proof of the theorem on transitive pinnings (Chapter 14): the ten oriented edges and the six pentagons of the
# dodecahedral space, and the colouring of the 24-cell.
import itertools
E={'a':(1,2),'b':(1,3),'c':(1,4),'d':(3,5),'e':(5,1),'f':(2,5),'g':(4,5),'h':(2,3),'i':(3,4),'j':(4,2)}
P=["b i g f- a-","c j f d- b-","a h d g- c-","d e a j- i-","g e b h- j-","f e c i- h-"]
cnt={k:0 for k in E}; types=[]
for p in P:
    w=[(x[0],-1 if x.endswith('-') else 1) for x in p.split()]
    ends=[E[x] if s>0 else E[x][::-1] for x,s in w]
    assert all(ends[i][1]==ends[(i+1)%5][0] for i in range(5)),p
    for x,_ in w: cnt[x]+=1
    types.append(''.join('+' if s>0 else '-' for _,s in w))
def norm(t):
    r=[t[i:]+t[:i] for i in range(5)]; inv=t[::-1].translate(str.maketrans('+-','-+')); r+=[inv[i:]+inv[:i] for i in range(5)]; return min(r)
print('closed pentagons: ok; each edge',set(cnt.values()),'times; types',set(map(norm,types)))
print('stabiliser of the type in D5:',sum(1 for i in range(5) for r in (0,1) if (lambda t:(t[i:]+t[:i])==types[0])(types[0] if r==0 else types[0][::-1].translate(str.maketrans('+-','-+')))))
# spanning-tree presentation of pi_1: abelianisation must be trivial
from fractions import Fraction
tree=['a','b','c','e']; gens=[k for k in E if k not in tree]
M=[]
for p in P:
    row={g:0 for g in gens}
    for x in p.split():
        if x[0] in row: row[x[0]]+= -1 if x.endswith('-') else 1
    M.append([row[g] for g in gens])
def det(M):
    M=[[Fraction(x) for x in r] for r in M]; n=len(M); d=Fraction(1)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return 0
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    return d
print('determinant of the relation matrix (H_1 trivial iff +-1):',det(M))
# order of pi_1 by coset enumeration (Todd-Coxeter, trivial subgroup)
def todd(gens,rels,limit=2000):
    al=[g for g in gens]+[g.upper() for g in gens]; inv={**{g:g.upper() for g in gens},**{g.upper():g for g in gens}}
    T=[{}]; par=[0]
    def find(x):
        while par[x]!=x: x=par[x]
        return x
    queue=[]
    def merge(a,b):
        a,b=find(a),find(b)
        if a==b: return
        if a>b: a,b=b,a
        par[b]=a; queue.append((a,b))
        while queue:
            a,b=queue.pop(); a=find(a)
            for x,y in list(T[b].items()):
                y=find(y); T[y].pop(inv[x],None) if find(T[y].get(inv[x],y))==find(b) else None
                a2=find(a)
                if x in T[a2]:
                    u,v=find(T[a2][x]),y
                    if u!=v:
                        if u>v:u,v=v,u
                        par[v]=u; queue.append((u,v))
                else: T[a2][x]=y
                y=find(y)
                if inv[x] in T[y]:
                    u,v=find(T[y][inv[x]]),find(a2)
                    if u!=v:
                        if u>v:u,v=v,u
                        par[v]=u; queue.append((u,v))
                else: T[y][inv[x]]=find(a2)
            T[b]={}
    def scan(c,w,fill):
        f=find(c);i=0;n=len(w)
        while i<n and w[i] in T[f]: f=find(T[f][w[i]]); i+=1
        if i==n: merge(f,c); return
        b=find(c);j=n-1
        while j>=i and inv[w[j]] in T[b]: b=find(T[b][inv[w[j]]]); j-=1
        if j<i: merge(f,b); return
        if j==i: T[f][w[i]]=b; T[b][inv[w[i]]]=f; return
        if fill:
            while i<j:
                T.append({}); par.append(len(par)); k=len(par)-1; T[f][w[i]]=k; T[k][inv[w[i]]]=f; f=k; i+=1
            T[f][w[i]]=b; T[b][inv[w[i]]]=f
    c=0
    while c<len(T):
        if find(c)==c:
            for w in rels:
                if find(c)!=c: break
                scan(c,w,True)
            if find(c)==c:
                for g in al:
                    if g not in T[c]:
                        T.append({}); par.append(len(par)); k=len(par)-1; T[c][g]=k; T[k][inv[g]]=c
        c+=1
        if len(T)>200000: return None
    return sum(1 for x in range(len(T)) if find(x)==x)
rels=[''.join((x[0] if not x.endswith('-') else x[0].upper()) for x in p.split() if x[0] not in tree) for p in P]
print('relators:',rels,' order of pi_1:',todd(gens,rels))
# 24-cell
V=[]
for i in range(4):
    for s in (2,-2):
        v=[0]*4; v[i]=s; V.append((tuple(v),0))
for s in itertools.product((1,-1),repeat=4): V.append((s,1 if s.count(-1)%2==0 else 2))
dot=lambda u,v:sum(a*b for a,b in zip(u,v))
assert all(c!=d for (u,c) in V for (v,d) in V if dot(u,v)==2)      # inner product 1/2 = adjacent (norm 4 scaling)
cells=[]
for i,j in itertools.combinations(range(4),2):
    for s in itertools.product((1,-1),repeat=2):
        n=[0]*4;n[i],n[j]=s; m=max(dot(n,v) for v,_ in V); cells.append([(v,c) for v,c in V if dot(n,v)==m])
print('24-cell: cells',len(cells),'sizes',{len(c) for c in cells},'colour counts',{tuple(sorted([d for _,d in c].count(k) for k in range(3))) for c in cells},
      'same colour <=> opposite:',all((c==d)==(dot(u,v)==0) for C in cells for (u,c) in C for (v,d) in C if u!=v))
