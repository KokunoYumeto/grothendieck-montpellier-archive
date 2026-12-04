#!/usr/bin/env python3
"""Independent exact review of unit 069; no writer code is imported.
Finite checks corroborate the separately read proofs. They do not prove the
infinite-group theorem or any open conjecture. Source candidates stay outside
chapter exposition.
"""
from pathlib import Path
from itertools import product, permutations, combinations
from fractions import Fraction as Q
from collections import Counter
import hashlib, json, sympy as sp
ROOT=Path(__file__).resolve().parents[2]
records=[]
def record(name, **data): records.append({'name':name,'status':'PASS',**data})
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class Group:
 def __init__(self, moduli):
  self.moduli=moduli; self.points=list(product(*(range(m) for m in moduli))); self.N=len(self.points)
  index={x:i for i,x in enumerate(self.points)}
  self.plus=[[index[tuple((a+b)%m for a,b,m in zip(x,y,moduli))] for y in self.points] for x in self.points]
  self.neg=[index[tuple(-a%m for a,m in zip(x,moduli))] for x in self.points]
  self.subsets=[frozenset(i for i in range(self.N) if mask>>i&1) for mask in range(1<<self.N)]
 def add(self,A,B): return frozenset(self.plus[a][b] for a in A for b in B)
 def conv(self,A,B):
  r=[0]*self.N
  for a in A:
   for b in B:r[self.plus[a][b]]+=1
  return r
 def stabilizer(self,A): return frozenset(h for h in range(self.N) if self.add(A,{h})==A)
 def satcores(self,A,H):
  parts=[]; remain=set(A)
  while remain:
   a=min(remain); block=self.add({a},H)&A; parts.append(block); remain-=block
  return [frozenset().union(*(parts[i] for i in range(len(parts)) if mask>>i&1)) for mask in range(1,1<<len(parts))]
def cap(r,t):return sum(min(x,t) for x in r)
def popular(r,t):return frozenset(i for i,x in enumerate(r) if x>=t)
def Ft(n,t):return Q(3*t*n-4*t*t+2*t,3)
counts=Counter(); groupcounts=[]
for mods in [(2,),(3,),(4,),(5,),(6,),(7,),(2,2),(2,3),(2,2,2)]:
 g=Group(mods); start=counts.copy()
 for A in g.subsets[1:]:
  a=len(A)
  for B in g.subsets[1:]:
   b=len(B); r=g.conv(A,B); C=popular(r,1); sr=sorted(r,reverse=True)
   counts['pairs']+=1
   rd=g.conv(A,{g.neg[x] for x in B})
   assert sum(x*x for x in r)==sum(x*x for x in rd); counts['energies']+=1
   if len(C)<a+b:
    H=g.stabilizer(C); h=len(H); rho=len(g.add(A,H))-a+len(g.add(B,H))-b
    assert len(C)==a+b-h+rho
    assert all(r[x]>=h-rho for x in C)
    counts['critical_pairs']+=1
   for t in range(1,min(a,b)+1):
    ct=cap(r,t); pt=popular(r,t); heavy=popular(r,t+1)
    assert ct==sum(len(popular(r,j)) for j in range(1,t+1))
    assert a*b-ct==max(sum(sr[:k])-k*t for k in range(g.N+1))
    y=len(heavy)*b-sum(r[x] for x in heavy)
    edges=sum(r[x] for x in range(g.N) if x not in heavy)
    assert y>=0 and ct==a*b-len(heavy)*(b-t)+y==t*len(heavy)+edges
    counts['clipping_and_ferrers']+=1
    if t<2 or ct>=t*(a+b-t):continue
    H=g.stabilizer(pt); h=len(H)
    found=[]
    for U in g.satcores(A,H):
     for V in g.satcores(B,H):
      ell=a+b-len(U)-len(V)
      if ell>t-1:continue
      rr=g.conv(U,V)
      if g.add(U,V)!=pt or popular(rr,t)!=pt:continue
      rho=len(g.add(U,H))-len(U)+len(g.add(V,H))-len(V); d=h-rho
      assert d>=t+1 and min(len(U),len(V))>=t+1
      assert len(pt)==len(U)+len(V)-d<len(U)+len(V)-t
      assert ct>=t*(a+b)-t*t-(t-ell)*(d-t)>=t*(a+b)-t*h
      for alpha in A-U: assert len(g.add({alpha},V)-pt)>=d
      for beta in B-V: assert len(g.add(U,{beta})-pt)>=d
      assert all(r[x]<=ell for x in range(g.N) if x not in pt)
      counts['saturated_cores']+=1; counts['nontrivial_deletion_cores']+=bool(ell)
      if ell==t-1:
       for z in set(range(g.N))-(set(A)|set(g.add(U,H))):
        assert cap(g.conv(A|{z},B),t)>=t*(a+b+1-t); counts['genuinely_new_points']+=1
       for z in set(range(g.N))-(set(B)|set(g.add(V,H))):
        assert cap(g.conv(A,B|{z}),t)>=t*(a+b+1-t); counts['genuinely_new_points']+=1
      found.append((U,V))
    if ct<Ft(a+b,t):
     assert found,(mods,A,B,t,ct); counts['below_current_threshold']+=1
   if g.N<=6:
    for z in range(g.N):
     Bz=g.add(B,{z}); U=A|Bz; V=A&Bz
     r0=g.conv(A,Bz); r1=g.conv(U,V); rem=g.conv(A-Bz,Bz-A)
     assert all(x==y+w for x,y,w in zip(r0,r1,rem))
     assert len(U)+len(V)==a+b
     for t in range(1,min(a,b)+1):assert cap(r1,t)<=cap(r0,t)
     counts['dyson_transforms']+=1
 groupcounts.append({'moduli':mods,**dict(counts-start)})
