"""Independent tetrahedral reconstruction, starting with even permutations of four points.

No writer or source checker is imported. The second model uses the binary
augmentation algebra and reconstructs the signed cocycle from actual word maps.
"""
from pathlib import Path
from itertools import product, permutations
from collections import Counter
import hashlib,json,time
from sympy.combinatorics import Permutation, PermutationGroup
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup

ROOT=Path(__file__).resolve().parents[2]
MAIN=ROOT/'book/chapters/082_tetrahedral_operation_image.tex'
OUT=Path(__file__).with_suffix('.json')
START=time.monotonic();records=[]
def record(name,**data):
    records.append({'name':name,'status':'PASS',**data});print(name,'PASS',flush=True)
def pc(p,q):return tuple(p[q[i]] for i in range(len(p)))
def pi(p):return tuple(p.index(i) for i in range(len(p)))
def parity(p):return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2
H=[p for p in permutations(range(4)) if not parity(p)];HI={p:i for i,p in enumerate(H)}
E=HI[(0,1,2,3)]
MT=[[HI[pc(a,b)] for b in H] for a in H];IV=[HI[pi(a)] for a in H]
def hp(a,n):
    r=E
    for _ in range(n):r=MT[r][a]
    return r
def order(a):return next(n for n in range(1,13) if hp(a,n)==E)
def hclosure(gens):
    seen={E};q=[E]
    for a in q:
        for g in gens:
            b=MT[a][g]
            if b not in seen:seen.add(b);q.append(b)
    return seen
def fm(a,b):
    c=0
    for k in range(2):
        if b&(1<<k):c^=a<<k
    if c&4:c^=7
    return c
WP=(1,2,3)
AFF={(a,r):HI[tuple(a^fm(WP[r],z) for z in range(4))] for a in range(4) for r in range(3)}
AI={v:k for k,v in AFF.items()}
assert len(AI)==12
assert all(MT[AFF[a,r]][AFF[b,s]]==AFF[a^fm(WP[r],b),(r+s)%3] for a,r,b,s in product(range(4),range(3),range(4),range(3)))
pairs=[(a,b) for a,b in product(range(12),repeat=2) if len(hclosure((a,b)))==12]
PI={p:i for i,p in enumerate(pairs)}
assert len(pairs)==96
for a,b in product(range(12),repeat=2):
    assert ((a,b) in PI)==((AI[a][1],AI[b][1])!=(0,0) and MT[a][b]!=MT[b][a])
assert Counter((AI[a][1],AI[b][1]) for a,b in pairs)==Counter({v:12 for v in product(range(3),repeat=2) if v!=(0,0)})
assert Counter((order(a),order(b),order(MT[a][b])) for a,b in pairs)==Counter({x:24 for x in [(2,3,3),(3,2,3),(3,3,2),(3,3,3)]})
record('even_permutation_generation_and_affine_identification',all_pairs=144,generating_pairs=96,affine_products=144)

def moves(a,b):return ((IV[a],b),(IV[b],IV[a]),(b,MT[IV[b]][IV[a]]))
PG=[bytes(PI[moves(a,b)[j]] for a,b in pairs) for j in range(3)]
assert all(len(set(g))==96 for g in PG)
tables=[g+bytes(range(96,256)) for g in PG]
L=[bytes(range(96))];LS=set(L)
for p in L:
    for tab in tables:
        q=p.translate(tab)
        if q not in LS:LS.add(q);L.append(q)
assert len(L)==110592
base=[(AFF[0,1],AFF[1,s]) for s in [0,1,2]]+[(AFF[1,0],AFF[0,1])]
stab=L;indices=[];sizes=[]
for p in base:
    k=PI[p];indices.append(len({g[k] for g in stab}));stab=[g for g in stab if g[k]==k];sizes.append(len(stab))
assert indices==[96,72,4,4] and sizes==[1152,16,4,1]
record('complete_elementary_permutation_group_and_old_base',group_order=len(L),generator_edges=3*len(L),indices=indices,stabilizers=sizes)

inner={};outer={}
for a,b in pairs:
    io=frozenset((MT[MT[h][a]][IV[h]],MT[MT[h][b]][IV[h]]) for h in range(12))
    ao=frozenset((HI[pc(pc(h,H[a]),pi(h))],HI[pc(pc(h,H[b]),pi(h))]) for h in permutations(range(4)))
    inner.setdefault(io,len(inner));outer.setdefault(ao,len(outer))
