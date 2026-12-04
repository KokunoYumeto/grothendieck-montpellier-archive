#!/usr/bin/env python3
"""Exact writer checks for unit067; finite certificates supplement its proofs."""
from collections import Counter
from itertools import product, combinations, combinations_with_replacement
from pathlib import Path
from hashlib import sha256
import json, time
B=Path(__file__).resolve().parents[2]
START=time.time(); RECORDS=[]
def record(name, **details):
    RECORDS.append(dict(check=name,status='PASS',**details))
    print(name,details,flush=True)
def conv(a,b,n=None):
    out=Counter()
    for x,c in a.items():
        if c:
            for y,d in b.items():
                if d:out[(x+y)%n if n else x+y]+=c*d
    return +out
def fun(v):return Counter({i:x for i,x in enumerate(v) if x})
def prof(f,n=None):
    a=sorted(f.values(),reverse=True)
    if n:a += [0]*(n-len(a))
    return a
def partial(f,n=None):
    a=prof(f,n);s=0;z=[]
    for x in a:s+=x;z.append(s)
    return z
def major(a,b):
    aa=partial(a);bb=partial(b)
    aa += [aa[-1] if aa else 0]*max(0,len(bb)-len(aa))
    bb += [bb[-1] if bb else 0]*max(0,len(aa)-len(bb))
    return all(x<=y for x,y in zip(aa,bb))
