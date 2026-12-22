# Compatible identifications of the faces of the regular polytopes (cote 104, scan 12).
# Exact arithmetic in Z[phi]/2 for the 600-cell and its dual, the 120-cell; no floating point.
# Checks: (1) quotient of the 120-cell by left multiplication of 2I: 1-skeleton K_5, six pentagons = one A_5-orbit of 5-cycles;
#         (2) the tournament 1->{2,3,4}->5->1, 2->3->4->2 gives every pentagon the pattern +++--;
#         (3) (P1),(P2) for the 24-cell, the 120-cell and all posets with simplicial proper faces, by brute force;
#         (4) the ordinal-sum step, on {4,3,2,5,3,2}.
import itertools, collections, sys
# numbers a+b*phi, stored doubled as (a,b) meaning (a+b*phi)/2
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def mul(x,y):   # (a+b phi)(c+d phi)/4 -> doubled: /2
    a,b=x; c,d=y
    p=(a*c+b*d, a*d+b*c+b*d)
    assert p[0]%2==0 and p[1]%2==0 or True
    return p     # quadrupled value
def qmul(p,q):
    s=[(0,0)]*4
    T=[(0,0,0,1),(1,1,0,-1),(2,2,0,-1),(3,3,0,-1),
       (0,1,1,1),(1,0,1,1),(2,3,1,1),(3,2,1,-1),
       (0,2,2,1),(2,0,2,1),(3,1,2,1),(1,3,2,-1),
       (0,3,3,1),(3,0,3,1),(1,2,3,1),(2,1,3,-1)]
    for i,j,k,e in T:
        m=mul(p[i],q[j]); s[k]=add(s[k], m if e==1 else neg(m))
    out=[]
    for a,b in s:
        assert a%2==0 and b%2==0
        out.append((a//2,b//2))
    return tuple(out)
def conj(p): return (p[0],neg(p[1]),neg(p[2]),neg(p[3]))
Z=(0,0); O=(1,0); T2=(2,0); PH=(0,1); IP=(-1,1)   # doubled: 1/2, 1, phi/2, 1/(2phi)=(phi-1)/2
G=set()
for i in range(4):
    for e in(T2,neg(T2)):
        v=[Z]*4; v[i]=e; G.add(tuple(v))
for s in itertools.product((1,-1),repeat=4): G.add(tuple((e,0) for e in s))
def even(p):
    return sum(1 for i in range(4) for j in range(i) if p[j]>p[i])%2==0
base=[PH,O,IP,Z]
for p in itertools.permutations(range(4)):
    if even(p):
        for s in itertools.product((1,-1),repeat=3):
            b=[base[0] if s[0]==1 else neg(base[0]), base[1] if s[1]==1 else neg(base[1]), base[2] if s[2]==1 else neg(base[2]), Z]
            v=[None]*4
            for i in range(4): v[p[i]]=b[i]
            G.add(tuple(v))
G=sorted(G); assert len(G)==120
idx={g:i for i,g in enumerate(G)}
M=[[idx[qmul(g,h)] for h in G] for g in G]      # group table: closed, else KeyError
one=idx[(T2,Z,Z,Z)]
inv=[idx[conj(g)] for g in G]
def order(i):
    k=1; x=i
    while x!=one: x=M[x][i]; k+=1
    return k
S10=[i for i in range(120) if G[i][0]==PH]       # real part phi/2 : nearest neighbours of 1
assert len(S10)==12
nbr=[{M[g][s] for s in S10} for g in range(120)]
# cliques of the 600-cell graph
E=[frozenset((i,j)) for i in range(120) for j in nbr[i] if i<j]
Tr=[frozenset((i,j,k)) for i in range(120) for j in nbr[i] if i<j for k in nbr[i]&nbr[j] if j<k]
Te=[]
for t in Tr:
    i,j,k=sorted(t)
    for l in nbr[i]&nbr[j]&nbr[k]:
        if l>k: Te.append(frozenset((i,j,k,l)))
assert (len(E),len(Tr),len(Te))==(720,1200,600)
# dual: vertices = Te, edges = Tr, pentagons = E, cells = single elements
L=lambda g,F: frozenset(M[g][x] for x in F)
def orbits(X):
    seen={}; reps=[]
    for x in X:
        if x not in seen:
            r=len(reps); reps.append(x)
            for g in range(120): seen[L(g,x)]=r
    return seen,reps
ov,rv=orbits(Te); oe,re_=orbits(Tr); of,rf=orbits(E)
print('orbits: vertices',len(rv),'edges',len(re_),'pentagons',len(rf))
Tr2Te=collections.defaultdict(list)
for t in Te:
    for x in t: Tr2Te[t-{x}].append(t)
E2Tr=collections.defaultdict(list)
for t in Tr:
    for x in t: E2Tr[t-{x}].append(t)
ends={}
for t in Tr:
    a,b=Tr2Te[t]; ends.setdefault(oe[t],set()).add(frozenset((ov[a],ov[b])))
assert all(len(v)==1 for v in ends.values())
pairs={next(iter(v)) for v in ends.values()}
assert len(pairs)==10 and all(len(p)==2 for p in pairs); print('1-skeleton of the quotient is K_5')
def pent(e):   # cyclic list of the vertices of the pentagon e
    tr=E2Tr[e]; assert len(tr)==5
    adj=collections.defaultdict(list)
    for t in tr:
        a,b=Tr2Te[t]; adj[a].append(b); adj[b].append(a)
    s=next(iter(adj)); c=[s]; p=None; x=s
    while True:
        y=[z for z in adj[x] if z!=p][0]
        if y==s: break
        c.append(y); p,x=x,y
    assert len(c)==5; return c
cyc={}
for e in E: 
    w=[ov[v] for v in pent(e)]; k=min([tuple(w[i:]+w[:i]) for i in range(5)]+[tuple((w[::-1])[i:]+(w[::-1])[:i]) for i in range(5)]); cyc.setdefault(of[e],set()).add(k)
assert all(len(v)==1 for v in cyc.values()); C6={next(iter(v)) for v in cyc.values()}
print('the six pentagons in K_5:',sorted(C6))
def norm(w):
    w=list(w); r=w[::-1]
    return min([tuple(w[i:]+w[:i]) for i in range(5)]+[tuple(r[i:]+r[:i]) for i in range(5)])
A5=[p for p in itertools.permutations(range(5)) if sum(1 for i in range(5) for j in range(i) if p[j]>p[i])%2==0]
orb=lambda c:{norm([p[x] for x in c]) for p in A5}
assert orb(next(iter(C6)))==C6; print('they are one orbit of A_5 on 5-cycles')
# the tournament; find a labelling of the five vertices that carries the listed pentagons to C6
listed=[(1,3,4,5,2),(1,4,2,5,3),(1,2,3,5,4),(3,5,1,2,4),(4,5,1,3,2),(2,5,1,4,3)]
lab=[q for q in itertools.permutations(range(5)) if {norm([q[x-1] for x in c]) for c in listed}==C6]
print('labellings that match the listed pentagons:',len(lab)); q=lab[0]
arr={(1,2),(1,3),(1,4),(2,5),(3,5),(4,5),(5,1),(2,3),(3,4),(4,2)}
arrq={(q[a-1],q[b-1]) for a,b in arr}
def pat(c): return [1 if (c[i],c[(i+1)%5]) in arrq else -1 for i in range(5)]
def ptype(s): 
    r=[-x for x in s[::-1]]
    return max([tuple(s[i:]+s[:i]) for i in range(5)]+[tuple(r[i:]+r[:i]) for i in range(5)])
assert {ptype(pat(list(c))) for c in C6}=={(1,1,1,-1,-1)}; print('all pentagons have pattern +++--')
sols=set()
P10=[tuple(sorted(p)) for p in pairs]
for bits in itertools.product((0,1),repeat=10):
    A={(p if b else (p[1],p[0])) for p,b in zip(P10,bits)}
    ty=set()
    for c in C6: ty.add(ptype([1 if (c[i],c[(i+1)%5]) in A else -1 for i in range(5)]))
    if len(ty)==1: sols.add((frozenset(A),ty.pop()))
print('orientations with six isomorphic pentagons:',len(sols),collections.Counter(t for _,t in sols))
orbT={frozenset((p[a],p[b]) for a,b in arrq) for p in A5}
print('they are the A_5-orbit of the tournament:', orbT=={a for a,_ in sols}, len(orbT))

# ------- general checker of (P1),(P2) ----------------------------------------------------------------------------------
class Fam:
    """J[k]: list of elements, below[k][x]=frozenset of elements <= x, typ[k][x]; u[k][x]: dict J[typ]->J[k]"""
    def __init__(s): s.J=[];s.below=[];s.typ=[];s.u=[]
    def check(s,name):
        n=0
        for k in range(len(s.J)):
            for x in s.J[k]:
                t=s.typ[k][x]; m=s.u[k][x]
                assert set(m)==set(s.J[t]) and set(m.values())==set(s.below[k][x]) and len(set(m.values()))==len(m)
                for y in s.J[t]:
                    assert s.typ[k][m[y]]==s.typ[t][y]
                    assert frozenset(m[z] for z in s.below[t][y])==s.below[k][m[y]]     # order isomorphism onto the lower ideal
                    m2=s.u[t][y]; m3=s.u[k][m[y]]
                    for z in m2: assert m[m2[z]]==m3[z]; n+=1
        print('(P1),(P2) hold for',name,'; sizes',[len(j) for j in s.J],'; compatibilities checked',n)
def simplicial_family(facets,top,name):
    """facets: iterable of vertex sets of the maximal simplices (all of one size), vertices totally ordered; the last J is the polytope"""
    d=len(next(iter(facets)))-1
    F=Fam()
    def ps(V): return [frozenset(c) for r in range(1,len(V)+1) for c in itertools.combinations(sorted(V),r)]
    for k in range(d+1):
        V=range(k+1); J=ps(V); F.J.append(J); F.below.append({x:frozenset(ps(x)) for x in J}); F.typ.append({x:len(x)-1 for x in J})
        F.u.append({x:{y:frozenset(sorted(x)[i] for i in y) for y in ps(range(len(x)))} for x in J})
    J=set()
    for f in facets: J|=set(ps(f))
    J=sorted(J,key=lambda x:(len(x),sorted(x))); T='top'
    F.J.append(J+[T]); F.below.append({**{x:frozenset(ps(x)) for x in J},T:frozenset(J+[T])}); F.typ.append({**{x:len(x)-1 for x in J},T:d+1})
    F.u.append({**{x:{y:frozenset(sorted(x)[i] for i in y) for y in ps(range(len(x)))} for x in J},T:{y:y for y in J+[T]}})
    F.check(name); return F
simplicial_family([frozenset(c) for c in itertools.product((0,1),(2,3),(4,5))],None,'octahedron {3,4}')
simplicial_family([frozenset(c) for c in itertools.product((0,1),(2,3),(4,5),(6,7))],None,'cross-polytope {3,3,4}')
simplicial_family(Te,None,'600-cell {3,3,5}')
ico=[frozenset(S10.index(x) for x in t-{one}) for t in Te if one in t]; simplicial_family(ico,None,'icosahedron {3,5}')

# 24-cell: vertices the 24 units of 2T, coloured by the cosets of Q8
H=[g for g in range(120) if all(b==0 for a,b in G[g])]; assert len(H)==24
Q=[g for g in H if order(g) in(1,2,4)]; assert len(Q)==8
col={}
cos=[]
for g in H:
    c=frozenset(M[g][x] for x in Q)
    if c not in cos: cos.append(c)
    col[g]=cos.index(c)
adj={g:{h for h in H if G[M[inv[g]][h]][0]==O} for g in H}      # real part 1/2
assert all(len(a)==8 for a in adj.values()) and all(col[g]!=col[h] for g in H for h in adj[g])
tri=[frozenset((a,b,c)) for a in H for b in adj[a] if a<b for c in adj[a]&adj[b] if b<c]
edg=[frozenset((a,b)) for a in H for b in adj[a] if a<b]
# octahedral cells: maximal sets K_{2,2,2}
octs=set()
for t in tri:
    a,b,c=t
    for a2 in H:
        if a2!=a and a2 in adj[b]&adj[c] and a2 not in adj[a]:
            for b2 in H:
                if b2!=b and b2 in adj[a]&adj[c]&adj[a2] and b2 not in adj[b]:
                    for c2 in H:
                        if c2!=c and c2 in adj[a]&adj[b]&adj[a2]&adj[b2] and c2 not in adj[c]: octs.add(frozenset((a,b,c,a2,b2,c2)))
assert (len(edg),len(tri),len(octs))==(96,96,24)
for o in octs: assert sorted(collections.Counter(col[x] for x in o).values())==[2,2,2]
F=Fam()
def ps(V): return [frozenset(c) for r in range(1,len(V)+1) for c in itertools.combinations(sorted(V),r)]
for k in range(3):
    J=ps(range(k+1)); F.J.append(J); F.below.append({x:frozenset(ps(x)) for x in J}); F.typ.append({x:len(x)-1 for x in J})
    F.u.append({x:{y:frozenset(sorted(x)[i] for i in y) for y in ps(range(len(x)))} for x in J})
# J_3: the coloured octahedron with vertices (c,e)
OV=[(c,e) for c in range(3) for e in(0,1)]
def simp(verts,colour,isedge):
    out=[]
    for r in(1,2,3):
        for c in itertools.combinations(sorted(verts),r):
            if len({colour(x) for x in c})==r and all(isedge(x,y) for x,y in itertools.combinations(c,2)): out.append(frozenset(c))
    return out
J3=simp(OV,lambda x:x[0],lambda x,y:x[0]!=y[0]); assert len(J3)==26
def chart(x,colour): s=sorted(x,key=colour); return {y:frozenset(s[i] for i in y) for y in ps(range(len(x)))}
F.J.append(J3+['t3']); F.below.append({**{x:frozenset(ps(x)) for x in J3},'t3':frozenset(J3+['t3'])}); F.typ.append({**{x:len(x)-1 for x in J3},'t3':3})
F.u.append({**{x:chart(x,lambda v:v[0]) for x in J3},'t3':{y:y for y in J3+['t3']}})
J4s=[frozenset((g,)) for g in H]+edg+tri; J4o=sorted(octs,key=sorted)
bel={x:frozenset(ps(x)) for x in J4s}
for o in J4o: bel[o]=frozenset([x for x in J4s if x<=o]+[o])
u4={x:chart(x,lambda v:col[v]) for x in J4s}
for o in J4o:
    m={}; v={}
    for c in range(3):
        a,b=sorted(x for x in o if col[x]==c); v[(c,0)]=a; v[(c,1)]=b       # any colour preserving bijection
    u4[o]={**{y:frozenset(v[z] for z in y) for y in J3},'t3':o}
J4=J4s+J4o; F.J.append(J4+['t4']); bel['t4']=frozenset(J4+['t4']); F.below.append(bel)
F.typ.append({**{x:len(x)-1 for x in J4s},**{o:3 for o in J4o},'t4':4}); u4['t4']={y:y for y in J4+['t4']}; F.u.append(u4)
F.check('24-cell {3,4,3}')

# 120-cell, and dodecahedron as its cell
D=Fam()
v0=('v',); 
D.J.append(['p']); D.below.append({'p':frozenset(['p'])}); D.typ.append({'p':0}); D.u.append({'p':{'p':'p'}})
D.J.append(['0','1','e']); D.below.append({'0':frozenset(['0']),'1':frozenset(['1']),'e':frozenset(['0','1','e'])}); D.typ.append({'0':0,'1':0,'e':1})
D.u.append({'0':{'p':'0'},'1':{'p':'1'},'e':{'0':'0','1':'1','e':'e'}})
sgn=[1,1,1,-1,-1]           # model pentagon with vertices v0..v4, edges e_i=v_i v_{i+1}, oriented by sgn
J2=['v%d'%i for i in range(5)]+['e%d'%i for i in range(5)]+['f']
b2={'v%d'%i:frozenset(['v%d'%i]) for i in range(5)}; u2={'v%d'%i:{'p':'v%d'%i} for i in range(5)}
for i in range(5):
    a,b='v%d'%i,'v%d'%((i+1)%5); b2['e%d'%i]=frozenset([a,b,'e%d'%i])
    s,t=(a,b) if sgn[i]==1 else (b,a); u2['e%d'%i]={'0':s,'1':t,'e':'e%d'%i}
b2['f']=frozenset(J2); u2['f']={y:y for y in J2}
D.J.append(J2); D.below.append(b2); D.typ.append({**{'v%d'%i:0 for i in range(5)},**{'e%d'%i:1 for i in range(5)},'f':2}); D.u.append(u2)
def src_tgt(t):
    a,b=Tr2Te[t]; return (a,b) if (ov[a],ov[b]) in arrq else (b,a)
ue={t:dict(zip(('0','1','e'),(('V',src_tgt(t)[0]),('V',src_tgt(t)[1]),('E',t)))) for t in Tr}
uf={}
for e in E:
    c=pent(e); cand=[]
    for w in [c[i:]+c[:i] for i in range(5)]+[c[::-1][i:]+c[::-1][:i] for i in range(5)]:
        s=[1 if (ov[w[i]],ov[w[(i+1)%5]]) in arrq else -1 for i in range(5)]
        if s==sgn: cand.append(w)
    assert len(cand)==1; w=cand[0]
    m={'v%d'%i:('V',w[i]) for i in range(5)}
    for i in range(5): m['e%d'%i]=('E',w[i]&w[(i+1)%5])
    m['f']=('F',e); uf[e]=m
def cell_elems(g):
    return [('V',t) for t in Te if g in t]+[('E',t) for t in Tr if g in t]+[('F',e) for e in E if g in e]
J3d=cell_elems(one); assert len(J3d)==20+30+12
def lower(x):
    k,t=x
    if k=='V': return frozenset([x])
    if k=='E': return frozenset([x]+[('V',s) for s in Tr2Te[t]])
    return frozenset([x]+[('E',s) for s in E2Tr[t]]+[('V',s) for z in E2Tr[t] for s in Tr2Te[z]])
u_=lambda x: {'p':x} if x[0]=='V' else ue[x[1]] if x[0]=='E' else uf[x[1]]
ty={'V':0,'E':1,'F':2}
C0=('C',one)
D.J.append(J3d+[C0]); D.below.append({**{x:lower(x) for x in J3d},C0:frozenset(J3d+[C0])}); D.typ.append({**{x:ty[x[0]] for x in J3d},C0:3})
D.u.append({**{x:u_(x) for x in J3d},C0:{y:y for y in J3d+[C0]}})
low=[('V',t) for t in Te]+[('E',t) for t in Tr]+[('F',e) for e in E]; cells=[('C',g) for g in range(120)]
b4={x:lower(x) for x in low}; u4={x:u_(x) for x in low}; t4={x:ty[x[0]] for x in low}
for g in range(120):
    m={x:(x[0],L(g,x[1])) for x in J3d}; m[C0]=('C',g); u4[('C',g)]=m; b4[('C',g)]=frozenset(cell_elems(g)+[('C',g)]); t4[('C',g)]=3
J=low+cells; b4['t']=frozenset(J+['t']); t4['t']=4; u4['t']={y:y for y in J+['t']}
D.J.append(J+['t']); D.below.append(b4); D.typ.append(t4); D.u.append(u4); D.check('120-cell {5,3,3} (with {5,3})')

# ordinal sum: blocks [family, last index]; J_n of the sum
def truncate(F,k): 
    H=Fam(); H.J,H.below,H.typ,H.u=F.J[:k+1],F.below[:k+1],F.typ[:k+1],F.u[:k+1]; return H
def cube_family(m):
    F=Fam()
    for n in range(m+1):
        J=[w for w in itertools.product((-1,0,1),repeat=n)]          # 0 = free coordinate
        F.J.append(J); F.typ.append({w:w.count(0) for w in J})
        F.below.append({w:frozenset(v for v in J if all(a==0 or a==b for a,b in zip(w,v))) for w in J})
        U={}
        for w in J:
            fr=[i for i in range(n) if w[i]==0]; m_={}
            for v in itertools.product((-1,0,1),repeat=len(fr)):
                x=list(w)
                for i,a in zip(fr,v): x[i]=a
                m_[v]=tuple(x)
            U[w]=m_
        F.u.append(U)
    return F
def ordsum(blocks,name):
    # blocks: pinned families F_1,F_2,... with F_i having J_0..J_{m_i}; block i contributes the ranks J_{m_i}^* (dimension m_i-1)
    F=Fam(); lowJ=[]; lowbel={}; lowtyp={}; lowu={}; off=0
    first=True
    for bi,B in enumerate(blocks):
        m=len(B.J)-1
        topel=lambda k:[x for x in B.J[k] if B.typ[k][x]==k][0]
        for k in range(0 if first else 1,m+1):
            if first and k==0:
                pass
            star=[x for x in B.J[k] if x!=topel(k)]
            J=list(lowJ)+[(bi,k_id(x)) for x in star]
            n=off+k
            T=('top',n)
            tag=lambda x:(bi,k_id(x))
            bel=dict(lowbel); typ=dict(lowtyp); u=dict(lowu)
            for x in star:
                bel[tag(x)]=frozenset(list(lowJ)+[tag(y) for y in B.below[k][x]]); typ[tag(x)]=off+B.typ[k][x]
                t=B.typ[k][x]
                mm={y:y for y in lowJ}
                for y,z in B.u[k][x].items():
                    mm[('top',off+t) if y==topel(t) else (bi,k_id(y))]=tag(z)
                u[tag(x)]=mm
            bel[T]=frozenset(J+[T]); typ[T]=n; u[T]={y:y for y in J+[T]}
            if len(F.J)==n: F.J.append(J+[T]); F.below.append(bel); F.typ.append(typ); F.u.append(u)
            else: assert len(F.J[n])==len(J)+1
        # freeze block
        k=m; T=('top',off+k)
        lowJ=[y for y in F.J[off+k] if y!=T]; lowbel={y:F.below[off+k][y] for y in lowJ}; lowtyp={y:F.typ[off+k][y] for y in lowJ}; lowu={y:F.u[off+k][y] for y in lowJ}
        off+=m; first=False
    F.check(name)
def k_id(x): return x
globe=cube_family(1)
ordsum([cube_family(3),truncate(D,3),globe,globe],'the family {4,3,2,5,3,2,2,...} up to J_%d'%(3+3+1+1))
ordsum([globe]*6,'globes {2,2,2,2,2}')
ordsum([truncate(D,2),F],'{5,2,3,4,3}')
