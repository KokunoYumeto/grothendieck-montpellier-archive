#!/usr/bin/env python3
"""Fresh root reconstruction for unit068; no writer/source certificate imports."""
from itertools import product, permutations
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

records=[]
def record(name,**data):
    row={'record':name,'status':'PASS',**data};records.append(row);print(json.dumps(row),flush=True)
def indicator(mask,q): return tuple((mask>>x)&1 for x in range(q))
def prefix(m): return (1<<m)-1
def convolution(a,b):
    q=len(a)
    return tuple(sum(a[x]*b[x^z] for x in range(q)) for z in range(q))
def partials(a):
    s=0;out=[]
    for x in sorted(a,reverse=True): s+=x;out.append(s)
    return tuple(out)
def weak(a,b): return all(x<=y for x,y in zip(partials(a),partials(b)))
def translate(a,t): return tuple(a[x^t] for x in range(len(a)))
def cmask(mask,w,q):
    bit=1<<(w.bit_length()-1);out=0
    for h in range(q):
        if h&bit: continue
        n=((mask>>h)&1)+((mask>>(h^w))&1)
        if n: out|=1<<h
        if n==2: out|=1<<(h^w)
    return out
def weight(mask,q): return sum(x for x in range(q) if (mask>>x)&1)
def fibre(mask,h,w): return ((mask>>h)&1) | (((mask>>(h^w))&1)<<1)
def zero_count(masks,q):
    z=(1,)+(0,)*(q-1)
    for a in masks: z=convolution(z,indicator(a,q))
    return z[0]

# Integer indexing, subgroup flags and all rank-three basis changes.
flagcases=0
for n in range(9):
    q=1<<n
    for j in range(n+1):
        H=set(range(1<<j))
        assert all(x^y in H for x in H for y in H)
        if j<n:
            for r in range((1<<j)+1):
                assert set(range((1<<j)+r))==H|{(1<<j)^x for x in range(r)}
                flagcases+=1
basis_maps=[]
for b in product(range(1,8),repeat=3):
    f=tuple((b[0] if x&1 else 0)^(b[1] if x&2 else 0)^(b[2] if x&4 else 0) for x in range(8))
    if len(set(f))==8: basis_maps.append(f)
assert len(basis_maps)==168
basisproducts=0
for f in basis_maps:
    for m in range(9):
        for k in range(9):
            a=indicator(prefix(m),8);b=indicator(prefix(k),8)
            ap=[0]*8;bp=[0]*8
            for x in range(8): ap[f[x]]=a[x];bp[f[x]]=b[x]
            c=convolution(a,b);cp=convolution(ap,bp)
            assert all(cp[f[x]]==c[x] for x in range(8));basisproducts+=1
record('index_flags_and_change_of_basis',recursive_flags=flagcases,invertible_rank_three_bases=len(basis_maps),transported_products=basisproducts)

# Empty/full/singleton cases without identifying the tuple sum with cardinality.
smalltuples=0
for k in range(2,9):
    for masks in product(range(4),repeat=k):
        z=zero_count(masks,2)
        pm=tuple(prefix(m.bit_count()) for m in masks)
        assert z<=zero_count(pm,2);smalltuples+=1
record('two_point_zero_sum_comparison',factor_range=[2,8],tuples=smalltuples)

dircases=0;fixedsets=0;gaps=0
for n in range(1,5):
    q=1<<n
    for w in range(1,q):
        bit=1<<(w.bit_length()-1);L=[h for h in range(q) if not h&bit]
        assert len({h^(e*w) for h in L for e in range(2)})==q
        assert all(h< h^w for h in L)
        assert all(x^y in L for x in L for y in L)
    for mask in range(1<<q):
        fixed=True
        W=weight(mask,q)
        for w in range(1,q):
            c=cmask(mask,w,q);dircases+=1
            assert c.bit_count()==mask.bit_count() and cmask(c,w,q)==c
            assert weight(c,q)<=W
            if c!=mask: assert weight(c,q)<W;fixed=False
        assert fixed==(mask==prefix(mask.bit_count()));fixedsets+=fixed
        if not fixed:
            x=next(x for x in range(q) if (mask>>x)&1 and any(not (mask>>y)&1 for y in range(x)))
            y=next(y for y in range(x) if not (mask>>y)&1)
            assert cmask(mask,x^y,q)!=mask;gaps+=1