def ind(A):return Counter({x:1 for x in A})
def interval(a,k,n=None):
    assert (a-k-1)%2==0
    return frozenset((x%n if n else x) for x in range((k-a+1)//2,(k+a-1)//2+1))
def levels(f):return [frozenset(x for x,c in f.items() if c>=r)for r in range(1,max(f.values(),default=0)+1)]
def fam(n,k):return {frozenset(range(n))}|{interval(a,k,n)for a in range(1,n)if(a-k-1)%2==0}
def prime(n):return n>=2 and all(n%d for d in range(2,int(n**.5)+1))

# All labelled generator products. The multiplication itself uses raw pairs.
pairs=0;labels=0;wrap=0;reflection=0;align=0
for n in range(2,17):
    families={k:fam(n,k)for k in range(2*n)}
    assert set().union(*(set(map(len,F))for F in families.values()))==set(range(1,n+1))
    for k,F in families.items():
        labels+=1
        for A in F:
            assert len(A)>0 and frozenset((k-x)%n for x in A)==A;reflection+=1
        assert all(A<=D or D<=A for A in F for D in F)
        for l,D in families.items():
            # Enumerate translations rather than impose the normalizing formula.
            assert any(all(A<=E or E<=A for A in F for E in [frozenset((x+t)%n for x in C)for C in D]) for t in range(n));align+=1
            for A in F:
                for C in D:
                    w=conv(ind(A),ind(C),n);pairs+=1
                    assert all(E in families[(k+l)%(2*n)] for E in levels(w))
                    if len(A)<n and len(C)<n and len(A)+len(C)-1>n:
                        ac=set(range(n))-A;cc=set(range(n))-C
                        z=conv(ind(ac),ind(cc),n);base=len(A)+len(C)-n
                        assert all(w[x]==base+z[x] for x in range(n));wrap+=1
record('all_labelled_cyclic_core_products',levels=list(range(2,17)),labels=labels,reflection_sets=reflection,alignment_pairs=align,generator_products=pairs,long_wrap_products=wrap)

cov=0
for n in range(2,41):
    for k in range(2*n):
        for t in range(n):
            assert {frozenset((x+t)%n for x in A)for A in fam(n,k)}==fam(n,(k+2*t)%(2*n));cov+=1
    T={x for x in range(n)if 2*x%n==0};ker={k for k in range(2*n)if k%n==0}
    assert len(ker)==2
    assert (len(T)==2)==(n%2==0)
    if n%2==0:
        for k in range(2*n):assert fam(n,k+n)=={frozenset((x+n//2)%n for x in A)for A in fam(n,k)}
record('translation_and_exact_kernel',levels=list(range(2,41)),translation_models=cov)

ip=0
for a,b,u,v in product(range(1,13),range(1,13),range(-2,3),range(-2,3)):
    A=set(range(u,u+a));D=set(range(v,v+b));w=conv(ind(A),ind(D));ip+=1
    for t in range(-2,a+b+2):assert w[u+v+t]==max(0,min(t+1,a,b,a+b-1-t))
    expected=[frozenset(range(u+v+r-1,u+v+a+b-r))for r in range(1,min(a,b)+1)]
    assert levels(w)==expected
    assert all(min(E)+max(E)==2*u+a-1+2*v+b-1 for E in expected)
record('integer_pair_counts_and_all_levels',models=ip)

op=0
for n in range(3,26,2):
    m=(n-1)//2
    E={frozenset(x%n for x in range(-i,i+1))for i in range(m+1)}
    F={frozenset(x%n for x in range(m-j,m+2+j))for j in range(m)}|{frozenset(range(n))}
    assert E==fam(n,0) and F==fam(n,n)
    mapping={(s,e):(2*s+n*e)%(2*n)for s in range(n)for e in range(2)}
    assert len(set(mapping.values()))==2*n
    assert all(mapping[(s,e)]%n==2*s%n for s,e in mapping)
    for X,Y,Z in [(E,E,E),(E,F,F),(F,F,E)]:
        for A,D in product(X,Y):assert all(L in Z for L in levels(conv(ind(A),ind(D),n)));op+=1
record('odd_cycle_two_families',levels=list(range(3,26,2)),three_rule_products=op)

pp=0;clips=0
for n in [2,3,5,7]:
    sets=[{i for i in range(n)if mask>>i&1}for mask in range(1<<n)]
    targets={(a,b):conv(ind(range(a)),ind(range(b)),n)for a in range(n+1)for b in range(n+1)}
    for A,D in product(sets,sets):
        u=conv(ind(A),ind(D),n);v=targets[len(A),len(D)];pp+=1
        assert major(u,v) and sum(u.values())==sum(v.values())
        for r2 in range(2*min(len(A),len(D))+3):
            hu=sum(min(2*u[x],r2)for x in range(n));hv=sum(min(2*v[x],r2)for x in range(n))
            assert hu>=hv;clips+=1
        for r in range(1,min(len(A),len(D))+1):
            assert sum(min(v[x],r)for x in range(n))==r*min(len(A)+len(D)-r,n)
record('prime_indicator_majorization_and_clipping',prime_levels=[2,3,5,7],all_indicator_pairs=pp,half_integral_clipping_tests=clips)

multi=0
for n in [3,5]:
    fs=[ind({i for i in range(n)if mask>>i&1})for mask in range(1<<n)]
    target={(a,b,c):conv(conv(ind(range(a)),ind(range(b)),n),ind(range(c)),n)for a,b,c in product(range(n+1),repeat=3)}
    for a,b,c in product(fs,repeat=3):
        u=conv(conv(a,b,n),c,n)
        assert major(u,target[len(a),len(b),len(c)]);multi+=1
record('three_factor_prime_indicator_profiles',prime_levels=[3,5],all_triples=multi)

orders=0
for n,qmax in [(3,5),(5,4),(7,3)]:
    O=[0]+[v%n for i in range(1,(n+1)//2)for v in [i,-i]]
    choices=[]
    for a in range(1,n+1):
        choices += [(a,0)]if a%2 else [(a,1),(a,-1)]
    for q in range(1,qmax+1):
        for seq in product(choices,repeat=q):
            delta=sum(k for a,k in seq)
            if abs(delta)>1:continue
            v=ind([0])
            for a,k in seq:v=conv(v,ind(interval(a,k,n)),n)
            if delta>=0:assert all(v[O[i]]>=v[O[i+1]]for i in range(n-1))
            if delta<=0:assert all(v[(-O[i])%n]>=v[(-O[i+1])%n]for i in range(n-1))
            orders+=1
record('Lev_signed_multi_interval_orders',signed_models=orders,scopes='C3 up to5 factors; C5 up to4; C7 up to3')

dual=0
for length in range(1,7):
    for values in product(range(4),repeat=length):
        S=sum(values);ps=[0];s=0
        for x in sorted(values,reverse=True):s+=x;ps.append(s)
        for k in range(length+2):
            mk=ps[min(k,length)]
            assert 2*mk==min(k*t2+2*S-sum(min(2*x,t2)for x in values)for t2 in range(8))
        for t2 in range(8):assert 2*S-sum(min(2*x,t2)for x in values)==max(2*ps[k]-k*t2 for k in range(length+1))
        dual+=1
record('clipped_mass_top_sum_duality',integer_lists=dual,thresholds='0,1/2,...,7/2')

def rearr(f,n,sign=1):
    O=[0]+[(sign*v)%n for i in range(1,(n+1)//2)for v in [i,-i]]
    return Counter({x:y for x,y in zip(O,prof(f,n)) if y})
def split(f,n):
    O=sorted(range(n),key=lambda x:(-f[x],x));a=prof(f,n)+[0];tri=Counter();box=Counter()
    for r in range(1,n+1):
        target=tri if r%2 else box
        for x in O[:r]:target[x]+=a[r-1]-a[r]
    return +tri,+box

dec=0
for n in [3,5,7,9]:
    for vv in combinations_with_replacement(range(5),n):
        f=fun(vv[::-1]);a,b=split(f,n)
        assert f==a+b and rearr(a,n,1)==rearr(a,n,-1)
        bp=rearr(b,n,1);bm=rearr(b,n,-1)
        assert all(bp[(x+1)%n]==bm[x]for x in range(n))
        assert all(len(L)%2 for L in levels(a))
        assert all(not len(L)%2 for L in levels(b))
        dec+=1
record('positive_level_parity_split',all_sorted_lists=dec,levels=[3,5,7,9],value_grid=[0,1,2,3,4])

mw=0
for n,bound in [(3,3),(5,2)]:
    fs=[fun(v)for v in product(range(bound+1),repeat=n)]
    arr={tuple(f[x]for x in range(n)):(rearr(f,n),rearr(f,n,-1),*split(f,n))for f in fs}
    O=[0]+[v%n for i in range(1,(n+1)//2)for v in [i,-i]]
    for f,g in product(fs,fs):
        fp,fm,_,_=arr[tuple(f[x]for x in range(n))]
        _,_,gt,gb=arr[tuple(g[x]for x in range(n))]
        R=conv(fp,rearr(gt,n),n)+conv(fm,rearr(gb,n),n)
        u=conv(f,g,n);assert major(u,R)and sum(u.values())==sum(R.values())
        assert all(R[O[i]]>=R[O[i+1]]for i in range(n-1));mw+=1
record('MWW_two_input_target_all_weight_grids',function_pairs=mw,grids='C3 values0..3; C5 values0..2')

weak=0;weakmodels=0
for n in [3,5]:
    fs=[fun(v)for v in product(range(3),repeat=n)]
    selected=[]
    for k in [0,1]:
        F=sorted(fam(n,k),key=len)
        for weights in [(2,)+(0,)*(len(F)-1),(1,)*len(F),(0,)*(len(F)-1)+(1,)]:
            f=Counter()
            for w,A in zip(weights,F):f+=Counter({x:w for x in A})
            selected.append(f)
    for f,g in product(selected,repeat=2):
        target=conv(f,g,n)
        us=[u for u in fs if major(u,f)];vs=[v for v in fs if major(v,g)]
        weakmodels+=1
        for u,v in product(us,vs):assert major(conv(u,v,n),target);weak+=1
record('weak_real_grid_replacements_in_interval_cones',target_pairs=weakmodels,weak_replacement_pairs=weak,interpretation='Integer units can be divided by2 for half-integral masses')

emb=0
sets=[{i-3 for i in range(7)if mask>>i&1}for mask in range(1,128)]
for A,D in product(sets,repeat=2):
    aa={x-min(A)for x in A};dd={x-min(D)for x in D}
    bound=max(max(aa)+max(dd),len(aa)+len(dd)-2)
    p=bound+1
    while not(prime(p)and p%2):p+=1
    z=conv(ind(aa),ind(dd));zp=conv(ind(aa),ind(dd),p)
    assert z==zp
    intervals=conv(ind(range(len(A))),ind(range(len(D))))
    assert intervals==conv(ind(range(len(A))),ind(range(len(D))),p)
    assert major(z,intervals);emb+=1
record('integer_large_prime_embedding',finite_set_pairs=emb,universe=list(range(-3,4)))

lc3=[v for v in product(range(1,4),repeat=3)if v[1]**2>=v[0]*v[2]]
lc2=list(product(range(1,4),repeat=2));sperner=0;families=0
cells=list(product(range(3),range(2)))
for a,b in product(lc3,lc2):
    rank=Counter()
    weights={(i,j):a[i]*b[j]for i,j in cells}
    for (i,j),w in weights.items():rank[i+j]+=w
    ranktop=[0]+partial(rank)
    for mask in range(64):
        S=[c for t,c in enumerate(cells)if mask>>t&1]
        heights={}
        for c in sorted(S,key=sum):heights[c]=1+max([heights[d]for d in heights if d!=c and all(x<=y for x,y in zip(d,c))]or[0])
        k=max(heights.values(),default=0)
        assert sum(weights[c]for c in S)<=ranktop[k];families+=1
    for A,D in product(combinations(range(6),3),combinations(range(6),2)):
        f=Counter(dict(zip(A,a)));g=Counter(dict(zip(D,b)))
        assert major(conv(f,g),rank);sperner+=1
record('weighted_Sperner_gap_removal_and_all_families',log_concave_weight_pairs=len(lc3)*len(lc2),support_pairs=sperner,all_poset_subsets=families,poset='3-by-2 weighted chain product')

comps=[]
for n in range(4,101):
    if prime(n):continue
    d=next(x for x in range(2,n)if n%x==0)
    assert prime(d)and n>=d*d and 2*d-2<n and 3*d-3<n
    f=ind(range(d));h=ind(range(0,n,n//d))
    ff=conv(f,f,n);hh=conv(h,h,n)
    fff=conv(ff,f,n);hhh=conv(hh,h,n)
    assert partial(ff)[1]==2*d-1<partial(hh)[1]==2*d
    assert max(fff.values())<=d*d-1<max(hhh.values())==d*d
    assert hh==Counter({x:d for x in h}) and hhh==Counter({x:d*d for x in h})
    comps.append({'N':n,'least_prime':d,'interval_cube_peak':max(fff.values()),'subgroup_cube_peak':d*d})
record('every_composite_model_up_to100',models=len(comps),values=comps)

# Every displayed arithmetic example, constructed from its actual supports.
assert prof(conv(ind(range(0,4)),ind(range(-1,2))))==[3,3,2,2,1,1]
assert [conv(ind(range(5)),ind(range(4)),7)[x]for x in range(7)]==[2,2,3,4,4,3,2]
E=[ind({x%7 for x in range(-i,i+1)})for i in range(4)]
F=[ind({x%7 for x in range(3-j,5+j)})for j in range(3)]
assert conv(E[1],E[1],7)==E[2]+E[1]+E[0]
assert conv(F[0],F[0],7)==E[1]+E[0]
assert conv(E[1],F[0],7)==F[1]+F[0]
record('displayed_integer_wrap_and_odd_cycle_examples',identities=5)
f=fun([6,1,4,0,3]);fp=rearr(f,5);fm=rearr(f,5,-1);t,b=split(f,5)
tt=rearr(t,5);bb=rearr(b,5)
assert [fp[x]for x in range(5)]==[6,4,1,0,3]
assert [fm[x]for x in range(5)]==[6,3,0,1,4]
assert [tt[x]for x in range(5)]==[4,2,0,0,2]
assert [bb[x]for x in range(5)]==[2,2,1,0,1]
u=conv(f,f,5);R=conv(fp,tt,5)+conv(fm,bb,5)
assert [u[x]for x in range(5)]==[42,36,49,17,52]
assert [R[x]for x in range(5)]==[62,52,25,17,40]
assert partial(u,5)==[52,101,143,179,196]
assert partial(R,5)==[62,114,154,179,196]
record('displayed_five_residue_weighted_example',identities=8)
f=Counter({0:1,3:2,7:1});g=Counter({0:1,5:1})
assert prof(conv(f,g))==[2,2,1,1,1,1]
assert prof(conv(Counter({0:1,1:2,2:1}),Counter({0:1,1:1})))==[3,3,1,1]
f=ind(range(3));h=ind([0,3,6])
assert prof(conv(f,f,9),9)==[3,2,2,1,1,0,0,0,0]
assert [conv(conv(f,f,9),f,9)[x]for x in range(7)]==[1,3,6,7,6,3,1]
assert max(conv(conv(h,h,9),h,9).values())==9
record('displayed_gap_and_C9_examples',identities=5)

src=B/'book/chapters/067_intervals_and_prime_cycles.tex'
out={'unit':'067','status':'PASS','kind':'writer exact finite checks; not an independent audit','source_sha256':sha256(src.read_bytes()).hexdigest(),'script_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),'elapsed_seconds':round(time.time()-START,3),'records':RECORDS}
(B/'book/checks/067_intervals_and_prime_cycles.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(RECORDS),'records',out['elapsed_seconds'],'seconds',flush=True)
