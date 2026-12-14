from functools import cache
from itertools import product, combinations
def powerset(vals):
 v=list(vals)
 return [frozenset(x)for i in range(len(v)+1)for x in combinations(v,i)]
P=powerset(range(3)); A=powerset(range(4)); B=powerset(A)
@cache
def orth(x,y):return (x & y).bit_count()%2==0
@cache
def perp(a):return frozenset(y for y in range(4)if all(orth(x,y)for x in a))
@cache
def c(a):return perp(perp(a))
@cache
def polar(b):return frozenset(y for y in A if all(y<=perp(x)for x in b))
for b in B:
 m=frozenset().union(*b)
 j=frozenset().union(*(c(x)for x in b))
 assert polar(polar(b))==frozenset(y for y in A if y<=c(j))==frozenset(y for y in A if y<=c(m))
print('Plane subset-families checked',len(B))
a,b=frozenset((0,1)),frozenset((0,2))
assert c(a)==a and c(b)==b and len(a|b)==3 and len(c(a|b))==4 and len(perp(a&b))==4
S=set(range(4))
I={(x,x)for x in S}
M=I|set(combinations(S,2))
def comp(A):return all((x,t)in A for (x,y),(s,t)in product(A,repeat=2) if y==s)
def pull(x,y,p):return min(x,p),min(y,p)
def stable(A):return all(pull(x,y,p)in A for x,y in A for p in range(y+1))
def transp(A,W):return frozenset((p,q)for p,q in M if all(pull(x,y,p)in W for x,y in A if y<=q))
def ker(L,W):return frozenset((x,y)for x,y in W if all(pull(x,y,p)in W for p,q in L if q==y))
W=I|{(0,2),(0,3)};A=I|{(0,3)}
assert transp(A,W)==M-{(1,3)}and ker(transp(A,W),W)==A
assert pull(0,3,2)in W-A and (2,3)not in transp(A,A)
Q=[I|a for a in powerset(M-I)if stable(I|a)]
PC=[I|a for a in powerset(M-I)if comp(I|a)]
count=total=0
for W in PC:
 for L in Q:
  K=ker(L,W)
  assert comp(K)
  if comp(L):assert L<=transp(K,K)
  for A in PC:
   if A<=W:
    T=transp(A,W)
    total+=1
    assert stable(T)and ((A<=K)==(L<=T))
    if A==K and L==T:
     count+=1
     assert comp(L)==(L<=transp(A,A))==(L==transp(A,A))
print('Exhaustive 4-object chain, combinations and closed pairs',total,count)
nrel=0
for n in range(4):
 for m in range(4):
  Rset=powerset(product(range(n),range(m)))
  for R in Rset:
   nrel+=1
   A=powerset(range(n));B=powerset(range(m))
   def T(a):return frozenset(y for y in range(m) if all((x,y)in R for x in a))
   def U(b):return frozenset(x for x in range(n) if all((x,y)in R for y in b))
   assert all(((a<=U(b))==(b<=T(a))) and T(U(T(a)))==T(a) for a,b in product(A,B))
print('Complete through 3-by-3 binary relations including empty dimensions',nrel)
