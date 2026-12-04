"""Independent exact finite checks authored for this edition, 3 December 2026.

Run with Python 3; SymPy is used only for the optional A4 permutation order.
These are reproducible computations, not formal proofs of the infinite claims.
"""
from itertools import permutations, product, combinations
from collections import deque, Counter
import json

OUT = {}

def check_nets():
    n=8
    original=[[((x//2 ^ y//2)*2 + ((x%2)^(y%2)^int(x//2==1 and y//2==1)))
               for y in range(n)] for x in range(n)]
    triples=[(x,y,original[x][y]) for x in range(n) for y in range(n)]
    count=0; witnesses=[]
    for perm in permutations(range(3)):
        t=[[None]*n for _ in range(n)]
        for xyz in triples:
            a,b,c=(xyz[i] for i in perm);t[a][b]=c
        ld=[[t[a].index(c) for c in range(n)] for a in range(n)]
        rd=[[next(a for a in range(n) if t[a][b]==c) for b in range(n)] for c in range(n)]
        for a,b in product(range(n),repeat=2):
            e=t[a][b]
            T=[ld[rd[t[a][x]][b]][e] for x in range(n)]
            assert all(T[T[x]]==x for x in range(n))
            c=[[t[rd[x][b]][ld[a][y]] for y in range(n)] for x in range(n)]
            assert all(c[e][x]==x==c[x][e] for x in range(n))
            assert all(c[x].index(e)==next(y for y in range(n) if c[y][x]==e) for x in range(n))
            failures=[(x,y) for x,y in product(range(n),repeat=2) if c[c[x][x]][y]!=c[x][c[x][y]]]
            assert failures
            witnesses.append((perm,a,b,failures[0]))
            count+=1
    OUT['net']={'parastrophes':6,'principal_isotopes_checked':count,'closure':True,'coincident_inverses':True,'left_alternative_isotopes':0,'explicit_original_failure':[original[original[2][2]][4],original[2][original[2][4]]],'first_failure':witnesses[0]}

def bform(x,y):
    return ((x&1)*((y>>1)&1)+((x>>1)&1)*(y&1))%2

def check_lifts():
    lin=[(0,)+p for p in permutations((1,2,3))]
    count=0; tables=set()
    for aa,bb,d in product(lin,lin,range(4)):
        bi=[bb.index(k) for k in range(4)]
        q=lambda x: int(x!=0) if d==0 else int(x==d)
        eps=-1 if d==0 else 1
        A=[[(-1)**bform(aa[i],j) for j in range(4)] for i in range(4)]
        B=[[(-1)**(q(j)+bform(bb[j],k)) for k in range(4)] for j in range(4)]
        C=[[-eps*(-1)**q(aa[i]^bi[k]) for i in range(4)] for k in range(4)]
        for M,N,P in ((A,B,C),(B,C,A),(C,A,B)):
            assert all(sum(M[i][j]*N[j][k] for j in range(4))==-2*P[k][i] for i,k in product(range(4),repeat=2))
        table=[]
        for i,j in product(range(4),repeat=2):
            kk=[k for k in range(4) if A[i][j]*B[j][k]*C[k][i]==1]
            assert kk==[bb[aa[i]^j^d]]
            table.extend(kk)
        tables.add(tuple(table));count+=1
    assert len(tables)==144
    OUT['lifts']={'parameter_systems':count,'distinct_labelled_tables':len(tables),'all_three_integral_matrix_equations':True}

def check_e6():
    dot=lambda v,w:v[0]*w[0]-sum(v[i]*w[i] for i in range(1,7))
    e=[tuple(int(i==j) for i in range(7)) for j in range(7)]
    lines=e[1:]+[tuple(e[0][k]-e[i][k]-e[j][k] for k in range(7)) for i,j in combinations(range(1,7),2)]+[tuple(2*e[0][k]-sum(e[j][k] for j in range(1,7) if j!=i) for k in range(7)) for i in range(1,7)]
    K=(-3,1,1,1,1,1,1)
    assert len(set(lines))==27 and all(dot(v,v)==-1 and dot(v,K)==-1 for v in lines)
    adj=[{j for j in range(27) if i!=j and dot(lines[i],lines[j])==1} for i in range(27)]
    assert all(len(a)==10 for a in adj)
    triangles=[(i,j,k) for i,j,k in combinations(range(27),3) if j in adj[i] and k in adj[i]&adj[j]]
    edges=[(i,j) for i,j in combinations(range(27),2) if j in adj[i]]
    assert len(triangles)==45 and len(edges)==135
    assert all(sum(i in t and j in t for t in triangles)==1 for i,j in edges)
    assert all(sum(j in adj[i] for j in t)==1 for t in triangles for i in range(27) if i not in t)
    roots=set()
    for i,j in permutations(range(1,7),2): roots.add(tuple(e[i][k]-e[j][k] for k in range(7)))
    for ijk in combinations(range(1,7),3):
        a=tuple(e[0][k]-sum(e[j][k] for j in ijk) for k in range(7));roots.add(a);roots.add(tuple(-x for x in a))
    a=(2,-1,-1,-1,-1,-1,-1);roots.add(a);roots.add(tuple(-x for x in a))
    assert len(roots)==72 and all(dot(a,a)==-2 and dot(a,K)==0 for a in roots)
    assert all(tuple(v[k]+dot(v,a)*a[k] for k in range(7)) in lines for a in roots for v in lines)
    OUT['e6']={'line_classes':27,'degree':10,'edges':135,'tritangent_triangles':45,'roots':72,'all_root_reflections_preserve_lines':True,'GQ_axioms':True}

def check_triangulations(m):
    canon=lambda a,b:min((a%12,b%12),((-a)%12,(-b)%12))
    import math
    P=sorted({canon(a,b) for a,b in product(range(12),repeat=2) if math.gcd(math.gcd(a,b),12)==1})
    S=[(u,v,a,b) for u,v in product(range(m),repeat=2) for a,b in P]
    idx={v:i for i,v in enumerate(S)}
    def point(u,v,a,b):return idx[(u%m,v%m,*canon(a,b))]
    x=[point(1-u,-v,-b,a) for u,v,a,b in S]
    r=[point(v,v-u,a+b,b) for u,v,a,b in S]
    lam=[point(u,v,5*a,5*b) for u,v,a,b in S]
    f=[point(u-v,-v,5*a,b) for u,v,a,b in S]
    theta=[point(u-v,-v,a,-b) for u,v,a,b in S]
    s=point(0,0,1,0)
    first=tuple(sorted((s,x[s]))); edges={first}; todo=deque([first])
    while todo:
        a,b=todo.popleft()
        for g in (x,r):
            z=tuple(sorted((g[a],g[b])))
            if z not in edges: edges.add(z);todo.append(z)
    adj=[set() for _ in S]
    for a,b in edges:adj[a].add(b);adj[b].add(a)
    assert len(S)==48*m*m and len(edges)==288*m*m
    assert all(len(a)==12 for a in adj)
    faces={(a,b,c) for a,b in edges for c in adj[a]&adj[b] if b<c}
    assert len(faces)==192*m*m
    for p in range(len(S)):
        na=adj[p];assert all(len(adj[a]&na)==2 for a in na)
        seen={next(iter(na))};todo=deque(seen)
        while todo:
            for a in adj[todo.popleft()]&na:
                if a not in seen:seen.add(a);todo.append(a)
        assert seen==na
    e1={tuple(sorted((a,lam[b]))) for u,v in edges for a,b in ((u,v),(v,u))}
    assert len(e1)==len(edges) and not(edges&e1)
    assert e1=={tuple(sorted((f[a],f[b]))) for a,b in edges}
    assert all(f[f[a]]==a and f[x[f[a]]]==lam[x[a]] for a in range(len(S)))
    assert all(f[r[f[a]]]==r[r[r[r[r[a]]]]] for a in range(len(S)))
    assert {tuple(sorted((theta[a],theta[b]))) for a,b in edges}==edges
    seen={s};todo=deque([s]);dist={s:0}
    while todo:
        a=todo.popleft()
        for b in adj[a]:
            if b not in seen:seen.add(b);todo.append(b);dist[b]=dist[a]+1
    assert len(seen)==len(S) and dist[lam[s]]==3
    OUT[f'tri_m{m}']={'vertices':len(S),'edges':len(edges),'faces':len(faces),'genus':24*m*m+1,'links_all_C12':True,'edge_disjoint':True,'f_interchanges_graphs':True,'lambda_displacement':3,'group_order_not_computed':True}

def check_H():
    # Five row bitmasks, encoded as a 25-bit integer.
    I=sum(1<<(5*i+i) for i in range(5))
    coords=[(0,1),(2,3),(0,2),(0,3),(0,4),(1,3),(1,4),(2,4)]
    def make(bits):
        a,b,c,d,e,f,g,h=bits
        entries=[(0,1,a),(1,2,a),(2,3,b),(3,4,b),(0,2,c),(0,3,d),(0,4,e),(1,3,f),(1,4,g),(2,4,h)]
        return I+sum(v<<(5*i+j) for i,j,v in entries)
    H=[make(bits) for bits in product(range(2),repeat=8)]
    hidx={a:i for i,a in enumerate(H)}
    def multiply(A,B):
        C=0
        for i in range(5):
            row=0
            for j in range(5):
                if (A>>(5*i+j))&1:row^=(B>>(5*j))&31
            C|=row<<(5*i)
        return C
    tab=[[hidx[multiply(a,b)] for b in H] for a in H]
    one=hidx[I]
    inv=[next(j for j in range(256) if tab[i][j]==one) for i in range(256)]
    def power(a,n):
        out=one
        for _ in range(n):out=tab[out][a]
        return out
    X=hidx[I+(1<<1)+(1<<7)]
    Ys=[hidx[I+(1<<13)+(1<<19)+t*(1<<9)] for t in range(2)]
    for Y in Ys:
        group={one};todo=deque([one])
        while todo:
            a=todo.popleft()
            for g in (X,Y):
                z=tab[a][g]
                if z not in group:group.add(z);todo.append(z)
        assert len(group)==256
    invariants=[]
    for Y in Ys:
        comm=H[tab[tab[tab[X][Y]][inv[X]]][inv[Y]]]
        d=(comm>>3)&1;g=(comm>>9)&1;e=(comm>>4)&1
        invariants.append(e^(d&g))
    assert invariants==[0,1] and all(power(a,8)==one for a in range(256))
    orbit={(X,Ys[0])};todo=deque(orbit)
    while todo:
        a,b=todo.popleft()
        moves=((inv[a],b),(inv[b],inv[a]),(b,tab[inv[b]][inv[a]]),(power(a,3),b))
        for z in moves:
            if z not in orbit:orbit.add(z);todo.append(z)
    assert (X,Ys[1]) not in orbit
    OUT['H256']={'order':256,'exponent_divides_8':True,'witnesses_generate':True,'commutator_invariants':invariants,'elementary_orbit_size_from_first':len(orbit),'second_pair_outside_orbit':True}

def check_A4():
    def parity(p):return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2
    G=[p for p in permutations(range(4)) if not parity(p)]
    idx={g:i for i,g in enumerate(G)}
    tab=[[idx[tuple(a[b[i]] for i in range(4))] for b in G] for a in G]
    one=idx[tuple(range(4))]; inv=[next(j for j in range(12) if tab[i][j]==one) for i in range(12)]
    pairs=[]
    for a,b in product(range(12),repeat=2):
        seen={one};todo=deque([one])
        while todo:
            z=todo.popleft()
            for g in (a,b):
                q=tab[z][g]
                if q not in seen:seen.add(q);todo.append(q)
        if len(seen)==12:pairs.append((a,b))
    assert len(pairs)==96
    pidx={p:i for i,p in enumerate(pairs)}
    ops=[[],[],[]]
    for a,b in pairs:
        for arr,p in zip(ops,((inv[a],b),(inv[b],inv[a]),(b,tab[inv[b]][inv[a]]))):arr.append(pidx[p])
    from sympy.combinatorics import Permutation, PermutationGroup
    order=PermutationGroup([Permutation(g) for g in ops]).order()
    assert order==110592
    OUT['A4']={'generating_pairs':96,'elementary_permutation_image_order':int(order),'method':'SymPy Schreier-Sims on three explicitly defined permutations; not formal verification'}

if __name__=='__main__':
    check_nets();check_lifts();check_e6();check_triangulations(1);check_triangulations(5);check_H();check_A4()
    print(json.dumps(OUT,indent=2,sort_keys=True))
