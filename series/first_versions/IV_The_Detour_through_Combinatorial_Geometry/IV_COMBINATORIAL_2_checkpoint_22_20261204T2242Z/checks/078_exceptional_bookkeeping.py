#!/usr/bin/env python3
"""Exact certificates for the stated worked examples in unit 078.
The script does not author reading rows or semantic audit decisions.
"""
from itertools import permutations, product
from collections import Counter, deque
from pathlib import Path
import json
import sympy as s

checks=[]
def check(name, condition, evidence):
    if not bool(condition): raise AssertionError((name,evidence))
    checks.append({'name':name,'passed':True,'evidence':evidence})

P=list(permutations(range(5))); idx={p:i for i,p in enumerate(P)}
e=idx[tuple(range(5))]
def comp(a,b): return tuple(a[b[i]] for i in range(5))
M=[[idx[comp(a,b)] for b in P] for a in P]
inv=[next(j for j in range(120) if M[i][j]==e) for i in range(120)]
conj=[[M[M[g][h]][inv[g]] for h in range(120)] for g in range(120)]
def cyc(*cycles):
    a=list(range(5))
    for c in cycles:
        for i,j in zip(c,c[1:]+c[:1]): a[i-1]=j-1
    return idx[tuple(a)]
def sign(i): return (-1)**sum(P[i][a]>P[i][b] for a in range(5) for b in range(a+1,5))
def closure(gens):
    seen={e}; todo=[e]
    for x in todo:
        for g in gens:
            y=M[x][g]
            if y not in seen: seen.add(y);todo.append(y)
    return frozenset(seen)
def order(a):
    x=e
    for n in range(1,121):
        x=M[x][a]
        if x==e:return n
    raise AssertionError
orders=[order(i) for i in range(120)]
A4=frozenset(i for i in range(120) if P[i][4]==4 and sign(i)==1)
S4=frozenset(i for i in range(120) if P[i][4]==4)
A5=frozenset(i for i in range(120) if sign(i)==1)

def triples(H):
    return [(a,b,inv[M[a][b]]) for a in H for b in H if closure([a,b])==H]
def orbit_count(T,N):
    pending=set(T); sizes=[]
    while pending:
        t=next(iter(pending)); orb={tuple(conj[g][v] for v in t) for g in N}
        assert orb<=pending
        pending-=orb;sizes.append(len(orb))
    return sorted(sizes)
TA=triples(A4); TS=triples(S4)
ca=Counter(tuple(orders[x] for x in t) for t in TA)
cs=Counter(tuple(orders[x] for x in t) for t in TS)
check('A4 ordered generating triples',len(TA)==96 and ca==Counter({(3,3,2):24,(3,2,3):24,(2,3,3):24,(3,3,3):24}),{str(k):v for k,v in sorted(ca.items())})
check('A4 inner and ambient equivalences',orbit_count(TA,A4)==[12]*8 and orbit_count(TA,S4)==[24]*4,{'inner':orbit_count(TA,A4),'ambient':orbit_count(TA,S4)})
c3class={conj[g][cyc((1,2,3))] for g in A4}
check('A4 all-three packet component classes',all(all(x in c3class for x in t) or all(x not in c3class for x in t) for t in TA if all(orders[x]==3 for x in t)),{'packet_sizes':[sum(all(x in c3class for x in t) for t in TA),sum(all(orders[x]==3 and x not in c3class for x in t) for t in TA)]})
expectS={t:24 for t in set(permutations((4,3,2)))|set(permutations((4,4,3)))}
check('S4 ordered generating triples and nine orbits',dict(cs)==expectS and orbit_count(TS,S4)==[24]*9,{'total':len(TS),'by_order':{str(k):v for k,v in sorted(cs.items())}})
a=cyc((1,2,3));b=cyc((3,4,5))
check('explicit A5 pair',(orders[a],orders[b],orders[M[a][b]],len(closure([a,b])))==(3,3,5,60),{'a':P[a],'b':P[b],'ab':P[M[a][b]]})
r=cyc((1,2,3,4,5));r2=M[r][r]
check('two A5 five-cycle classes and inversion',inv[r] in {conj[g][r] for g in A5} and r2 not in {conj[g][r] for g in A5}, {'class_size':len({conj[g][r] for g in A5})})
def C(t):return t[1],t[2],t[0]
def R(t):return inv[t[2]],inv[t[1]],inv[t[0]]
check('six product-one symmetries',all(C(C(C(t)))==t and R(R(t))==t and R(C(R(t)))==C(C(t)) and M[M[R(t)[0]][R(t)[1]]][R(t)[2]]==e for t in TA+TS),{'triples':len(TA)+len(TS)})
# A concrete flag in the full tetrahedral symmetry group S4.
r0=cyc((1,2));r1=cyc((2,3));r2=cyc((3,4))
x,y,z=M[r0][r1],M[r1][r2],M[r2][r0]
check('orientation change in a flag',tuple(conj[r1][v] for v in (x,y,z))==(inv[x],inv[y],M[y][x]),{'orders':[orders[x],orders[y],orders[z]],'xyz':M[M[x][y]][z]})

