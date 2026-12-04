"""Exact, definitions-based checks for the whole binary-convolution unit.

No source or predecessor certificate is imported. Infinite-rank arguments
are proved in the chapter; these exhaustive finite models challenge the
compression, common-order and exact-label implementations separately.
"""
from pathlib import Path
from itertools import product, combinations
from functools import lru_cache
from collections import Counter
import hashlib, json, time

ROOT=Path(__file__).resolve().parents[2]
MAIN=ROOT/'book/chapters/068_binary_initial_segments.tex'
OUT=Path(__file__).with_suffix('.json')
START=time.monotonic()
records=[]
def record(name,**kw):
    records.append(dict(name=name,status='PASS',**kw))
    print(name,'PASS',flush=True)

def points(mask,q):return tuple(x for x in range(q) if mask>>x&1)
def mask(xs):return sum(1<<x for x in xs)
def prefix(a):return (1<<a)-1
def translate(a,t,q):return mask(x^t for x in points(a,q))
def conv(f,g):
    q=len(f);z=[0]*q
    for x,a in enumerate(f):
        if a:
            for y,c in enumerate(g):
                if c:z[x^y]+=a*c
    return tuple(z)
def iconv(a,b,q):
    z=[0]*q
    for x in points(a,q):
        for y in points(b,q):z[x^y]+=1
    return tuple(z)
def partial(f):
    ans=[];s=0
    for x in sorted(f,reverse=True):s+=x;ans.append(s)
    return tuple(ans)
def majorized(f,g):return all(a<=b for a,b in zip(partial(f),partial(g)))
def decreasing(f):return all(f[i]>=f[i+1] for i in range(len(f)-1))
def compressed(a,w,q):
    j=1<<(w.bit_length()-1);z=a
    for h in range(q):
        if not h&j and not a>>h&1 and a>>(h^w)&1:
            z^=(1<<h)|(1<<(h^w))
    return z
def weight(a,q):return sum(points(a,q))
def indicator(a,q):return tuple(int(a>>x&1) for x in range(q))

# Binary order really is vector addition, and the flag recursion determines
# the intended prefixes at every cardinality, including both endpoints.
models=recursions=0
for n in range(9):
    q=1<<n
    for x in range(q):
        digits=tuple((x>>j)&1 for j in range(n))
        assert sum(d<<j for j,d in enumerate(digits))==x
    for j in range(n):
        for r in range((1<<j)+1):
            assert prefix((1<<j)+r)==prefix(1<<j)|translate(prefix(r),1<<j,q)
            recursions+=1
    assert len({prefix(a) for a in range(q+1)})==q+1
    models+=1
record('binary_order_flag_and_every_prefix_recursion',ranks=list(range(9)),models=models,recursions=recursions)

# Test every set and every direction through dimension four.  Compression
# must preserve size, move only downward and have exactly the stated fixed sets.
directions=sets=0
for n in range(5):
    q=1<<n;fixed=[]
    for a in range(1<<q):
        allfixed=True
        for w in range(1,q):
            c=compressed(a,w,q);directions+=1
            assert c.bit_count()==a.bit_count()
            assert weight(c,q)<=weight(a,q)
            assert (c==a)==(weight(c,q)==weight(a,q))
            assert compressed(c,w,q)==c
            allfixed &= c==a
        if allfixed:fixed.append(a)
        sets+=1
    assert set(fixed)=={prefix(a) for a in range(q+1)}
record('all_compressions_and_common_fixed_points',ranks=list(range(5)),sets=sets,set_direction_cases=directions)

# One-dimensional fibre inequality, all empty/full/singleton cases and
# arbitrarily many factors in the proof, with exhaustive finite lengths here.
fibre_cases=0
for s in range(2,8):
    for xs in product(range(4),repeat=s):
        f=(1,0);g=(1,0)
        for a in xs:
            f=conv(f,indicator(a,2));g=conv(g,indicator(prefix(a.bit_count()),2))
        assert f[0]<=g[0]
        if any(a==0 for a in xs):assert f[0]==g[0]==0
        elif any(a==3 for a in xs):assert f[0]==g[0]
        else:assert g[0]==1 and f[0] in (0,1)
        fibre_cases+=1
