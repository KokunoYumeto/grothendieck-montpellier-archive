#!/usr/bin/env python3
"""Exact finite controls for the frozen parity/mixed derivation; no source proof reads."""
from pathlib import Path
import itertools,json,hashlib,datetime
import sympy as s
checks=[]
def ck(name,value,kind="positive",detail=""):
    ok=bool(value)
    checks.append(dict(name=name,kind=kind,passed=ok,detail=detail))
    if not ok: raise AssertionError(name)
I=s.eye(4);Z=s.zeros(4)
E=s.zeros(4);E[1,0]=1;E[3,2]=1
F=s.zeros(4);F[2,0]=1;F[3,1]=-1
H=s.diag(0,1,-1,0);H2=-H
parity=s.diag(1,-1,-1,1)
strace=lambda M:s.trace(parity*M)
ck("odd_square_E",E*E==Z)
ck("odd_square_F",F*F==Z)
ck("odd_anticommutator",E*F+F*E==H+H2)
ck("Cartan_root_E",H*E-E*H==E)
ck("Cartan_root_F",H*F-F*H==-F)
ck("ordinary_dimension",s.trace(I)==4)
ck("superdimension_zero",strace(I)==0)
ck("parity_trace_is_ordinary_dimension",strace(parity)==4)
ck("identity_trace_cancellation_must_fail",strace(I)!=4,"negative",
   "The omitted parity insertion gives zero, so it cannot produce the cancelling scalar.")
ck("parity_anticommutes_odd_E",parity*E+E*parity==Z)
ck("parity_anticommutes_odd_F",parity*F+F*parity==Z)
ck("parity_is_not_G_intertwiner",parity*E-E*parity!=Z,"negative",
   "External algebraicity is distinct from an intertwiner in the original G-category.")
invariants=E.col_join(F).col_join(H).nullspace()
aug=s.Matrix([[1,0,0,0]])
ck("invariant_space",len(invariants)==1 and invariants[0]==s.Matrix([0,0,0,1]))
ck("augmentation_vanishes_on_invariants",all(aug*v==s.zeros(1,1) for v in invariants))
ck("blanket_semisimplicity_must_fail",not any((aug*v)[0]!=0 for v in invariants),"negative",
   "A G-linear section of P0 -> 1 would require an invariant vector of augmentation1.")
t=s.symbols('t')
u=parity+t*I
ck("noninvolutive_parity_lift",u*u!=I)
ck("noninvolutive_lift_same_trace",strace(u)==4)
# Super permutation on (Q^{1|1})^{tensor4}, basis indexed by bit tuples.
bits=list(itertools.product([0,1],repeat=4));ix={v:i for i,v in enumerate(bits)}
def perm_matrix(p,koszul):
    M=s.zeros(16)
    for col,v in enumerate(bits):
        out=[0]*4
        for i in range(4):out[p[i]]=v[i]
        sign=(-1)**sum(v[i]*v[j] for i in range(4) for j in range(i+1,4) if p[i]>p[j]) if koszul else 1
        M[ix[tuple(out)],col]=sign
    return M
def compose(p,q):return tuple(p[q[i]] for i in range(4))
id4=tuple(range(4));r1=(1,0,2,3);r2=(0,1,3,2);c1=(2,1,0,3);c2=(0,3,2,1)
rows=[id4,r1,r2,compose(r1,r2)]
cols=[(id4,1),(c1,-1),(c2,-1),(compose(c1,c2),1)]
def young(koszul):
    R=sum((perm_matrix(p,koszul) for p in rows),s.zeros(16))
    C=sum((sgn*perm_matrix(p,koszul) for p,sgn in cols),s.zeros(16))
    return R*C
ys=young(True);yu=young(False)
ck("full_1_1_rectangle_vanishes",ys==s.zeros(16))
ck("omitted_Koszul_rectangle_must_fail",yu!=s.zeros(16),"negative")
# Exact rational contraction, first algebraic and then a transcendental coefficient.
c,x,y,z=s.symbols('c x y z')
gb=s.groebner([c*c-2,x-z,y-c*z],c,z,y,x,order='lex')
elim=[s.expand(p.as_expr()) for p in gb.polys if not (p.as_expr().has(c) or p.as_expr().has(z))]
ck("algebraic_coefficient_rational_contraction",elim==[y*y-2*x*x])
alpha=s.sqrt(2)
ck("full_field_relation_vanishes",s.expand((y-alpha*x).subs({x:z,y:alpha*z}))==0)
ck("full_field_relation_not_rational",not all(q.is_Rational for q in s.Poly(y-alpha*x,x,y,extension=alpha).coeffs()),"negative")
gb2=s.groebner([x-z,y-c*z],c,z,y,x,order='lex')
elim2=[p.as_expr() for p in gb2.polys if not (p.as_expr().has(c) or p.as_expr().has(z))]
ck("transcendental_coefficient_rational_kernel_zero",elim2==[])
out={
 "created_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "agent":"/root/bivariant_reproof",
 "model":"Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override",
 "status":"Independent finite controls after own freeze and before inherited target proofs",
 "derivation_sha256":"9eee7a368e24cdc812e2aa41384d5a74fd96610f4aa3d6cad195422836dd5403",
 "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "sympy_version":s.__version__,
 "positive_count":sum(x["kind"]=="positive" for x in checks),
 "negative_count":sum(x["kind"]=="negative" for x in checks),
 "all_passed":all(x["passed"] for x in checks),
 "induced_module":{"E":E.tolist(),"F":F.tolist(),"H1":H.tolist(),"H2":H2.tolist(),"parity":parity.tolist()},
 "unsigned_rectangle_rank":yu.rank(),
 "rational_contraction":[str(p) for p in elim],
 "checks":checks,
 "limits":"Finite representation/formal algebra controls, not Chow rational-equivalence decisions or an independent proof of all supergroup induction theory."
}
path=Path(__file__).resolve().parents[1]/"records/CH03_PARITY_MIXED_BIVARIANT_CHECKS.json"
path.write_text(json.dumps(out,indent=2,default=str)+"\n")
print(json.dumps({k:out[k] for k in ["positive_count","negative_count","all_passed","unsigned_rectangle_rank","rational_contraction"]}))
print("output_sha256",hashlib.sha256(path.read_bytes()).hexdigest())
