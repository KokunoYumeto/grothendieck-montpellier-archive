"""Independent exact audit of 080; no writer/source certificate imported.
Build signed conjugation directly on three matrix basis elements. Compare the
generated group with independently enumerated determinant-plus/minus-one lifts,
then test literal affine support equations and actual cell vertex partitions.
"""
from pathlib import Path
from itertools import product,combinations
from collections import defaultdict,deque
from math import gcd
import json,hashlib,time
import sympy as sp
ROOT=Path(__file__).resolve().parents[2]
START=time.time(); RECORDS=[]
def record(name,**details):
 RECORDS.append(dict(name=name,status='PASS',details=details));print(name,details,flush=True)
def mul(A,B,n,k=2):
 return tuple(sum(A[k*i+h]*B[k*h+j] for h in range(k))%n for i in range(k) for j in range(k))
def act(A,v,n):return tuple(sum(A[3*i+j]*v[j] for j in range(3))%n for i in range(3))
def ident(k):return tuple(int(i==j) for i in range(k) for j in range(k))
def det2(g,n):return (g[0]*g[3]-g[1]*g[2])%n
def addv(v,w,n):return tuple((a+b)%n for a,b in zip(v,w))
def M(v,n):a,c=v;return a*c%n,-a*a%n,c*c%n
def psi(g,n):
 d=det2(g,n);assert gcd(d,n)==1
 gi=tuple(pow(d,-1,n)*x%n for x in (g[3],-g[1],-g[2],g[0]))
 cols=[]
 for B in ((1,0,0,-1),(0,1,0,0),(0,0,1,0)):
  C=mul(mul(g,B,n),gi,n);C=tuple(d*x%n for x in C)
  assert (C[0]+C[3])%n==0
  cols.append((C[0],C[1],C[2]))
 return tuple(cols[j][i] for i in range(3) for j in range(3))
def closure(gens,n,k=3):
 S={ident(k)};Q=deque(S)
 while Q:
  g=Q.popleft()
  for h in gens:
   gh=mul(g,h,n,k)
   if gh not in S:S.add(gh);Q.append(gh)
 return S
def factor(n):
 D={};p=2
 while p*p<=n:
  while n%p==0:D[p]=D.get(p,0)+1;n//=p
  p+=1
 if n>1:D[n]=1
 return D