record('all_two_point_fibre_patterns',factor_counts=list(range(2,8)),tuples=fibre_cases)

# Complete rank-two triple and quadruple compression, as actual zero-sum
# tuple counts.  Quadruples use independently enumerated pair sums.
q=4;C={(w,a):compressed(a,w,q) for w in range(1,q) for a in range(1<<q)}
R={(a,b):iconv(a,b,q) for a in range(1<<q) for b in range(1<<q)}
triple_cases=quad_cases=0
for a,b,d in product(range(1<<q),repeat=3):
    z=sum(R[a,b][x] for x in points(d,q))
    for w in range(1,q):
        z1=sum(R[C[w,a],C[w,b]][x] for x in points(C[w,d],q))
        assert z<=z1;triple_cases+=1
for a,b,c,d in product(range(1<<q),repeat=4):
    z=sum(x*y for x,y in zip(R[a,b],R[c,d]))
    for w in range(1,q):
        z1=sum(x*y for x,y in zip(R[C[w,a],C[w,b]],R[C[w,c],C[w,d]]))
        assert z<=z1;quad_cases+=1
record('all_rank_two_tested_triple_and_quadruple_compressions',triple_direction_cases=triple_cases,quadruple_direction_cases=quad_cases)

# Independently check the fibre decomposition itself, not just its inequality.
fibre_identities=0
for w in range(1,8):
    L=[h for h in range(8) if not h&(1<<(w.bit_length()-1))]
    for a in range(256):
        for b in (0,1,3,7,15,51,85,129,170,204,240,255):
            for d in (0,1,3,7,15,85,170,255):
                direct=sum(iconv(a,b,8)[x] for x in points(d,8));split=0
                for h in L:
                    for k in L:
                        ell=h^k
                        fibres=[]
                        for E,base in [(a,h),(b,k),(d,ell)]:
                            fibres.append(((E>>base)&1)|(((E>>(base^w))&1)<<1))
                        u=conv(indicator(fibres[0],2),indicator(fibres[1],2))
                        split+=sum(u[x] for x in points(fibres[2],2))
                assert direct==split;fibre_identities+=1
record('rank_three_direct_sum_fibre_identity',identities=fibre_identities)

# Complete indicator pair majorization through eight points, and the
# source's stronger setwise test for all three-factor models on four points.
pair_cases=0
for n in range(4):
    q=1<<n
    targets={(a,b):iconv(prefix(a),prefix(b),q) for a in range(q+1) for b in range(q+1)}
    for a in range(1<<q):
        for c in range(1<<q):
            u=iconv(a,c,q);v=targets[a.bit_count(),c.bit_count()]
            assert majorized(u,v) and sum(u)==sum(v)
            pair_cases+=1
q=4;three_cases=tested_cases=0
for a,b,c in product(range(16),repeat=3):
    u=conv(R[a,b],indicator(c,q))
    v=conv(iconv(prefix(a.bit_count()),prefix(b.bit_count()),q),indicator(prefix(c.bit_count()),q))
    assert majorized(u,v)
    for d in range(16):
        assert sum(u[x] for x in points(d,q))<=sum(v[:d.bit_count()]);tested_cases+=1
    three_cases+=1
record('complete_indicator_majorization_and_tested_three_factor_models',pair_cases=pair_cases,three_factor_cases=three_cases,all_testing_sets=tested_cases)

# Common output order across all initial sizes at larger ranks, and products
# of up to six factors at small rank.  No monotonicity shortcut computes them.
ordered_pairs=ordered_multi=0
for n in range(7):
    q=1<<n
    for a,b in product(range(q+1),repeat=2):
        u=iconv(prefix(a),prefix(b),q)
        assert decreasing(u) and sum(u)==a*b
        assert all(mask(x for x,z in enumerate(u) if z>=k)==prefix(sum(z>=k for z in u)) for k in set(u) if k>0)
        ordered_pairs+=1
for r in range(1,7):
    for sizes in product(range(5),repeat=r):
        u=(1,0,0,0)
        for a in sizes:u=conv(u,indicator(prefix(a),4))
        assert decreasing(u);ordered_multi+=1
record('all_prefix_product_orders_and_positive_levels',ranks=list(range(7)),pair_models=ordered_pairs,factor_counts=list(range(1,7)),several_factor_models=ordered_multi)

