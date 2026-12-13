#!/usr/bin/env python3
"""Exact actual-class S2 Clifford-family diagnostic; see the frozen protocol."""
from __future__ import annotations
import argparse, datetime, hashlib, itertools, json, math, os, sys
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
sys.set_int_max_str_digits(0)
Z=(0,0); ONE=(1,0); I=(0,1)
D=10; M=20; SDIM=8; FULL=(1<<M)-1
PROTOCOL_SHA="e031eec7783dc8f6a1b8db30ad53d7ffdb94649e20935b99e6598795bb1f7ad5"
ASSERTIONS=0
def check(ok,msg):
 global ASSERTIONS
 ASSERTIONS+=1
 if not ok: raise AssertionError(msg)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,n): return (a[0]*n,a[1]*n)
def conj(a): return (a[0],-a[1])
def sgn(n): return (n>0)-(n<0)
@lru_cache(maxsize=400000)
def wedge_sign(a,b):
 z=0
 while a:
  bit=a&-a; z+=(b&(bit-1)).bit_count(); a-=bit
 return -1 if z&1 else 1
def put(f,m,z):
 if z==Z: return
 v=add(f.get(m,Z),z)
 if v==Z: f.pop(m,None)
 else: f[m]=v
def wedge(a,b):
 out={}
 for ma,za in a.items():
  for mb,zb in b.items():
   if ma&mb: continue
   put(out,ma|mb,scale(mul(za,zb),wedge_sign(ma,mb)))
 return out
def fs(a,c):
 return {m:scale(z,c) for m,z in a.items() if scale(z,c)!=Z}
def fa(a,b):
 out=dict(a)
 for m,z in b.items(): put(out,m,z)
 return out
def mon(indices):
 out={0:ONE}
 for i in indices: out=wedge(out,{1<<i:ONE})
 return out
def powers(a,n):
 out=[{0:ONE}]
 for k in range(n): out.append(wedge(out[-1],a))
 return out
def jf(a):
 out={}
 for mask,z in a.items():
  term={0:conj(z)}
  for i in range(M):
   if mask>>i&1:
    term=wedge(term,{1<<(i^1):((-1 if i&1 else 1),0)})
  for m,w in term.items(): put(out,m,w)
 return out