record('all_small_compressions_and_gap_directions',ranks=[1,4],directions=dircases,common_fixed_sets=fixedsets,nonprefix_gap_witnesses=gaps)

q=4;vectors=[indicator(m,q) for m in range(1<<q)]
pairconv={(a,b):convolution(vectors[a],vectors[b]) for a in range(16) for b in range(16)}
z2={(a,b,c):zero_count((a,b,c),2) for a,b,c in product(range(4),repeat=3)}
fibrechecks=0;testchecks=0
for w in range(1,4):
    bit=1<<(w.bit_length()-1);L=[h for h in range(4) if not h&bit]
    compressed=[cmask(a,w,q) for a in range(16)]
    fs={(a,h):fibre(a,h,w) for a in range(16) for h in L}
    for a,b,d in product(range(16),repeat=3):
        orig=sum(pairconv[a,b][x] for x in range(4) if (d>>x)&1)
        rhs=sum(z2[fs[a,h],fs[b,k],fs[d,h^k]] for h in L for k in L)
        assert orig==rhs;fibrechecks+=1
        after=sum(pairconv[compressed[a],compressed[b]][x] for x in range(4) if (compressed[d]>>x)&1)
        assert orig<=after;testchecks+=1
assert zero_count((2,1,2),2)==1
assert zero_count((1,1,2),2)==0
assert zero_count((1,1,1),2)==1
record('direct_sum_fibres_and_moving_test_set',fibre_identities=fibrechecks,tested_inequalities=testchecks,input_only_countercontrol=[1,0,1])

termination=0;steps=0
for initial in product(range(16),repeat=3):
    state=initial;seen=set()
    while True:
        assert state not in seen;seen.add(state)
        changed=None
        for w in range(1,4):
            nxt=tuple(cmask(a,w,4) for a in state)
            if nxt!=state: changed=(w,nxt);break
        if changed is None: break
        nxt=changed[1]
        assert sum(weight(a,4) for a in nxt)<sum(weight(a,4) for a in state)
        assert zero_count(state,4)<=zero_count(nxt,4)
        state=nxt;steps+=1
    assert state==tuple(prefix(a.bit_count()) for a in initial);termination+=1
record('simultaneous_integer_weight_termination',all_rank_two_triples=termination,strict_steps=steps)

setpairs=0;settriples=0
for n in range(4):
    q=1<<n;v=[indicator(m,q) for m in range(1<<q)]
    targets={(i,j):convolution(indicator(prefix(i),q),indicator(prefix(j),q)) for i in range(q+1) for j in range(q+1)}
    for a,b in product(range(1<<q),repeat=2):
        out=convolution(v[a],v[b]);tar=targets[a.bit_count(),b.bit_count()]
        assert weak(out,tar) and sum(out)==sum(tar);setpairs+=1
for a,b,c in product(range(16),repeat=3):
    out=convolution(pairconv[a,b],vectors[c])
    tar=convolution(convolution(vectors[prefix(a.bit_count())],vectors[prefix(b.bit_count())]),vectors[prefix(c.bit_count())])
    assert weak(out,tar) and sum(out)==sum(tar);settriples+=1
record('indicator_majorization_all_small_sets',pair_ranks=[0,3],pairs=setpairs,rank_two_triples=settriples)

monotone=0;finalparity=0
for n in range(6):
    q=1<<n
    for a,b in product(range(q+1),repeat=2):
        out=convolution(indicator(prefix(a),q),indicator(prefix(b),q))
        assert all(out[i]>=out[i+1] for i in range(q-1));monotone+=1
        for parity in (0,1):
            shifted=translate(out,(q-1) if parity else 0)
            assert shifted==(out[::-1] if parity else out);finalparity+=1