# Final-segment parity and arbitrary input translations are direct products.
final_cases=translation_cases=0
for r in range(1,5):
    for sizes in product(range(5),repeat=r):
        base=(1,0,0,0)
        for a in sizes:base=conv(base,indicator(prefix(a),4))
        for signs in product(range(2),repeat=r):
            u=(1,0,0,0)
            for a,s in zip(sizes,signs):u=conv(u,indicator(translate(prefix(a),3*s,4),4))
            shift=3*(sum(signs)%2)
            assert u==tuple(base[x^shift] for x in range(4));final_cases+=1
for a,b,t,s in product(range(9),range(9),range(8),range(8)):
    u=iconv(translate(prefix(a),t,8),translate(prefix(b),s,8),8)
    v=iconv(prefix(a),prefix(b),8)
    assert u==tuple(v[x^t^s] for x in range(8));translation_cases+=1
record('final_segment_parity_and_arbitrary_translations',final_segment_models=final_cases,translated_pairs=translation_cases)

# All invertible changes of three-dimensional basis transport the product.
bases=[]
for cols in product(range(1,8),repeat=3):
    image=tuple((cols[0] if x&1 else 0)^(cols[1] if x&2 else 0)^(cols[2] if x&4 else 0) for x in range(8))
    if len(set(image))==8:bases.append(image)
assert len(bases)==168
basis_cases=0
for image in bases:
    for a,b in product(range(9),repeat=2):
        u=iconv(mask(image[x] for x in range(a)),mask(image[x] for x in range(b)),8)
        v=iconv(prefix(a),prefix(b),8)
        assert tuple(u[image[x]] for x in range(8))==v;basis_cases+=1
record('all_GL3_changes_of_basis',bases=168,prefix_product_models=basis_cases)

# Layer expansions and all equimeasurable functional comparisons on a full
# value grid.  Sorting is used only to construct the proposed competitor.
functional_cases=0
functions=list(product(range(4),repeat=4))
for f in functions:
    fsharp=tuple(sorted(f,reverse=True));layers=[]
    for m in range(1,5):layers.append(fsharp[m-1]-(fsharp[m] if m<4 else 0))
    assert tuple(sum(layers[m-1] for m in range(1,5) if x<m) for x in range(4))==fsharp
    for g in functions:
        u=conv(f,g);v=conv(fsharp,tuple(sorted(g,reverse=True)))
        assert majorized(u,v) and sum(u)==sum(v) and decreasing(v)
        functional_cases+=1
record('full_function_value_grid',values=[0,1,2,3],grid_functions=256,ordered_pairs=functional_cases)

# Genuine weak replacements include lower mass, zeros, and half-integral
# coordinates.  Scaling by two makes every comparison exactly integral.
weak_cases=0
f=(6,4,2,0);g=(4,2,2,0);bound=conv(f,g)
Fs=[a for a in product(range(7),repeat=4) if majorized(a,f)]
Gs=[a for a in product(range(5),repeat=4) if majorized(a,g)]
for F in Fs:
    for G in Gs:
        assert majorized(conv(F,G),bound);weak_cases+=1
assert any(sum(F)<sum(f) for F in Fs) and any(any(x%2 for x in F) for F in Fs)
record('all_half_integral_weak_replacements_of_worked_targets',left_replacements=len(Fs),right_replacements=len(Gs),pairs=weak_cases,scale=2)

