"""Finite exact controls for the trace mechanism and graded cup-length bound."""
from fractions import Fraction as Q
from pathlib import Path
import datetime,hashlib,itertools,json
R=Path(__file__).resolve().parents[1]
checks=0
def check(x):
 global checks
 assert x
 checks+=1
def kron(a,b):
 return [[x*y for x in ar for y in br] for ar in a for br in b]
def partial_supertrace(m,dims,p):
 return [[sum((-1)**p[a]*m[i*len(p)+a][j*len(p)+a] for a in range(len(p))) for j in range(dims[1])] for i in range(dims[0])]
def scale(c,m): return [[c*x for x in row] for row in m]
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
f=[[Q(1),Q(2)],[Q(-3),Q(5)]];parity=[0,0,1,1]
trace_cases=[]
for diagonal in [[1,1,1,1],[1,1,-1,-1],[2,3,5,7],[Q(1,2),Q(1,3),Q(1,5),Q(1,7)]]:
 v=[[Q(diagonal[i]) if i==j else Q(0) for j in range(4)] for i in range(4)]
 c=sum((-1)**parity[i]*v[i][i] for i in range(4))
 value=partial_supertrace(kron(f,v),(2,2),parity)
 check(value==scale(c,f))
 if c: check(scale(1/c,value)==f)
 trace_cases.append({'diagonal':[str(x) for x in diagonal],'supertrace':str(c),'partial_trace_identity':True})
check(partial_supertrace(kron(f,[[Q(i==j) for j in range(4)] for i in range(4)]),(2,2),parity)==scale(0,f))
check(f!=scale(0,f))
cup=[]
# A monomial in exterior degree-one generators and one degree-two generator
# has a nonzero product only when its exterior support is distinct and
# its total degree is at most 2n. We enumerate these basis products.
for n in range(1,7):
 for b1 in range(0,2*n+2):
  cap=min(2*n,n+b1//2);max_length=0;witness=None
  for s in range(b1+1):
   for q in range(n+1):
    if s+2*q<=2*n:
     length=s+q;check(length<=cap)
     if length>max_length:max_length=length;witness={'degree_one_factors':s,'degree_two_factors':q}
  check(max_length==cap)
  cup.append({'n':n,'b1':b1,'bound':cap,'attained_in_truncated_graded_algebra':max_length,'witness':witness})
geometric=[]
for n in range(1,7):
 for g in range(n+1):
  # Exterior algebra in 2g variables times Q[u]/u^(n-g+1).
  best=max(s+q for s in range(2*g+1) for q in range(n-g+1))
  check(best==n+g==min(2*n,n+(2*g)//2))
  geometric.append({'n':n,'abelian_dimension':g,'maximal_product_length':best})
# Modulo two, a degree-one polynomial generator need not square to zero.
# This deliberately drops the characteristic-zero premise.
bad_n=2;bad_b1=1;bad_length=4
check(bad_length>min(2*bad_n,bad_n+bad_b1//2))
result={'started_utc':started,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','assertions':checks,'arithmetic':'Python Fraction and exact integer degree counts; no floating point','trace_cases':trace_cases,'cup_bound_cases':cup,'geometric_ring_cases':geometric,'adverse_controls':{'identity_supertrace_zero_does_not_cancel_nonzero_f':True,'characteristic_two_degree_one_polynomial_breaks_bound':True},'scope':'Finite checks of the stated proof mechanisms; neither a proof of categorical tensor faithfulness nor a substitute for the written graded-algebra argument. Root program written before reading guard program/output.'}
p=R/'records/CH03_ROOT_TELEGRAM004_EXACT_CONTROLS_V1_20261206.json';assert not p.exists();p.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'assertions':checks,'trace_cases':len(trace_cases),'cup_cases':len(cup),'geometric_cases':len(geometric),'output_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'started_utc':started,'completed_utc':result['completed_utc']},indent=2))
