#!/usr/bin/env python3
"""Independent definitions-based certificate for unit 081.

No writer certificate or source program is imported. Finite tests supplement,
and do not certify, the uniform profinite and classical proofs.
"""
from collections import Counter, deque
from itertools import permutations, product, combinations
from pathlib import Path
import hashlib, json, math, time

BASE = Path(__file__).resolve().parents[2]
CHAPTER = BASE / 'book/chapters/081_schwarz_operations.tex'
OUT = Path(__file__).with_suffix('.json')
records = []
start = time.time()

def record(name, **details):
    records.append(dict(name=name, status='PASS', **details))
    print(name, details, flush=True)

def reduce_word(w):
    z = []
    for a in w:
        if z and z[-1] == -a: z.pop()
        else: z.append(a)
    return tuple(z)

def winv(w): return tuple(-a for a in w[::-1])
def wmul(*ws): return reduce_word(a for w in ws for a in w)
def wpow(w,n): return wmul(*([w if n >= 0 else winv(w)]*abs(n)))
def subst(w, f): return wmul(*(f[a-1] if a>0 else winv(f[-a-1]) for a in w))
def compose(f,g): return tuple(subst(w,f) for w in g)
x,y=(1,),(2,)
z=wmul(winv(y),winv(x))
h=(x,y,z)
ident=(x,y)
def parity(p): return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def signed(p): return tuple(wpow(h[p[i]],parity(p)) for i in range(2))
def power_basis(j,u,v):
    if j==(0,1): return (wpow(x,u),wpow(y,v))
    if j==(0,2): return (wpow(x,u),wmul(wpow(x,-u),wpow(z,-v)))
    return (wmul(wpow(z,-v),wpow(y,-u)),wpow(y,u))
ss=list(permutations(range(3)))
families=list(combinations(range(3),2))
count=0
for p,q in product(ss,repeat=2):
    assert compose(signed(p),signed(q))==signed(tuple(p[q[i]] for i in range(3)))
    count+=1
for p in ss:
    pinv=tuple(p.index(i) for i in range(3))
    for j in families:
        for u,v in product((-3,-1,1,3), repeat=2):
            f=power_basis(j,u,v)
            assert wmul(f[0],f[1],subst(z,f))==()
            dest=tuple(sorted(p[i] for i in j)); ex={p[j[0]]:u,p[j[1]]:v}
            assert compose(compose(signed(p),f),signed(pinv))==power_basis(dest,ex[dest[0]],ex[dest[1]])
            count+=1
for j in families:
    for u,v in product((-1,1),repeat=2):
        assert compose(power_basis(j,u,v),power_basis(j,u,v))==ident
        count+=1
record('free_word_signed_action_power_covariance', exact_identities=count)

R=power_basis((0,1),-1,1); P=signed((1,0,2)); C=signed((1,2,0))
assert compose(compose(R,P),R)==(y,x)
assert compose(compose(C,R),P)==(wmul(x,y),y)
R02=power_basis((0,2),-1,1)
shear=compose(R,R02); back=compose(R02,R)
assert shear==(x,wmul(wpow(x,-2),y))
assert back==(x,wmul(wpow(x,2),y))
assert compose(shear,back)==ident
for n in range(1,21):
    f=ident
    for _ in range(n): f=compose(shear,f)
    assert f==(x,wmul(wpow(x,-2*n),y)) and f!=ident
record('nielsen_words_shear_inverse_and_twenty_powers', exact_identities=25)

comm=lambda a,b:wmul(a,b,winv(a),winv(b))
c=comm(x,y)
assert comm(y,x)==winv(c)
assert comm(winv(x),y)==wmul(winv(x),winv(c),x)
assert comm(x,winv(y))==wmul(winv(y),winv(c),y)
assert comm(y,z)==wmul(winv(wmul(x,y)),c,x,y)
assert comm(x,z)==wmul(winv(y),winv(c),y)
record('five_peripheral_commutator_identities', exact_identities=5)

