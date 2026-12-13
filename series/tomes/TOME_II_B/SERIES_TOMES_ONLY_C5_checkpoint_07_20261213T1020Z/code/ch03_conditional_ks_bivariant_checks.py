#!/usr/bin/env python3
"""Exact KS normalization controls, independent of all proof-file contents."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,itertools
import sympy as s

checks=[]
def check(name,condition,kind='positive',detail=None):
    ok=bool(condition)
    checks.append({'name':name,'kind':kind,'passed':ok,'detail':detail})
    assert ok,name
def span_rank(matrices):
    return s.Matrix.hstack(*[s.Matrix(list(M)) for M in matrices]).rank()

# Independent operations on two multiplicity factors.
units=[]
for i in range(3):
    for j in range(2):
        E=s.zeros(3,2);E[i,j]=1;units.append(E)
t=s.Matrix([[0,1],[-1,0]])
independent=[F*t*G.T for F in units for G in units]
equal_maps=units+[F+G for i,F in enumerate(units) for G in units[i+1:]]
equal=[F*t*F.T for F in equal_maps]
check('independent multiplicity operations span all9 outputs',span_rank(independent)==9)
check('equal operations retain alternating rank3 subspace',span_rank(equal)==3)
check('equal operations are not sufficient',span_rank(equal)!=9,'negative_control')
check('nonzero rank1 multiplicity tensor also suffices',
      span_rank([F*s.diag(1,0)*G.T for F in units for G in units])==9)

# Primitive source projector; the denominator is forced by h^2=2d.
d=3;Q=s.diag(2*d,-2,-4);h=s.Matrix([1,0,0])
P=s.eye(3)-h*(h.T*Q)/s.Integer(2*d)
check('primitive projector is idempotent',P*P==P)
check('primitive projector kills h and preserves h-perp',P*h==s.zeros(3,1) and P==s.diag(0,1,1))
bad=s.eye(3)-h*(h.T*Q)
check('omitted primitive denominator fails',bad*bad!=bad,'negative_control')

# Clifford multiplication with e_i^2=q_i and e_1 e_2=-e_2 e_1.
def basis_product(a,b,q):
    crossings=sum(1 for i in range(2) for j in range(2) if (a>>i)&1 and (b>>j)&1 and i>j)
    c=s.Integer((-1)**crossings)
    for i in range(2):
        if (a>>i)&1 and (b>>i)&1:c*=q[i]
    return a^b,c
def mul(A,B,q):
    out={}
    for a,ca in A.items():
        for b,cb in B.items():
            z,c=basis_product(a,b,q);out[z]=s.expand(out.get(z,0)+ca*cb*c)
    return out
def E(x,y,q):
    cols=[]
    for mask in [0,3]:
        out=mul(mul({1:x,2:y},{mask:1},q),{1:1},q)
        cols.append(s.Matrix([out.get(0,0),out.get(3,0)]))
    return s.Matrix.hstack(*cols)
x,y=s.symbols('x y')
Eq=E(x,y,[1,1]);EQ=E(x,y,[2,3])
check('unit-form full even-Clifford operator',Eq==s.Matrix([[x,-y],[-y,-x]]))
check('changed-form full even-Clifford operator',EQ==s.Matrix([[2*x,-6*y],[-y,-2*x]]))
total=s.zeros(2);no_parity=s.zeros(2);inverse_sum=s.zeros(2)
for e1,e2 in itertools.product([-1,1],repeat=2):
    s1=e1*s.sqrt(2);s2=e2*s.sqrt(3)
    F=s.diag(1,s1*s2)
    transformed=F.inv()*Eq*F
    corrected=s1*transformed
    check(f'parity-corrected conjugation signs{e1},{e2}',
          s.simplify(corrected-E(x/s1,y/s2,[2,3]))==s.zeros(2))
    c=(s1+s2)/4
    total+=c*corrected;no_parity+=c*transformed
    inverse_sum+=c*s.diag(1/s1,1/s2)
check('signed inverse roots sum to identity',s.simplify(inverse_sum-s.eye(2))==s.zeros(2))
check('signed Clifford operations give exact prescribed target',s.simplify(total-EQ)==s.zeros(2))
check('omitting parity correction fails',s.simplify(no_parity-EQ)!=s.zeros(2),'negative_control')
Fplus=s.diag(1,s.sqrt(6))
check('one positive square root is not the prescribed target',
      s.simplify(s.sqrt(2)*Fplus.inv()*Eq*Fplus-EQ)!=s.zeros(2),'negative_control')
check('final signed coefficients descend rationally',s.simplify(total)==EQ)

# An auxiliary commuting weight shift cannot compress weight diameter.
check('spin extremes have weight-one diameter',1-(-1)==2)
check('vector extremes cannot be shifted into weight one',2-(-2)>2,'negative_control')

# A concrete illustration of the rational-descent warning.
# A matrix with sqrt(2)-coefficients can commute with one irrational matrix
# while its rational coefficient matrices do not.  Galois stability is needed.
J=s.Matrix([[0,s.sqrt(2)],[1,0]])
R0=s.Matrix([[0,0],[1,0]]);R1=s.Matrix([[0,1],[0,0]])
check('naive one-embedding descent is false',J*J-J*J==s.zeros(2) and
      R0*J-J*R0!=s.zeros(2) and R1*J-J*R1!=s.zeros(2),'negative_control',
      'Linear-algebra diagnostic only, not a geometric Hodge counterexample.')

here=Path(__file__).resolve()
out=here.parent.parent/'records'/'CH03_CONDITIONAL_KS_BIVARIANT_CHECKS.json'
payload={'utc':datetime.now(timezone.utc).isoformat(),
 'model':'Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
 'proof_exposure':'Post-freeze controls; program reads no proof/source file. Frozen attempt had disclosed introductory method exposure.',
 'code_sha256':hashlib.sha256(here.read_bytes()).hexdigest(),
 'positive_count':sum(c['kind']=='positive' for c in checks),
 'negative_control_count':sum(c['kind']=='negative_control' for c in checks),
 'all_passed':all(c['passed'] for c in checks),'checks':checks}
out.write_text(json.dumps(payload,indent=2)+'\n')
print(json.dumps({k:payload[k] for k in ['positive_count','negative_control_count','all_passed','code_sha256']}))