assert len(inner)==8 and all(len(o)==12 for o in inner)
assert len(outer)==4 and all(len(o)==24 for o in outer)
qorders=[]
for orbits in [inner,outer]:
    label={PI[p]:k for o,k in orbits.items() for p in o}
    reps=[min(PI[p] for p in o) for o in orbits]
    gens=[Permutation([label[g[k]] for k in reps]) for g in PG]
    qorders.append(int(PermutationGroup(gens).order()))
assert qorders==[48,24]
record('both_marking_quotients',inner_classes=8,target_classes=4,faithful_orders=qorders)

for A,B in pairs:
    b3=hp(B,3);w=MT[MT[IV[A]][b3]][A]
    assert MT[MT[w][A]][IV[w]]==MT[A][b3]
    assert MT[MT[w][B]][IV[w]]==B
record('same_nielsen_cube_word_on_every_epimorphism',epimorphisms=96)

reps=[(AFF[0,1],AFF[1,0]),(AFF[1,0],AFF[0,1]),(AFF[0,1],AFF[1,1]),(AFF[0,1],AFF[1,2])]
X=tuple(p[0] for p in reps);Y=tuple(p[1] for p in reps);GE=(E,)*4
def gm(a,b):return tuple(MT[x][y] for x,y in zip(a,b))
def gi(a):return tuple(IV[x] for x in a)
gg=(X,Y,gi(X),gi(Y));words={GE:()};G=[GE]
for a in G:
    for j,g in enumerate(gg):
        b=gm(a,g)
        if b not in words:words[b]=words[a]+(j,);G.append(b)
assert len(G)==2304
T=list(product(range(3),repeat=2));TI={t:i for i,t in enumerate(T)}
def add(a,b):return ((a[0]+b[0])%3,(a[1]+b[1])%3)
def neg(a):return ((-a[0])%3,(-a[1])%3)
def chars(t):r,s=t;return (r,s,(r+s)%3,(r-s)%3)
def encode(v,t):return tuple(AFF[a,r] for a,r in zip(v,chars(t)))
def decode(g):
    ar=[AI[x] for x in g];t=(ar[0][1],ar[1][1])
    assert tuple(z[1] for z in ar)==chars(t)
    return tuple(z[0] for z in ar),t
expected={encode(v,t) for v in product(range(4),repeat=4) for t in T}
assert set(G)==expected and decode(X)==((0,1,0,0),(1,0)) and decode(Y)==((1,0,1,1),(0,1))
assert [g for g in G if gm(g,X)==gm(X,g) and gm(g,Y)==gm(Y,g)]==[GE]
comm=lambda a,b:gm(gm(gm(a,b),gi(a)),gi(b))
C=comm(X,Y);assert decode(C)==((3,3,3,3),(0,0))
derived_generators={comm(g,h) for g in G for h in [X,Y]}
DS={GE};DQ=[GE]
for a in DQ:
    for b in derived_generators:
        c=gm(a,b)
        if c not in DS:DS.add(c);DQ.append(c)
assert DS=={encode(v,(0,0)) for v in product(range(4),repeat=4)}
complements={frozenset(gm(gm(encode(v,(0,0)),encode((0,0,0,0),t)),encode(v,(0,0))) for t in T) for v in product(range(4),repeat=4)}
assert len(complements)==256
record('actual_four_factor_common_quotient',order=len(G),derived_order=len(DS),center_order=1,distinct_V_conjugate_complements=len(complements),commutator=[3]*4)

J=(1<<9)-1;I=[a for a in range(512) if a.bit_count()%2==0]
def shift(a,t):return sum(1<<TI[add(T[i],t)] for i in range(9) if a>>i&1)
def algebra(a,b):
    z=0
    for i,t in enumerate(T):
        if b>>i&1:z^=shift(a,t)
    return z
def fourier(a):
    v=[0]*4
    for i,t in enumerate(T):
        if a>>i&1:
            for j,e in enumerate(chars(t)):v[j]^=WP[e]
    return tuple(v)
IF={fourier(a):a for a in I};assert len(IF)==256
assert len({(a.bit_count()%2,fourier(a)) for a in range(512)})==512
projectors=[]
for j in range(4):
    e=sum(1<<TI[t] for t in T if chars(t)[j]==0);p=e^J;projectors.append(p)
    assert fourier(p)==tuple(int(k==j) for k in range(4))
    assert all(algebra(p,a)==IF[tuple(x if k==j else 0 for k,x in enumerate(fourier(a)))] for a in I)