q=16
for a,b,c in product(range(q+1),repeat=3):
    out=convolution(convolution(indicator(prefix(a),q),indicator(prefix(b),q)),indicator(prefix(c),q))
    assert all(out[i]>=out[i+1] for i in range(q-1));monotone+=1
record('common_prefix_order_and_final_parity',prefix_products=monotone,final_segment_parity_checks=finalparity)

functions=list(product(range(3),repeat=4));functional=0;layerchecks=0
for f in functions:
    fs=tuple(sorted(f,reverse=True));jumps=tuple(fs[i]-(fs[i+1] if i<3 else 0) for i in range(4))
    assert all(c>=0 for c in jumps)
    reconstructed=tuple(sum(jumps[m-1] for m in range(1,5) if x<m) for x in range(4))
    assert reconstructed==fs;layerchecks+=1
    for g in functions:
        gs=tuple(sorted(g,reverse=True));out=convolution(f,g);tar=convolution(fs,gs)
        assert weak(out,tar) and sum(out)==sum(tar);functional+=1
trifunctions=list(product(range(3),repeat=2));functiontriples=0
for f,g,h in product(trifunctions,repeat=3):
    out=convolution(convolution(f,g),h)
    tar=convolution(convolution(tuple(sorted(f,reverse=True)),tuple(sorted(g,reverse=True))),tuple(sorted(h,reverse=True)))
    assert weak(out,tar) and sum(out)==sum(tar);functiontriples+=1
record('positive_function_layers_and_products',rank_two_layers=layerchecks,rank_two_pairs=functional,rank_one_triples=functiontriples,normalization='arbitrary nonnegative masses; integer numerators also represent half-integral inputs')

p=(8,4,2,0);r=(6,2,2,0);target=convolution(p,r)
grid=list(product(range(5),repeat=4));P=[f for f in grid if weak(f,p)];R=[g for g in grid if weak(g,r)]
weakchecks=0;strictmass=0
for f in P:
    for g in R:
        out=convolution(f,g);assert weak(out,target);weakchecks+=1
        strictmass+=(sum(f)<sum(p) or sum(g)<sum(r))
record('half_integral_weak_replacements',p_numerators=list(p),q_numerators=list(r),denominator=2,p_vectors=len(P),q_vectors=len(R),ordered_pairs=weakchecks,strict_mass_pairs=strictmass)

labels=0;generatorproducts=0;cancellations=0;alignments=0;covariance=0;reflection=0;kernelorders=[]
for n in range(4):
    q=1<<n;V=tuple(range(q));labs=list(product(V,repeat=2));J=(1,)*q
    fam={(g,t):tuple(translate(indicator(prefix(m),q),t) for m in range(1,q+1)) if g==0 else (J,) for g,t in labs}
    assert {g for g,t in labs}==set(V)
    kernel=[(g,t) for g,t in labs if g==0]
    assert kernel==[(0,t) for t in V];kernelorders.append(len(kernel));labels+=len(labs)
    for g,t in labs:
        F=fam[g,t]
        assert F and J in F
        for a in F: assert translate(a,g)==a;reflection+=1
        for u in V:
            assert fam[g,t^u]==tuple(translate(a,u) for a in F);covariance+=1
        for h,s in labs:
            second=tuple(translate(b,t^s) for b in fam[h,s])
            supports=[{x for x,v in enumerate(a) if v} for a in F+second]
            assert all(A<=B or B<=A for A in supports for B in supports);alignments+=1
            for a in F:
                for b in fam[h,s]:
                    out=convolution(a,b);u=t^s;ordered=tuple(out[x^u] for x in V)
                    if (g^h)==0:
                        assert all(ordered[x]>=ordered[x+1] for x in range(q-1))
                        jumps=tuple(ordered[x]-(ordered[x+1] if x+1<q else 0) for x in V)
                        assert all(c>=0 for c in jumps)
                        assert all(out[z]==sum(jumps[m-1]*fam[0,u][m-1][z] for m in range(1,q+1)) for z in V)
                    else: assert len(set(out))==1
                    if g and h and g==h:
                        assert out==(q,)*q;cancellations+=1
                    generatorproducts+=1