def egcd(a,b):
 if b==0:return a,1,0
 d,x,y=egcd(b,a%b);return d,y,x-(a//b)*y
def primitive(n):return [(a,c) for a,c in product(range(n),repeat=2) if gcd(gcd(a,c),n)==1]
def lifts(n):
 for a,c in primitive(n):
  d0,x,y=egcd(a,c);_,u,_=egcd(d0,n);d=x*u%n;b=-y*u%n
  assert (a*d-c*b)%n==1
  for t in range(n):
   bt=(b+a*t)%n;dt=(d+c*t)%n
   yield a,bt,c,dt
   yield a,-bt%n,c,-dt%n

def symbolic():
 a,c,b,d,u,l=sp.symbols('a c b d u l');v=sp.Matrix([a,c]);w=sp.Matrix([b,d]);J=sp.Matrix([[0,-1],[1,0]]);g=sp.Matrix([[a,b],[c,d]])
 F=lambda v:v*v.T*J
 assert F(v).trace()==0 and F(v)**2==sp.zeros(2)
 assert sp.expand((F(v)*F(w)).trace()+(a*d-b*c)**2)==0
 x,y=sp.symbols('x y');z=sp.Matrix([x,y])
 assert sp.simplify(F(g*z)-g.det()*g*F(z)*g.inv())==sp.zeros(2)
 assert F(u*z)==u*u*F(z)
 e1=sp.Matrix([1,0]);e2=sp.Matrix([0,1]);r=sp.Matrix([[0,-1],[1,-1]])
 Sigma=F(e1)+F(e2)+F(-e1-e2)
 assert Sigma==sp.eye(2)+2*r and Sigma**2==-3*sp.eye(2) and r**3==sp.eye(2)
 assert (sp.eye(2)-l*F(e1))*e2==e2+l*e1
 U=F(e1);V=F(e2);units=[[-U*V,U],[-V,-V*U]]
 for i,j,k,h in product(range(2),repeat=4):assert units[i][j]*units[k][h]==(units[i][h] if j==k else sp.zeros(2))
 record('universal_matrix_identities',identities=7,matrix_unit_products=16)

def complete(n):
 roots={u for u in range(n) if (u*u-1)%n==0};points=primitive(n);mu=defaultdict(set)
 for v in points:mu[M(v,n)].add(v)
 assert all(vs=={(u*v[0]%n,u*v[1]%n) for u in roots} for vs in mu.values() for v in [next(iter(vs))])
 images=defaultdict(int)
 for g in lifts(n):images[psi(g,n)]+=1
 H=set(images);assert set(images.values())=={len(roots)}
 R=[(0,1,1,0),(-1,1,0,1),(-1,0,0,1)];T=[psi(g,n) for g in R];I=ident(3)
 assert closure(T,n)==H
 P=[closure([T[j] for j in range(3) if j!=i],n) for i in range(3)]
 v0=M((1,0),n);v1=M((0,1),n);v2=M((1,1),n);direction=(0,1,1)
 inline=lambda v:v[0]==0 and (v[2]-v[1])%n==1
 cov=(-1,-1,1)
 def inplane(v):return sum(c*x for c,x in zip(cov,v))%n==1
 def fixplane(A):return all(sum(cov[i]*A[3*i+j] for i in range(3))%n==cov[j]%n for j in range(3))
 K0={A for A in H if act(A,v0,n)==v0}
 K1={A for A in H if inline(act(A,v0,n)) and (lambda v:v[0]==0 and v[1]==v[2] and gcd(v[1],n)==1)(act(A,direction,n))}
 K2={A for A in H if fixplane(A)}
 C=sum((r*r+3*s*s-1)%n==0 for r,s in product(range(n),repeat=2));ss=len(roots);jj=len(points)
 assert len(H)==2*n*jj//ss
 assert [len(Pi) for Pi in P]==[2*n,4,6]
 assert K0==P[0] and [len(K0),len(K1),len(K2)]==[2*n,2*ss,2*C//ss]
 assert K0&K1=={I,T[2]} and K0&K2=={I,T[1]} and K1&K2=={I,T[0]}
 assert K0&K1&K2=={I}
 # Complete string intersection condition, all 64 pairs of subsets.
 subs={mask:closure([T[i] for i in range(3) if mask>>i&1],n) for mask in range(8)}
 for x,y in product(range(8),repeat=2):assert subs[x]&subs[y]==subs[x&y]
 orbit={act(A,v0,n) for A in H};assert orbit==set(mu)
 linepts={v for v in orbit if inline(v)};planepts={v for v in orbit if inplane(v)}
 assert linepts=={(0,(e-1)%n,e) for e in range(n) if e*e%n==e}
 assert planepts=={M((a,c),n) for a,c in product(range(n),repeat=2) if (a*a-a*c+c*c)%n==1}
 assert len(linepts)==ss and len(planepts)==C//ss
 for K,base,pts,size,expected in [(K1,(v0,v1),linepts,2,ss//2),(K2,(v0,v1,v2),planepts,3,C//(3*ss))]:
  cells={frozenset(act(A,v,n) for v in base) for A in K}
  assert len(cells)==expected and all(len(c)==size for c in cells)
  assert set().union(*cells)==pts and sum(map(len,cells))==len(pts)
 # Actual global edge/face vertex sets: no artificial multiplicity hidden.
 edges={frozenset([act(A,v0,n),act(A,v1,n)]) for A in H}
 faces={frozenset([act(A,v0,n),act(A,v1,n),act(A,v2,n)]) for A in H}
 assert len(edges)==len(H)//4 and len(faces)==len(H)//6
 minusI=tuple(-x%n for x in I);assert (minusI in H)==any((u*u+1)%n==0 for u in range(n))
 record(f'complete_group_supports_{n}',lifts=sum(images.values()),group=len(H),primitive_columns=jj,roots=ss,vertices=len(orbit),edges=len(edges),faces=len(faces),line_points=len(linepts),plane_points=len(planepts),edge_fibre=ss//2,face_fibre=C//(3*ss),string_intersection_pairs=64)
 return H,T

def local_norms():
 count=0
 for n in list(range(3,126,2))+[243,343,625]:
  f=factor(n);pred=1
  for p,k in f.items():
   ch=0 if p==3 else (1 if pow(-3%p,(p-1)//2,p)==1 else -1)
   pred*=2*p**k if p==3 else p**(k-1)*(p-ch)
  actual=sum((a*a+3*b*b-1)%n==0 for a,b in product(range(n),repeat=2))
  assert actual==pred
  ss=2**len(f);assert (pred==3*ss)==(n in (3,5,7));count+=1
 record('norm_counts_and_exact_injectivity',odd_levels=count,maximum=625)

def composite_sign_control():
 # Enlarge only the determinant signs modulo15; observe new intersections.
 n=15;units=[u for u in range(n) if gcd(u,n)==1];mu=[u for u in units if u*u%n==1];H=set()
 for a,b,c,d in product(range(n),repeat=4):
  if (a*d-b*c)%n in mu:H.add(psi((a,b,c,d),n))
 v0=(0,14,0);cov=(-1,-1,1);dr=(0,1,1)
 inline=lambda v:v[0]==0 and (v[2]-v[1])%n==1
 both={A for A in H if inline(act(A,v0,n)) and (lambda v:v[0]==0 and v[1]==v[2] and gcd(v[1],n)==1)(act(A,dr,n)) and all(sum(cov[i]*A[3*i+j] for i in range(3))%n==cov[j]%n for j in range(3))}
 assert len(H)==2880 and len(both)==4
 record('global_sign_necessity_control',enlarged_group=len(H),enlarged_line_plane_intersection=len(both))

def f5_geometry():
 n=5;canon=lambda v:min(tuple(x%n for x in v),tuple(-x%n for x in v));V={canon(v) for v in primitive(n)}
 det=lambda v,w:(v[0]*w[1]-v[1]*w[0])%n
 alpha=lambda v:canon(tuple(2*x for x in v));E=[];F=[];S={min(canon(tuple(u*x for x in v)) for u in range(1,5)) for v in V}
 project=lambda v:min(canon(tuple(u*x for x in v)) for u in range(1,5))
 for signs in ({1,4},{2,3}):
  edges={frozenset((v,w)) for v,w in combinations(V,2) if det(v,w) in signs}
  faces={frozenset(t) for t in combinations(V,3) if all(frozenset(p) in edges for p in combinations(t,2))}
  assert len(edges)==30 and len(faces)==20
  for v in V:
   nbr={w for w in V if frozenset((v,w)) in edges};assert len(nbr)==5
   assert all(sum(frozenset((w,z)) in edges for z in nbr)==2 for w in nbr)
  E.append(edges);F.append({frozenset(project(v) for v in t) for t in faces})
 assert len(S)==6 and len(F[0])==len(F[1])==10 and not F[0]&F[1]
 assert F[1]=={frozenset(S-t) for t in F[0]}
 assert all((frozenset((v,w)) in E[1])==(frozenset((v,alpha(w))) in E[0]) for v,w in combinations(V,2))
 perms=set();kernels=[]
 VL=sorted(V)
 for g in product(range(5),repeat=4):
  if not det2(g,5):continue
  pp=tuple(VL.index(canon((g[0]*a+g[1]*c,g[2]*a+g[3]*c))) for a,c in VL);perms.add(pp)
  if pp==tuple(range(12)):kernels.append(g)
 assert len(perms)==240 and len(kernels)==2
 allnil={v for v in product(range(5),repeat=3) if (v[0]*v[0]+v[1]*v[2])%5==0 and v!=(0,0,0)};chosen={M(v,5) for v in V}
 other={tuple(2*x%5 for x in v) for v in chosen}
 assert len(allnil)==24 and len(chosen)==len(other)==12 and chosen|other==allnil and not chosen&other
 record('complementary_F5_geometry',vertices=12,edges_per_graph=30,faces_per_graph=20,quotient_triples_per_graph=10,faithful_matrix_permutations=240,nilpotents=24)

def worked():
 n=9;g=(4,3,6,7);assert mul(mul(g,g,n),g,n)==ident(2)
 pts=[(0,8,0),(0,0,1),(1,8,1)];expect=[pts,[(6,2,0),(3,0,4),(1,5,7)],[(3,5,0),(6,0,7),(1,2,4)]];A=psi(g,n);cur=pts
 for row in expect:assert cur==row;cur=[act(A,v,n) for v in cur]
 assert len(set(sum(expect,[])))==9
 record('level9_displayed_triangles',distinct_points=9,triangles=3)
 n=15;e=6;A=psi((1-e,-e,e,1-e),n);assert {act(A,(0,14,0),n),act(A,(0,0,1),n)}=={(0,5,6),(0,9,10)}
 record('level15_displayed_pairs',idempotents=[0,1,6,10],quotient_sizes=[192//2,192//4,192//8])
 n=5;T=[psi(g,n) for g in [(0,1,1,0),(-1,1,0,1),(-1,0,0,1)]];A=mul(mul(T[0],T[1],n,3),T[2],n,3);P=ident(3)
 for _ in range(5):P=mul(P,A,n,3)
 assert P==tuple(-x%n for x in ident(3));record('antipodal_word',level=5,power=5)

if __name__=='__main__':
 symbolic()
 for n in [3,5,7,9,11,15,21,25,27,35,45]:complete(n)
 local_norms();composite_sign_control();f5_geometry();worked()
 out={'unit':'080','reviewer':'quadratic_writer','date':'2026-12-04','status':'PASS','main_sha256':hashlib.sha256((ROOT/'book/chapters/080_signed_adjoint_support.tex').read_bytes()).hexdigest(),'independence':'No writer/source checker imported or executed; fresh direct conjugation, complete group enumeration and support equations','elapsed_seconds':round(time.time()-START,3),'records':RECORDS}
 (Path(__file__).with_suffix('.json')).write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(RECORDS),'records',out['elapsed_seconds'],'seconds')