record('Finite abelian-group clipping, energy, Ferrers and critical Kneser identities',groups=groupcounts,counts=dict(counts))
record('Saturated cores, all quantitative conclusions and genuine new-point extension',core_count=counts['saturated_cores'],nontrivial_deletion_count=counts['nontrivial_deletion_cores'],new_point_count=counts['genuinely_new_points'],below_current_threshold=counts['below_current_threshold'],scope='Every nonempty ordered pair in the listed finite groups; no general theorem follows from this enumeration.')
record('Pointwise Dyson decomposition',transforms=counts['dyson_transforms'])
# Complete displayed profiles.
g=Group((12,)); H=frozenset([0,3,6,9]); A=H|{1}; B=H; r=g.conv(A,B)
assert r==[4,1,0,4,1,0,4,1,0,4,1,0] and cap(r,2)==12 and cap(r,3)==16
assert 16<3*9+(-4*3*3+2*3+2)//3==17 and 16==3*9-2*9+9-2
record('C12 strict separation from the reported predecessor threshold',multiplicities=r,C2=12,C3=16,new_threshold=17,reported_2013_threshold=16)
g=Group((13,)); r=g.conv(frozenset(range(5)),frozenset(range(4)))
assert sorted((x for x in r if x),reverse=True)==[4,4,3,3,2,2,1,1]
assert cap(r,2)==14
record('C13 Ferrers example',positive_profile=sorted((x for x in r if x),reverse=True),heavy_rows=4,missing_heavy_rectangle_boxes=2,light_pairs=6,capped_total=14)
# The exceptional t=2 contradiction is an exact symbolic calculation.
a,b,v=sp.symbols('a b v')
den=a+(a-b*b/2+b-sp.Rational(3,2))*(b-1)
pol=sp.expand(2*((a+sp.Rational(3,2)*b-sp.Rational(5,2))*den-a*a*b))
coeff=sp.expand(pol).coeff(a)
assert sp.expand(coeff-(-b**3+6*b**2-10*b+3))==0
assert sp.expand(coeff.subs(b,v+3))==-v**3-3*v**2-v
terminal=sp.expand(2*pol.subs(a,b))
assert terminal==-5*b**4+26*b**3-50*b**2+40*b-15
assert sp.expand(terminal.subs(b,v+3))==-5*v**4-34*v**3-86*v**2-98*v-48
record('Exceptional base-case energy contradiction for every b at least three',coefficient=str(coeff),after_b_equals_3_plus_v=str(sp.expand(terminal.subs(b,v+3))))
# Exact rational checks on every numerical branch through t=100.
nt=nc1=nc2=0
for t in range(3,101):
 for u in range(1,t-1):
  f=Q((t-1)**2,3*u)-u+Q(2*t-5,3)
  assert f>=Q(t-1,3*(t-2))>0; nt+=1
 for ell in range(t):
  assert -t*t+t-ell>Q(-4*t*t+2*t,3); nc1+=1
  for d in range(t+1,3*t+2):
   if 3*ell<=2*t:
    assert Ft(0,t-1)-ell-2*t+2>=Ft(0,t)
   elif d<=2*t-2:
    assert -t*ell-t*d+ell*d>=-2*t*t+2*t+ell*(t-2)>Ft(0,t)
   else:
    S=d-2*t+2
    assert -t*ell-t*d+t*S+ell*(d-S)==-2*t*t+2*t+ell*(t-2)>Ft(0,t)
   nc2+=1