record('complete_labelled_core_and_exact_kernel',ranks=[0,3],label_types=labels,generator_products=generatorproducts,nonzero_reflection_cancellations=cancellations,aligned_label_pairs=alignments,covariance_identities=covariance,reflection_checks=reflection,kernel_orders=kernelorders)

scalarchecks=0
for a,b in product(range(9),repeat=2):
    for x in range(a+1):
        for y in range(b+1): assert x*y<=a*b;scalarchecks+=1
record('rank_zero_scalar_system',weak_scalar_comparisons=scalarchecks)

p=(4,2,1,0);q=(3,1,1,0);out=convolution(p,q)
assert out==(15,10,7,3) and sum(out)==35
assert out==tuple(5*(x<1)+3*(x<2)+4*(x<3)+3 for x in range(4))
assert convolution(translate(p,1),translate(q,2))==(3,7,10,15)
competitor=convolution((4,1,2,0),(3,1,0,1))
assert competitor==(13,9,7,6)
assert partials(competitor)==(13,22,29,35) and partials(out)==(15,25,32,35)
assert convolution((2,)*4,(3,)*4)==(24,)*4
assert convolution(translate(p,1),(2,)*4)==(14,)*4
chains=[tuple(frozenset(x^t for x in range(m)) for m in range(1,5)) for t in range(4)]
assert chains==[
 (frozenset({0}),frozenset({0,1}),frozenset({0,1,2}),frozenset(range(4))),
 (frozenset({1}),frozenset({0,1}),frozenset({0,1,3}),frozenset(range(4))),
 (frozenset({2}),frozenset({2,3}),frozenset({0,2,3}),frozenset(range(4))),
 (frozenset({3}),frozenset({2,3}),frozenset({1,2,3}),frozenset(range(4)))]
assert (1^1,2^3)==(0,1)
record('displayed_four_point_families_and_weights',rich_chains=4,constant_only_families=12,weighted_profile=list(out),competitor_profile=list(competitor),target_partial_sums=list(partials(out)),competitor_partial_sums=list(partials(competitor)))

sets=[{1,2,7},{0,4,6},{3,5}]
state=tuple(sum(1<<x for x in S) for S in sets)
expected=[(None,({1,2,7},{0,4,6},{3,5}),28,2),(1,({0,2,6},{0,4,6},{2,4}),24,4),(2,({0,2,4},{0,4,6},{0,4}),20,5),(3,({0,1,4},{0,4,5},{0,4}),18,5),(4,({0,1,4},{0,1,4},{0,4}),14,5),(5,({0,1,4},{0,1,4},{0,1}),11,5),(6,({0,1,2},{0,1,2},{0,1}),7,5)]
for w,ss,W,T in expected:
    if w is not None:
        first=next(v for v in range(1,8) if tuple(cmask(m,v,8) for m in state)!=state)
        assert first==w;state=tuple(cmask(m,w,8) for m in state)
    assert tuple({x for x in range(8) if m>>x&1} for m in state)==ss
    assert sum(weight(m,8) for m in state)==W and zero_count(state,8)==T
record('displayed_eight_point_compression_path',states=7,directions=[1,2,3,4,5,6],weights=[x[2] for x in expected],tested_counts=[x[3] for x in expected])

chapter=Path('book/chapters/068_binary_initial_segments.tex')
result={'unit':'068','reviewer':'root; fresh independent reconstruction without writer imports','completed_utc':datetime.now(timezone.utc).isoformat(),'source_sha256':sha256(chapter.read_bytes()).hexdigest(),'records':records,'record_count':len(records),'status':'PASS','scope':'Finite exact controls support, but do not replace, the complete general proof and actual source consultation.'}
Path('book/checks/068_root_computations.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(records)}))