def norm_content(a):
 c=0
 for z in a.values():
  c=math.gcd(c,abs(z[0])); c=math.gcd(c,abs(z[1]))
 check(c>0,"zero product has no positive normalization")
 out={m:(z[0]//c,z[1]//c) for m,z in a.items()}
 return out,c
def tau(a): return a.get(FULL,Z)
def realtau(a,msg):
 z=tau(a); check(z[1]==0,msg+" is not real"); return z[0]
def fraction_data(a): return [str(a.numerator),str(a.denominator)]
def hform(lo,hi):
 out={}
 for q in range(lo,hi): out[(1<<(2*q))|(1<<(2*q+1))]=ONE
 return out
H=hform(0,D); HK=hform(4,D); HP=powers(H,D)
def cmul(a,b):
 n=len(a); out=[[Z for j in range(n)] for i in range(n)]
 for i in range(n):
  for k in range(n):
   if a[i][k]==Z: continue
   for j in range(n):
    if b[k][j]!=Z: out[i][j]=add(out[i][j],mul(a[i][k],b[k][j]))
 return out
def qneg(q): return tuple(-x for x in q)
def qmatrix_to_complex(q):
 n=len(q); c=[[Z for j in range(2*n)] for i in range(2*n)]
 for r in range(n):
  for s in range(n):
   q0,q1,q2,q3=q[r][s]; a=(q0,q1); b=(q2,q3)
   c[2*r][2*s]=a; c[2*r][2*s+1]=b
   c[2*r+1][2*s]=neg(conj(b)); c[2*r+1][2*s+1]=conj(a)
 return c
def matrix_to_twoform(c):
 out={}
 for i in range(len(c)):
  ji=i^1; ji_sign=-1 if i&1 else 1
  for r in range(len(c)):
   z=c[r][i]
   if z==Z or r==ji: continue
   ma=1<<r; mb=1<<ji
   put(out,ma|mb,scale(z,ji_sign*wedge_sign(ma,mb)))
 for m,z in list(out.items()):
  check(z[0]%2==0 and z[1]%2==0,"matrix-to-form half is not integral")
  out[m]=(z[0]//2,z[1]//2)
 return out
def clifford_data():
 zero=(0,0,0,0); one=(1,0,0,0)
 units=[one,(0,1,0,0),(0,0,1,0),(0,0,0,1)]
 g=[[[one,zero],[zero,qneg(one)]]]
 for q in units: g.append([[zero,q],[tuple([q[0],-q[1],-q[2],-q[3]]),zero]])
 qq=[]
 for a in g:
  c=[[zero for j in range(4)] for i in range(4)]
  for i in range(2):
   for j in range(2): c[i][j+2]=a[i][j]; c[i+2][j]=a[i][j]
  qq.append(c)
 qq.append([[((1 if i<2 else -1),0,0,0) if i==j else zero for j in range(4)] for i in range(4)])
 cc=[qmatrix_to_complex(q) for q in qq]
 for i,c in enumerate(cc):
  for r in range(8):
   for s in range(8): check(c[r][s]==conj(c[s][r]),"Clifford matrix not Hermitian")
  sq=cmul(c,c)
  for r in range(8):
   for s in range(8): check(sq[r][s]==(ONE if r==s else Z),"Clifford square failed")
  check(sum(c[r][r][0] for r in range(8))==0,"Clifford trace failed")
  for j in range(i):
   ab=cmul(c,cc[j]); ba=cmul(cc[j],c)
   for r in range(8):
    for s in range(8): check(add(ab[r][s],ba[r][s])==Z,"Clifford anticommutator failed")
 forms=[matrix_to_twoform(c) for c in cc]
 for f in forms: check(jf(f)==f,"Clifford form not j-real")
 return qq,forms
def scalar_certificate(N,b):
 A=Fraction(2*math.comb(N,2),math.comb(D,2))
 B=Fraction(math.comb(N,4),math.comb(D,4))
 y=b*b; val=1-A*y+B*y*y; margin=A/(2*B)-y
 disc=A*A-4*B
 ok=(b>=0 and A>0 and B>0 and disc>0 and val>0 and margin>0)
 return ok,{"N":N,"A":fraction_data(A),"B":fraction_data(B),
  "b":fraction_data(b),"line_value":fraction_data(val),
  "left_of_vertex_margin":fraction_data(margin),"lambda_discriminant":fraction_data(disc),
  "strict_root_certificate":ok,
  "eigenvalue_description":"1 repeated N-4 times, and 1 +/- b sqrt(lambda_+), 1 +/- b sqrt(lambda_-), where lambda^2-A lambda+B=0"}
def choose_parameters(beta):
 bs=[]; choices=[]
 for N in range(9,3,-1):
  A=Fraction(2*math.comb(N,2),math.comb(D,2)); B=Fraction(math.comb(N,4),math.comb(D,4))
  disc=float(A*A-4*B); lp=(float(A)+math.sqrt(disc))/2
  R=1/math.sqrt(lp)
  p=math.floor(1_000_000*float(beta)*R); initial=p
  while True:
   b=Fraction(p,1_000_000); ok,cert=scalar_certificate(N,b)
   if ok: break
   p-=1
   check(p>=0,"rational parameter selection failed")
  bs.append(b); choices.append({"initial_grid_numerator":initial,"final_grid_numerator":p,
   "grid_denominator":1000000,"rounding_decrements":initial-p,"selection_only_float_R":R,"exact":cert})
 return bs,choices
def build_prefix(forms,bs):
 omega=dict(H); logs=[]
 for i,(g,b) in enumerate(zip(forms,bs)):
  a=i+1; N=D-a
  before=realtau(wedge(omega,HP[N]),"old reference")
  check(before>0,"old prefix reference nonpositive")
  gp=powers(g,5); check(not gp[5],"rank-four Clifford form has nonzero fifth power")
  coeff=[]
  for k in range(N+1):
   if k>4: v=0
   else: v=math.comb(N,k)*realtau(wedge(wedge(omega,gp[k]),HP[N-k]),"line coefficient")
   coeff.append(v)
  expected=[Fraction(0) for k in range(N+1)]; expected[0]=Fraction(before)
  expected[2]=-Fraction(2*math.comb(N,2)*before,math.comb(D,2))
  expected[4]=Fraction(math.comb(N,4)*before,math.comb(D,4))
  for k in range(N+1): check(Fraction(coeff[k])==expected[k],"actual prefix line differs from analytic certificate")
  accepted,cert=scalar_certificate(N,b); check(accepted,"candidate outside actual reference cone")
  p,q=b.numerator,b.denominator
  theta=fa(fs(H,q),fs(g,p)); theta,fc=norm_content(theta)
  check(jf(theta)==theta,"factor is not j-real")
  product=wedge(omega,theta); omega,pc=norm_content(product)
  after=realtau(wedge(omega,HP[N-1]),"new reference")
  check(after>0,"new prefix reference nonpositive")
  check(Fraction(after)==Fraction(q*before,fc*pc),"new reference exact scaling mismatch")
  logs.append({"stage":i+2,"old_length":a,"old_effective_weight":N,"parameter":fraction_data(b),
    "physical_negative_eigenvalue_count":2 if p>q else 0,
    "physical_zero_eigenvalue_count":2 if p==q else 0,
    "factor_positive_content_removed":str(fc),"product_positive_content_removed":str(pc),
    "old_reference":str(before),"actual_line_coefficients":[str(x) for x in coeff],
    "new_reference":str(after),"cone_certificate":cert,
    "factor_coefficients":[[m,str(z[0]),str(z[1])] for m,z in sorted(theta.items())]})
 check(jf(omega)==omega,"final product not j-real")
 return omega,logs
def pair(omega,alpha,jbeta):
 total=Z
 for ma,za in alpha.items():
  for mb,zb in jbeta.items():
   if ma&mb: continue
   six=ma|mb; complement=FULL^six
   zo=omega.get(complement,Z)
   if zo==Z: continue
   sign=-wedge_sign(ma,mb)*wedge_sign(complement,six)
   total=add(total,scale(mul(zo,mul(za,zb)),sign))
 return total
def matrix(omega,basis):
 jb=[jf(x) for x in basis]; n=len(basis)
 # Standard conjugate-first matrix H_ij=Q(basis_j,basis_i).
 out=[[pair(omega,basis[j],jb[i]) for j in range(n)] for i in range(n)]
 for i in range(n):
  for j in range(n): check(out[i][j]==conj(out[j][i]),"middle matrix is not Hermitian")
 return out
def swap_congruence(a,i,j):
 if i==j:return
 a[i],a[j]=a[j],a[i]
 for row in a: row[i],row[j]=row[j],row[i]
def inertia(inp):
 a=[list(row) for row in inp]; n=len(a); prev=1
 pos=negc=zeros=0; pivots=[]; operations=[]; exact_divisions=0
 for k in range(n):
  for i in range(k,n): check(a[i][i][1]==0,"nonreal Hermitian diagonal")
  pidx=next((i for i in range(k,n) if a[i][i][0]!=0),None)
  if pidx is None:
   edge=next(((i,j) for i in range(k,n) for j in range(i+1,n) if a[i][j]!=Z),None)
   if edge is None:
    zeros=n-k; break
   i,j=edge
   if i!=k: swap_congruence(a,i,k); operations.append({"step":k,"swap":[i,k]})
   z=a[k][j]; c=ONE if z[0] else I
   newdiag=add(add(a[k][k],mul(c,z)),mul(conj(c),conj(z)))
   newdiag=add(newdiag,a[j][j])
   for r in range(k+1,n):
    a[r][k]=add(a[r][k],mul(c,a[r][j])); a[k][r]=conj(a[r][k])
   a[k][k]=newdiag
   operations.append({"step":k,"shear_column":k,"using_column":j,"coefficient":list(c)})
   pidx=k
  if pidx!=k: swap_congruence(a,pidx,k); operations.append({"step":k,"swap":[pidx,k]})
  p=a[k][k][0]; check(p!=0 and a[k][k][1]==0,"invalid exact pivot")
  sign=sgn(p)*sgn(prev)
  if sign>0:pos+=1
  else:negc+=1
  pivots.append({"step":k,"numerator":str(p),"denominator":str(prev),"sign":sign})
  for i in range(k+1,n):
   for j in range(k+1,n):
    z=sub(scale(a[i][j],p),mul(a[i][k],a[k][j]))
    check(z[0]%prev==0 and z[1]%prev==0,"fraction-free exact division failed")
    a[i][j]=(z[0]//prev,z[1]//prev);exact_divisions+=2
  for i in range(k+1,n):a[i][k]=Z;a[k][i]=Z
  prev=p
 return {"positive":pos,"negative":negc,"zero":zeros,"dimension":n,
  "pivots":pivots,"operations":operations,"checked_integer_divisions":exact_divisions}
def bases():
 xi1=mon([8]); xi2=mon([8,10]); xi3=mon([8,10,12])
 b0=[mon(c) for c in itertools.combinations(range(SDIM),3)]
 b0 += [wedge(HK,mon([i])) for i in range(SDIM)]
 b1=[wedge(mon(c),xi1) for c in itertools.combinations(range(SDIM),2)]
 b1 += [wedge(HK,xi1)]
 b2=[wedge(mon([i]),xi2) for i in range(SDIM)]
 b3=[xi3]
 return [b0,b1,b2,b3]
def small_controls():
 cases=[
  ("real_off_diagonal",[[Z,ONE],[ONE,Z]],(1,1,0)),
  ("imaginary_off_diagonal",[[Z,I],[neg(I),Z]],(1,1,0)),
  ("nonzero_null_block",[[(2,0),Z],[Z,Z]],(1,0,1)),
  ("negative_previous_pivot",[ [(-2,0),ONE],[ONE,(3,0)] ],(1,1,0))]
 out=[]
 for label,a,expected in cases:
  r=inertia(a);got=(r["positive"],r["negative"],r["zero"])
  check(got==expected,"exact inertia control failed: "+label)
  out.append({"name":label,"expected":list(expected),"actual":r,"passed":True})
 for b,label in [(Fraction(11,10),"first_root_crossing"),(Fraction(2),"positive_endpoint_wrong_component")]:
  ok,cert=scalar_certificate(9,b);check(not ok,"adverse cone control accepted")
  if b==2:check(Fraction(*map(int,cert["line_value"]))>0,"wrong-component endpoint not positive")
  out.append({"name":label,"rejected":True,"certificate":cert})
 return out
def serialize_form(a):return [[m,str(z[0]),str(z[1])] for m,z in sorted(a.items())]
def serialize_matrix(a):return [[[str(z[0]),str(z[1])] for z in row] for row in a]
def write_exact(path,body):
 raw=(json.dumps(body,separators=(",",":"),ensure_ascii=False)+"\n").encode()
 with path.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
 rb=path.read_bytes();check(rb==raw,"output readback mismatch")
 return {"path":str(path),"bytes":len(rb),"sha256":hashlib.sha256(rb).hexdigest(),
  "verified_utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}
def main():
 parser=argparse.ArgumentParser();parser.add_argument("--outdir",default=str(Path(__file__).resolve().parents[1]/"records"))
 args=parser.parse_args();outdir=Path(args.outdir);outdir.mkdir(parents=True,exist_ok=True)
 started=datetime.datetime.now(datetime.timezone.utc).isoformat()
 program_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 qmat,forms=clifford_data(); controls=small_controls(); blockbases=bases()
 check([len(b) for b in blockbases]==[64,29,8,1],"block dimensions")
 multiplicities=[1,12,65,208]; expected=[(56,8,0),(28,1,0),(8,0,0),(1,0,0)]
 check(sum(len(b)*m for b,m in zip(blockbases,multiplicities))==math.comb(M,3),"complete dimension mismatch")
 receipts=[]; summaries=[]
 for tag,beta in [("BASELINE",Fraction(0)),("NEAR_99",Fraction(99,100)),("NEAR_999999",Fraction(999999,1000000))]:
  trial_start=datetime.datetime.now(datetime.timezone.utc).isoformat()
  bs,choices=choose_parameters(beta);omega,logs=build_prefix(forms,bs);blocks=[]
  for bi,basis in enumerate(blockbases):
   a=matrix(omega,basis);r=inertia(a)
   if tag=="BASELINE":check((r["positive"],r["negative"],r["zero"])==expected[bi],"baseline inertia mismatch")
   blocks.append({"index":bi,"multiplicity":multiplicities[bi],"basis":[serialize_form(x) for x in basis],
     "matrix":serialize_matrix(a),"inertia":r})
  total={key:sum(b["multiplicity"]*b["inertia"][key] for b in blocks) for key in ["positive","negative","zero"]}
  check(sum(total.values())==math.comb(M,3),"full inertia dimension mismatch")
  huS=[wedge(H,mon([i])) for i in range(SDIM)];huK=[wedge(H,mon([8]))]
  uchecks=[inertia(matrix(omega,b)) for b in [huS,huK]]
  check((uchecks[0]["positive"],uchecks[0]["negative"],uchecks[0]["zero"])==(0,8,0),"hW core negative restriction failed")
  check((uchecks[1]["positive"],uchecks[1]["negative"],uchecks[1]["zero"])==(0,1,0),"hW complement negative restriction failed")
  check(total["negative"]>=M,"full negative index below forced hW index")
  if tag=="BASELINE":
   bad={"positive":total["negative"],"negative":total["positive"],"zero":total["zero"]}
   check(bad["negative"]!=M,"negated baseline was not rejected")
   controls.append({"name":"negated_baseline_pairing","actual_negated_inertia":bad,"rejected":True})
  candidate=total["negative"]>M
  result={"provenance":"GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not separately exposed, TOME_II_B, same-model reproof, no human verification.",
   "program_sha256":program_sha,"protocol_sha256":PROTOCOL_SHA,"tag":tag,"beta":fraction_data(beta),
   "started_utc":trial_start,"finished_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
   "d":D,"s":7,"n":3,"parameters":[fraction_data(x) for x in bs],"parameter_selection":choices,
   "clifford_quaternionic_matrices":qmat,"clifford_twoforms":[serialize_form(f) for f in forms],
   "prefix_checks":logs,"final_product":serialize_form(omega),"final_product_coefficient_count":len(omega),
   "blocks":blocks,"full_middle_inertia":total,"hW_negative_restriction_checks":uchecks,
   "actual_middle_quotient_rank":total["positive"]+total["negative"],
   "middle_annihilator_dimension":total["zero"],
   "actual_quotient_Hilbert_dimensions":[1,M,math.comb(M,2),total["positive"]+total["negative"],math.comb(M,2),M,1],
   "adverse_and_elimination_controls":controls,
   "assertions_so_far":ASSERTIONS,
   "status":"EXCESS_NEGATIVE_INDEX_CANDIDATE_REQUIRES_EXACT_PRIMITIVE_WITNESS" if candidate else "NO_MIDDLE_HR_FAILURE_IN_THIS_EXACT_FINITE_CONTROL",
   "limitations":"No general theorem inferred; scalar determinants were not used to infer quotient rank. Rank is from the exact complete middle pairing. Lower dimensions use the independently proved strict low-degree theorem and quotient duality."}
  path=outdir/("CH04_S2_SECOND_N3_CLIFFORD_EXACT_"+tag+"_OUTPUT_2026-12-06.json")
  receipt=write_exact(path,result);receipts.append(receipt)
  summary={"tag":tag,"parameters":[fraction_data(x) for x in bs],"full_middle_inertia":total,
   "block_inertias":[{k:b["inertia"][k] for k in ["positive","negative","zero"]} for b in blocks],
   "candidate":candidate,"receipt":receipt}
  summaries.append(summary);print(json.dumps(summary),flush=True)
  if candidate:break
 final={"started_utc":started,"finished_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
  "program_sha256":program_sha,"protocol_sha256":PROTOCOL_SHA,"assertions":ASSERTIONS,
  "receipts":receipts,"summaries":summaries,
  "control_scope":"Exact Gaussian-integer exterior products and complete exact block inertias; no floating-point inertia or numerical rank used."}
 fr=write_exact(outdir/"CH04_S2_SECOND_N3_CLIFFORD_EXACT_EXECUTION_RECEIPT_2026-12-06.json",final)
 print(json.dumps({"final_receipt":fr,"assertions":ASSERTIONS}),flush=True)
if __name__=="__main__":main()
