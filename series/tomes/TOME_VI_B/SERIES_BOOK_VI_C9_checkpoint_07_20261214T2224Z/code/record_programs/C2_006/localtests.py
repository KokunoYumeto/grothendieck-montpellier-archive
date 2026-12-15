"""Fresh controls for the additional arguments. GPT-6 Astra (OpenAI), ChatGPT Pro mode,
project attribution, SERIES_BOOK_VI_C2, TOME_VI_B, blind31. Python 3, stdlib."""
from repeat import *
def circle(n):return close(range(n),[(i,(i+d)%n) for i in range(0,n,2) for d in (-1,1)])
def components(v,a):
 E=close(v,a|{(j,i)for i,j in a})
 return {i:min(j for j in v if (i,j)in E) for i in v}
def circleproof():
 E,F=circle(8),circle(4);q=lambda i:i%4
 assert all((q(i),q(j)) in F for i,j in E)
 assert all(len(set(components(range(n),C).values()))==1 for n,C in [(8,E),(4,F)])
 trace=[]
 for a,b in sorted(F):
  for i in range(8):
   for mode in range(2):
    if q(i)!=(a,b)[mode]:continue
    lifts=[(x,y)for x,y in E if (x,y)[mode]==i and (q(x),q(y))==(a,b)]
    assert len(lifts)==1
    trace.append(dict(test='target' if mode else 'source',vertex=i,arrow=(a,b),lift=lifts[0]))
 for x in range(4):
  fib=[u for u in range(8) if q(u)==x]
  assert len(set(components(fib,{(i,j)for i,j in E if i in fib and j in fib}).values()))==2
 put('COVER.tsv',trace)
 print('Degree-two component example checks',len(trace),'lifts. All 4 fibres discrete of cardinal two.')
def collage():
 # X=[2]. Each tag stores its underlying input arrow. Composable triples test associativity.
 total=0
 for b,c in product(range(3),repeat=2):
  M={(i,j,None) for i in range(3) for j in range(i,3)}|{(i,3,k)for k,z in enumerate([b,c]) for i in range(z+1)}|{(3,3,None)}
  def comp(x,y):
   assert x[1]==y[0]
   z=(x[0],y[1],y[2] if x[1]!=3 else x[2]);assert z in M
   return z
  for x in M:
   assert comp((x[0],x[0],None),x)==x==comp(x,(x[1],x[1],None))
  for x,y,z in product(M,repeat=3):
   if x[1]==y[0] and y[1]==z[0]:
    assert comp(comp(x,y),z)==comp(x,comp(y,z));total+=1
  if b==c:assert len([z for z in M if z[:2]==(b,3)])==2
 print('Tagged sink for [2]. All nine pairs, including equal objects. Composable triples',total)
def mult():
 n=0
 # component pullbacks taking copies indexed only by the image over a fixed two-component base
 for x in range(4):
  for a in product(range(2),repeat=x):
   for m in product(range(3),repeat=2):
    for p in product(range(x),repeat=x):
     if len(set(p))!=x:continue
     y=[0]*x
     for i,j in enumerate(p):y[j]=a[i]
     f={(i,k):(p[i],k) for i in range(x) for k in range(m[a[i]])}
     assert set(f.values())=={(j,k) for j in range(x) for k in range(m[y[j]])} and len(f)==len(set(f.values()))
     n+=1
 print('Component-bijection multiplicities',n,'including omitted fibres and empty source.')
if __name__=='__main__':
 print(datetime.now(timezone.utc).isoformat(),platform.python_version())
 assert __debug__
 circleproof();collage();mult()
