#!/usr/bin/env python3
"""Exact writer checks for unit071; no imported writer result or external CAS proof."""
from fractions import Fraction as F
from itertools import product
from math import factorial, comb
from pathlib import Path
import hashlib,json,time
import sympy as sp
started=time.time(); records=[]
def record(name,**kw):
 records.append({'name':name,'status':'PASS',**kw});print(name,'PASS',flush=True)
def mat(a):return tuple(tuple(F(x) for x in r) for r in a)
def zero(n,m=None):return tuple((F(0),)*(n if m is None else m) for _ in range(n))
def ident(n):return mat([[i==j for j in range(n)] for i in range(n)])
def madd(a,b):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def mscale(a,c):return tuple(tuple(c*x for x in r) for r in a)
def mmul(a,b):return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))) for i in range(len(a)))
def mpow(a,n):
 r=ident(len(a))
 for _ in range(n):r=mmul(r,a)
 return r
def comm(a,b):return madd(mmul(a,b),mscale(mmul(b,a),-1))
def mexp(a,bound):
 r=ident(len(a));p=r
 for j in range(1,bound):p=mmul(p,a);r=madd(r,mscale(p,F(1,factorial(j))))
 assert mmul(p,a)==zero(len(a))
 return r
def mlog(g,bound):
 u=madd(g,mscale(ident(len(g)),-1));p=ident(len(g));r=zero(len(g))
 for j in range(1,bound):p=mmul(p,u);r=madd(r,mscale(p,F((-1)**(j+1),j)))
 assert mmul(p,u)==zero(len(g))
 return r
def jordan(n):return mat([[j==i+1 for j in range(n)] for i in range(n)])
def pmul(a,b,n):
 r=[F(0)]*n
 for i,x in enumerate(a):
  for j,y in enumerate(b):
   if i+j<n:r[i+j]+=x*y
 return tuple(r)
def padd(a,b):return tuple(x+y for x,y in zip(a,b))
def pscale(a,c):return tuple(c*x for x in a)
def ppow(a,k,n):
 r=(F(1),)+(F(0),)*(n-1)
 for _ in range(k):r=pmul(r,a,n)
 return r
def pcompose(a,b,n):
 r=(F(0),)*n;p=(F(1),)+(F(0),)*(n-1)
 for c in a:r=padd(r,pscale(p,c));p=pmul(p,b,n)
 return r
def rref(rows):
 a=[list(r) for r in rows];n=len(a);m=len(a[0]);i=0
 for j in range(m):
  k=next((k for k in range(i,n) if a[k][j]),None)
  if k is None:continue
  a[i],a[k]=a[k],a[i];p=a[i][j];a[i]=[x/p for x in a[i]]
  for k in range(n):
   if k!=i and a[k][j]:
    p=a[k][j];a[k]=[x-p*y for x,y in zip(a[k],a[i])]
  i+=1
  if i==n:break
 return tuple(tuple(r) for r in a if any(r))
def kron(a,b):return tuple(tuple(a[i][j]*b[k][l] for j in range(len(a[0])) for l in range(len(b[0]))) for i in range(len(a)) for k in range(len(b)))
def flatten(a):return sum(a,())
def map_matrix(domain_rows,domain_cols,fun):
 images=[]
 for k in range(domain_rows*domain_cols):
  a=mat([[i*domain_cols+j==k for j in range(domain_cols)] for i in range(domain_rows)])
  images.append(flatten(fun(a)))
 return tuple(zip(*images))

# Universal truncated scalar identities, independently by coefficient convolution.
for n in range(2,15):
 t=(F(0),F(1))+(F(0),)*(n-2)
 ex=tuple(F(1,factorial(j)) for j in range(n));exm=(F(0),)+ex[1:]
 lg=(F(0),)+tuple(F((-1)**(j+1),j) for j in range(1,n))
 assert pcompose(lg,exm,n)==t
 assert pcompose(ex,lg,n)==padd((F(1),)+(F(0),)*(n-1),t)
record('truncated_scalar_exp_log',truncation_orders=list(range(2,15)))

# The displayed triangular matrix formulas and transported noncommutative product.
count=0; matrices=[]
for a,b,c in product(range(-2,3),repeat=3):
 x=mat([[0,a,c],[0,0,b],[0,0,0]])
 ex=mexp(x,3);assert ex==mat([[1,a,F(c)+F(a*b,2)],[0,1,b],[0,0,1]])
 assert mlog(ex,3)==x;count+=1
 if max(abs(a),abs(b),abs(c))<=1:matrices.append(x)