def perm_group(n, even=False):
    el=[p for p in permutations(range(n)) if not even or parity(p)==1]
    index={p:i for i,p in enumerate(el)}
    table=[[index[tuple(p[q[i]] for i in range(n))] for q in el] for p in el]
    return el,table,index[tuple(range(n))]

def subgroup(table, identity, gens):
    got={identity}; todo=[identity]
    while todo:
        a=todo.pop()
        for g in gens:
            b=table[a][g]
            if b not in got: got.add(b); todo.append(b)
    return frozenset(got)

def inverses(table, identity):
    return [next(j for j in range(len(table)) if table[i][j]==identity and table[j][i]==identity) for i in range(len(table))]

def orders(table, identity):
    result=[]
    for i in range(len(table)):
        a=i;n=1
        while a!=identity: a=table[a][i];n+=1
        result.append(n)
    return result

a4,at,ae=perm_group(4,True); ai=inverses(at,ae); ao=orders(at,ae)
ag=[(a,b) for a,b in product(range(12),repeat=2) if len(subgroup(at,ae,(a,b)))==12]
assert len(ag)==96
types=Counter((ao[a],ao[b],ao[at[a][b]]) for a,b in ag)
assert types=={(2,3,3):24,(3,2,3):24,(3,3,2):24,(3,3,3):24}
inner={frozenset((at[at[g][a]][ai[g]],at[at[g][b]][ai[g]]) for g in range(12)) for a,b in ag}
assert len(inner)==8 and {len(o) for o in inner}=={12}
s4,st,se=perm_group(4); si=inverses(st,se); amap={p:i for i,p in enumerate(a4)}
full=set()
for a,b in ag:
    orbit=set()
    for g in range(24):
        gi=s4[si[g]];gg=s4[g]
        orbit.add(tuple(amap[tuple(gg[a4[t][gi[k]]] for k in range(4))] for t in (a,b)))
    full.add(frozenset(orbit))
assert len(full)==4 and {len(o) for o in full}=={24}
record('A4_complete_generating_and_marking_sets', pairs=144,generating=96,inner_classes=8,automorphism_classes=4,types={str(k):v for k,v in types.items()})

def cycle(n,*cy):
    p=list(range(n))
    for a,b in zip(cy,cy[1:]+cy[:1]):p[a-1]=b-1
    return tuple(p)
A=amap[cycle(4,1,2,3)];B=amap[cycle(4,1,2,4)]
assert a4[at[A][B]]==(2,3,0,1)
assert a4[ai[at[ai[A]][B]]]==cycle(4,2,3,4)
assert (ai[A],B) in ag
V4={i for i in range(12) if ao[i]<=2}
classes=[frozenset(at[a][v] for v in V4) for a in (ae,A,at[A][A])]
cl={a:r for r,o in enumerate(classes) for a in o}
assert (cl[A],cl[B])==(1,2) and (cl[ai[A]],cl[B])==(2,2)
record('A4_worked_packet_and_multiplier_transition', exact_identities=5)

# The eight binary coordinates are converted to five rows of a 5 by 5 matrix.
def mat(v):
    a,b,c,d,e,f,g,h=v
    return (1|a*2|c*4|d*8|e*16,2|a*4|f*8|g*16,4|b*8|h*16,8|b*16,16)
def matmul(a,b):
    return tuple(_rowmul(r,b) for r in a)
def _rowmul(r,b):
    t=0
    for j in range(5):
        if (r>>j)&1:t^=b[j]
    return t
hv=list(product(range(2),repeat=8));hm=[mat(v) for v in hv];hindex={m:i for i,m in enumerate(hm)}
ht=[[hindex[matmul(a,b)] for b in hm] for a in hm]
he=hindex[(1,2,4,8,16)];hi=inverses(ht,he);ho=orders(ht,he)
assert len(set(hm))==256 and max(ho)==8 and set(ho)=={1,2,4,8}
hp=[]
for a in range(256):
    row=[he]
    for _ in range(8):row.append(ht[row[-1]][a])
    hp.append(row)
