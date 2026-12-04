"""Independent integer/rational certificates for unit 070; no writer imports.
Finite evidence accompanies the separately read general proofs, not a Lean replay.
"""
from pathlib import Path
from itertools import product, combinations
from fractions import Fraction as Q
from math import comb
import json, hashlib
import sympy as sp

records=[]
def save(name,detail):
    records.append({'id':'070-RC%02d'%(len(records)+1),'check':name,'outcome':'PASS','detail':detail})
def space(p,n):
    pts=list(product(range(p),repeat=n)); at={v:i for i,v in enumerate(pts)}
    add=[[at[tuple((a+b)%p for a,b in zip(x,y))] for y in pts] for x in pts]
    diff=[[at[tuple((a-b)%p for a,b in zip(x,y))] for y in pts] for x in pts]
    return pts,add,diff

def leastpower(p,t):
    h=1
    while h<t:h*=p
    return h

def weights(B,N,diff):
    out=[0]*N
    for b in B:
        for c in B:out[diff[c][b]]+=1
    return out

def subsetsums(v):
    scores=[0]*(1<<len(v));cards=[0]*len(scores)
    for m in range(1,len(scores)):
        bit=m&-m;j=bit.bit_length()-1
        scores[m]=scores[m^bit]+v[j];cards[m]=cards[m^bit]+1
    return scores,cards

all_spectra={}; pair_total=0; direction_checks=0; schur_checked=0; fixed_subspace=0; sidon_checked=0
for n in [1,2]:
    pts,add,diff=space(3,n);N=len(pts);M=N//3
    R={(s,t):set() for s in range(N+1) for t in range(N+1)}
    diffsizes=[N+1]*(N+1); schur={t:[] for t in range(N+1)}
    all_B=[]
    for bm in range(1<<N):
        B=[i for i in range(N) if bm>>i&1];t=len(B);nu=weights(B,N,diff)
        assert sum(nu)==t*t and nu[0]==t
        for a in range(N):
            literal=sum(add[a][b] in B for b in B)
            assert nu[a]==literal==nu[diff[0][a]]
            if a: assert nu[a]>=max(0,t-M,2*t-N)
            direction_checks+=1
        diffsizes[t]=min(diffsizes[t],sum(x>0 for x in nu))
        st=sum(nu[a] for a in B);schur[t].append(st);schur_checked+=1
        values,cards=subsetsums(nu)
        fixed={s:set() for s in range(N+1)}
        for am,v in enumerate(values):
            s=cards[am];R[s,t].add(v);fixed[s].add(v)
            assert v+values[((1<<N)-1)^am]==t*t
            pair_total+=1
        if B and 0 in B and all(add[a][b] in B for a in B for b in B):
            for s in range(N+1):
                assert fixed[s]=={j*t for j in range(max(0,s-(N-t)),min(s,t)+1)}
                fixed_subspace+=1
        if B and all(x<=1 for x in nu[1:]):
            d=t*(t-1);z=N-1-d
            for s in range(N+1):
                predicted=set(range(max(0,s-z),min(s,d)+1))|{t+k for k in range(max(0,s-1-z),min(s-1,d)+1)}
                assert fixed[s]==predicted
                sidon_checked+=1
        all_B.append(nu)
    for bm,nu in enumerate(all_B):
        t=bm.bit_count();co=all_B[((1<<N)-1)^bm]
        assert co==[N-2*t+x for x in nu]
    for s,t in R:
        c=max(0,t-M,2*t-N);mn,mx=min(R[s,t]),max(R[s,t])
        assert R[N-s,t]=={t*t-v for v in R[s,t]}
        assert R[s,N-t]=={s*(N-2*t)+v for v in R[s,t]}
        if s<=2*M:assert mn==s*c
        if s>=M:assert mx==t*t-(N-s)*c
        if s:assert (mx==s*t)==(t%leastpower(3,s)==0)
        if t:assert (mx==t*t)==(s>=leastpower(3,t))
        if 1<=s<=3:assert mx==s*t-(s-1)*(t%3!=0)
        if s and s==leastpower(3,s) and s>=3 and 0<t<N and t%s==0:
            assert mx==s*t and all(v not in R[s,t] for v in range(s*t-s+1,s*t))
        if s==1 and t%3==0:assert t-1 not in R[s,t]
    for t,ss in schur.items():
        if t<=2*M:assert min(ss)==t*max(0,t-M)
        if t>=M:
            expect=M*M+2*(t-M)**2 if t<=2*M else 3*t*t-3*N*t+N*N
            assert max(ss)==expect
        if t:assert diffsizes[t]==leastpower(3,t)
    all_spectra[n]=R
