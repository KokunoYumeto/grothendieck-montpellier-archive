"""Exact corroboration of unit029 examples and incidence algebra.
The positive matrices below are explicit linear-algebra models, not computed
canonical-cap Hessians. The global analytic theorem is proved in the chapter.
No writer or supplied checking program is imported.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import hashlib,json
import sympy as s
records=[]
def rec(name,**data):records.append(dict(name=name,outcome='PASS',**data))
def connected(v,edges):
 seen={0}
 while True:
  old=len(seen)
  for a,b in edges:
   if a in seen or b in seen:seen.update((a,b))
  if len(seen)==old:return len(seen)==v

def det(a):
 a=[[Q(z) for z in r] for r in a];ans=Q(1)
 for i in range(len(a)):
  k=next((k for k in range(i,len(a)) if a[k][i]),None)
  if k is None:return Q(0)
  if k!=i:a[k],a[i]=a[i],a[k];ans=-ans
  p=a[i][i];ans*=p
  for k in range(i+1,len(a)):
   c=a[k][i]/p
   for j in range(i+1,len(a)):a[k][j]-=c*a[i][j]
 return ans
models=0;loops=0;minors=0;dimension_models=0
for v in range(1,4):
 possible=list((i,j) for i in range(v) for j in range(i,v))
 for ne in range(4):
  for edges in product(possible,repeat=ne):
   if not connected(v,edges):continue
   for nl in range(3):
    if ne+nl==0:continue
    for legs in product(range(v),repeat=nl):
     n=ne+nl;flags=[[] for _ in range(v)]
     for j,(a,b) in enumerate(edges):flags[a].append(j);flags[b].append(j)
     for j,a in enumerate(legs,ne):flags[a].append(j)
     gram=[[0]*n for _ in range(n)]
     hessian=[[0]*n for _ in range(n)]
     for fs in flags:
      # A_v=I+u u^T, u=(1,...,number of flags), is positive definite.
      for i,j in enumerate(fs):
       gram[j][j]+=1
       for k,l in enumerate(fs):hessian[j][l]+=(1 if i==k else 0)+(i+1)*(k+1)
     assert gram==[[((2 if i<ne else 1) if i==j else 0) for j in range(n)] for i in range(n)]
     for k in range(1,n+1):
      assert det([r[:k] for r in hessian[:k]])>0;minors+=1
     # Add enough cusp marks to make genus-zero vertices stable.
     cusps=[max(0,3-len(fs)) for fs in flags]
     nv=[len(fs)+c for fs,c in zip(flags,cusps)]
     g=ne-v+1;nc=sum(cusps)
     assert all(x>2 for x in nv)
     assert sum(-6+2*x for x in nv)+2*ne+nl==6*g-6+3*nl+2*nc
     assert sum(-2+x for x in nv)==2*g-2+nl+nc
     dimension_models+=1;models+=1;loops+=sum(a==b for a,b in edges)
rec('all connected labelled small incidence models',models=models,positive_leading_minors=minors,loop_occurrences=loops,scope='one to three vertices, zero to three labelled edges, zero to two labelled active legs, every endpoint assignment; added cusps ensure stability')
rec('stable graph dimension and Euler characteristic identities',models=dimension_models)
B1=s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0]])
B2=s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1]])
a,b,c,d,e,f,A,B,C,D,E,F=s.symbols('a b c d e f A B C D E F')
M1=s.Matrix([[a,b,c],[b,d,e],[c,e,f]])
M2=s.Matrix([[A,B,C],[B,D,E],[C,E,F]])
H=B1.T*M1*B1+B2.T*M2*B2
assert H==s.Matrix([[a+A,b+B,c,C],[b+B,d+D,e,E],[c,e,f,0],[C,E,0,F]])
assert B1.T*B1+B2.T*B2==s.diag(2,2,1,1)
rec('displayed two-edge two-leg matrix and all mixed entries')
M=s.Matrix([[a,b],[b,c]]);u=s.Matrix([1,1]);assert (u.T*M*u)[0]==a+2*b+c
# Negative mixed term does not prevent positive constrained derivative.
M=s.Matrix([[2,-1],[-1,2]]);assert det(M.tolist())==3 and (u.T*M*u)[0]==2
rec('loop derivative with both flags and negative mixed example',derivative=2)
z=s.symbols('z');w=s.symbols('w');q1=1/(z*z*(z-1));q2=-1/(z*z*(z-1)**2)
f1=4*w/(1+w)**2;f0=w/(1+w);fnear1=1+w/(1-w)
assert s.simplify(q1.subs(z,f1)*s.diff(f1,w)**2+1/w**2)==0
assert s.diff(f1,w).subs(w,0)==4
assert s.simplify(q2.subs(z,f0)*s.diff(f0,w)**2+1/w**2)==0
assert s.simplify(q2.subs(z,fnear1)*s.diff(fnear1,w)**2+1/w**2)==0
assert s.diff(f0,w).subs(w,0)==s.diff(fnear1,w).subs(w,0)==1
rec('actual slit and half-plane extremal-map pullbacks',slit_radius=4,halfplane_radii=[1,1],separating_bound=16,loop_bound=1)
# Explicit chain rule for a genuinely coupled test potential. This is not a cap potential.
x1,x2,x3,x4=s.symbols('x1 x2 x3 x4');x=s.Matrix([x1,x2,x3,x4]);ys=s.symbols('u0:3')
Phi=(sum(v*v for v in ys)+(sum((i+1)*v for i,v in enumerate(ys)))**2)/2
Psi=sum(Phi.subs(dict(zip(ys,T*x))) for T in (B1,B2))
D=s.hessian(Phi,ys);expected=B1.T*D*B1+B2.T*D*B2
assert s.hessian(Psi,list(x))==expected
rec('chain-rule Hessian for an explicit coupled algebraic test potential',scope='linear-algebra corroboration only, no canonical cap radius values inferred')
# Support inequalities are preserved under the common affine contraction.
weights=[tuple(Q(i,2) for i in a) for a in product(range(4),repeat=3) if any(a)]
ysmall=[Q(-3),Q(-2),Q(-1)];ystar=[Q(-1),Q(-3),Q(-2)]
count=0
for a in weights:
 h=sum(a)*Q(1,7)
 gap=lambda y:h-sum(q*r for q,r in zip(a,y))
 for t in (Q(0),Q(1,5),Q(1,2),Q(4,5),Q(1)):
  yt=[(1-t)*u+t*v for u,v in zip(ysmall,ystar)]
  assert gap(yt)==(1-t)*gap(ysmall)+t*gap(ystar)>0;count+=1
rec('exact strict-support gap along every sampled contraction',tests=count,scope='affine identity for arbitrary support constants; no numerical approximation to H_Gamma')
# Frame covariance at the level of logarithms is purely affine.
cov=0
for y in product(range(-2,3),repeat=2):
 for shift in product(range(-1,2),repeat=2):
  star=(Q(-2),Q(-3));t=Q(2,5)
  r=[(1-t)*Q(a)+t*b for a,b in zip(y,star)]
  changed=[(1-t)*(Q(a)-Q(c))+t*(b-Q(c)) for a,b,c in zip(y,star,shift)]
  assert changed==[u-Q(c) for u,c in zip(r,shift)];cov+=1
rec('intrinsic contraction covariance under frame shifts',tests=cov)
I=s.I;scalars=[1,-1,I,-I,1+I,1-I,2+I]
fr=0
for dh,dk in product(scalars,repeat=2):
 q=3+2*I;star=5-I
 # Ratios of squared moduli are exact rational functions and frame independent.
 abs2=lambda x:s.simplify(x*s.conjugate(x))
 assert s.simplify(abs2(star/(dh*dk))/abs2(q/(dh*dk))-abs2(star)/abs2(q))==0
 fr+=1
rec('complex tensor-frame modulus ratios',tests=fr)
# Recession/defect scaling uses one edge variable twice through B, never an extra factor.
a=s.Matrix([2,3,5,7]);F1=s.Matrix([11,13,17]);F2=s.Matrix([19,23,29])
assert (a.T*(B1.T*F1+B2.T*F2))[0]==((B1*a).T*F1)[0]+((B2*a).T*F2)[0]
rec('graph defect pairing multiplicity with two internal edges')
# The proposed two hook groups have complete bilingual selectors and disjoint lines.
selectors=[('geodesic-image-question',78,4,6),('geodesic-topology-question',81,6,20),('geodesic-topology-question',82,4,5)]
for _,n,lo,hi in selectors:
 for lang in ('french','english'):
  lines=Path(f'source/his_{lang}/67/67_scan{n:03}.tex').read_text().splitlines();assert len(lines)>=hi
rec('hook selector bounds',groups=2,source_ranges=3,scope='syntax only; both actual language passages were read manually')
p=Path('book/chapters/029_geodesic_gluing_image.tex')
out={'status':'PASS','writer':'root','date':'2026-12-04','source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'record_count':len(records),'records':records,'limitation':'Exact corroboration of incidence algebra, elementary examples and covariance; no numerical verification of an unknown canonical cap Hessian or of the global analytic theorem is claimed.'}
Path('book/checks/029_gluing_examples.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='records'},indent=2))
print('models',models,'positive_minors',minors)
