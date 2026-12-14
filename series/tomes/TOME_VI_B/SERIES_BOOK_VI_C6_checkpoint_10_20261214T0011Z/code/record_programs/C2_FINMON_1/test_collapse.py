"""Independent failure controls for LIBRARY 608.5, 2026-12-11."""
import itertools as it
from check import cyclic,homology,check_assoc
for k in range(1,6):
 # The opposites have a cyclic source and a terminal-side trivial monoid.
 # C_p approximates the H1 failure over F_p. The collapsed cat has b2=0.
 from check import cone
 for n in [1,2,3,4,5]:
  e,m=cone(cyclic(k),[tuple(range(n))]*k)
  for p in (2,3,5,101):
   b2=homology(2,len(e),m,p)[1]
   assert b2==(n-1)*(k%p==0),(p,k,n,b2)
print('100 finite cyclic controls passed, including characteristic dividing group order.')
def z(i,g):return i*g
terms=0
for i,g,h in it.product(range(2),range(-60,61),range(-60,61)):
 assert 0-z(i,h)+z(i,g+h)-z(i,g)==0
 terms+=1
assert z(1,1)-z(0,1)==1
print(terms,'signed integer cocycle identities at g,h from -60 to 60; pairing = 1.')