# Exact all-label construction.  Families and convolution are generated
# directly from group elements; only the proof, not this test, supplies all n.
label_counts=[];reflection=covariance=alignment=generator_products=cancellations=0
for n in range(5):
    q=1<<n;full=(1<<q)-1;labels=list(product(range(q),repeat=2))
    families={(g,t):tuple(translate(prefix(m),t,q) for m in range(1,q+1)) if not g else (full,) for g,t in labels}
    assert len(labels)==q*q
    assert {a for a in labels if a[0]==0}=={(0,u) for u in range(q)}
    assert {a[0] for a in labels}==set(range(q))
    assert {E.bit_count() for F in families.values() for E in F}==set(range(1,q+1))
    def comparable(A,B):return A&B==A or A&B==B
    @lru_cache(None)
    def output(A,B):return iconv(A,B,q)
    for (g,t),F in families.items():
        assert F and all(E for E in F) and full in F
        assert all(comparable(A,B) for A in F for B in F)
        for E in F:
            assert translate(E,g,q)==E;reflection+=1
        for u in range(q):
            assert tuple(translate(E,u,q) for E in F)==families[g,t^u];covariance+=1
    for (g,t),(h,s) in product(labels,repeat=2):
        F=families[g,t];H=families[h,s];target=families[g^h,t^s]
        aligned=tuple(translate(E,t^s,q) for E in H)
        assert all(comparable(A,B) for A in F for B in aligned);alignment+=1
        for A,B in product(F,H):
            u=output(A,B)
            levels={mask(x for x,z in enumerate(u) if z>=k) for k in set(u) if k>0}
            assert levels<=set(target)
            assert sum(u)==A.bit_count()*B.bit_count()
            generator_products+=1
            if g and h and g==h:
                assert u==(q,)*q and full in target;cancellations+=1
    label_counts.append({'rank':n,'group_order':q,'labels':len(labels),'kernel_order':q})
record('all_exact_core_labels_and_all_generator_products',models=label_counts,reflection_tests=reflection,covariance_tests=covariance,alignment_pairs=alignment,generator_products=generator_products,nonzero_cancellation_products=cancellations)

# Reconstruct every printed step rather than accepting a table of expected
# counts as its own test.  The first changing direction is chosen afresh.
A,B,D=map(mask,[(1,2,7),(0,4,6),(3,5)])
path=[]
while True:
    path.append({'sets':[list(points(E,8)) for E in (A,B,D)],'weight':sum(weight(E,8) for E in (A,B,D)),
                 'tested':sum(iconv(A,B,8)[x] for x in points(D,8))})
    w=next((w for w in range(1,8) if any(compressed(E,w,8)!=E for E in (A,B,D))),None)
    if w is None:break
    A,B,D=(compressed(E,w,8) for E in (A,B,D))
    path[-1]['next_direction']=w
assert [p['weight'] for p in path]==[28,24,20,18,14,11,7]
assert [p['tested'] for p in path]==[2,4,5,5,5,5,5]
assert [p.get('next_direction') for p in path[:-1]]==[1,2,3,4,5,6]
assert (A,B,D)==(prefix(3),prefix(3),prefix(2))
assert sum(iconv(mask([1]),mask([0]),2)[x] for x in [1])==1
assert sum(iconv(mask([0]),mask([0]),2)[x] for x in [1])==0
assert sum(iconv(mask([0]),mask([0]),2)[x] for x in [0])==1
record('complete_compression_path_and_testing_set_control',path=path,steps=6)

p=(4,2,1,0);q0=(3,1,1,0);out=conv(p,q0)
assert out==(15,10,7,3)
assert out==tuple(5*(x<1)+3*(x<2)+4*(x<3)+3 for x in range(4))
assert conv(tuple(p[x^1] for x in range(4)),tuple(q0[x^2] for x in range(4)))==(3,7,10,15)
competitor=conv((4,1,2,0),(3,1,0,1))
assert competitor==(13,9,7,6)
assert partial(competitor)==(13,22,29,35) and partial(out)==(15,25,32,35)
assert conv((1,)*4,(1,)*4)==(4,)*4
assert conv((2,)*4,(3,)*4)==(24,)*4
assert conv(tuple(p[x^1] for x in range(4)),(2,)*4)==(14,)*4
assert (1^1,2^3)==(0,1) and (0^2,1^3)==(2,2)
record('all_weighted_four_point_and_label_examples',identities=11,target_profile=list(out),competing_profile=list(competitor))

data={'unit':'068','writer':'/root/quadratic_writer','date':'2026-12-04','status':'PASS',
      'source_sha256':hashlib.sha256(MAIN.read_bytes()).hexdigest(),
      'certificate_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'record_count':len(records),'seconds':round(time.monotonic()-START,3),'records':records,
      'scope':'Exact finite checks from definitions. General-rank and real-coefficient proofs are supplied in the chapter; source reading and manual coverage have separate receipts.'}
OUT.write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'record_count':len(records),'seconds':data['seconds'],'status':'PASS'},indent=2))
