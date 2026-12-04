"""Fresh independent 066 checks; no writer/source program is imported."""
from pathlib import Path
from itertools import product, permutations, combinations
from fractions import Fraction
import hashlib,json
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
records=[]
def note(name,**data):records.append(dict(name=name,outcome='PASS',**data))

def group(name,els,law):
    index={x:i for i,x in enumerate(els)}
    tab=np.array([[index[law(a,b)] for b in els] for a in els],dtype=np.int16)
    n=len(els)
    assert np.array_equal(tab[0],np.arange(n)) and np.array_equal(tab[:,0],np.arange(n))
    inv=np.array([next(j for j in range(n) if tab[i,j]==tab[j,i]==0) for i in range(n)])
    for i,j,k in product(range(n),repeat=3):assert tab[tab[i,j],k]==tab[i,tab[j,k]]
    return dict(name=name,els=els,tab=tab,inv=inv,n=n)

groups=[group(f'C{n}',list(range(n)),lambda a,b,n=n:(a+b)%n) for n in range(1,9)]
groups += [group('C2xC2',list(range(4)),lambda a,b:a^b),
           group('C2xC2xC2',list(range(8)),lambda a,b:a^b),
           group('C4xC2',list(product(range(4),range(2))),lambda a,b:((a[0]+b[0])%4,(a[1]+b[1])%2))]
def dihedral(m):return group(f'D{2*m}',list(product(range(m),range(2))),lambda a,b:((a[0]+(-1)**a[1]*b[0])%m,(a[1]+b[1])%2))
groups.append(dihedral(4))
def qmul(a,b):
    sa,aa=divmod(a,4);sb,bb=divmod(b,4);sign=sa^sb
    if not aa:return 4*sign+bb
    if not bb:return 4*sign+aa
    if aa==bb:return 4*(sign^1)
    cc=6-aa-bb
    if (aa,bb) not in ((1,2),(2,3),(3,1)):sign^=1
    return 4*sign+cc
groups.append(group('Q8',list(range(8)),qmul))
perms=list(permutations(range(3)))
S3=group('S3',perms,lambda a,b:tuple(a[b[i]] for i in range(3)))
groups.append(S3)

def convolution(g,f,h):
    out=[0]*g['n']
    for i,fi in enumerate(f):
        for j,hj in enumerate(h):out[int(g['tab'][i,j])]+=fi*hj
    return tuple(out)
def profile(f):return tuple(sorted(f,reverse=True))
def partial(f):return tuple(np.cumsum(profile(f),dtype=np.int64))
def delta(n,i,c=1):return tuple(c if j==i else 0 for j in range(n))