save('Complete small ternary spectra and complement identities',{'ordered_A_B_pairs':pair_total,'individual_translation_counts':direction_checks,'groups':['F3','F3^2'],'all_endpoint_regimes':True})
R=all_spectra[2]
assert R[2,3]=={0,1,2,3,4,6} and R[2,2]=={0,1,2,3} and R[7,2]=={1,2,3,4}
save('All stated small examples, Schur extrema and minimum difference sizes',{'B_sets':schur_checked,'R_2_3':sorted(R[2,3]),'Schur_min_max_t4':[4,11],'Schur_max_t7':39})
save('Exact subspace/Sidon spectra and both global-hole regimes',{'subspace_size_tests':fixed_subspace,'Sidon_size_tests':sidon_checked,'all_small_spectrum_holes_checked':True})

pts,add,diff=space(3,2);N=9
D={4:[0,3,4,3,5,5,3,4,3],5:[0,4,6,6,8,8,6,6,4]};maxscores={s:[-1]*10 for s in D};plane_checks=0
for bm in range(512):
    B=[i for i in range(9) if bm>>i&1];m=len(B);nu=weights(B,9,diff)
    e1=pts.index((1,0));e2=pts.index((0,1))
    for s in D:
        q=m+2*nu[e1]+(s-3)*nu[e2]
        assert q<=s*m-D[s][m%9]
        maxscores[s][m]=max(maxscores[s][m],q);plane_checks+=1
for s in D:
    assert maxscores[s]==[s*m-D[s][m%9] for m in range(10)]
save('All nine-point weighted plane scores with exact maxima',{'weighted_subsets':plane_checks,'maxima':maxscores})
residues=0;triples=0
for s in D:
    for a,b in product(range(9),repeat=2):
        assert D[s][(a+b)%9]<=D[s][a]+D[s][b];residues+=1
    for a,b,c in product(range(10),repeat=3):
        assert D[s][(a+b+c)%9]<=sum(D[s][x%9] for x in [a,b,c]);triples+=1
save('Residue subadditivity and multi-fibre aggregation',{'residue_pairs':residues,'three_fibre_sizes':triples})

pts,add,diff=space(3,3);N=27;M=9;small_sets=0;direction_reductions=0;witnesses=0
for k in range(5):
    for Btuple in combinations(range(N),k):
        B=set(Btuple)
        for C in [B,set(range(N))-B]:
            t=len(C);nu=weights(C,N,diff);small_sets+=1
            assert sum(nu)==t*t
            assert sum(x==t for x in nu) in [1,3,9,27]
            assert all(nu[a]>=max(0,t-9,2*t-27) for a in range(N))
            if t:assert sum(x>0 for x in nu)>=leastpower(3,t)
            for s in [4,5]:assert sum(sorted(nu,reverse=True)[:s])<=s*t-D[s][t%9]
save('Actual three-dimensional sparse sets and their complements',{'distinct_B_sets':small_sets,'sizes':[0,1,2,3,4,23,24,25,26,27],'actual_ordered_differences_counted':True})
# Every selection A of size four/five in the nine-point plane and every B.
p2,a2,d2=space(3,2)
for bm in range(512):
    B=[i for i in range(9) if bm>>i&1];nu=weights(B,9,d2)
    for s in [4,5]:
        for A in combinations(range(9),s):
            u=max((a for a in A if a!=0),key=lambda a:nu[a])
            exceptional={0,u,d2[0][u]}
            v=max((a for a in A if a not in exceptional),key=lambda a:nu[a])
            assert v not in exceptional and sum(nu[a] for a in A)<=len(B)+2*nu[u]+(s-3)*nu[v]
            direction_reductions+=1
