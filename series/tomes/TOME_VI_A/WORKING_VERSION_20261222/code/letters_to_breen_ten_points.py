# Part (a) of the proposition on hypercoverings and steps has no converse: U = the join of two circles, a space with ten points.
# Y = 4-point circle; points p_ij (3 of them) with smallest neighbourhood Y u {p_ij}; points p_i with V_i = Y u {p_i, p_ij, p_ik}.
# (1) H^q(U, F_2) by the order complex: expected 1,0,0,1. (2) The finest hypercovering of type 1 is the Cech nerve of V_1,V_2,V_3,
# because every V_i and V_i n V_j is the smallest neighbourhood of a point; H^3 of its cochains (constant sheaf): expected 0.
# (3) The finest hypercovering of type 2 refines V_1 n V_2 n V_3 = Y by its two smallest-neighbourhood opens: H^3 expected 1.
import itertools
Y=['a','b','c','d']                                   # a,b open points; c,d with neighbourhoods {a,b,c}, {a,b,d}
nb={'a':{'a'},'b':{'b'},'c':{'a','b','c'},'d':{'a','b','d'}}
for i,j in ((1,2),(1,3),(2,3)): nb['p%d%d'%(i,j)]=set(Y)|{'p%d%d'%(i,j)}
for i in (1,2,3): nb['p%d'%i]=set(Y)|{'p%d'%i}|{p for p in ('p12','p13','p23') if str(i) in p[1:]}
P=list(nb)
def rank(rows):
    piv={}; r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
le=lambda x,y: x in nb[y]
chains=[[ (p,) for p in P ]]
while chains[-1]: chains.append([c+(q,) for c in chains[-1] for q in P if q!=c[-1] and le(c[-1],q)])
chains.pop(); idx=[{c:i for i,c in enumerate(l)} for l in chains]
rk=[0]+[rank([sum(1<<idx[k-1][c[:i]+c[i+1:]] for i in range(k+1)) for c in chains[k]]) for k in range(1,len(chains))]+[0]
print('H^q(U,F_2):',[len(chains[k])-rk[k]-rk[k+1] for k in range(len(chains))],' points',len(P))
def comps(W):
    W=set(W); out=[]
    while W:
        s={W.pop()}; todo=list(s)
        while todo:
            x=todo.pop()
            for y in list(W):
                if le(x,y) or le(y,x): W.discard(y); s.add(y); todo.append(y)
        out.append(frozenset(s))
    return sorted(out,key=sorted)
def cover(W):                                          # the finest covering: maximal smallest neighbourhoods
    c=[frozenset(nb[p]) for p in W]; return sorted({x for x in c if not any(x<y for y in c)},key=sorted)
def simplices(r,m):
    out=[({},{})]
    for size in range(1,min(r,m)+2):
        for F in itertools.combinations(range(m+1),size):
            new=[]
            for lab,op in out:
                W=frozenset(P) if size==1 else frozenset.intersection(*[op[G] for G in itertools.combinations(F,size-1)])
                for i,o in enumerate(cover(W)): new.append(({**lab,F:i},{**op,F:o}))
            out=new
    return [(lab,frozenset.intersection(*op.values())) for lab,op in out]
def face(lab,i,m):
    new={j:a for a,j in enumerate([j for j in range(m+1) if j!=i])}
    return {tuple(new[j] for j in F):v for F,v in lab.items() if i not in F}
key=lambda l: tuple(sorted(l.items()))
def coh(r,q):
    S={m:simplices(r,m) for m in (q-1,q,q+1)}; ix={}; ops={}
    for m in S:
        ix[m]={}; ops[m]={}
        for l,W in S[m]:
            ops[m][key(l)]=comps(W)
            for c in ops[m][key(l)]: ix[m][(key(l),c)]=len(ix[m])
    rk={}
    for m in (q-1,q):
        rows=[]
        for l,W in S[m+1]:
            fs=[key(face(l,i,m+1)) for i in range(m+2)]
            for c in ops[m+1][key(l)]:
                v=0
                for k in fs: v^=1<<ix[m][(k,next(d for d in ops[m][k] if c<=d))]
                rows.append(v)
        rk[m]=rank(rows)
    return len(ix[q])-rk[q]-rk[q-1]
for r in (0,1,2): print('type',r,' H^3 =',coh(r,3))