all_pairs=0;co_two=0;stored={}
for g in groups:
    n=g['n'];M=1<<n
    bits=np.array([[(a>>i)&1 for i in range(n)] for a in range(M)],dtype=np.int16)
    size=bits.sum(1);comp=np.arange(M-1,-1,-1)
    counts=np.zeros((M,M,n),dtype=np.int16)
    for A in range(1,M):
        bit=A&-A;i=bit.bit_length()-1
        counts[A]=counts[A-bit]+bits[:,g['tab'][g['inv'][i],:]]
    sums=np.concatenate([np.zeros((M,M,1),dtype=np.int32),
                         np.cumsum(np.sort(counts,axis=2)[:,:,::-1],axis=2,dtype=np.int32)],axis=2)
    assert np.array_equal(counts[comp],size[None,:,None]-counts)
    assert np.array_equal(counts[:,comp],size[:,None,None]-counts)
    assert np.array_equal(counts[comp][:,comp],n-size[:,None,None]-size[None,:,None]+counts)
    mass=size[:,None]*size[None,:]
    for k in range(n+1):
        assert np.array_equal(sums[comp,:,k],k*size[None,:]-mass+sums[:,:,n-k])
        assert np.array_equal(sums[:,comp,k],k*size[:,None]-mass+sums[:,:,n-k])
    bounds=np.zeros((n+1,n+1,n+1),dtype=np.int32)
    for a,b in product(range(n+1),repeat=2):
        bounds[a,b]=sums[size==a][:,size==b,:].max((0,1))
    extremal=np.all(sums==bounds[size[:,None],size[None,:]],axis=2)
    assert np.array_equal(extremal,extremal[comp])
    assert np.array_equal(extremal,extremal[:,comp])
    assert np.array_equal(extremal,extremal[comp][:,comp])
    for i,j in product(range(n),repeat=2):
        A=(M-1)^(1<<i);B=(M-1)^(1<<j)
        assert extremal[A,B]
        expected=[n-2]*n;expected[g['tab'][i,j]]+=1
        assert tuple(counts[A,B])==tuple(expected)
    for A in range(M):
        m=int(size[A])
        for i,j in combinations(range(n),2):
            B=(1<<i)|(1<<j);r=int(np.count_nonzero(counts[A,B]==2))
            if m>=2:
                expected=(m,)*(n-2*m+r)+(m-1,)*(2*m-2*r)+(m-2,)*r
                assert profile(counts[A,comp[B]])==expected
                assert sum(expected)==m*(n-2)
            assert extremal[A,B]==extremal[A,comp[B]]
            co_two+=1
    all_pairs+=M*M
    note('complete indicator and complement comparison '+g['name'],order=n,ordered_pairs=M*M,
         extremal_pairs=int(extremal.sum()),all_partial_sum_endpoints=True)
    if g['name'] in ('C2xC2xC2','C6','S3'):stored[g['name']]=(g,counts,sums,extremal)

g,counts,sums,E=stored['C2xC2xC2'];size=np.array([i.bit_count() for i in range(256)])
triple=np.where(size==3)[0];five=np.where(size==5)[0]
assert np.all(np.sum(counts[triple][:,triple]==3,axis=2)<=1)
triple_bounds=np.array([0,3,5,7,9,9,9,9,9])
five_bounds=np.array([0,3,6,9,12,13,14,15,15])
assert np.all(sums[triple][:,triple]<=triple_bounds)
assert np.all(sums[triple][:,five]<=five_bounds)
H=(0,1,2,3);A=(0,1,2);B=H+(4,)
am=sum(1<<i for i in A);bm=sum(1<<i for i in B)
assert tuple(counts[am,bm])==(3,3,3,3,1,1,1,0) and E[am,bm]
note('binary three-by-three and three-by-five full envelopes',triple_pairs=len(triple)**2,three_five_pairs=len(triple)*len(five))

g,counts,sums,E=stored['C6']
mask=lambda xs:sum(1<<i for i in xs)
assert profile(counts[mask((0,2,4)),63^mask((0,2))])==(3,3,3,1,1,1)
assert profile(counts[mask((0,1,3)),63^mask((0,3))])==(3,3,2,2,1,1)
note('displayed C6 transported strict gap',first_three=9,second_three=8)

# Lists are constructed independently of the indicator computation.
lists=list(product(range(4),repeat=4));comparisons=0
for u in lists:
    c=3;M=sum(u);ps=(0,)+partial(u)
    assert (0,)+partial(tuple(c-x for x in u))==tuple(k*c-M+ps[4-k] for k in range(5))
    for v in lists:
        if sum(v)!=M:continue
        dom=all(a<=b for a,b in zip(partial(u),partial(v)))
        cdom=all(a<=b for a,b in zip(partial(tuple(c-x for x in u)),partial(tuple(c-x for x in v))))
        assert dom==cdom;comparisons+=1
assert not all(a<=b for a,b in zip(partial((1,1)),partial((0,1))))
note('fixed-mass complement transform and its necessary mass hypothesis',lists=len(lists),equal_mass_comparisons=comparisons)

extra=[dihedral(5),dihedral(6)]
even4=[p for p in permutations(range(4)) if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0]
extra.append(group('A4',even4,lambda a,b:tuple(a[b[i]] for i in range(4))))
witnesses=0
for g in groups+extra:
    n=g['n'];local=0
    for a,b in product(range(n),repeat=2):
        if g['tab'][a,b]==g['tab'][b,a]:continue
        f=list(delta(n,0));f[a]+=2
        h=list(delta(n,b));h[g['tab'][g['inv'][a],b]]+=2
        forward=convolution(g,f,h);reverse=convolution(g,h,f)
        assert max(forward)==5 and max(reverse)==4
        local+=1
    if local:
        note('universal weighted witness '+g['name'],noncommuting_pairs=local)
        witnesses+=local

