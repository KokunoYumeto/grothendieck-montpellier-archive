"""Additional tests after the main 21 comparisons, 11 December 2026.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B, blind31.
"""
from check import cats,band,check_assoc,homology,graded_products,boundary,span
import itertools as it
def edge_labels():
 # Ordinal sum of three discrete pairs. Unique arrows between successive levels.
 return [(a,b) for a in range(6) for b in range(6) if a//2 < b//2]
def singleton(active_corner,suppress):
 # Noncontractible monoid permitted at all active vertices. Labels 0,...,5 for identities.
 ends=[(i,i) for i in range(6)]+[e for e in edge_labels() if e not in suppress]
 joints={(a,b):i for i,(a,b) in enumerate(ends)}
 indexes={}
 for i in active_corner:
  indexes[i]=[i]+list(range(len(ends),len(ends)+4));ends+=4*[(i,i)]
 m={}
 for i,(a,b) in enumerate(ends):
  for j,(c,d) in enumerate(ends):
   if b!=c:continue
   if a!=d:m[i,j]=joints[a,d]
   elif a not in indexes:m[i,j]=a
   else:
    z=indexes[a];m[i,j]=z[band(2)[z.index(i),z.index(j)]]
 check_assoc(ends,m)
 # formula for b1 in homology() presumes connectivity. Only b2 is used here.
 return homology(6,len(ends),m)[1]
if __name__=='__main__':
 m4=list(cats(1,4));assert len(m4)==156
 assert all(homology(1,4,m)[1]==0 for e,m in m4)
 print('156 four-element labelled monoids. All H2 over F101 vanish.')
 # Three objects disconnected: two or three components. Place pair on chosen labels.
 mon={n:list(cats(1,n)) for n in range(1,5)}
 pair={n:list(cats(2,n)) for n in range(3,6)}
 counts={}
 for n in range(3,7):
  nums=0
  for sizes in [x for x in it.product(range(1,5),repeat=3) if sum(x)==n]:
   nums+=len(mon[sizes[0]])*len(mon[sizes[1]])*len(mon[sizes[2]])
  for m in range(3,n):
   nums+=3*len(pair[m])*len(mon[n-m])
  counts[n]=nums
 print('Disconnected labelled three-object tables by arrow count, via disjoint unions',counts)
 # The retraction of normalized cochains via the section is automatic.
 # H2 rank tests test that no additional degree-two classes survive.
 ks=[singleton([],set()),singleton([0],set()),singleton(range(6),set()),
     singleton([0],set(e for e in edge_labels() if 0 in e))]
 print('H2/F101, octahedral support with zero, one or six band corners, then isolated band',ks)
 assert ks==[1,1,1,1]  # Last one is the band only, support loses its sphere.
 assert singleton([],set(e for e in edge_labels() if 0 in e))==0
 print('Isolated corner control after replacing the band by a point has H2=0.')