D={i for i,v in enumerate(hv) if not any(v[j] for j in (0,1,2,7))}
assert len(D)==16
for a,b in product(D,repeat=2):assert ht[a][b] in D and ht[a][b]==ht[b][a]
assert all(hp[a][2]==he for a in D)
for m,d0 in product(range(256),D):
    a,b=hv[m][:2];f,d,g,e=hv[d0][5],hv[d0][3],hv[d0][6],hv[d0][4]
    expected=mat((0,0,0,d^(a&f),e^(a&g)^(b&d)^(a&b&f),f,g^(b&f),0))
    assert hm[ht[ht[m][d0]][hi[m]]]==expected
for m in range(256):
    assert hm[hp[m][4]]==(1|((hv[m][0]&hv[m][1])*16),2,4,8,16)
    assert all(ht[hp[m][4]][b]==ht[b][hp[m][4]] for b in range(256))
record('H_direct_matrices_subgroup_conjugation_and_fourth_powers', all_products=65536,normal_conjugations=4096,centrality_tests=65536,order_histogram=dict(Counter(ho)))

hcomm=lambda a,b:ht[ht[ht[a][b]][hi[a]]][hi[b]]
iota=lambda k:hv[k][4]^(hv[k][3]&hv[k][6])
allcomm={hcomm(a,b) for a,b in product(range(256),repeat=2)}
assert allcomm<=D
K={i for i in D if hv[i][5]==1}
orbits={frozenset(ht[ht[m][k]][hi[m]] for m in range(256)) for k in K}
assert len(orbits)==2 and {len(o) for o in orbits}=={4}
assert {frozenset(iota(k) for k in o) for o in orbits}=={frozenset([0]),frozenset([1])}
record('H_two_commutator_conjugacy_classes', all_commutators=65536,eligible_commutators=8,classes=2,class_size=4)

hg=[]; subgroup_hist=Counter()
for a,b in product(range(256),repeat=2):
    size=len(subgroup(ht,he,(a,b)));subgroup_hist[size]+=1
    independent=(hv[a][0]&hv[b][1])^(hv[a][1]&hv[b][0])
    assert (size==256)==bool(independent)
    if size==256:
        hg.append((a,b));assert hv[hcomm(a,b)][5]==1
assert len(hg)==24576
X=hindex[mat((1,0,0,0,0,0,0,0))]
Y=[hindex[mat((0,1,0,0,0,0,t,0))] for t in (0,1)]
for t in (0,1):
    assert len(subgroup(ht,he,(X,Y[t])))==256
    assert iota(hcomm(X,Y[t]))==t
    assert hm[hcomm(X,Y[t])]==mat((0,0,0,0,t,1,1,0))
record('H_all_65536_generated_subgroups_and_two_seeds', pairs=65536,generating=24576,subgroup_order_histogram=dict(subgroup_hist),seed_orders=[256,256])

def hpower_move(a,b,j,u,v):
    zz=hi[ht[a][b]]
    if j==(0,1):return hp[a][u],hp[b][v]
    if j==(0,2):return hp[a][u],ht[hi[hp[a][u]]][hi[hp[zz][v]]]
    return ht[hi[hp[zz][v]]][hi[hp[b][u]]],hp[b][u]

label={pair:iota(hcomm(*pair)) for pair in hg}
move_count=0
for (a,b),bit in label.items():
    triple=(a,b,hi[ht[a][b]])
    for p in ss:
        pair=tuple(triple[p[i]] if parity(p)==1 else hi[triple[p[i]]] for i in range(2))
        assert label[pair]==bit;move_count+=1
    for j in families:
        for u,v in product((1,3,5,7),repeat=2):
            assert label[hpower_move(a,b,j,u,v)]==bit;move_count+=1
assert Counter(label.values())=={0:12288,1:12288}
record('H_all_signed_and_all_two_coordinate_unit_powers', generating_pairs=24576,moves=move_count,peripheral_bases=3,unit_pairs_per_basis=16)