save('Selection of two independent directions for arbitrary shift sets',{'actual_A_B_models':direction_reductions,'zero_and_opposite_absence_included':True})

plane=[i for i,v in enumerate(pts) if v[2]==0]
base_order=[(0,0,0),(1,0,0),(2,0,0),(0,1,0)]
for t in range(28):
    q,r=divmod(t,9)
    partial={pts.index(v) for v in base_order[:r]} if r<=4 else set(plane)-{pts.index(v) for v in base_order[:9-r]}
    B={pts.index((x,y,z)) for z in range(q) for x in range(3) for y in range(3)}
    if q<3:B|={pts.index((pts[i][0],pts[i][1],q)) for i in partial}
    assert len(B)==t
    nu=weights(B,27,diff)
    for s in [4,5]:
        A=[pts.index(x) for x in [(0,0,0),(1,0,0),(2,0,0),(0,1,0)]+([(0,2,0)] if s==5 else [])]
        assert sum(nu[a] for a in A)==s*t-D[s][r]
        witnesses+=1
save('Every four-/five-shift extremizer size in F3^3',{'actual_A_B_pairs':witnesses,'includes_empty_full_and_all_residues':True})
B={pts.index((x,y,0)) for x in range(3) for y in range(3)}|{pts.index((x,y,1)) for x,y in [(0,0),(1,0),(2,0),(0,1)]}
nu=weights(B,27,diff)
assert len(B)==13 and nu[pts.index((1,0,0))]==12 and nu[pts.index((0,1,0))]==10
assert all(nu[i]==4 for i,v in enumerate(pts) if v[2]!=0)
assert sum(sorted(nu,reverse=True)[:4])==47 and sum(sorted(nu,reverse=True)[:5])==57
save('Thirteen-point worked spectrum data',{'max_four':47,'max_five':57,'min_four':sum(sorted(nu)[:4]),'selected_overlaps':[12,10]})
cycle_patterns=0
for p in [3,5,7,11,13]:
    best=[p+1]*(p+1)
    for mask in range(1<<p):
        k=mask.bit_count();edges=sum(bool(mask>>i&1) and bool(mask>>((i+1)%p)&1) for i in range(p))
        assert edges>=max(0,2*k-p,k-(p-1)//2)
        best[k]=min(best[k],edges);cycle_patterns+=1
    assert best==[max(0,2*k-p) for k in range(p+1)]
save('Complete odd-cycle occupancy minima',{'patterns':cycle_patterns,'primes':[3,5,7,11,13]})
layer_models=0;layer_translations=0
for p,n in [(3,3),(5,2),(7,2)]:
    pp,aa,dd=space(p,n);at={v:i for i,v in enumerate(pp)};U=list(product(range(p),repeat=n-1));M=len(U);N=len(pp)
    order=list(range(0,p,2))+list(range(1,p,2));q=(p-1)//2
    for layers in range(p):
        for mask in range(1<<M):
            partial=[u for j,u in enumerate(U) if mask>>j&1]
            B={at[u+(z,)] for z in order[:layers] for u in U}|{at[u+(order[layers],)] for u in partial}
            t=len(B);nu=weights(B,N,dd);c=max(0,t-q*M,2*t-N)
            for u in U:
                for sign in [1,p-1]:
                    assert nu[at[u+(sign,)]]==c;layer_translations+=1
            layer_models+=1
save('Odd-prime simultaneous layers, every partial subset',{'models':layer_models,'individual_shifts':layer_translations,'spaces':['F3^3','F5^2','F7^2']})
# Actual partial-coset construction, optimizing A inside the chosen plane.
pp,aa,dd=space(3,2);values={s:{r:-1 for r in range(9)} for s in range(4,9)};tested=0
for bm in range(511):
    C=[i for i in range(9) if bm>>i&1];r=len(C);nu=weights(C,9,dd)
    for s in range(4,9):
        v=sum(sorted(nu,reverse=True)[:s]);values[s][r]=max(values[s][r],v);tested+=1
for s in range(4,9):
    for r in range(9):
        assert values[s][r]==r*r-(9-s)*max(0,r-3,2*r-9)
        for q in range(3):
            t=9*q+r
            if r:
                lower=9*q*s+values[s][r];upper=min(t*t,s*t-s+1)
                assert lower<=upper
                if r in [1,8] or s==4 and r==6:assert lower==upper
save('All interior partial-plane constructions and equality residues',{'actual_partial_set_shift_sizes':tested,'parameter_triples':5*9*3,'shift_sizes':[4,5,6,7,8]})
M,u,a0,x,beta=sp.symbols('M u a0 x beta',real=True);a=M+u
F=(a-x)*(2*x-M+u)+a0*(3*x+a0-2*a)
assert sp.expand(sp.diff(F,x,2))==-4
assert sp.expand(F.subs(x,M)-a*u-a0*(M+a0-2*u))==0
assert sp.expand(F.subs(x,sp.Rational(2,3)*M)-((M/3+u)**2+a0*a0-2*u*a0))==0
spectral=a**3/(3*M)+(u-M/2)*a*(1-a/(3*M))
assert sp.simplify(spectral-sp.Rational(3,2)*a*u)==0
delta=Q(1,1000);eps=Q(1,30)
assert (1+delta)*delta<=eps**2
assert Q(1,9)-delta/3-delta*delta>0
lo=Q(7,15);hi=Q(2,3)
# beta-beta^2-1/10 is concave and strictly positive at both ends.
assert min(lo-lo*lo-Q(1,10),hi-hi*hi-Q(1,10))>0
# Cross-multiplying final contradiction yields beta^2-(8/15)beta+1/30;
# value at lo positive and derivative >=2lo-8/15>0.
assert lo*lo-Q(8,15)*lo+Q(1,30)==Q(1,450)
assert 2*lo-Q(8,15)>0
assert sp.expand((2*beta-sp.Rational(1,3))*(beta-sp.Rational(1,10))-beta**2)==beta**2-sp.Rational(8,15)*beta+sp.Rational(1,30)
save('Exact algebra and interval signs in the older spectral proof',{'delta':str(delta),'epsilon':str(eps),'spectral_identity':'3*a*u/2','concavity_second_derivative':-4,'final_polynomial_at_left':str(Q(1,450)),'interval_proof':'concavity endpoint signs; increasing positive quadratic'})
# Source-only candidate: finite Grassmann average, kept separate from chapter tests.
pp,aa,dd=space(3,3);zero=(0,0,0);lines=set()
for v in pp:
    if v!=zero:lines.add(frozenset(tuple((c*x)%3 for x in v) for c in range(3)))
S={(1,0,0)};observed=Q(sum(len(S&set(L)) for L in lines),len(lines));c=Q(3-1,27-1)
assert len(lines)==13 and observed==c==Q(1,13)
assert 1+(len(S)-1)*c==1
assert observed<1
source_candidate={'id':'070-NF01','source':'Lee (2018), Lemma14, p10','scope':'Expectation display only; no theorem refutation','lines':len(lines),'actual_mean':str(observed),'printed_mean':1,'exact_general_formula':'e+(|S|-e)c, e=1_{0 in S}','repair':'Replace the first equality by <=, or retain 0 in S; used S=A-A already contains 0.'}
Path('book/checks/070_root_lee_source_candidate.json').write_text(json.dumps(source_candidate,indent=2)+'\n')
result={'auditor':'GPT-6 Astra Pro /root; independent of writer','writer_module_imported':False,'formal_replay':False,'records':records,'all_pass':True,'source_candidate_separate':'070_root_lee_source_candidate.json'}
Path('book/checks/070_root_exact_review.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'records':len(records),'all_pass':True,'counts':[r['detail'] for r in records]},indent=2))