g=S3;n=6;index={p:i for i,p in enumerate(perms)}
e=index[(0,1,2)];a=index[(1,0,2)];b=index[(0,2,1)];ab=int(g['tab'][a,b]);ba=int(g['tab'][b,a]);aba=int(g['tab'][ab,a])
f=list(delta(n,e));f[a]+=2
h=list(delta(n,b));h[ab]+=2
assert profile(convolution(g,f,h))==(5,4,0,0,0,0)
assert profile(convolution(g,h,f))==(4,2,2,1,0,0)
shifted=convolution(g,delta(n,b),h)
assert profile(convolution(g,f,shifted))==(4,2,2,1,0,0)
IH=tuple(int(i in (e,a)) for i in range(n));IHs=tuple(int(i in (ab,b)) for i in range(n))
assert profile(convolution(g,IH,IHs))==(2,2,0,0,0,0)
assert profile(convolution(g,IHs,IH))==(1,1,1,1,0,0)
assert {int(g['tab'][g['tab'][i,ab],j]) for i,j in product((e,a),repeat=2)}=={ab,ba,b,aba}
note('all three named S3 examples with right-to-left permutations',forward=[5,4],reverse=[4,2,2,1],indicator_reverse=[1,1,1,1])

# All half-integral weak replacements of profile(2,1), scaled by2.
weak=np.array([v for v in product(range(5),repeat=6) if sum(v)<=6],dtype=np.int16)
wc=np.zeros((len(weak),len(weak),6),dtype=np.int16)
for i,j in product(range(6),repeat=2):wc[:,:,g['tab'][i,j]]+=np.outer(weak[:,i],weak[:,j])
assert int(wc.max())<=20 and int(wc.sum(axis=2).max())<=36
note('S3 full weak half-grid forward extremality',weak_vectors=len(weak),ordered_weak_pairs=len(weak)**2,scaled_peak_bound=20,scaled_mass_bound=36)

small=list(product(range(3),repeat=6));outer_count=0;reflection_count=0
def check(g,v):return tuple(v[int(g['inv'][i])] for i in range(g['n']))
reflected=[]
for v in small:
    if any(v==convolution(g,delta(6,r),check(g,v)) for r in range(6)):reflected.append(v)
for v,w in product(reflected,repeat=2):
    assert profile(convolution(g,v,w))==profile(convolution(g,w,v))
    reflection_count+=1
note('individually reflected S3 factors preserve whole output profile on reversal',reflected_vectors=len(reflected),pairs=reflection_count)

# A distinct finite weighted set tests both translation sides and inversion.
weighted=[v for v in product(range(3),repeat=6) if sum(v)<=3]
for v,w in product(weighted[:24],weighted[-24:]):
    conv=convolution(g,v,w)
    assert check(g,conv)==convolution(g,check(g,w),check(g,v))
    for a,b in product(range(6),repeat=2):
        lhs=convolution(g,convolution(g,delta(6,a),v),convolution(g,w,delta(6,b)))
        rhs=convolution(g,convolution(g,delta(6,a),conv),delta(6,b))
        assert lhs==rhs;outer_count+=1
note('ordered covariance and inversion identities from direct products',outer_translation_cases=outer_count,inversion_cases=24*24)

source=ROOT/'chapters/066_complements_and_noncommutative_symmetry.tex'
report=dict(status='PASS',reader='root independent auditor',date='2026-12-04',source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),records=records,record_count=len(records),indicator_pairs=all_pairs,co_two_point_placements=co_two,universal_noncommuting_witnesses=witnesses,scope='Fresh exact finite corroboration; arbitrary-group and real-coefficient proofs independently read in full.')
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('records','scope')}))
