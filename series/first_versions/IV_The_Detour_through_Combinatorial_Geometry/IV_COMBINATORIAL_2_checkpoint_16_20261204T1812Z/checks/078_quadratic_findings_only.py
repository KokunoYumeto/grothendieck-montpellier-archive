"""Independent second check of the writer's segregated positivity observation.

This certificate is not an exposition source or a completeness claim.
"""
from pathlib import Path
import json
import hashlib
import sympy as s

z=s.symbols('z',real=True)
lam=-s.Rational(1,2)+s.I*s.sqrt(3)/2
P=s.diag(1,0)
Q=s.Matrix([[z,1],[z*(1-z),1-z]])
X=s.eye(2)+(lam-1)*P
Y=s.eye(2)+(lam-1)*Q
A=lambda M:s.simplify(s.trace(M)**2/M.det()-2)
alpha=(s.sqrt(5)-1)/2
lo=(2-alpha)/3; hi=(2+alpha)/3
checks={
 'initial invariant':s.simplify(A(X*Y)-((2-3*z)**2-2))==0,
 'powered invariant':s.simplify(A(X**2*Y)-((3*z-1)**2-2))==0,
 'both initial classes five-prime':all(s.simplify(A(X*Y).subs(z,t)+1+alpha)==0 for t in (lo,hi)),
 'smaller powered value':s.simplify(A(X**2*Y).subs(z,lo)+3*alpha)==0,
 'larger powered value':s.simplify(A(X**2*Y).subs(z,hi)-alpha)==0,
 'smaller value excluded':all(s.simplify(-3*alpha-v)!=0 for v in [-2,-1,0,alpha,-1-alpha]),
 'strict positive couplings':all(s.ask(s.Q.positive(t)) and s.ask(s.Q.positive(1-t)) for t in (lo,hi)),
 'nonzero rank-one commutator':s.simplify((P*Q-Q*P)[0,1])==1,
 'angle sum':s.Rational(1,3)+s.Rational(1,3)+s.Rational(2,5)==s.Rational(16,15),
}
assert all(checks.values()),checks
here=Path(__file__)
receipt={'status':'CONFIRMED','scope':'NEW_FINDINGS only; no claim of novelty or exhaustive classification',
         'certificate_sha256':hashlib.sha256(here.read_bytes()).hexdigest(),
         'checks':{k:bool(v) for k,v in checks.items()}}
here.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
