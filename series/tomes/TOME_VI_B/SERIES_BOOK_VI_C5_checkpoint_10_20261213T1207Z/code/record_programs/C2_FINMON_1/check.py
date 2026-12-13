"""Checks from definitions, 2026-12-11. No prior code imported.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B, blind31.
Arrow labels put identities first, multiplication in traversal order.
"""
import itertools as it
from collections import Counter
import sys
def algebra(k,ends):
 n=len(ends); choices={}
 for i,(a,b) in enumerate(ends):
  choices.setdefault((a,b),[]).append(i)
 mult={}; pairs=[]
 for i,(a,b) in enumerate(ends):
  for j,(c,d) in enumerate(ends):
   if b!=c: continue
   if (a,d) not in choices: return
   if i<k: mult[i,j]=j
   elif j<k: mult[i,j]=i
   else: pairs.append((i,j))
 triples=[(i,j,l) for i,j in pairs for m,l in pairs if m==j]
 def vals(i,j): return choices[ends[i][0],ends[j][1]]
 for rows in it.product(*(vals(*x) for x in pairs)):
  mult.update(zip(pairs,rows))
  if all(mult[mult[i,j],l]==mult[i,mult[j,l]] for i,j,l in triples):
   yield mult.copy()

def cats(k,n):
 for extra in it.combinations_with_replacement(list(it.product(range(k),repeat=2)),n-k):
  comp={0}
  while True:
   larger=comp.union(*(set(e) for e in extra if comp.intersection(e)))
   if comp==larger:break
   comp=larger
  if len(comp)!=k:continue
  ends=[(i,i) for i in range(k)]+list(extra)
  for m in algebra(k,ends):yield ends,m

def check_assoc(ends,m):
 for i,(a,b) in enumerate(ends):
  for j,(c,d) in enumerate(ends):
   assert ((i,j) in m)==(b==c)
   if b!=c: continue
   assert ends[m[i,j]]==(a,d)
   for l,(e,f) in enumerate(ends):
    if d==e: assert m[i,m[j,l]]==m[m[i,j],l]

def boundary(k,m,n,upto=3):
 cells={1:[(i,) for i in range(k,n)]}; ds={}
 for d in range(2,upto+1):
  prev=cells[d-1]; lab={s:i for i,s in enumerate(prev)}
  cells[d]=[s+(i,) for s in prev for i in range(k,n) if (s[-1],i) in m]
  ds[d]=[]
  for s in cells[d]:
   faces=[s[1:]]+[s[:j-1]+(m[s[j-1],s[j]],)+s[j+1:] for j in range(1,d)]+[s[:-1]]
   chain=Counter()
   for j,u in enumerate(faces):
    if u in lab: chain[lab[u]]+=(-1)**j
   ds[d].append({i:c for i,c in chain.items() if c})
  if d>2:
   for z in ds[d]:
    b=Counter()
    for i,w in z.items():
     for j,v in ds[d-1][i].items(): b[j]+=v*w
    assert not any(b.values())
 return cells,ds

def pivots(columns,p=101):
 base={}
 for z in columns:
  x={i:c%p for i,c in z.items() if c%p}
  while x:
   v=min(x)
   if v not in base:
    base[v]={k:y*pow(x[v],-1,p)%p for k,y in x.items()}
    break
   c=x[v]
   for i,y in base[v].items():
    x[i]=(x.get(i,0)-y*c)%p
    if not x[i]:del x[i]
 return base
def span(cols,p):return len(pivots(cols,p))
def homology(k,n,m,p=101):
 cells,d=boundary(k,m,n)
 return n-2*k+1-span(d[2],p),len(cells[2])-span(d[2],p)-span(d[3],p)

def graded_products(k,n,m,p):
 cells,d=boundary(k,m,n,5)
 # Degree two cocycles, represented by cochains modulo rows of d2
 def transpose(mat,r):
  t=[{} for i in range(r)]
  for i,col in enumerate(mat):
   for j,x in col.items():t[j][i]=x
  return t
 eq=pivots(d[3],p); r=len(cells[2]); coboundary=transpose(d[2],n-k)
 basis=[]
 for v in sorted(set(range(r))-set(eq)):
  x={v:1}
  for i in sorted(eq,reverse=True):
   y=-sum(w*x.get(j,0) for j,w in eq[i].items())%p
   if y:x[i]=y
  assert all(sum(x.get(i,0)*w for i,w in col.items())%p==0 for col in d[3])
  b=coboundary+basis
  if span(b,p)<span(b+[x],p):basis.append(x)
 ways={s:i for i,s in enumerate(cells[2])}
 products=[]
 for a,b in it.product(basis,repeat=2):
  z={i:(a.get(ways[s[:2]],0)*b.get(ways[s[2:]],0))%p for i,s in enumerate(cells[4])}
  assert all(sum(z.get(i,0)*w for i,w in col.items())%p==0 for col in d[5])
  products.append(z)
 w=transpose(d[4],len(cells[3]))
 return len(basis),span(w+products,p)-span(w,p)

