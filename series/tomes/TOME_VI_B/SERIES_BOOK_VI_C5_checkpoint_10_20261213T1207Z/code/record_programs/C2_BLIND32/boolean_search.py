from itertools import product
def sub(x,y):return x&y==x
def find(n):
 B=range(2**n)
 E=[(x,y) for x in B for y in B if x!=y and sub(x,y)]
 for c in product(range(3),repeat=len(B)):
  if set(c)!=set(range(3)) or any(c[x]>c[y] for x,y in E): continue
  weak=[(x,y) for x,y in E if c[x]==c[y]]
  I={i for i in B if all(c[x&i]==c[y&i] for x,y in weak)}
  if any(c[x&z]!=c[y&z] for x,y in weak if x in I and y in I for z in B): continue
  W=[x for x in I if c[x]==1]
  if len(W)!=1:continue
  Z={x for x in B if c[x]==1}
  reached=set(W)
  for i in B:reached |= {x for x in Z if any(sub(x,w) or sub(w,x) for w in reached)}
  if reached!=Z:continue
  extras=[x for x in Z if not sub(x,W[0]) and not sub(W[0],x)]
  if extras:
   print('colour',c,'intrinsic',I,'middle',Z,'extra',extras)
   return
find(3)
