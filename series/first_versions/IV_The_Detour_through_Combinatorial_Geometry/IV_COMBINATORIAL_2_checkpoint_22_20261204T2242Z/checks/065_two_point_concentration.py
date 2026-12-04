"""Exact writer certificate for unit 065, built from group multiplication.

No source-paper or earlier-unit computation is imported. Exhaustive finite
checks corroborate, rather than replace, the arbitrary-group written proof.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from itertools import product, permutations
from math import gcd, factorial
from pathlib import Path
import hashlib, json

records=[]
def record(name,**data):
    records.append(dict(name=name,status='PASS',**data));print(name,'PASS',flush=True)

@dataclass
class Group:
    name:str
    elements:list
    operation:object
    identity:object
    def __post_init__(self):
        self.n=len(self.elements);index={x:i for i,x in enumerate(self.elements)}
        self.e=index[self.identity]
        self.table=[[index[self.operation(x,y)] for y in self.elements] for x in self.elements]
        self.inverse=[next(j for j in range(self.n) if self.table[i][j]==self.e and self.table[j][i]==self.e) for i in range(self.n)]
        assert all(self.table[self.e][i]==self.table[i][self.e]==i for i in range(self.n))
        assert all(self.table[self.table[i][j]][k]==self.table[i][self.table[j][k]] for i,j,k in product(range(self.n),repeat=3))
        self.orders=[]
        for d in range(self.n):
            x=self.e;n=0
            while True:
                n+=1;x=self.table[x][d]
                if x==self.e:break
                assert n<=self.n
            self.orders.append(n)

def cyclic(n):return Group(f'C{n}',list(range(n)),lambda x,y:(x+y)%n,0)
def abelian(*ns):
    return Group('x'.join(f'C{n}' for n in ns),list(product(*[range(n) for n in ns])),
                 lambda x,y:tuple((a+b)%n for a,b,n in zip(x,y,ns)),(0,)*len(ns))
def dihedral(n):
    return Group(f'D{2*n}',list(product(range(n),range(2))),
                 lambda x,y:((x[0]+(-1)**x[1]*y[0])%n,(x[1]+y[1])%2),(0,0))
def quaternion():
    # Positive basis 1,i,j,k; signs are separate. The table directly records
    # i*j=k, j*k=i, k*i=j and reversed negative products.
    bas=[[(1,0),(1,1),(1,2),(1,3)],[(1,1),(-1,0),(1,3),(-1,2)],
         [(1,2),(-1,3),(-1,0),(1,1)],[(1,3),(1,2),(-1,1),(-1,0)]]
    def op(x,y):
        s,b=bas[x[1]][y[1]];return x[0]*y[0]*s,b
    return Group('Q8',list(product([1,-1],range(4))),op,(1,0))
def permutation_group(n,even=False):
    ps=list(permutations(range(n)))
    if even:ps=[p for p in ps if sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2==0]
    return Group(('A' if even else 'S')+str(n),ps,lambda x,y:tuple(x[y[i]] for i in range(n)),tuple(range(n)))

def convolution(g,f,h):
    out=[0]*g.n
    for i,a in enumerate(f):
        if a:
            for j,b in enumerate(h):
                if b:out[g.table[i][j]]+=a*b
    return out
def cumulative(u):
    out=[0];s=0
    for a in sorted(u,reverse=True):s+=a;out.append(s)
    return out
def max_overlap(m,N):return 0 if not m else m if gcd(m,N)>1 else m-1
def profile(m,r,alpha,beta,N):
    if beta:
        p=[alpha+beta]*r+[alpha]*(m-r)+[beta]*(m-r)
    else:p=[alpha]*m
    assert len(p)<=N
    return sorted(p+[0]*(N-len(p)),reverse=True)
def formula(k,m,r,a,b):
    return (a+b)*min(k,r)+a*min(max(k-r,0),m-r)+b*min(max(k-m,0),m-r)
def orbits(g,d):
    unseen=set(range(g.n));ans=[]
    while unseen:
        x=min(unseen);cyc=[];y=x
        while y not in cyc:
            cyc.append(y);unseen.remove(y);y=g.table[y][d]
        assert y==x and len(cyc)==g.orders[d];ans.append(cyc)
    return ans

WEIGHTS=[(1,1),(3,1),(5,2),(35,6),(3,0)]
def exhaustive_group(g):
    N=g.n;observed=[-1]*(N+1);attainers=[0]*(N+1)
    counts=dict(support_displacement_pairs=0,weighted_profiles=0,partial_sum_tests=0,
                orbit_segment_tests=0,all_extremizing_placements=0)
    ds=[d for d in range(N) if d!=g.e];cycles={d:orbits(g,d) for d in ds}
    targets={(m,a,b):cumulative(profile(m,max_overlap(m,N),a,b,N)) for m in range(N+1) for a,b in WEIGHTS}
    for mask in range(1<<N):
        A=[i for i in range(N) if mask>>i&1];m=len(A);aset=set(A)
        for d in ds:
            translated={g.table[x][d] for x in A};r=len(aset&translated)
            counts['support_displacement_pairs']+=1
            if r>observed[m]:observed[m]=r;attainers[m]=1
            elif r==observed[m]:attainers[m]+=1
            full=0;segments=0;incomplete=0
            for cyc in cycles[d]:
                occ=[bool(mask>>x&1) for x in cyc]
                if all(occ):full+=1
                elif any(occ):
                    incomplete+=1
                    segments+=sum(occ[j] and not occ[j-1] for j in range(len(cyc)))
            assert m-r==segments
            D=max_overlap(m,N)
            equality=(segments==0) if D==m else (segments==1 and incomplete==1)
            assert (r==D)==equality
            if r==D:counts['all_extremizing_placements']+=1
            counts['orbit_segment_tests']+=1
            for a,b in WEIGHTS:
                raw=[0]*N
                for x in A:raw[x]+=a;raw[g.table[x][d]]+=b
                actual=cumulative(raw);expected=profile(m,r,a,b,N)
                assert sorted(raw,reverse=True)==expected
                assert actual==[formula(k,m,r,a,b) for k in range(N+1)]
                target=targets[m,a,b]
                assert all(x<=y for x,y in zip(actual,target))
                if b and r<D:assert target[r+1]-actual[r+1]==b
                if not b:assert actual==target
                counts['weighted_profiles']+=1;counts['partial_sum_tests']+=N+1
    assert observed==[max_overlap(m,N) for m in range(N+1)]
    assert all(n>0 for n in attainers)
    for m in range(1,N+1):
        prime_orders=[p for p in set(g.orders) if p>1 and all(p%q for q in range(2,p))]
        assert (gcd(m,N)>1)==any(m%p==0 for p in prime_orders)
    record('all_supports_'+g.name,order=N,observed_maxima=observed,attainer_counts=attainers,weights=WEIGHTS,**counts)

def arbitrary_atom_positions(g):
    tested=0
    for mask in range(1<<g.n):
        A={i for i in range(g.n) if mask>>i&1};m=len(A)
        f=[int(i in A) for i in range(g.n)]
        for b in range(g.n):
            for c in range(g.n):
                if b==c:continue
                d=g.table[c][g.inverse[b]]
                r=len(A&{g.table[x][d] for x in A})
                h=[0]*g.n;h[b]=3;h[c]=1
                raw=convolution(g,f,h)
                assert sorted(raw,reverse=True)==profile(m,r,3,1,g.n)
                tested+=1
    return tested

def weak_real_competitors(g,ms):
    # F/2 has values 0,1/2,1; H has integer values from0 through3.
    # Both tests are exact, and include support enlargement and mass loss.
    tested=0;expanded=0;mass_loss=0
    hs=[h for h in product(range(4),repeat=g.n) if sum(h)<=4]
    for m in ms:
        bound=[2*x for x in cumulative(profile(m,max_overlap(m,g.n),3,1,g.n))]
        fs=[f for f in product(range(3),repeat=g.n) if sum(f)<=2*m]
        for f in fs:
            assert all(x<=2*min(k,m) for k,x in enumerate(cumulative(f)))
            for h in hs:
                assert all(x<=3 if k==1 else x<=4 for k,x in enumerate(cumulative(h)[1:],1))
                actual=cumulative(convolution(g,f,h))
                assert all(x<=y for x,y in zip(actual,bound))
                tested+=1
                expanded+=sum(x>0 for x in f)>m or sum(x>0 for x in h)>2
                mass_loss+=sum(f)<2*m or sum(h)<4
    return dict(group=g.name,cardinalities=ms,exact_weak_pairs=tested,
                enlarged_support_pairs=expanded,reduced_mass_pairs=mass_loss)

def worked_examples():
    g=permutation_group(3)
    e=g.e;ind={p:i for i,p in enumerate(g.elements)}
    b=ind[(1,0,2)];c=ind[(1,2,0)];d=ind[(2,1,0)]
    A={e,d};true=g.table[c][g.inverse[b]];wrong=g.table[g.inverse[b]][c]
    assert true==d and wrong==ind[(0,2,1)]
    assert len(A&{g.table[x][true] for x in A})==2
    assert len(A&{g.table[x][wrong] for x in A})==0
    f=[int(i in A) for i in range(6)];h=[0]*6;h[b]=3;h[c]=1
    raw=convolution(g,f,h);assert raw[b]==raw[c]==4 and sum(raw)==8
    record('noncommutative_displacement_witness',true_overlap=2,wrong_overlap=0,output_profile=sorted(raw,reverse=True))

    def integer_conv(A,a,b,d):
        out={}
        for x in A:out[x]=out.get(x,0)+a;out[x+d]=out.get(x+d,0)+b
        return sorted(out.values(),reverse=True)
    assert integer_conv(range(4),2,1,1)==[3,3,3,2,1]
    assert integer_conv([0,1,3,4],2,1,1)==[3,3,2,2,1,1]
    for m in range(1,25):
        for d in [-5,-2,1,4]:
            A={7+j*d for j in range(m)}
            assert len(A&{x+d for x in A})==m-1
    record('integer_progressions_and_fragmentation',progressions=96,profiles=[[3,3,3,2,1],[3,3,2,2,1,1]])

    G=cyclic(9);A={0,3,6,1};f=[int(i in A) for i in range(9)]
    h=[0]*9;h[0]=3;h[3]=1
    assert sorted(convolution(G,f,h),reverse=True)==[4,4,4,3,1,0,0,0,0]
    G=cyclic(6);A={0,1,3};H={0,2,4}
    for a,b in WEIGHTS:
        raw=convolution(G,[int(i in A) for i in range(6)],[a,0,0,b,0,0])
        best=convolution(G,[int(i in H) for i in range(6)],[a,0,b,0,0,0])
        assert cumulative(best)[3]-cumulative(raw)[3]==b
    record('C9_full_cycle_and_C6_ambient_torsion',C9_profile=[4,4,4,3,1],C6_weighted_gaps=[b for a,b in WEIGHTS])

    for n in range(2,13):
        G=cyclic(n)
        if n%2==0:
            u=n//2
            for mask in range(1<<n):
                E={i for i in range(n) if mask>>i&1}
                if {(i+u)%n for i in E}!=E:continue
                assert len(E)%2==0
                for x in set(range(n))-E:
                    A=E|{x};r=len(A&{(i+u)%n for i in A})
                    assert r==len(A)-1
                    assert (r==max_overlap(len(A),n))==(gcd(len(A),n)==1)
    record('all_involution_plus_one_cyclic_examples',cyclic_orders=list(range(2,13,2)))

    G=cyclic(7)
    for A,r in [(set(range(4)),3),({0,1,4,5},2)]:
        assert len(A&{(x+1)%7 for x in A})==r
    G=cyclic(4);f=[1,Fraction(1,2),Fraction(1,2),0];h=[2,1,1,0]
    assert convolution(G,f,h)==[Fraction(5,2),2,Fraction(5,2),1]
    record('authored_diagram_and_fractional_example',C7_overlaps=[3,2],C4_sorted_partial_sums=['5/2','5','7','8'])

    # Bounded pieces of Z x C2 are enough for the two exact displayed products.
    def mul(x,y):return x[0]+y[0],(x[1]+y[1])%2
    H={(0,0),(0,1)};A={(0,0),(1,0)}
    assert len(H&{mul(x,(0,1)) for x in H})==2
    assert len(A&{mul(x,(1,0)) for x in A})==1
    record('infinite_group_with_torsion',finite_torsion_overlap=2,infinite_displacement_overlap=1)

def cauchy_checks(groups):
    checked=0;tuple_orbits=0
    for g in groups:
        ps=[p for p in range(2,g.n+1) if g.n%p==0 and all(p%q for q in range(2,p))]
        for p in ps:
            fixed=sum(n in (1,p) for n in g.orders)
            assert fixed%p==0 and fixed>=p
            assert (g.n**(p-1)-fixed)%p==0
            checked+=1
        if g.name in ['C2','C3','C5','S3']:
            for p in ps:
                tuples=set()
                for first in product(range(g.n),repeat=p-1):
                    v=g.e
                    for x in first:v=g.table[v][x]
                    tup=first+(g.inverse[v],);tuples.add(tup)
                assert len(tuples)==g.n**(p-1)
                while tuples:
                    t=next(iter(tuples));orb={t[i:]+t[:i] for i in range(p)}
                    assert len(orb) in [1,p] and orb<=tuples
                    tuples-=orb;tuple_orbits+=1
    record('Cauchy_rotation_argument',group_prime_pairs=checked,explicit_small_tuple_orbits=tuple_orbits)

def main():
    groups=[cyclic(n) for n in range(2,13)]
    groups += [abelian(2,2),abelian(2,4),abelian(2,2,2),abelian(3,3)]
    groups += [dihedral(4),dihedral(5),dihedral(6),quaternion(),permutation_group(3),permutation_group(4,True)]
    for g in groups:exhaustive_group(g)
    record('all_atom_locations',groups=['C5','S3','D8','Q8'],support_atom_pairs=sum(arbitrary_atom_positions(g) for g in groups if g.name in ['C5','S3','D8','Q8']))
    for name,ms in [('C3',[1,2,3]),('C4',[2]),('S3',[2,3])]:
        record('weak_real_'+name,**weak_real_competitors(next(g for g in groups if g.name==name),ms))
    worked_examples();cauchy_checks(groups)
    totals={k:sum(r.get(k,0) for r in records) for k in ['support_displacement_pairs','weighted_profiles','partial_sum_tests','orbit_segment_tests','all_extremizing_placements']}
    main_file=Path(__file__).parents[1]/'chapters/065_sharp_two_point_concentration.tex'
    out=dict(unit='065',status='PASS',groups=len(groups),source_sha256=hashlib.sha256(main_file.read_bytes()).hexdigest(),
             source_checker_imported=False,record_count=len(records),totals=totals,records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(totals),flush=True)

if __name__=='__main__':main()