def cone(mt,action):
 # labels 0,1 are identities of source and sink
 n=len(action); a=lambda i:i+int(i>0); l=lambda s:n+1+s
 e=[(0,0),(1,1)]+[(0,0)]*(n-1)+[(0,1)]*len(action[0])
 m={(a(i),a(j)):a(w) for (i,j),w in mt.items()};m[1,1]=1
 for i,t in enumerate(action):
  for s,w in enumerate(t):m[a(i),l(s)]=l(w);m[l(s),1]=l(s)
 check_assoc(e,m)
 return e,m
def acts(n,m):
 for ts in it.product(it.product(range(2),repeat=2),repeat=n-1):
  t=((0,1),)+ts
  if all(t[i][t[j][s]]==t[w][s] for (i,j),w in m.items() for s in (0,1)):yield t
def cyclic(k):return {(i,j):(i+j)%k for i,j in it.product(range(k),repeat=2)}
def band(k):
 return {(i,j):(j if not i else i if not j else 1+((i-1)//k)*k+(j-1)%k)
         for i,j in it.product(range(k*k+1),repeat=2)}

def testnerve():
 print('Python',sys.version.split()[0]);print('k n tables total F101 Betti2')
 distributions=Counter()
 for k in range(1,4):
  for n in range(2*k-1,2*k+2):
   count=0;h=0
   for e,m in cats(k,n):
    count+=1;b1,b2=homology(k,n,m)
    assert b1>=0 and b2>=0
    h+=b2
    if k==1:
     for action in acts(n,m):
      e2,m2=cone(m,action);r,z=graded_products(2,len(e2),m2,3)
      distributions['permutation' if all(len(set(t))==2 for t in action) else 'constant present',r,z]+=1
      assert not z
   print(k,n,count,h)
   assert h==0
 print('all two-point right actions of all monoids through order three (type,dim H2,dim product span over F3)',sorted(distributions.items()))
 c3=cyclic(3); assert graded_products(1,3,c3,3)==(1,1)
 e,m=cone(cyclic(2),[(0,1),(1,0)])
 assert graded_products(2,len(e),m,2)==(1,1)
 print('fail controls: C3/F3 and freely acting C2 cone/F2 both have H2 and cup-square image of dimension one')
 e,m=cone(band(2),[(0,1),(0,0),(0,0),(1,1),(1,1)])
 out=graded_products(2,len(e),m,3)
 print('two-constant action of unitized 2x2 band, H2 and product span over F3',out)
 assert out[1]==0
 assert homology(1,5,band(2))==(0,1)
 rose={(0,0):0,(1,1):1}
 for s in (2,3,4): rose[0,s]=rose[s,1]=s
 assert homology(2,5,rose)==(2,0)
 print('F101 controls: unitized 2x2 band b1,b2=0,1 then parallel triple b1,b2=2,0')
def graph_rank(columns):
 basis={}
 for u in columns:
  while u:
   k=u.bit_length()
   if k not in basis:basis[k]=u;break
   u^=basis[k]
 return len(basis)
def graphs():
 V=range(6); c=list(it.combinations(V,2));t=list(it.combinations(V,3));q=list(it.combinations(V,4))
 E={s:1<<i for i,s in enumerate(c)};T={s:1<<i for i,s in enumerate(t)}
 def edges(s):return sum(E[t] for t in it.combinations(s,2))
 triangles=list(map(edges,t)); tets=[(edges(s),sum(T[t] for t in it.combinations(s,3))) for s in q]
 cycles=[]
 for n in range(4,7):
  for vs in it.combinations(V,n):
   for w in it.permutations(vs[1:]):
    if w[0]>w[-1]:continue
    s=(vs[0],)+w
    cycles.append((edges(vs),sum(E[tuple(sorted((x,y)))] for x,y in zip(s,s[1:]+s[:1]))))
 h=Counter();low=0;wheel=False
 for g in range(1<<len(c)):
  verts=[(1<<a)+(1<<b) for (a,b),e in E.items() if g&e]
  R=len(verts)-graph_rank(verts)
  d2=[u for u in triangles if u&g==u];d3=[v for u,v in tets if u&g==u]
  r2=graph_rank(d2); b1=R-r2; b2=len(d2)-r2-graph_rank(d3)
  if b2:h[R,b2]+=1
  if R<=3 and not b1:
   low+=1;assert not any(g&mask==cyc for mask,cyc in cycles)
  if R==4 and not b1 and not wheel and any(g&mask==cyc for mask,cyc in cycles):wheel=True
 print('32768 graphs on 6 labels over F2, nonzero H2 by (cycle rank, b2)',dict(h))
 print('mod-two H1 zero and R<=3 verified chordal',low,'; R=4 nonchordal control detected',wheel)
 assert h=={(7,1):15} and wheel
if __name__=='__main__':testnerve(); graphs()