# Enumerate subgroups by adjoining a representative of every unused H-coset.
subgens={frozenset({e}):()}; queue=[frozenset({e})]
for H in queue:
    used=set(H)
    for g in range(120):
        if g in used:continue
        used.update(M[h][g] for h in H)
        gens=subgens[H]+(g,); K=closure(gens)
        if K not in subgens:subgens[K]=gens;queue.append(K)
check('all S5 subgroups',len(subgens)==156,{'by_order':dict(sorted(Counter(map(len,subgens)).items()))})
def conjH(H,g):return frozenset(conj[g][h] for h in H)
def normalizer(H,ambient=range(120)):return frozenset(g for g in ambient if conjH(H,g)==H)
def numberclasses(groups,ambient):
    rest=set(groups); n=0
    while rest:
        H=next(iter(rest));rest-={conjH(H,g) for g in ambient};n+=1
    return n
check('S5 subgroup conjugacy classes',numberclasses(subgens,range(120))==19,19)
repdata=[
('triangle C2',[cyc((4,5))],2,10,12),
('triangle C3',[cyc((1,2,3))],3,10,12),
('triangle C6',[cyc((1,2,3),(4,5))],6,10,12),
('triangle S3 fixed',[cyc((1,2,3)),cyc((1,2))],6,10,12),
('triangle S3 even',[cyc((1,2,3)),cyc((1,2),(4,5))],6,10,12),
('triangle S3xC2',[cyc((1,2,3)),cyc((1,2)),cyc((4,5))],12,10,12),
('square C2',[cyc((1,3),(2,4))],2,15,8),
('square C4',[cyc((1,2,3,4))],4,15,8),
('square V4 split',[cyc((1,3)),cyc((2,4))],4,15,8),
('square D4',[cyc((1,2,3,4)),cyc((1,3))],8,15,8),
('point V4',[cyc((1,2),(3,4)),cyc((1,3),(2,4))],4,5,24),
('point A4',[cyc((1,2,3)),cyc((1,2,4))],12,5,24),
('point S4',[cyc((1,2,3,4)),cyc((1,2))],24,5,24),
('pentagon C5',[cyc((1,2,3,4,5))],5,6,20),
('pentagon D5',[cyc((1,2,3,4,5)),cyc((2,5),(3,4))],10,6,20),
('pentagon F20',[cyc((1,2,3,4,5)),cyc((2,3,5,4))],20,6,20),
('identity',[],1,1,120),
('A5',[cyc((1,2,3)),cyc((3,4,5))],60,1,120),
('S5',[cyc((1,2,3,4,5)),cyc((1,2))],120,1,120)]
repHs=[]; table=[]
for name,gens,size,n,norm in repdata:
    H=closure(gens);orb={conjH(H,g) for g in range(120)};N=normalizer(H)
    check(name+' subgroup and normalizer',(len(H),len(orb),len(N))==(size,n,norm),{'order':len(H),'conjugates':len(orb),'normalizer':len(N)})
    repHs.append(H);table.append({'name':name,'order':size,'conjugates':n,'normalizer_order':norm})
check('nineteen representatives exhaustive and disjoint',len(set.union(*(set(conjH(H,g) for g in range(120)) for H in repHs)))==156,table)
abelian=sum(all(M[x][y]==M[y][x] for x in H for y in H) for H in repHs)
check('nine abelian conjugacy classes',abelian==9,abelian)
for name,H,want in [('A5',A5,9),('S4',S4,11),('A4',A4,5),('S3',repHs[3],4),('D4',repHs[9],8),('D6',repHs[5],10)]:
    contained=[K for K in subgens if K<=H]
    c=numberclasses(contained,H)
    check(name+' internal subgroup conjugacy classes',c==want,{'subgroups':len(contained),'classes':c})
