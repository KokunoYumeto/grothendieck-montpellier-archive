"""Independent finite checks of the explicitly read support examples.
No primary text extraction or page-summary generation occurs here.
"""
from itertools import combinations, product
from pathlib import Path

def subsets(E):
 return [frozenset(c) for k in range(len(E)+1) for c in combinations(E,k)]
def support_data(E,edge_list):
 edges={frozenset(e) for e in edge_list}
 def orth(x,y):return frozenset((x,y)) in edges and x!=y
 def polar(A):return frozenset(x for x in E if all(orth(x,y) for y in A))
 def cl(A):return polar(polar(A))
 closed=[A for A in subsets(E) if cl(A)==A]
 return orth,polar,cl,closed
out=[]
for name,E,edges,expected in [
 ('MO2',tuple('abcd'),['ab','cd'],6),
 ('O6',('ap','a','b','bp'),[('ap','a'),('a','b'),('b','bp')],6)]:
 o,N,cl,closed=support_data(E,edges)
 assert len(closed)==expected
 out.append(f'{name}: all {2**len(E)} subsets checked; {len(closed)} closed supports: '+repr(closed))
 if name=='MO2':
  A,B,C=map(frozenset,[['a'],['b'],['c']])
  assert A & cl(B|C)==A and cl((A&B)|(A&C))==frozenset()
 else:
  assert cl({'a','b'}) & N({'a'})==frozenset({'ap','b'}) !=cl({'b'})

M=('a','b','X','p','e','w','h','g');L=tuple(x for x in M if x!='X')
point_edges=['ab','ap','bp','ae','bw','pw','eh','hg','gw']
R_edges={frozenset(e) for e in point_edges}|{frozenset(('X',x)) for x in ('a','b','w')}
R=lambda x,y:x!=y and frozenset((x,y)) in R_edges
le=lambda x,y:x==y or (y=='X' and x in ('a','b'))
fine=lambda x,y:le(x,y) or (x=='p' and y=='X')
principal=lambda x:frozenset(y for y in M if le(y,x))
def carrier(z,x):
 candidates=[y for y in M if le(y,x) and fine(z,y)]
 least=[y for y in candidates if all(le(y,t) for t in candidates)]
 assert len(least)==1
 return least[0]
rho=lambda x,y:fine(x,y) and carrier(x,y)==y
for order in (le,fine):
 assert all(order(x,x) for x in M)
 assert all(not(order(x,y) and order(y,x)) or x==y for x,y in product(M,repeat=2))
 assert all(not(order(x,y) and order(y,z)) or order(x,z) for x,y,z in product(M,repeat=3))
assert all(not le(x,y) or fine(x,y) for x,y in product(M,repeat=2))
for z,x in product(M,repeat=2):
 if fine(z,x):carrier(z,x)
assert all(R(x,y)==R(y,x) for x,y in product(M,repeat=2)) and all(not R(x,x) for x in M)
assert all(not(R(x,y) and rho(a,x) and rho(b,y)) or R(a,b) for x,y,a,b in product(M,repeat=4))
assert all(not(le(a,x) and le(b,x) and a!=b) or R(a,b) for x,a,b in product(M,repeat=3))
def compat(x,y):
 A,B=principal(x),principal(y)
 return all(R(a,b) for a in A-B for b in B-A)
figures=[F for F in subsets(M) if all(principal(x)<=F for x in F) and all(compat(x,y) for x in F for y in F)]
figset=set(figures)
disjF=lambda F,G: F.isdisjoint(G) and F|G in figset
ordinary_edges=[(x,y) for x,y in combinations(M,2) if disjF(principal(x),principal(y))]
orth,N,cl,closed=support_data(M,ordinary_edges)
assert {frozenset(e) for e in ordinary_edges}=={frozenset(e) for e in point_edges}
assert len(closed)==18
ell=lambda F:frozenset(p for p in L if any(fine(p,x) for x in F))
U=lambda X:frozenset(p for p in L if rho(p,X))
assert all(U(x) for x in M)
assert all(R(x,y)==all(orth(p,q) for p in U(x) for q in U(y)) for x,y in product(M,repeat=2))
assert all(disjF(F,G)==all(orth(p,q) for p in ell(F) for q in ell(G)) for F,G in product(figures,repeat=2))
assert all(not(compat(x,y) and x!=y) or all(orth(p,q) for p in U(x) for q in U(y)) for x,y in product(M,repeat=2))
for x,y in product(M,repeat=2):
 K=principal(x)&principal(y)
 exterior=all(orth(p,q) for p in ell(principal(x))-ell(K) for q in ell(principal(y))-ell(K))
 assert exterior==compat(x,y)
# Old absorption, using the whole-principal-figure polarity.
for x in M:
 H=cl(principal(x)) & N(principal(x)-{x})
 assert all(fine(z,x) for z in H)
 assert H==U(x)
# Old support-witness condition on refinements of elementary parents.
for x in M:
 for F in figures:
  if not all(fine(z,x) for z in F):continue
  for y in M:
   if disjF(principal(y),F) and not disjF(principal(y),principal(x)):
    assert any(fine(z,x) and disjF(principal(z),F) and not orth(z,x) for z in M)
S=lambda A:cl(frozenset().union(*(U(x) for x in A)))
F=frozenset(('a','b','X'))
assert F in figset
assert S(F)==frozenset(M)
assert S(F)&N(S({'a'}))==frozenset(('b','p','e'))
assert S({'b','X'})==frozenset(('b','p'))
assert S({'a','X'})&S({'a','b'})==frozenset(('a','w'))
assert S({'a'})==frozenset(('a',))
out.append(f'Eight-stratum model: all256 subsets, {len(figures)} admitted figures, and all indicated finite axiom instances checked.')
out.append('Passed nested orders, least carriers, Mag heredity/distinct faces, L1, primitive internal-locus detection, old L2/L3/CL, old absorption, and old elementary support-witness condition.')
out.append('All18 old-polar closed supports: '+repr(closed))
out.append('Exact relative-complement failure: {b,p,e} != {b,p}; exact nonempty-meet failure: {a,w} != {a}.')
Path('deliverables/audit/v2_v3_support_finite_checks.txt').write_text('\n'.join(out)+'\n')
print('\n'.join(out))