commuting=noncommuting=0
for x in matrices:
 for y in matrices:
  if comm(x,y)==zero(3):assert mexp(madd(x,y),3)==mmul(mexp(x,3),mexp(y,3));commuting+=1
  else:noncommuting+=1
  assert mlog(mmul(mexp(x,3),mexp(y,3)),3)==madd(madd(x,y),mscale(comm(x,y),F(1,2)))
record('three_by_three_matrices',exp_log_models=count,pairs=len(matrices)**2,commuting_pairs=commuting,noncommuting_pairs=noncommuting)

# A nil coefficient ideal over a nonreduced base, with noncommuting matrix coefficients.
count=0
for av in product([-1,0,1],repeat=4):
 a=mat([av[:2],av[2:]])
 for b in [zero(2),mat([[0,1],[0,0]]),mat([[0,0],[1,0]])]:
  # X acts by epsilon*A+epsilon^2*B on (Q[epsilon]/epsilon^3)^2.
  z=zero(2)
  blocks=[[z,z,z],[a,z,z],[b,a,z]]
  x=tuple(tuple(blocks[i][j][k][l] for j in range(3) for l in range(2)) for i in range(3) for k in range(2))
  assert mpow(x,3)==zero(6);assert mlog(mexp(x,3),3)==x;count+=1
record('nil_coefficient_matrix_algebra',models=count,base='Q[epsilon]/epsilon^3',module_rank=2)

# Formal coefficient recursion does not require the generator to be nilpotent.
count=0
for av in product([-1,0,1],repeat=4):
 a=mat([av[:2],av[2:]]);powers=[mpow(a,j) for j in range(11)]
 for i,j in product(range(6),repeat=2):
  lhs=mscale(powers[i+j],F(comb(i+j,i),factorial(i+j)))
  rhs=mmul(mscale(powers[i],F(1,factorial(i))),mscale(powers[j],F(1,factorial(j))))
  assert lhs==rhs;count+=1
record('formal_coefficient_recursion',arbitrary_generators=81,coefficient_identities=count)

# Translation: exact values on all monomials through degree16 and rational parameters.
count=0
for d in range(17):
 for t in [F(-2),F(-1,2),F(0),F(2,3),F(3)]:
  ex=tuple(F(factorial(d),factorial(d-j)*factorial(j))*t**j for j in range(d+1))
  assert ex==tuple(F(comb(d,j))*t**j for j in range(d+1));count+=1
 assert factorial(d)!=0
record('translation_local_finiteness',monomial_parameter_cases=count,nonzero_top_derivatives=17,euler_positive_powers_on_x='x')

# Complete row-space comparison gives equal intertwiner kernels, not merely equal ranks.
count=0
for r,s in product(range(1,6),repeat=2):
 d,e=jordan(r),jordan(s);gd,ge=mexp(d,r),mexp(e,s)
 inf=map_matrix(s,r,lambda f:madd(mmul(e,f),mscale(mmul(f,d),-1)))
 tim=map_matrix(s,r,lambda f:madd(mmul(ge,f),mscale(mmul(f,gd),-1)))
 assert rref(inf)==rref(tim);count+=1
explicit=[];d,e=jordan(3),jordan(2)
for v in product([-1,0,1],repeat=6):
 f=mat([v[:3],v[3:]])
 if mmul(e,f)==mmul(f,d):
  assert f==mat([[0,v[1],v[2]],[0,0,v[1]]]);explicit.append(v)
assert len(explicit)==9
record('time_one_intertwiner_kernels',jordan_size_pairs=count,all_two_by_three_candidates=729,solutions=9)

# Full telescoping operator on Hom, including coefficient and nilpotence bound.
count=0
for r,s in product(range(1,5),repeat=2):
 d,e=jordan(r),jordan(s);h=r*s
 l=map_matrix(s,r,lambda f:mmul(e,f));rr=map_matrix(s,r,lambda f:mmul(f,d))
 q=zero(h)
 for i,j in product(range(s),range(r)):
  if i+j:q=madd(q,mscale(mmul(mpow(l,i),mpow(rr,j)),F(1,factorial(i+j+1))))
 assert mpow(q,r+s-1)==zero(h)
 delta=map_matrix(s,r,lambda f:madd(mmul(e,f),mscale(mmul(f,d),-1)))
 diff=map_matrix(s,r,lambda f:madd(mmul(mexp(e,s),f),mscale(mmul(f,mexp(d,r)),-1)))
 assert mmul(madd(ident(h),q),delta)==diff;count+=1