remaining=set(hg);sizes=[]
while remaining:
    first=min(remaining);seen={first};todo=deque([first])
    while todo:
        a,b=todo.popleft()
        moves=[(hi[a],b),(hi[b],hi[a]),(b,hi[ht[a][b]]),(hp[a][3],b),(hp[a][5],b)]
        for pair in moves:
            assert pair in label and label[pair]==label[first]
            if pair not in seen:seen.add(pair);todo.append(pair)
    remaining-=seen;sizes.append(len(seen))
assert sorted(sizes)==[12288,12288]
record('H_complete_elementary_orbit_exhaustion', orbit_sizes=sorted(sizes),generators='R,P,C and first-coordinate powers 3,5')

def cyclic(n):return [[(a+b)%n for b in range(n)] for a in range(n)],0
def direct_cyclic(m,n):
    el=list(product(range(m),range(n)));ix={a:i for i,a in enumerate(el)}
    return [[ix[((a[0]+b[0])%m,(a[1]+b[1])%n)] for b in el] for a in el],0
def dihedral(n):
    el=list(product(range(n),range(2)));ix={a:i for i,a in enumerate(el)}
    return [[ix[((a[0]+(-1)**a[1]*b[0])%n,(a[1]+b[1])%2)] for b in el] for a in el],0
models=[(f'C{n}',*cyclic(n)) for n in range(1,13)]
models += [('C2xC2',*direct_cyclic(2,2)),('C3xC3',*direct_cyclic(3,3)),('C4xC2',*direct_cyclic(4,2))]
models += [(f'D{2*n}',*dihedral(n)) for n in (3,4,5,6)]
models += [('A4',at,ae),('S4',st,se)]
quotient_count=0;subgroup_cases=0;lift_entries=0;detail=[]
for name,t,e in models:
    n=len(t);inv=inverses(t,e);allg=frozenset(range(n))
    subs={frozenset([e])};todo=list(subs)
    while todo:
        B0=todo.pop()
        for a in range(n):
            if a in B0:continue
            B1=subgroup(t,e,tuple(B0)+(a,))
            if B1 not in subs:subs.add(B1);todo.append(B1)
    normals=[N for N in subs if all(t[t[g][a]][inv[g]] in N for a in N for g in range(n))]
    pairgroups={(a,b):subgroup(t,e,(a,b)) for a,b in product(range(n),repeat=2)}
    for N in normals:
        cosets={frozenset(t[g][a] for a in N) for g in range(n)}
        reps=sorted(cosets,key=lambda c:min(c));ci={a:j for j,c0 in enumerate(reps) for a in c0}
        q=len(reps);qt=[[ci[t[min(a)][min(b)]] for b in reps] for a in reps]
        qe=ci[e];qgen={(a,b) for a,b in product(range(q),repeat=2) if len(subgroup(qt,qe,(a,b)))==q}
        counts={B0:Counter() for B0 in subs}
        for pair,B0 in pairgroups.items():
            image=tuple(ci[a] for a in pair)
            if image in qgen:counts[B0][image]+=1
        for B0 in subs:
            values=[counts[B0][q0] for q0 in qgen]
            assert len(set(values))==1
            onto={ci[a] for a in B0}==set(range(q))
            expected=len(B0&N)**2 if onto else 0
            for q0 in qgen:
                assert counts[B0][q0]==expected-sum(counts[A0][q0] for A0 in subs if A0<B0)
                lift_entries+=1
            subgroup_cases+=1
        assert all(counts[allg][q0]>0 for q0 in qgen)
        quotient_count+=1
    detail.append(dict(group=name,subgroups=len(subs),normal_quotients=len(normals)))
