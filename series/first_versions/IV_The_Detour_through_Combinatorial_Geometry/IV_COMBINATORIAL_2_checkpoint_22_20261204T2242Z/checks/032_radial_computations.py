"""Fresh finite/symbolic checks for the full radial obstruction proof.
These checks validate stated formulas and examples; the chapter supplies the
infinite geometric argument, the covering and CAT(0) inputs are not numerical.
"""
from pathlib import Path
from fractions import Fraction as F
import itertools,math,hashlib,json
import sympy as S
records=[]
def record(name,**data):records.append({'name':name,'passed':True,**data})
l,t,s,u=S.symbols('ell tau s u',real=True);pi=S.pi
Hs=S.Matrix([l,t+s*l/(2*pi)])
J=Hs.jacobian([l,t]);O=S.Matrix([[0,1],[-1,0]])
assert S.simplify(J.T*O*J-O)==S.zeros(2)
assert S.simplify(Hs.subs(t,t+u*l/(2*pi))-S.Matrix([l,t+(s+u)*l/(2*pi)]))==S.zeros(2,1)
assert S.simplify(Hs.subs(s,0)-S.Matrix([l,t]))==S.zeros(2,1)
record('global flow, inverse, deck and symplectic form',jacobian=str(J),determinant=str(J.det()),deck_at_two_pi=str(Hs.subs(s,2*pi)))
V=S.Matrix([0,l/(2*pi)]);contraction=V.T*O;H=-l*l/(4*pi)
assert contraction==S.Matrix([[S.diff(H,l),S.diff(H,t)]])
assert S.diff(contraction[0,1],l)-S.diff(contraction[0,0],t)==0
record('Hamiltonian sign and closed contraction',hamiltonian=str(H),contraction=str(contraction))
beta=S.Function('beta')(l)
phase=2*pi*t/l+beta
assert S.simplify(phase.subs(t,t+s*l/(2*pi))-phase-s)==0
T=S.Matrix([l,l*t/(2*pi)]).jacobian([l,t])
assert S.simplify(T.T*O*T-l/(2*pi)*O)==S.zeros(2)
record('zero-section independence and angle area form',angle_area_coefficient='ell/(2*pi)')
Jc=S.Matrix([[0,-1],[1,0]]);g=O*Jc
assert g==S.eye(2)
comm=S.simplify(J*Jc-Jc*J)
assert comm.subs(s,1)!=S.zeros(2)
assert S.simplify(J.T*g*J-g).subs(s,1)!=S.zeros(2)
record('symplectic does not imply isometric without complex preservation',standard_complex_commutator=str(comm))
h=S.Function('h')(l);th=S.symbols('theta',real=True)
xy=S.Matrix([h*S.cos(th),h*S.sin(th)])
assert S.simplify(xy.jacobian([l,th]).det()-h*S.diff(h,l))==0
r=S.Function('r')(l)
assert S.simplify((h*S.diff(h,l)).subs(S.Function('h')(l),r*r).doit()-2*r**3*S.diff(r,l))==0
e=S.symbols('epsilon',real=True)
A=S.diag(1+e,1-e)
assert S.expand(A.det())==1-e*e
record('real Jacobian and antiholomorphic control',radial='h*h_prime',canonical='2*r^3*r_prime',control='1-epsilon^2')
count=0
for ell in [F(i,3) for i in range(1,13)]:
 for tau in [F(j,4) for j in range(-5,6)]:
  vals=[tau+F(k,5)*ell for k in range(-12,13)]
  assert len(set(vals))==25
  for a,b in itertools.product(range(-3,4),repeat=2):
   assert tau+F(a,5)*ell+F(b,5)*ell==tau+F(a+b,5)*ell
   count+=1
record('finite rational flow and distinctness models',group_law_models=count,distinct_times_per_point=25,points=132,scope='phase divided by 2*pi is rational; uncountability is proved in the chapter')
def ray(v):
 a,b=v;d=math.gcd(a,b);a//=d;b//=d
 if b<0 or (b==0 and a<0):a=-a;b=-b
 return a,b
def det(v,w):return v[0]*w[1]-v[1]*w[0]
matrices=0;neighbor_tests=0;triangle_tests=0
for a,b,c,d in itertools.product(range(-5,6),repeat=4):
 v=(a,c);w=(b,d)
 if abs(det(v,w))!=1:continue
 matrices+=1
 expected={ray((a+b,c+d)),ray((a-b,c-d))};found=set()
 for k,j in itertools.product(range(-3,4),repeat=2):
  x=(k*a+j*b,k*c+j*d)
  if x==(0,0):continue
  neighbor_tests+=1
  if abs(det(v,x))==abs(det(w,x))==1:found.add(ray(x))
 assert found==expected
 for x in expected:assert abs(det(v,x))==abs(det(w,x))==1;triangle_tests+=1
assert abs(det((0,1),(2,1)))==2
record('Farey common-neighbor propagation',unimodular_matrices=matrices,exact_neighbor_tests=neighbor_tests,triangles=triangle_tests,nonadjacent_example=[[0,1],[2,1]])
a,b,c,d,p,q,r0,z=S.symbols('a b c d p q r z',integer=True)
M=S.Matrix([[a,b],[c,d]]);v=S.Matrix([p,q]);w=S.Matrix([r0,z])
assert S.expand(S.det(S.Matrix.hstack(M*v,M*w))-(a*d-b*c)*(p*z-q*r0))==0
record('Farey determinant covariance',identity='det(Mv,Mw)=det(M)det(v,w)')
# Complete exact hook, including both diagrams and the two dimension statements.
selections=[('67_scan076.tex',16,22),('67_scan077.tex',3,18)]
for lang in ['french','english']:
 block='\n'.join('\n'.join(Path(f'source/his_{lang}/67/{fn}').read_text().splitlines()[a-1:b]) for fn,a,b in selections)
 for env in ['tikzcd']:
  assert block.count('\\begin{'+env+'}')==block.count('\\end{'+env+'}')==2
 assert '3g-3+' in block
record('complete bilingual hook',ranges=selections,languages=['French','English'],diagrams_per_language=2)
main=Path('book/chapters/032_radial_nonholomorphicity.tex')
out={'status':'all fresh checks passed','chapter_sha256':hashlib.sha256(main.read_bytes()).hexdigest(),'scope':'Exact symbolic and finite examples only; full theorem established by the written geometric proof.','records':records}
Path('book/checks/032_radial_computations.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'records':len(records),'flow_models':count,'unimodular_matrices':matrices,'neighbor_tests':neighbor_tests,'status':out['status']}))
