"""Exact independent controls for cycle stabilization and Jannsen's diagonal identity.
Written from tensor/graded-string definitions; no primary tome code imported.
"""
import json
from pathlib import Path
import sympy as s

h,t=s.symbols('h t')
stabilization=[]
for d in range(10):
    p=sum((-1)**a*h**a*t**(d-a) for a in range(d+1))
    residual=s.expand((h+t)*p)
    expected=t**(d+1)+(-1)**d*h**(d+1)
    coefficient=s.expand(p*p).coeff(t,d)
    assert s.expand(residual-expected)==0
    assert coefficient==(-1)**d*(d+1)*h**d
    # Removing the alternating signs fails primitivity in every positive d.
    wrong=sum(h**a*t**(d-a) for a in range(d+1))
    wrong_middle=s.expand((h+t)*wrong)-t**(d+1)-h**(d+1)
    assert (wrong_middle==0)==(d==0)
    stabilization.append({'d':d,'telescope':str(residual),'square_t_d':str(coefficient),'unsigned_control_failed':d>0})

# A formal Poincare-Lefschetz module of center dimension 3.
# One even length-4 string, and two odd length-3 strings paired symplectically.
# The odd strings model primitive degree-one pairs; this catches transpose signs.
positions=[('even',a) for a in range(4)]+[(w,a) for w in ['u','v'] for a in range(3)]
N=len(positions); idx={x:i for i,x in enumerate(positions)}
L=s.zeros(N);D=s.zeros(N);B=s.zeros(N)
for (w,a),i in idx.items():
    r=3 if w=='even' else 2
    if a<r:L[idx[(w,a+1)],i]=1
    if a>0:D[idx[(w,a-1)],i]=a*(r-a+1)
    if w=='even':B[i,idx[(w,r-a)]]=1
    elif w=='u':B[i,idx[('v',r-a)]]=1
    else:B[i,idx[('u',r-a)]]=-1
assert B.det()!=0 and D.T*B==B*D
T=B.inv()  # tensor coefficients whose correspondence action is identity
assert T.T*B.T==s.eye(N)
DT=D*T+T*D.T
represented=DT.T*B.T
assert represented==2*D
assert represented!=D

# Exact rational interpolation recovers unit lowering from weighted lowering.
# Each primitive length is present once; no prewritten projector code imported.
positions2=[(r,a) for r in range(7) for a in range(r+1)]
ix={x:i for i,x in enumerate(positions2)};M=len(ix)
R=s.zeros(M);W=s.zeros(M);U=s.zeros(M)
for (r,a),i in ix.items():
    if a<r:R[ix[(r,a+1)],i]=1
    if a>0:
        W[ix[(r,a-1)],i]=a*(r-a+1)
        U[ix[(r,a-1)],i]=1
H=W*R-R*W; C=H**2+2*H+4*R*W;I=s.eye(M)
assert H==s.diag(*[r-2*a for r,a in positions2])
assert C==s.diag(*[r*(r+2) for r,a in positions2])
rec=s.zeros(M)
for r in range(7):
    Er=I
    for rr in range(7):
        if rr!=r:Er=Er*(C-rr*(rr+2)*I)/s.Integer(r*(r+2)-rr*(rr+2))
    for a in range(1,r+1):
        Ea=Er
        for aa in range(r+1):
            if aa!=a:Ea=Ea*(H-(r-2*aa)*I)/s.Integer(2*(aa-a))
        rec+=W*Ea/s.Integer(a*(r-a+1))
assert rec==U
# Leaving out the weight factor must fail on the length-three string.
assert W!=U

# Unit lowering is not additive under tensor products: P^1 x P^1.
R1=s.Matrix([[0,0],[1,0]]);U1=s.Matrix([[0,1],[0,0]])
Rt=s.kronecker_product(R1,s.eye(2))+s.kronecker_product(s.eye(2),R1)
Ut=s.kronecker_product(U1,s.eye(2))+s.kronecker_product(s.eye(2),U1)
e0=s.Matrix([1,0,0,0])
assert Ut*Rt*e0==2*e0 and Ut*Rt*e0!=e0

out={'primitive_lift_controls':stabilization,'diagonal_module_dimension':N,'diagonal_2D':True,
     'odd_Poincare_sign_test':True,'missing_factor_two_control_failed':True,
     'weighted_to_unit_lengths':list(range(1,8)),'interpolation_exact':True,
     'unit_tensor_additivity_control_failed':True}
Path('work/math_ch4_review/exact_controls.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='primitive_lift_controls'},indent=2))