assert all(algebra(a,b)==(a if i==j else 0) for i,a in enumerate(projectors) for j,b in enumerate(projectors))
assert projectors[0]^projectors[1]^projectors[2]^projectors[3]==1^J
for a in I:
    for t in T:
        assert fourier(shift(a,t))==tuple(fm(WP[r],v) for r,v in zip(chars(t),fourier(a)))
record('augmentation_algebra_fourier_isomorphism_and_projectors',algebra_vectors=512,augmentation_vectors=256,projector_inputs=1024,translation_covariances=2304)

def mv(m,t):a,b,c,d=m;r,s=t;return ((a*r+b*s)%3,(c*r+d*s)%3)
def mm(m,n):a,b,c,d=m;e,f,g,h=n;return ((a*e+b*g)%3,(a*f+b*h)%3,(c*e+d*g)%3,(c*f+d*h)%3)
EM=(1,0,0,1);GL=[m for m in product(range(3),repeat=4) if (m[0]*m[3]-m[1]*m[2])%3]
MI={m:next(n for n in GL if mm(m,n)==EM) for m in GL};assert len(GL)==48
def linear(a,m):return sum(1<<TI[mv(m,T[i])] for i in range(9) if a>>i&1)
def pack(v):return sum(x<<(2*j) for j,x in enumerate(v))
def unpack(v):return tuple((v>>(2*j))&3 for j in range(4))
def natural(v,m):return pack(fourier(linear(IF[unpack(v)],m)))
NAT={m:tuple(natural(v,m) for v in range(256)) for m in GL}
def diag(v,e):return pack(tuple(fm(x,WP[r]) for x,r in zip(unpack(v),e)))
W=list(product(range(3),repeat=4));DT={e:tuple(diag(v,e) for v in range(256)) for e in W}
def compose(p,q):return tuple(p[q[x]] for x in range(len(p)))
NM={(e,m):compose(DT[e],NAT[m]) for e in W for m in GL}
assert len(set(NM.values()))==81*48
for m in GL:
    for t in T:
        for v in range(256):
            a=IF[unpack(v)]
            assert linear(shift(a,t),m)==shift(linear(a,m),mv(m,t))
for e in W:
    for t in T:
        for v in [1<<j for j in range(8)]:
            a=IF[unpack(v)]
            assert diag(pack(fourier(shift(a,t))),e)==pack(fourier(shift(IF[unpack(diag(v,e))],t)))
record('complete_signed_intertwiner_normalizer',linear_maps=48,diagonals=81,distinct_normalizer_maps=len(NM),linear_covariances=48*9*256,diagonal_basis_covariances=81*9*8)

def evalword(word,a,b):
    generators=(a,b,gi(a),gi(b));v=GE
    for j in word:v=gm(v,generators[j])
    return v
def induced(a,b):
    ta=decode(a)[1];tb=decode(b)[1];m=(ta[0],tb[0],ta[1],tb[1])
    p=[]
    for v in range(256):
        u,t=decode(evalword(words[encode(unpack(v),(0,0))],a,b));assert t==(0,0);p.append(pack(u))
    return m,tuple(p)
gens=[induced(gi(X),Y),induced(gi(Y),gi(X)),induced(Y,gm(gi(Y),gi(X)))]
states=[(EM,tuple(range(256)))];SS=set(states)
for m,p in states:
    for n,q in gens:
        z=(mm(n,m),compose(q,p))
        if z not in SS:SS.add(z);states.append(z)
assert len(states)==432
reverse={v:k for k,v in NM.items()};SD={(reverse[p][0],m) for m,p in states}
assert all(reverse[p][1]==m for m,p in states)
assert Counter(m for e,m in SD)==Counter({m:9 for m in GL})
innerT=set(map(chars,T))
assert {e for e,m in SD if m==EM}==innerT
z=tuple(2*x%3 for x in EM);_,invV=induced(gi(X),gi(Y))
assert invV==tuple(pack((fm(v[0],v[0]),fm(v[1],v[1]),fm(3,fm(v[2],v[2])),fm(2,fm(v[3],v[3])))) for v in map(unpack,range(256)))
assert reverse[invV]==((0,0,2,1),z)
record('word_reconstructed_elementary_quotient_and_inversion',L_over_V_order=len(states),inner_diagonal_order=len(innerT),actual_inversion_diagonal=[0,0,2,1])

def wadd(a,b):return tuple((x+y)%3 for x,y in zip(a,b))
def wneg(a):return tuple(-x%3 for x in a)
def wc(e):return tuple((x-y)%3 for x,y in zip(e,chars((e[0],e[1]))))
Wact={}
for m in GL:
    for e in W:
        p=compose(compose(NAT[m],DT[e]),NAT[MI[m]])
        ee,mi=reverse[p];assert mi==EM;Wact[m,e]=ee
