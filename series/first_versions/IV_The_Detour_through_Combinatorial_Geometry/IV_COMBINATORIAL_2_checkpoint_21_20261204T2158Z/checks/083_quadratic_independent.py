"""Independent definitions-based controls for unit083; no author-checker import.

Uniform assertions are proved in the chapter and audited separately. This file
checks free words exactly and complete stated finite models, not profinite
compactness or a general presentation of the operation group.
"""
from collections import Counter, deque
from itertools import permutations, product
from math import gcd, lcm
from pathlib import Path
import hashlib, json, time

B=Path(__file__).resolve().parents[1]
started=time.time(); records=[]
def passed(name,**data): records.append(dict(name=name,status='PASS',**data))
def red(w):
 out=[]
 for x in w:
  if out and out[-1]==-x:out.pop()
  else:out.append(x)
 return tuple(out)
def inv(w):return tuple(-x for x in w[::-1])
def concat(*ws):return red(x for w in ws for x in w)
def apply(f,w):return concat(*(f[x-1] if x>0 else inv(f[-x-1]) for x in w))
def compose(f,g):return tuple(apply(f,w) for w in g)
identity=((1,),(2,)); h=((1,),(2,),(-2,-1))
Js=((0,1),(1,2),(0,2))
def from_retained(J,a,b):
 if J==(0,1):return (a,b)
 if J==(1,2):return (concat(inv(b),inv(a)),a)
 return (a,concat(inv(a),inv(b)))
ops={}
for J in Js:
 for k in J:
  ops[(J,k)]=from_retained(J,inv(h[J[0]]) if k==J[0] else h[J[0]],inv(h[J[1]]) if k==J[1] else h[J[1]])
for (J,k),f in ops.items():
 assert compose(f,f)==identity
 for j in J:assert apply(f,h[j])==(inv(h[j]) if j==k else h[j])
 assert concat(apply(f,h[0]),apply(f,h[1]),apply(f,h[2]))==()
assert len(set(ops.values()))==6
expected=[((-1,),(2,)),((1,),(-2,)),((1,2,2),(-2,)),((-2,-1,-2),(2,)),((-1,),(1,1,2)),((1,),(-1,-2,-1))]
assert list(ops.values())==expected
passed('six substitutions derived from the retained basis and product relation',involutions=6,retained_basis_tests=12)

