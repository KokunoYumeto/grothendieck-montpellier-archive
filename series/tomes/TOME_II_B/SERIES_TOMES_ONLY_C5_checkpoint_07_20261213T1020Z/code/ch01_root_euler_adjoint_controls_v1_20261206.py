"""Compute multiplication adjoints from tensor Gram matrices, independently of the Euler formula."""
from pathlib import Path
from itertools import product
import datetime,hashlib,json
import sympy as s
R=Path(__file__).resolve().parents[1]
checks=0
def check(v):
 global checks
 assert v
 checks+=1
def run_case(name,degrees,multiply,trace,unit,arity_max):
 n=len(degrees);G=s.Matrix(n,n,lambda i,j: sum(c*trace[k] for k,c in multiply(i,j).items()))
 check(G.det()!=0)
 results=[];Euler=None;L=None
 for r in range(1,arity_max+1):
  words=list(product(range(n),repeat=r));N=len(words)
  M=s.zeros(n,N)
  for j,w in enumerate(words):
   v={w[0]:s.Integer(1)}
   for q in w[1:]:
    out={}
    for k,c in v.items():
     for z,e in multiply(k,q).items():out[z]=out.get(z,0)+c*e
    v=out
   for k,c in v.items():M[k,j]=c
  H=s.zeros(N,N)
  for i,a in enumerate(words):
   for j,b in enumerate(words):
    val=s.prod(G[x,y] for x,y in zip(a,b))
    if val:
     sign=sum(degrees[a[u]]*degrees[b[v]] for u in range(r) for v in range(u))
     H[i,j]=(-1)**sign*val
  adj=H.inv()*M.T*G
  check(H*adj==M.T*G)
  handle=M*adj
  if r==2:
   Euler=handle*s.Matrix(unit)
   L=s.zeros(n,n)
   for j in range(n):
    for i,c in enumerate(Euler):
     for z,e in multiply(i,j).items():L[z,j]+=c*e
   check(handle==L)
   check((s.Matrix([trace]).dot(Euler))==sum((-1)**d for d in degrees))
   # Compare the sign-bearing dual-basis coevaluation only after computing the adjoint.
   diagonal=s.zeros(n*n,1);Gi=G.inv()
   for i in range(n):
    for j in range(n):diagonal[i*n+j]=(-1)**degrees[i]*Gi[j,i]
   check(adj*s.Matrix(unit)==diagonal)
  if r==1:check(handle==s.eye(n))
  if r>=2:check(handle==L**(r-1))
  results.append({'arity':r,'tensor_dimension':N,'adjoint_and_euler_identity':True})
 return {'name':name,'degrees':degrees,'euler_coordinates':[str(x) for x in Euler],'arities':results,'L':L}
started=datetime.datetime.now(datetime.timezone.utc).isoformat();cases=[]
for n in (1,2,3):
 m=lambda i,j,n=n:({i+j:s.Integer(1)} if i+j<=n else {})
 z=run_case('projective_space_'+str(n),[2*i for i in range(n+1)],m,[0]*n+[1],[1]+[0]*n,3)
 check(z['euler_coordinates']==['0']*n+[str(n+1)])
 check(z.pop('L')**2==s.zeros(n+1));cases.append(z)
def exterior(i,j):
 if i&j:return {}
 sign=sum(1 for a in range(2) for b in range(2) if a>b and i&(1<<a) and j&(1<<b))
 return {i|j:s.Integer((-1)**sign)}
z=run_case('elliptic_exterior',[0,1,1,2],exterior,[0,0,0,1],[1,0,0,0],3)
check(z['euler_coordinates']==['0']*4);check(z.pop('L')==s.zeros(4));cases.append(z)
# The unsigned right-dual diagonal has ordinary-dimension trace four.
G=s.Matrix(4,4,lambda i,j:exterior(i,j).get(3,0));Gi=G.inv();wrong=s.zeros(4,1)
for i in range(4):
 for j in range(4):
  for k,c in exterior(i,j).items():wrong[k]+=Gi[j,i]*c
check(wrong==s.Matrix([0,0,0,4]))
z=run_case('two_weighted_points',[0,0],lambda i,j:({i:s.Integer(1)} if i==j else {}),[s.Integer(2),s.Integer(3)],[1,1],4)
check(z['euler_coordinates']==['1/2','1/3']);check(z['L']**2!=s.zeros(2));z.pop('L');cases.append(z)
out={'actual_started_utc':started,'actual_completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','assertions':checks,'method':'SymPy exact tensor Gram matrices and solved trace adjoints, followed by comparison with Euler multiplication; no Euler formula used to define the adjoints','cases':cases,'adverse_controls':{'unsigned_exterior_diagonal_yields_4_top_instead_of_zero':True,'dimension_zero_handle_cube_is_nonzero':True},'worker_program_not_read_before_root_program':True,'scope':'Finite algebraic controls; the all-arity proof is separately written.'}
p=R/'records/CH01_ROOT_EULER_ADJOINT_CONTROLS_V1_20261206.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'assertions':checks,'cases':len(cases),'completed_utc':out['actual_completed_utc'],'output_sha256':hashlib.sha256(p.read_bytes()).hexdigest()},indent=2))