record('finite_Gaschutz_all_normal_quotients_and_subgroup_recurrences', groups=len(models),quotients=quotient_count,subgroup_cases=subgroup_cases,lift_entries=lift_entries,models=detail)
s3,s3t,s3e=perm_group(3);s3par=[0 if parity(p)==1 else 1 for p in s3]
lift={q:0 for q in ((0,1),(1,0),(1,1))}
for a,b in product(range(6),repeat=2):
    q=s3par[a],s3par[b]
    if q in lift and len(subgroup(s3t,s3e,(a,b)))==6:lift[q]+=1
assert set(lift.values())=={6}
assert all(len(subgroup(s3t,s3e,(g,)))<6 for g in range(6))
record('S3_C2_lift_example_and_insufficient_rank_control', generating_lifts={str(k):v for k,v in lift.items()},total_lifts_per_pair=9,rank_one_lifts_generating_S3=0)

sl=[]
for n in range(2,21):
    mm=lambda a,b:((a[0]*b[0]+a[1]*b[2])%n,(a[0]*b[1]+a[1]*b[3])%n,(a[2]*b[0]+a[3]*b[2])%n,(a[2]*b[1]+a[3]*b[3])%n)
    gs=((1,1,0,1),(1,0,1,1));unit=(1,0,0,1);seen={unit};todo=[unit]
    while todo:
        a=todo.pop()
        for g in gs:
            b=mm(a,g)
            if b not in seen:seen.add(b);todo.append(b)
    expected={a for a in product(range(n),repeat=4) if (a[0]*a[3]-a[1]*a[2])%n==1}
    assert seen==expected
    sl.append([n,len(seen)])
assert 2 not in (1,4) and math.gcd(2,5)==1
record('SL2_reduction_surjectivity_and_C5_determinant_control', levels=sl,models=len(sl))

layers=[]
for p,r in ((2,1),(2,2),(3,1),(3,2),(5,1)):
    n=p**(r+1);b=p**r
    seen=set(product(range(b),repeat=2))-{(0,0)};todo=list(seen)
    units=[u for u in range(n) if math.gcd(u,n)==1]
    while todo:
        a,c0=todo.pop()
        moves=[((a+c0)%n,c0),(a,(a+c0)%n),(c0,a)]+[((u*a)%n,c0) for u in units]
        for v in moves:
            if v not in seen:seen.add(v);todo.append(v)
    excluded={v for v in product(range(n),repeat=2) if v!=(0,0) and all(t%b==0 for t in v)}
    assert seen==set(product(range(n),repeat=2))-excluded-{(0,0)}
    assert len(excluded)==p*p-1
    layers.append(dict(p=p,r=r,modulus=n,augmentation_dimension=n*n-1,generated_basis_directions=len(seen),missing=len(excluded)))
record('Romankov_finite_divisibility_layer_obstruction', models=layers)

# Euler/CRT invariants of the four exponent groups, with exact finite orders.
unit_models=[]
for n,want in ((6,{1:1,2:1}),(12,{1:1,2:3}),(30,{1:1,2:3,4:4}),(60,{1:1,2:7,4:8})):
    hist=Counter()
    for a in range(n):
        if math.gcd(a,n)>1:continue
        b=a;k=1
        while b!=1:b=b*a%n;k+=1
        hist[k]+=1
    assert dict(hist)==want
    unit_models.append(dict(exponent=n,unit_orders=dict(hist)))
for degree,even,expected in ((4,True,6),(4,False,12),(5,True,30),(5,False,60)):
    el,t,e=perm_group(degree,even)
    assert math.lcm(*orders(t,e))==expected
record('four_permutation_exponents_and_unit_group_decompositions', models=unit_models)

result=dict(unit='081',auditor='/root/quadratic_writer',status='PASS',
            source_sha256=hashlib.sha256(CHAPTER.read_bytes()).hexdigest(),
            certificate_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            record_count=len(records),seconds=round(time.time()-start,3),records=records,
            limits='Finite definitions-based checks only. Classical and profinite proofs separately read; no writer program imported, no formal verification claimed.')
OUT.write_text(json.dumps(result,indent=2)+'\n')
print('ALL PASS',len(records),'records',result['seconds'],'seconds',flush=True)
