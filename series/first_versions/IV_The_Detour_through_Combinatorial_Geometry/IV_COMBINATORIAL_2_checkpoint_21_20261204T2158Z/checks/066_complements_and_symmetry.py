"""Fresh finite checks for Unit066; no source or earlier checker imported.

Products are counted from independently built group tables.  Indicator
extremality is decided by comparing with every equal-cardinality product,
before testing its preservation by complementation.
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd
from pathlib import Path
import hashlib
import json

records=[]

def record(name, **values):
    records.append(dict(name=name,status='PASS',**values))
    print(name,'PASS',flush=True)

class Group:
    def __init__(self,name,elements,operation,identity):
        self.name=name
        self.elements=list(elements)
        self.index={x:i for i,x in enumerate(self.elements)}
        self.n=len(self.elements)
        self.e=self.index[identity]
        self.t=[[self.index[operation(x,y)] for y in self.elements]
                for x in self.elements]
        full=set(range(self.n))
        assert all(set(row)==full for row in self.t)
        assert all({self.t[i][j] for i in range(self.n)}==full
                   for j in range(self.n))
        assert all(self.t[self.e][i]==self.t[i][self.e]==i
                   for i in range(self.n))
        self.inv=[next(j for j in range(self.n)
                       if self.t[i][j]==self.t[j][i]==self.e)
                  for i in range(self.n)]
        assert all(self.t[self.t[i][j]][k]==self.t[i][self.t[j][k]]
                   for i,j,k in product(range(self.n),repeat=3))

def cyclic(n):
    return Group('C'+str(n),range(n),lambda x,y:(x+y)%n,0)

def binary(n):
    return Group('C2^'+str(n),range(2**n),lambda x,y:x^y,0)

def dihedral(n):
    return Group('D'+str(2*n),product(range(n),range(2)),
                 lambda x,y:((x[0]+(-1)**x[1]*y[0])%n,x[1]^y[1]),(0,0))

def quaternion():
    # (sign,basis), with bases1,i,j,k numbered0,1,2,3.
    def mul(x,y):
        sign=x[0]^y[0]; i=x[1]; j=y[1]
        if i==0:return sign,j
        if j==0:return sign,i
        if i==j:return sign^1,0
        basis=6-i-j
        positive=(i,j) in [(1,2),(2,3),(3,1)]
        return sign^(not positive),basis
    return Group('Q8',product(range(2),range(4)),mul,(0,0))

def symmetric(n,even=False):
    elems=list(permutations(range(n)))
    if even:
        elems=[p for p in elems
               if sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2==0]
    return Group(('A' if even else 'S')+str(n),elems,
                 lambda p,q:tuple(p[q[i]] for i in range(n)),tuple(range(n)))

def indicator(g,s):
    return tuple(int(i in s) for i in range(g.n))

def atoms(g,terms):
    out=[0]*g.n
    for i,c in terms:out[i]+=c
    return tuple(out)

def conv(g,f,h):
    out=[0]*g.n
    for i,a in enumerate(f):
        if a:
            for j,b in enumerate(h):
                if b:out[g.t[i][j]]+=a*b
    return tuple(out)

def ps(f):
    out=[0]
    for x in sorted(f,reverse=True):out.append(out[-1]+x)
    return tuple(out)

def weak(f,h):
    return all(a<=b for a,b in zip(ps(f),ps(h)))

def left(g,f,a):
    out=[0]*g.n
    for i,v in enumerate(f):out[g.t[a][i]]=v
    return tuple(out)

def right(g,f,b):
    out=[0]*g.n
    for i,v in enumerate(f):out[g.t[i][b]]=v
    return tuple(out)

def inversion(g,f):
    return tuple(f[g.inv[i]] for i in range(g.n))

def list_complements():
    lists=0; equal_mass_pairs=0; partial_tests=0
    for n in range(1,11):
        by_mass=defaultdict(list)
        for u in combinations_with_replacement(range(4),n):
            m=sum(u); q=ps(u); cu=tuple(3-x for x in u); qc=ps(cu)
            assert all(qc[k]==3*k-m+q[n-k] for k in range(n+1))
            by_mass[m].append((u,cu,q,qc)); lists+=1;partial_tests+=n+1
        for bucket in by_mass.values():
            for u,cu,pu,pcu in bucket:
                for v,cv,pv,pcv in bucket:
                    assert all(pcu[k]-pcv[k]==pu[n-k]-pv[n-k]
                               for k in range(n+1))
                    assert all(x<=y for x,y in zip(pu,pv))==all(x<=y for x,y in zip(pcu,pcv))
                    equal_mass_pairs+=1
    assert weak((0,0),(1,0)) and not weak((1,1),(0,1))
    record('fixed_mass_list_complements',lengths=[1,10],cap=3,
           decreasing_lists=lists,equal_mass_pairs=equal_mass_pairs,
           direct_partial_formulas=partial_tests,unequal_mass_boundary=True)

def exhaustive_indicator_pairs(g):
    n=g.n; full=(1<<n)-1
    subsets=[tuple(i for i in range(n) if mask>>i&1) for mask in range(full+1)]
    sizes=list(map(len,subsets)); outputs={}; partials={}; maxima={}
    for a,A in enumerate(subsets):
        for b,B in enumerate(subsets):
            out=[0]*n
            for x in A:
                for y in B:out[g.t[x][y]]+=1
            out=tuple(out); p=ps(out); key=(sizes[a],sizes[b])
            assert sum(out)==sizes[a]*sizes[b]
            assert max(out)<=min(sizes[a],sizes[b])
            outputs[a,b]=out; partials[a,b]=p
            old=maxima.setdefault(key,(0,)*(n+1))
            maxima[key]=tuple(max(x,y) for x,y in zip(old,p))
    extremal={key:(p==maxima[sizes[key[0]],sizes[key[1]]])
              for key,p in partials.items()}
    co_two=0; coincident_maxima=0
    for a,A in enumerate(subsets):
        for b,B in enumerate(subsets):
            sa=sizes[a];sb=sizes[b]; u=outputs[a,b];p=partials[a,b]
            ac=full^a;bc=full^b
            assert outputs[ac,b]==tuple(sb-x for x in u)
            assert outputs[a,bc]==tuple(sa-x for x in u)
            assert outputs[ac,bc]==tuple(n-sa-sb+x for x in u)
            assert all(partials[ac,b][k]==k*sb-sa*sb+p[n-k] for k in range(n+1))
            assert all(partials[a,bc][k]==k*sa-sa*sb+p[n-k] for k in range(n+1))
            assert extremal[a,b]==extremal[ac,b]==extremal[a,bc]==extremal[ac,bc]
            if extremal[a,b]:coincident_maxima+=1
            if sb==2:
                b0,b1=B; d=g.t[b1][g.inv[b0]]
                overlap=len(set(A)&{g.t[x][d] for x in A})
                target=([sa]*(n-2*sa+overlap)
                        +[sa-1]*(2*sa-2*overlap)+[sa-2]*overlap)
                assert len(target)==n and min(target)>=0
                assert tuple(sorted(outputs[a,bc],reverse=True))==tuple(target)
                D=0 if sa==0 else (sa if gcd(sa,n)>1 else sa-1)
                assert extremal[a,bc]==(overlap==D)
                co_two+=1
    record('indicator_complements_'+g.name,order=n,
           all_ordered_support_pairs=len(outputs),
           complemented_extremality_quadruples=len(outputs),
           extremizing_ordered_pairs=coincident_maxima,
           co_two_point_placements=co_two)

def binary_small_profiles(g):
    triples=list(combinations(range(g.n),3))
    U=(3,2,2,2,0,0,0,0); V=(3,3,3,3,1,1,1,0)
    count3=count5=attainers3=attainers5=0
    for C in triples:
        for D in triples:
            u=conv(g,indicator(g,C),indicator(g,D))
            assert max(u)<=3 and sum(x==3 for x in u)<=1 and sum(u)==9
            assert weak(u,U)
            dc=set(range(8))-set(D)
            v=conv(g,indicator(g,C),indicator(g,dc))
            assert v==tuple(3-x for x in u) and weak(v,V)
            count3+=1;count5+=1
            attainers3+=ps(u)==ps(U);attainers5+=ps(v)==ps(V)
    H={0,1,2,3}; A={0,1,2}; B=H|{4}
    out=conv(g,indicator(g,A),indicator(g,B))
    assert out==V and ps(out)==(0,3,6,9,12,13,14,15,15)
    record('binary_three_by_three_and_three_by_five',triple_pairs=count3,
           three_by_five_pairs=count5,attaining_triple_pairs=attainers3,
           attaining_three_by_five_pairs=attainers5,displayed_raw_values=list(out))

def cosingletons(groups):
    cases=0
    for g in groups:
        for a,b in product(range(g.n),repeat=2):
            f=tuple(int(i!=a) for i in range(g.n)); h=tuple(int(i!=b) for i in range(g.n))
            out=conv(g,f,h)
            target=[g.n-2]*g.n;target[g.t[a][b]]+=1
            assert out==tuple(target)
            if g.n==1:assert out==(0,)
            else:assert tuple(sorted(out,reverse=True))==(g.n-1,)+(g.n-2,)*(g.n-1)
            cases+=1
    g=cyclic(6);H={0,2,4};A={0,1,3}
    p=conv(g,indicator(g,H),indicator(g,set(range(6))-{0,2}))
    q=conv(g,indicator(g,A),indicator(g,set(range(6))-{0,3}))
    assert sorted(p,reverse=True)==[3,3,3,1,1,1]
    assert sorted(q,reverse=True)==[3,3,2,2,1,1]
    assert ps(p)[3]-ps(q)[3]==1
    record('cosingletons_and_C6_transport',removed_point_pairs=cases,
           C6_maximum_profile=sorted(p,reverse=True),C6_comparison_profile=sorted(q,reverse=True))

def noncommutative_witness(g):
    count=0;profiles=Counter()
    for a,b in product(range(g.n),repeat=2):
        if g.t[a][b]==g.t[b][a]:continue
        f=atoms(g,[(g.e,1),(a,2)])
        h=atoms(g,[(b,1),(g.t[g.inv[a]][b],2)])
        forward=conv(g,f,h); reverse=conv(g,h,f)
        assert sum(forward)==sum(reverse)==9
        assert max(forward)==5 and max(reverse)==4
        profiles[(tuple(sorted(forward,reverse=True)),tuple(sorted(reverse,reverse=True)))]+=1
        count+=1
    assert count>0
    record('universal_peak_witness_'+g.name,ordered_noncommuting_pairs=count,
           observed_profile_cases=[dict(forward=list(p),reverse=list(q),count=c) for (p,q),c in profiles.items()])

def S3_examples_and_transformations(g):
    a=g.index[(1,0,2)];b=g.index[(0,2,1)]
    ab=g.t[a][b];ba=g.t[b][a];aba=g.t[ab][a]
    assert g.elements[ab]==(1,2,0) and g.elements[ba]==(2,0,1)
    assert g.elements[aba]==(2,1,0)
    f=atoms(g,[(g.e,1),(a,2)]);h=atoms(g,[(b,1),(ab,2)])
    assert conv(g,f,h)==atoms(g,[(b,5),(ab,4)])
    assert conv(g,h,f)==atoms(g,[(b,1),(ba,2),(ab,2),(aba,4)])
    assert ps(conv(g,f,h))==(0,5,9,9,9,9,9)
    assert ps(conv(g,h,f))==(0,4,6,8,9,9,9)
    wrong=left(g,h,g.inv[b]);c=g.t[g.t[g.inv[b]][a]][b]
    assert wrong==atoms(g,[(g.e,1),(c,2)])
    assert conv(g,f,wrong)==atoms(g,[(g.e,1),(a,2),(c,2),(g.t[a][c],4)])
    assert g.elements[g.t[a][c]]==(2,0,1)
    H={g.e,a};s=ab;Hs={g.t[x][s] for x in H}
    assert conv(g,indicator(g,H),indicator(g,Hs))==tuple(2*v for v in indicator(g,Hs))
    hsH={g.t[g.t[x][s]][y] for x,y in product(H,repeat=2)}
    assert len(hsH)==4
    assert conv(g,indicator(g,Hs),indicator(g,H))==indicator(g,hsH)
    record('all_displayed_S3_products',weighted_forward=[5,4],weighted_reverse=[4,2,2,1],
           indicator_forward=[2,2],indicator_reverse=[1,1,1,1],wrong_side=[4,2,2,1])

    weak_vectors=[v for v in product(range(3),repeat=g.n) if sum(v)<=3]
    target=(5,4,0,0,0,0);weak_cases=0
    for u,v in product(weak_vectors,repeat=2):
        assert weak(u,(2,1,0,0,0,0)) and weak(v,(2,1,0,0,0,0))
        out=conv(g,u,v)
        assert max(out)<=5 and sum(out)<=9 and weak(out,target)
        weak_cases+=1
    indicator_vectors=[v for v in product(range(2),repeat=g.n) if sum(v)<=2]
    for u,v in product(indicator_vectors,repeat=2):
        assert weak(conv(g,u,v),(2,2,0,0,0,0))
    record('S3_weak_competitor_bounds',weighted_integer_vectors=len(weak_vectors),
           weighted_weak_pairs=weak_cases,indicator_weak_pairs=len(indicator_vectors)**2)

    placements=[atoms(g,[(i,2),(j,1)]) for i,j in product(range(g.n),repeat=2) if i!=j]
    outer=reverse_count=0
    for u,v in product(placements,repeat=2):
        w=conv(g,u,v)
        assert inversion(g,w)==conv(g,inversion(g,v),inversion(g,u))
        reverse_count+=1
        for a,b in product(range(g.n),repeat=2):
            actual=conv(g,left(g,u,a),right(g,v,b))
            expected=right(g,left(g,w,a),b)
            assert actual==expected and ps(actual)==ps(w)
            outer+=1
    record('S3_ordered_covariance',weighted_placement_pairs=reverse_count,
           independently_counted_outer_products=outer,inversion_products=reverse_count)

    reflected=[]
    for u in product(range(3),repeat=g.n):
        for r in range(g.n):
            if left(g,inversion(g,u),r)==u:
                assert right(g,inversion(g,u),r)==u
                reflected.append((u,r));break
    for (u,r),(v,s) in product(reflected,repeat=2):
        forward=conv(g,u,v);reverse=conv(g,v,u)
        assert reverse==right(g,left(g,inversion(g,forward),s),r)
        assert ps(forward)==ps(reverse)
    record('S3_translated_reflections',coefficient_values=[0,1,2],
           reflected_functions=len(reflected),all_reflected_pairs=len(reflected)**2,
           zero_and_constant_functions_included=True)

def main():
    list_complements()
    small=[cyclic(n) for n in range(1,9)]+[binary(2),binary(3),dihedral(4),quaternion(),symmetric(3)]
    for g in small:exhaustive_indicator_pairs(g)
    binary_small_profiles(next(g for g in small if g.name=='C2^3'))
    further=[dihedral(5),dihedral(6),symmetric(4,True),symmetric(4)]
    cosingletons(small+further)
    for g in [g for g in small if g.name in ['D8','Q8','S3']]+further:
        noncommutative_witness(g)
    S3_examples_and_transformations(next(g for g in small if g.name=='S3'))
    path=Path(__file__).parents[1]/'chapters/066_complements_and_noncommutative_symmetry.tex'
    totals={key:sum(r.get(key,0) for r in records) for key in
            ['all_ordered_support_pairs','complemented_extremality_quadruples','co_two_point_placements',
             'ordered_noncommuting_pairs','independently_counted_outer_products']}
    data=dict(unit='066',status='PASS',source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
              source_checker_imported=False,earlier_checker_imported=False,
              small_groups=len(small),additional_witness_groups=len(further),record_count=len(records),
              totals=totals,records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(totals),flush=True)

if __name__=='__main__':main()