def parity(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
sigmas=list(permutations(range(3)))
signed={p:tuple(h[p[i]] if parity(p)==1 else inv(h[p[i]]) for i in range(2)) for p in sigmas}
for p in sigmas:
 ip=tuple(p.index(i) for i in range(3));assert compose(signed[p],signed[ip])==identity
 for (J,k),f in ops.items():
  lhs=compose(compose(signed[p],f),signed[ip]);key=(tuple(sorted(p[j] for j in J)),p[k])
  # The retained-pair order is irrelevant, but dictionary keeps its declared order.
  target=next(g for (L,i),g in ops.items() if set(L)==set(key[0]) and i==key[1])
  assert lhs==target
assert len({compose(compose(signed[p],expected[0]),signed[tuple(p.index(i) for i in range(3))]) for p in sigmas})==6
passed('signed conjugation and a free six-element orbit',conjugation_identities=36)

def exponent(w,i):return sum(1 if x==i else -1 if x==-i else 0 for x in w)
def mat(f):return (exponent(f[0],1),exponent(f[1],1),exponent(f[0],2),exponent(f[1],2))
def mm(A,C,n=None):
 a,b,c,d=A;e,f,g,h0=C;out=(a*e+b*g,a*f+b*h0,c*e+d*g,c*f+d*h0)
 return tuple(x%n for x in out) if n else out
def det(A):a,b,c,d=A;return a*d-b*c
oplist=list(ops.items()); yes=[]
for i,((J,k),f) in enumerate(oplist):
 for j,((L,l),g) in enumerate(oplist):
  answer=(J==L)
  assert (compose(f,g)==compose(g,f))==answer
  assert (mm(mat(f),mat(g),3)==mm(mat(g),mat(f),3))==answer
  if answer:yes.append([i,j])
assert len(yes)==12
R=expected[0];Q=expected[3]
assert compose(R,Q)[0]==(-2,1,-2) and compose(Q,R)[0]==(2,1,2)
passed('complete commuting criterion and the wrong transposition',ordered_comparisons=36,commuting_ordered_pairs=12,wrong_images=[list(compose(R,Q)[0]),list(compose(Q,R)[0])])

a=expected[3];b=compose(expected[0],expected[1]);ab=compose(a,b)
assert ab==compose(b,a)==((2,1,2),(-2,)) and compose(ab,ab)==identity
def normal(syllables):
 out=[]
 for label,value in syllables:
  if not value:continue
  if out and out[-1][0]==label:
   v=out.pop()[1]^value
   if v:out.append((label,v))
  else:out.append((label,value))
 return out
formal=[(1,2),(0,3),(1,2),(0,3)]
assert normal(formal)==formal
passed('missing relation in exact free words and formal free-product syllables',actual_ab=[list(x) for x in ab],formal_reduced_length=len(normal(formal)))

def pc(p,q):return tuple(p[q[i]] for i in range(len(p)))
def closure(gens,multiply,one):
 todo=[one];seen={one}
 for a0 in todo:
  for g in gens:
   b0=multiply(a0,g)
   if b0 not in seen:seen.add(b0);todo.append(b0)
 return seen
r=tuple((-x)%4 for x in range(4));s=tuple((1-x)%4 for x in range(4));one4=tuple(range(4))
dihedral=closure([r,s],pc,one4)
assert len(dihedral)==8 and pc(pc(r,s),pc(r,s))==tuple((x-2)%4 for x in range(4))!=one4
for f in [lambda v:r if v&2 else one4,lambda v:s if v&1 else one4,lambda v:one4]:
 for u,v in product(range(4),repeat=2):assert f(u^v)==pc(f(u),f(v))
passed('continuous finite-factor detector for the profinite word',dihedral_order=8,factor_multiplication_tests=48,half_turn=list(pc(pc(r,s),pc(r,s))))

Rmat=mat(expected[0]);Pmat=mat(signed[(1,0,2)]);Cmat=mat(signed[(1,2,0)])
matrix_models=[]
for n in [1,2,3,4,5,6,8,9,10,12,15,16]:
 one=(1%n,0,0,1%n);units=[u for u in range(n) if gcd(u,n)==1]
 gens=[tuple(x%n for x in M) for M in [Rmat,Pmat,Cmat]]
 discrete=closure(gens,lambda A,C:mm(A,C,n),one)
 unitgens=gens+[(u,0,0,1%n) for u in units]
 full=closure(unitgens,lambda A,C:mm(A,C,n),one)
 allgl={M for M in product(range(n),repeat=4) if gcd(det(M),n)==1}
 assert full==allgl
 signs={1%n,(-1)%n};assert discrete=={M for M in allgl if det(M)%n in signs}
 for J in Js:
  vectors=[(exponent(h[i],1),exponent(h[i],2)) for i in J]
  A=(vectors[0][0],vectors[1][0],vectors[0][1],vectors[1][1]);da=det(A)
  Ai=(A[3]//da,-A[1]//da,-A[2]//da,A[0]//da)
  for u,v in product(units,repeat=2):assert mm(mm(A,(u,0,0,v)),Ai,n) in full
 fibres=Counter(det(M)%n for M in allgl)
 assert len(set(fibres.values()))==1
 assert (discrete==full)==(n in {1,2,3,4,6})
 item=dict(n=n,all_invertible_matrices=len(allgl),discrete=len(discrete),determinant_fibres=dict(sorted(fibres.items())))
 matrix_models.append(item);passed('complete exact matrix images from elementary generators',**item)
 if n==4:assert len(full)==len(discrete)==96
 if n==12:
  assert len(discrete)==2304 and len(full)==4608 and set(fibres.values())=={1152}
  remaining=set(full);orbits=[]
  while remaining:
   seed=next(iter(remaining));orb=closure(gens,lambda A,C:mm(A,C,n),seed)
   assert orb<=remaining;remaining-=orb;orbits.append(orb)
  assert sorted(map(len,orbits))==[2304,2304]
  assert {frozenset(det(M)%n for M in orb) for orb in orbits}=={frozenset([1,11]),frozenset([5,7])}
  switch=(5,0,0,1);assert mm(switch,switch,n)==one
  assert {mm(M,switch,n) for M in orbits[0]}==orbits[1]
  for M in full:
   d=pow(det(M)%n,-1,n);Mi=tuple((d*x)%n for x in (M[3],-M[1],-M[2],M[0]))
   assert mm(Mi,M,n)==one
  twelve_orbits=dict(orbit_sizes=[2304,2304],bases=4608,target_automorphism_quotient_points=1,actual_pair_representative=(5,0,0,1))
passed('global-sign obstruction and complete marking quotients at twelve',**twelve_orbits)

small=[]
for n in range(1,1001):
 units=[u for u in range(n) if gcd(u,n)==1];answer=set(units)<={1%n,(-1)%n}
 assert answer==(n in {1,2,3,4,6})
 if answer:small.append(n)
passed('bounded control of the proved unit classification',moduli=1000,accepted=small)

def porder(p):
 q=tuple(range(len(p)))
 for k in range(1,121):
  q=pc(q,p)
  if q==tuple(range(len(p))):return k
 raise AssertionError('order bound')
exceptional=[]
for degree,even in [(4,True),(4,False),(5,True),(5,False)]:
 G=[p for p in permutations(range(degree)) if not even or parity(p)==1];e=lcm(*(porder(p) for p in G));us=[u for u in range(e) if gcd(u,e)==1]
 orders=[]
 for u in us:
  v=1
  for k in range(1,17):
   v=v*u%e
   if v==1:orders.append(k);break
 exceptional.append(dict(group=('A' if even else 'S')+str(degree),order=len(G),exponent=e,units=len(us),unit_order_distribution=dict(sorted(Counter(orders).items()))))
assert [x['exponent'] for x in exceptional]==[6,12,30,60]
assert [x['units'] for x in exceptional]==[2,4,8,16]
assert [x['unit_order_distribution'] for x in exceptional]==[{1:1,2:1},{1:1,2:3},{1:1,2:3,4:4},{1:1,2:7,4:8}]
passed('source exceptional-exponent table reconstructed from permutations',rows=exceptional)

def p_inverse(p):return tuple(p.index(i) for i in range(len(p)))
def ppow(p,k):
 q=tuple(range(len(p)))
 for _ in range(k):q=pc(q,p)
 return q
def power_triple(H,J,u,v):
 out=list(H);out[J[0]]=ppow(H[J[0]],u);out[J[1]]=ppow(H[J[1]],v)
 if J==(0,1):out[2]=p_inverse(pc(out[0],out[1]))
 elif J==(1,2):out[0]=p_inverse(pc(out[1],out[2]))
 else:out[1]=pc(p_inverse(out[0]),p_inverse(out[2]))
 return tuple(out)
nonabelian=[]
for name,G in [('D8',dihedral),('S3',set(permutations(range(3)))),('A4',{p for p in permutations(range(4)) if parity(p)==1})]:
 G=list(G);one=tuple(range(len(G[0])));e=lcm(*(porder(p) for p in G));units=[u for u in range(e) if gcd(u,e)==1];tests=0;generating=0
 for a0,b0 in product(G,repeat=2):
  H=(a0,b0,p_inverse(pc(a0,b0)));before=closure([a0,b0],pc,one)
  if len(before)==len(G):generating+=1
  for J in Js:
   for u,v in product(units,repeat=2):
    actual=power_triple(H,J,u,v);sign=power_triple(H,J,1 if u==1 else e-1,1 if v==1 else e-1)
    assert actual==sign and pc(pc(actual[0],actual[1]),actual[2])==one
    assert closure(list(actual[:2]),pc,one)==before;tests+=1
 nonabelian.append(dict(group=name,exponent=e,actual_pairs=len(G)**2,generating_pairs=generating,all_peripheral_power_tests=tests))
passed('nonabelian sign reduction on all actual and generating pairs',models=nonabelian)

result=dict(unit='083',date='2026-12-04',status='PASS',main_sha256=hashlib.sha256((B/'chapters/083_universal_power_operations.tex').read_bytes()).hexdigest(),script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),elapsed_seconds=round(time.time()-started,3),records=records,records_count=len(records),scope='Fresh exact reconstruction from definitions; no source or writer certificate imported. General topological and universal arguments were read and checked separately; no formal verification is claimed.')
(B/'checks/083_quadratic_independent.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='records'},indent=2))