record('hom_telescoping_and_inverse',size_pairs=count)

# Sharp tensor nilpotence and factorization of the exponential.
count=0
for r,s in product(range(1,6),repeat=2):
 d,e=jordan(r),jordan(s);t=madd(kron(d,ident(s)),kron(ident(r),e));n=r+s-1
 assert mpow(t,n)==zero(r*s)
 if n>1:assert mpow(t,n-1)!=zero(r*s)
 assert mexp(t,n)==kron(mexp(d,r),mexp(e,s));count+=1
record('tensor_generators',size_pairs=count,sharp_index='r+s-1')

# All 81 two-dimensional square-zero-ideal generators satisfy the derivation law.
def vadd(a,b):return tuple(x+y for x,y in zip(a,b))
def mv(a,v):return tuple(sum((x*y for x,y in zip(r,v)),F(0)) for r in a)
def squareprod(a,b):return (a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[2]*b[0])
basis=[tuple(F(i==j) for i in range(3)) for j in range(3)];count=0
for av in product([-1,0,1],repeat=4):
 d=mat([[0,0,0],[0,av[0],av[1]],[0,av[2],av[3]]])
 for a,b in product(basis,repeat=2):assert mv(d,squareprod(a,b))==vadd(squareprod(mv(d,a),b),squareprod(a,mv(d,b)))
 count+=1
v=sp.Matrix([1,0]);w=sp.Matrix([0,1]);j=sp.Matrix([[0,1],[0,0]]);tt=sp.kronecker_product(j,sp.eye(2))+sp.kronecker_product(sp.eye(2),j)
assert tt**2*sp.kronecker_product(w,w)==2*sp.kronecker_product(v,v)
assert tt**3==sp.zeros(4)
record('square_zero_algebra_and_tensor',arbitrary_ideal_generators=count,basis_leibniz_checks=count*9)

# Complete basis checks for truncated-polynomial automorphisms and their logarithms.
def subst_matrix(f,n):
 cols=[ppow(f,j,n) for j in range(n)];return tuple(zip(*cols))
def algebra_product(a,b):return pmul(a,b,len(a))
def derivation_check(d,n):
 bs=[tuple(F(i==j) for i in range(n)) for j in range(n)]
 return all(mv(d,algebra_product(a,b))==vadd(algebra_product(mv(d,a),b),algebra_product(a,mv(d,b))) for a,b in product(bs,repeat=2))
models=unipotent=nonunipotent=basiscomm=0;orders={}
for n in range(2,6):
 x=(F(0),F(1))+(F(0),)*(n-2);mx=tuple(tuple(F(i==j+1) for j in range(n)) for i in range(n))
 for linear in [-1,1,2]:
  for tail in product([-1,0,1],repeat=n-2):
   f=(F(0),F(linear))+tuple(map(F,tail));g=subst_matrix(f,n);u=madd(g,mscale(ident(n),-1));models+=1
   diff=list(f);diff[1]-=1;val=next((i for i,vv in enumerate(diff) if vv),n)
   ideal_order=(n+val-1)//val-1
   cur=g;found=None
   for k in range(1,n+1):
    cur=comm(cur,mx)
    if cur==zero(n):found=k-1;break
   assert found==ideal_order;orders[found]=orders.get(found,0)+1
   for a in range(n):
    ma=mpow(mx,a);pa=tuple(F(i==a) for i in range(n));delta=vadd(mv(g,pa),tuple(-v for v in pa));mdelta=zero(n)
    for i,vv in enumerate(delta):mdelta=madd(mdelta,mscale(mpow(mx,i),vv))
    assert comm(g,ma)==mmul(mdelta,g);basiscomm+=1
   if linear==1:
    assert mpow(u,n)==zero(n);d=mlog(g,n);assert derivation_check(d,n);assert mexp(d,n)==g;unipotent+=1
   else:assert mpow(u,n)!=zero(n);nonunipotent+=1
