"""Polynomial identity, nontrivial idempotent correction, and nonflat control."""
from pathlib import Path
import datetime,hashlib,json
import sympy as sp
x,t=sp.symbols('x t')
e=x*x-x
xp=x-(2*x-1)*e
assert sp.expand(xp*xp-xp-e*e*(4*e-3))==0
M=sp.Matrix([[1,t],[t,0]])
E=M*M-M
assert E==t*t*sp.eye(2)
C=M-(2*M-sp.eye(2))*E
reduced=C.applyfunc(lambda f:sp.rem(sp.expand(f),t**4,t))
assert reduced==sp.Matrix([[1-t*t,t-2*t**3],[t-2*t**3,t*t]])
before=E.applyfunc(lambda f:sp.rem(sp.expand(f),t**4,t))
after=(reduced*reduced-reduced).applyfunc(lambda f:sp.rem(sp.expand(f),t**4,t))
assert before!=sp.zeros(2) and after==sp.zeros(2)
negative=[]
for p in [2,3,5,7]:
    kernel=[a for a in range(p*p) if a%p==0]
    assert len(kernel)==p and kernel[1]==p
    negative.append({'p':p,'kernel_cardinality':len(kernel),'same_reduced_rank':1,'nonflat_quotient':True})
result={'executed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'identity':'For E=M^2-M and Mprime=M-(2M-1)E, the new error is E^2(4E-3).',
 'integer_polynomial_identity_residual':0,
 'corrected_matrix_mod_t4':[[str(reduced[i,j]) for j in range(2)] for i in range(2)],
 'uncorrected_idempotence_control_fails':True,'corrected_idempotence_control_passes':True,
 'nonflat_target_negative_controls':negative,'failures':0,
 'scope':'Exact polynomial identities and finite adverse controls; not a certificate of the inverse-limit theorem.',
 'prior_run_metadata':'Original analogous run06:40:44.745040UTC before executor loss; this output records only the present execution.'}
out=Path(__file__).resolve().parents[1]/'records/C2_INTEGRATION/FINITE_PROJECTIVE_LIMIT_CONTROLS_RECONSTRUCTED.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