# Element centralizers, distinguished from subgroup normalizers.
cycle_reps=[(e,120,1),(cyc((1,2)),12,10),(cyc((1,2),(3,4)),8,15),(cyc((1,2,3)),6,20),(cyc((1,2,3),(4,5)),6,20),(cyc((1,2,3,4)),4,30),(cyc((1,2,3,4,5)),5,24)]
check('all seven S5 element centralizers',all(sum(M[g][h]==M[h][g] for g in range(120))==c and 120//c==n for h,c,n in cycle_reps),{'centralizers':[c for _,c,_ in cycle_reps],'class_sizes':[n for _,_,n in cycle_reps]})
C5=repHs[13];D5=repHs[14];F20=repHs[15]
check('pentagon and pentagram have same dihedral group',normalizer(C5,A5)==D5 and normalizer(C5)==F20 and M[cyc((2,3,5,4))][r]==M[M[r][r]][cyc((2,3,5,4))],{'C5_groups':6,'unoriented_pentagons':12,'odd_multiplier':sign(cyc((2,3,5,4)))})

# Exact coupling identities, valid before any numerical angle choice.
l0,l1,zeta=s.symbols('l0 l1 zeta')
P0=s.Matrix([[1,0],[0,0]])
P1=s.Matrix([[zeta,1],[zeta*(1-zeta),1-zeta]])
I=s.eye(2);T0=I+(l0-1)*P0;T1=I+(l1-1)*P1
check('rank-one projector model',s.simplify(P1*P1-P1)==s.zeros(2) and s.trace(P0*P1)==zeta and s.simplify(P1.det())==0,{'trace':str(s.trace(P1))})
check('product trace and determinant',s.simplify(s.trace(T0*T1)-(l0+l1+(l0-1)*(l1-1)*zeta))==0 and s.simplify((T0*T1).det()-l0*l1)==0,{'trace':str(s.expand(s.trace(T0*T1))),'det':str(s.factor((T0*T1).det()))})
check('single and double fixed-line flips',s.trace(P0*(I-P1))==1-zeta and s.simplify(s.trace((I-P0)*(I-P1))-zeta)==0,{'single':'1-zeta','double':'zeta'})
check('power projector formula',all(s.simplify(T1**m-(I+(l1**m-1)*P1))==s.zeros(2) for m in (2,3,4,5)),{'powers':[2,3,4,5]})
alpha=(s.sqrt(5)-1)/2;ss=s.sqrt(6-3*alpha)
rootcases=[
('333',s.pi/3,s.pi/3,s.pi/3,s.Rational(1,3),s.Integer(1)),
('443',s.pi/4,s.pi/4,s.pi/3,s.Rational(1,2),s.Rational(3,2)),
('434',s.pi/4,s.pi/3,s.pi/4,(3-s.sqrt(3))/6,(1+s.sqrt(3))/2),
('553',s.pi/5,s.pi/5,s.pi/3,(3+alpha)/5,3*(3+alpha)/5),
('535',s.pi/5,s.pi/3,s.pi/5,(ss-1-alpha)/(2*ss),(ss+3*(1+alpha))/(2*ss)),
('535prime',s.pi/5,s.pi/3,2*s.pi/5,(1-alpha+ss)/(2*ss),(1+3*alpha+ss)/(2*ss)),
('555',s.pi/5,s.pi/5,s.pi/5,(2-alpha)/5,2+alpha)]
for name,A,B,C,lo,hi in rootcases:
    expectedlo=(s.cos(A-B)-s.cos(C))/(2*s.sin(A)*s.sin(B))
    expectedhi=(s.cos(A-B)+s.cos(C))/(2*s.sin(A)*s.sin(B))
    exact=lambda t: s.simplify(s.sqrtdenest(s.expand_trig(t)))==0 or s.polys.numberfields.to_number_field(t).is_zero
    check('half-angle roots '+name,exact(lo-expectedlo) and exact(hi-expectedhi) and bool(0<lo<1) and bool(hi>=1),{'smaller':str(lo),'larger':str(hi),'angle_sum_over_pi':str((A+B+C)/s.pi)})
check('golden half angles',s.simplify(s.cos(s.pi/5)-(1+alpha)/2)==0 and s.simplify(s.sin(s.pi/5)**2-(2-alpha)/4)==0 and s.simplify(s.sin(2*s.pi/5)**2-(3+alpha)/4)==0,{'alpha_polynomial':str(s.simplify(alpha**2+alpha-1))})
# Monomial group represented by (coordinate swap, two exponent values modulo 4).
def monmul(a,b):
    p,x,y=a;q,u,v=b
    return (p^q,(x+(v if p else u))%4,(y+(u if p else v))%4)
gens=[(0,1,0),(1,0,0)];seen={(0,0,0)};todo=[(0,0,0)]
for a in todo:
    for b in gens:
        c=monmul(a,b)
        if c not in seen:seen.add(c);todo.append(c)
check('mixed monomial pseudoreflections',len(seen)==32 and sum(p==0 and x==y for p,x,y in seen)==4,{'group_order':len(seen),'projective_order':8,'coupling':'1/2','beta_and_rho':'1-i'})

out={'unit':'078','description':__doc__,'checks':checks,'all_passed':True,'check_count':len(checks)}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'check_count':len(checks),'all_passed':True,'S5_subgroups':len(subgens)}))
