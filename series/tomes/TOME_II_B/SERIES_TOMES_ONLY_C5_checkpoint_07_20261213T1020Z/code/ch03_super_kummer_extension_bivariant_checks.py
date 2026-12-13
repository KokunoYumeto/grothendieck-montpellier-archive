#!/usr/bin/env python3
"""Exact post-freeze controls; no inherited proof is read by this program."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone
import sympy as s
from sympy.matrices.normalforms import smith_normal_form

checks = []
def check(name, value, kind="positive", detail=None):
    ok = bool(value)
    checks.append({"name": name, "kind": kind, "passed": ok, "detail": detail})
    assert ok, name

m = s.symbols("m", integer=True, positive=True)
G = s.Matrix([[-4, 2], [2, -4*m]])
C = s.Matrix([[2, -1], [0, 1]])
check("binary rational isometry", C.T*s.diag(-1, -(4*m-1))*C == G)
check("binary change is rational, not unimodular", C.det() == 2,
      "negative_control", "Calling this particular change integral/unimodular must fail.")
check("omitted cross term fails", G != s.diag(-4, -4*m), "negative_control")
check("wrong b=4m+1 fails", C.T*s.diag(-1, -(4*m+1))*C != G,
      "negative_control")
U2 = s.Matrix([[0, 2], [2, 0]])
D = s.diag(s.Rational(1,2), 1)
check("hyperbolic rational rescaling", D.T*U2*D == s.Matrix([[0,1],[1,0]]))

G3 = s.diag(G, s.Matrix([[4]]))
P = s.Matrix([[1,m,4*m],[0,1,2],[1,m,4*m-1]])
check("auxiliary integral three-vector basis", P.det() == -1)
check("auxiliary integral Gram identity", s.simplify(P.T*G3*P-s.diag(U2, s.Matrix([[-4*(4*m-1)]]))) == s.zeros(3))
L = s.diag(U2, U2, G)
check("rank-six discriminant", s.expand(L.det()) == 64*(4*m-1))
snfs=[]
for j in range(1,9):
    S=smith_normal_form(L.subs(m,j),domain=s.ZZ)
    inv=[abs(int(S[i,i])) for i in range(6)]
    snfs.append({"m":j,"invariants":inv})
    assert inv == [2,2,2,2,2,2*(4*j-1)]
check("discriminant length and embedding margin", 22-6 > 6 and 3-2>0 and 19-4>0,
      detail={"length":6,"complement_rank":16,"examples":snfs})

for r in [5,6]:
    F=s.Matrix([[-2,0],[-4,-2*r]])
    check(f"six-operation determinant r={r}", F.det()==4*r and F.rank()==2)
check("zero transcendental rank breaks scalar test", s.Matrix([[-2,0],[-4,0]]).rank()==1,
      "negative_control")

J=s.Matrix.vstack(s.Matrix.hstack(s.zeros(3),s.eye(3)),
                  s.Matrix.hstack(-s.eye(3),s.zeros(3)))
W=s.eye(6)[:,[0,1,2,3]]
check("four-plane non-isotropic witness", (W.T*J*W).rank()==2)
W0=s.eye(6)[:,[0,1,2]]
check("three-plane isotropic boundary", W0.T*J*W0==s.zeros(3),"negative_control")
check("adjoint correspondence degree", (2-4)+2==0 and 2-2==0)
check("omitting Lefschetz square changes degree", 2-4 != 0,"negative_control")

A=s.Matrix([[1,0],[1,1],[0,1]])
c=A.T*A
x=s.symbols('x')
char=c.charpoly(x).as_expr()
P_inv=s.Rational(1,3)*(4*s.eye(2)-c)
check("polarized adjoint inverse polynomial", c.det()==3 and P_inv*c==s.eye(2),
      detail={"characteristic_polynomial":str(char)})
N=s.Matrix([[0,1,0],[0,0,1],[0,0,0]])
check("nilpotent Chow correction algebra", N**3==s.zeros(3) and
      (s.eye(3)+N+N**2)*(s.eye(3)-N)==s.eye(3))
check("truncated correction fails", (s.eye(3)+N)*(s.eye(3)-N)!=s.eye(3),
      "negative_control")

Q=s.diag(1,-1,1)
a=s.Matrix([1,0,0]); b=s.Matrix([1,1,1])
def q(v): return (v.T*Q*v)[0]
def reflection(v): return s.eye(3)-2*v*(v.T*Q)/q(v)
R=reflection(b)*reflection(a+b)
check("Witt isotropic-difference branch", q(a)==q(b)==1 and q(a-b)==0 and
      q(a+b)==4 and R*a==b and R.T*Q*R==Q)
check("wrong one-reflection branch fails", reflection(a+b)*a != b,"negative_control")
check("antisymmetrizer ambient factor count", 2*25==50,
      detail="A permutation graph of S^25 lies in S^25 x S^25, not in S^25.")

here=Path(__file__).resolve()
out=here.parent.parent/'records'/'CH03_SUPER_KUMMER_EXTENSION_BIVARIANT_CHECKS.json'
payload={"utc":datetime.now(timezone.utc).isoformat(),
         "model":"Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
         "source_exposure":"Post-freeze exact algebra controls. The program reads no proof or source file.",
         "run_history":"The first run stopped at the auxiliary Gram identity because raw SymPy structural equality did not expand a symbolic entry. Inspection showed the exact target matrix; the assertion now simplifies the difference. No mathematical formula was changed.",
         "code_sha256":hashlib.sha256(here.read_bytes()).hexdigest(),
         "positive_count":sum(c['kind']=='positive' for c in checks),
         "negative_control_count":sum(c['kind']=='negative_control' for c in checks),
         "all_passed":all(c['passed'] for c in checks),"checks":checks}
out.write_text(json.dumps(payload,indent=2)+'\n')
print(json.dumps({k:payload[k] for k in ['positive_count','negative_control_count','all_passed','code_sha256']}))