record('Integer margins in the Ferrers restriction and both Dyson deletion cases',small_input_parameter_pairs=nt,union_deletion_parameters=nc1,intersection_deletion_parameters=nc2)
# Exact symbolic terminal-case bounds and conjectural remainder implication.
n,t,c,d,h,rho=sp.symbols('n t c d h rho')
assert sp.expand(t*(n-h+(h-c-d))+t*(c-t+1)+(t-1)*d-(t*n-t*t+t-d))==0
assert sp.expand(t*(n-h+(h-c-d))+c*d-(t*n-t*t+(t-c)*(t-d)))==0
remcount=0
for tv in range(2,151):
 for hv in range(1,tv):
  s=(tv-1)//hv; u=tv-s*hv
  assert 1<=u<=hv and Q(u*(hv-u))==Q(tv*u-(s+1)*u*u,s)
  assert Q(u*(hv-u))<=Q(tv*tv,4*s*(s+1))<=Q(tv*tv,8)
  remcount+=1
record('Terminal small-slice inequalities and numerical implication of the open conjecture',remainder_parameters=remcount,open_conjecture_proved=False)
# Classical nine-eighths examples, including full no-core check at q=1.
barriers=[]
for q in range(1,21):
 g=Group((9*q,)) if q==1 else None
 N=9*q; H=set(range(0,N,3)); A=H|{(1+x)%N for x in H}; r=[0]*N
 for x in A:
  for y in A:r[(x+y)%N]+=1
 assert cap(r,4*q)==30*q*q and popular(r,4*q)==frozenset((1+x)%N for x in H)
 assert 30*q*q==4*q*(12*q)-Q(9,8)*(4*q)**2
 barriers.append({'q':q,'size':6*q,'height':4*q,'capped_total':cap(r,4*q)})
no_core=0
for N,A,tv in [(5,{0,1},2),(6,{0,1,3,4},3),(9,{0,1,3,4,6,7},4)]:
 g=Group((N,)); A=frozenset(A); r=g.conv(A,A); p=popular(r,tv)
 assert cap(r,tv)==2*tv*len(A)+((-4*tv*tv+2*tv+2)//3)
 for U in g.subsets[1:]:
  if not U<=A:continue
  for V in g.subsets[1:]:
   if not V<=A:continue
   rr=g.conv(U,V); assert not(g.add(U,V)==p==popular(rr,tv)); no_core+=1
record('Nine-eighths barrier and sharp equality cases',families=barriers,all_subset_pairs_excluding_any_core=no_core)
# All dense pairs and all injections into G, for groups of order at most four.
matching=parameters=0
for mods in [(2,),(3,),(4,),(2,2)]:
 g=Group(mods); N=g.N
 for A in g.subsets[1:]:
  for B in g.subsets[1:]:
   if len(A)+len(B)<N+1:continue
   M=min(len(A),len(B)); r=g.conv(A,B)
   for values in permutations(range(N),len(A)):
    tau=dict(zip(sorted(A),values)); R={g.plus[a][b] for a in A for b in B if b!=tau[a]}; matching+=1
    forbidden=sum(tau[a] in B for a in A)
    assert forbidden<=M
    if M==1:assert len(R)==N-1
    for tv in range(2,M+1):
     assert len(R)>=Q(N)-Q(4*tv,3)-Q(M,tv)+Q(5,3)
     assert cap(r,tv)<=tv*len(R)+forbidden; parameters+=1
record('Restricted sumsets with every injective forbidden map in small groups',injections=matching,integer_bounds=parameters)
g=Group((11,)); A=frozenset(range(6)); r=g.conv(A,A); R=sorted({(a+b)%11 for a in A for b in A if a!=b})
assert r==[1,2,3,4,5,6,5,4,3,2,1] and R==list(range(1,10)) and cap(r,2)==20 and cap(r,3)==27
assert Q(11)-Q(8,3)-3+Q(5,3)==7 and Q(11)-4-2+Q(5,3)==Q(20,3)
record('Restricted C11 interval and exact integer improvements',multiplicities=r,restricted_set=R,C2=20,C3=27,parameter_two_bound='7',parameter_three_bound='20/3',integer_consequence=7)
# Bounds for optimizing t use integer-square comparisons instead of float rounding.
for M in range(2,10001):
 tv=next(k for k in range(1,M+1) if 4*k*k>=3*M)
 assert 2<=tv<=M and 4*(tv-1)**2<3*M<=4*tv*tv
record('Square-root optimizer has an admissible ceiling',M_values=9999)
out={'unit':'069','reviewer':'root, independent of quadratic writer','chapter_sha256':sha(ROOT/'book/chapters/069_popular_sums.tex'),'records':records,'record_count':len(records),'status':'PASS'}
(ROOT/'book/checks/069_root_exact_review.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(records),'counts':dict(counts),'dense_injections':matching,'integer_bounds':parameters},indent=2))