assert all(Wact[z,e]==wneg(e) for e in W)
f={m:wc(next(e for e,n in SD if n==m)) for m in GL}
assert all(wc(e)==f[m] for e,m in SD)
for m in GL:
    for n in GL:
        assert f[mm(m,n)]==wc(wadd(f[m],Wact[m,f[n]]))
c=tuple(2*x%3 for x in f[z]);assert c==(0,0,1,2)
assert all(f[m]==wc(wadd(c,wneg(Wact[m,c]))) for m in GL)
assert all(wadd(wadd(wneg(c),e),Wact[m,c]) in innerT for e,m in SD)
cosets=[]
for a,b in product(range(3),repeat=2):
    e0=(0,0,a,b);cosets.append({(wadd(e0,e),m) for e,m in SD})
assert len(set.union(*cosets))==3888 and sum(map(len,cosets))==3888
record('actual_cocycle_signed_action_and_nine_cosets',cocycle_identities=48*48,central_negation_checks=81,coboundary_checks=48,conjugated_states=432,disjoint_cosets=9)

orbit={decode(gm(gm(g,C),gi(g)))[0] for g in G};assert len(orbit)==9
assert orbit=={tuple(fm(3,WP[e]) for e in chars(t)) for t in T}
cpack=pack((3,3,3,3));stabilizer={(e,m) for (e,m),p in NM.items() if unpack(p[cpack]) in orbit}
assert stabilizer==SD
c0=1^J;assert fourier(c0)==(1,1,1,1)
assert {shift(c0,t) for t in T}=={(1<<TI[t])^J for t in T}
assert {e for e in W if unpack(diag(pack((1,1,1,1)),e)) in set(map(lambda t:tuple(WP[r] for r in chars(t)),T))}==innerT
record('commutator_orbit_is_exact_elementary_stabilizer',orbit_size=9,normalizer_candidates=3888,stabilizer_order=432,full_stabilizer_order=256*432)

sigma_e=(0,0,1,0)
def sigma(g):v,t=decode(g);return encode(unpack(diag(pack(v),sigma_e)),t)
assert sigma(X)==X and decode(sigma(Y))==((1,0,2,1),(0,1))
assert decode(sigma(C))==((3,3,1,3),(0,0)) and decode(sigma(C))[0] not in orbit
syword=words[sigma(Y)]
def heval(word,a,b):
    gens=(a,b,IV[a],IV[b]);v=E
    for j in word:v=MT[v][gens[j]]
    return v
extra=bytes(PI[a,heval(syword,a,b)] for a,b in pairs)
assert len(set(extra))==96 and extra not in LS
full=PermutationGroup([Permutation(list(g)) for g in PG+[extra]])
assert int(full.order())==995328 and int(full.stabilizer(0).order())==10368
assert int(PermutationGroup([Permutation(list(g)) for g in PG]).order())==110592
for orbits,expected_order in [(inner,48),(outer,24)]:
    label={PI[p]:k for o,k in orbits.items() for p in o};reps_idx=[min(PI[p] for p in o) for o in orbits]
    assert all(label[extra[k]]==label[k] for k in range(96))
    induced_gens=[Permutation([label[g[k]] for k in reps_idx]) for g in PG+[extra]]
    assert int(PermutationGroup(induced_gens).order())==expected_order
record('extra_automorphism_and_full_permutation_image',extra_word=list(syword),full_order=int(full.order()),elementary_index=9,full_point_stabilizer=10368,marking_orders=[48,24])

F,a,b=free_group('a,b');triangle=FpGroup(F,[a**2,b**3,(a*b)**3])
assert triangle.order()==12
F,s,u=free_group('s,u');central=FpGroup(F,[s**4,(s*u)**3*s**-2,u**3])
assert central.order()==24
record('congruence_normal_closure_upper_bound_relations',triangle_quotient_order=12,central_quotient_order=24)

data={'unit':'082','reviewer':'/root/quadratic_writer','date':'2026-12-04','status':'PASS',
      'main_sha256':hashlib.sha256(MAIN.read_bytes()).hexdigest(),'certificate_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'records':records,'record_count':len(records),'seconds':round(time.monotonic()-START,3),
      'scope':'Independent exact reconstruction from four-point permutations and the binary augmentation algebra; no writer/source certificate import. General mathematical and primary-source audit recorded separately.'}
OUT.write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(records),'seconds':data['seconds']},indent=2))