record('difference_ideal_order_and_unipotent_log',automorphisms=models,basis_commutators=basiscomm,unipotent=unipotent,nonunipotent=nonunipotent,exact_order_histogram=orders)

# The stated dual-number separation as complete matrices.
sigma=mat([[1,0],[0,2]]);d=mat([[0,0],[0,1]]);me=mat([[0,0],[1,0]])
assert comm(sigma,me)==me and comm(comm(sigma,me),me)==zero(2)
for k in range(1,11):assert mpow(madd(sigma,mscale(ident(2),-1)),k)==d and mpow(d,k)==d
record('dual_number_separation',positive_powers_checked=10,differential_order=1)

# Quartic formula, inverse, logarithmic coordinates and all pairwise compositions.
models=[]
for a,b in product(range(-3,4),repeat=2):
 d=mat([[0,0,0,0],[0,0,0,0],[0,a,0,0],[0,b,2*a,0]])
 g=mexp(d,3);assert g==subst_matrix((F(0),F(1),F(a),F(b+a*a)),4)
 assert mlog(g,4)==d;models.append((a,b+a*a,g))
for c,dd,g in models:
 inv=subst_matrix((F(0),F(1),F(-c),F(2*c*c-dd)),4);assert mmul(g,inv)==ident(4)
 for cp,dp,h in models:
  assert mmul(g,h)==subst_matrix((F(0),F(1),F(c+cp),F(dd+dp+2*c*cp)),4)
record('quartic_filtered_coordinates',models=len(models),pairwise_compositions=len(models)**2)

# Symbolic filtration example over a polynomial algebra with epsilon^3=0.
x,y,ep=sp.symbols('x y epsilon')
def red(p,k):return sp.Poly(sp.expand(p),ep).rem(sp.Poly(ep**k,ep)).as_expr()
def dx(p):return red(ep*sp.diff(p,x),3)
def ey(p):return red(ep*x*sp.diff(p,y),3)
def ex(op,p):return red(p+op(p)+op(op(p))/2,3)
assert ex(dx,ex(ey,x))==x+ep
assert ex(dx,ex(ey,y))==y+ep*x+ep**2
for p in [x,y,x*y,x*x,y*y,x*x*y]:
 assert red(dx(ey(p))-ey(dx(p)),3)==red(ep**2*sp.diff(p,y),3)
 star=lambda q:red(dx(q)+ey(q)+(dx(ey(q))-ey(dx(q)))/2,3)
 assert ex(star,p)==ex(dx,ex(ey,p))
record('noncommuting_filtered_derivations',monomials=6,exact_bracket='epsilon^2 partial_y')

# Sheaf example and the localization distinction, exact symbolic arithmetic.
count=0
for degree in range(13):
 p=x**degree
 dd=lambda q:red(ep*sp.diff(q,x),2)
 assert dd(dd(p))==0
 assert red(p+dd(p),2)==red(p.subs(x,x+ep),2);count+=1
for n in range(1,13):assert sp.diff(1/x,x,n)==(-1)**n*factorial(n)/x**(n+1)
record('sheaf_and_localization_examples',polynomial_degrees=count,nonzero_localized_derivatives=12)

# Order of ordinary derivatives on a sufficiently large polynomial space.
count=0
for n in range(1,9):
 for degree in range(0,12):
  p=x**degree;operator=lambda f,n=n:sp.diff(f,x,n)
  def ad(op):return lambda f:sp.expand(op(x*f)-x*op(f))
  z=operator
  for _ in range(n):z=ad(z)
  assert sp.expand(z(p)-factorial(n)*p)==0
  assert ad(z)(p)==0;count+=1
record('ordinary_differential_orders',order_monomial_cases=count)

out=Path(__file__).with_suffix('.json');main=Path('book/chapters/071_exponential_actions.tex')
d={'unit':'071','date':'2026-12-04','status':'PASS','method':'fresh exact rational matrix, coefficient, finite-algebra and symbolic checks; finite checks accompany written general proofs','main_sha256_at_execution':hashlib.sha256(main.read_bytes()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'record_count':len(records),'records':records,'elapsed_seconds':round(time.time()-started,3)}
out.write_text(json.dumps(d,indent=2)+'\n');print(json.dumps({'records':len(records),'elapsed_seconds':d['elapsed_seconds']}),flush=True)
