"""Exact composition checks for the three completed C7 period propositions.

These seven identities check signs and coordinate compositions.  The
transcendence, descent, subgroup and extension arguments are in the text.
"""
import datetime
import json
import sympy as s

a,h,hb,c,t,w,z,lam,p,q=s.symbols('a h hb c t w z lam p q')
P=s.Matrix([[w,-(h+c)*w],[t*w,-(h-c)*t*w]])
T=s.Matrix([[2*a,1],[1,0]])
S=s.Matrix([[(a-h-c)/(c*t),(a-h)/c],[(a-h)/c,(a-h+c)*t/c]])
M=s.Matrix([[-h/c,1/c],[c-h*hb/c,hb/c]])
Mb=M.xreplace({h:hb,hb:h})
J=s.Matrix([[0,1],[-1,0]])
u0,u1,u2=s.symbols('u0 u1 u2')
Ts=s.Matrix([[u0,u1],[u1,u2]])
checks={
 'tensor_matrix':P*T*P.T/(2*c*t*w*w)-S,
 'period_determinant':P.det()-2*c*t*w*w,
 'conjugate_determinant':M.det()+1,
 'conjugate_inverse':Mb*M-s.eye(2),
 'determinant_twist':(P*Ts*P.T/P.det())*J-P*(Ts*J)*P.inv(),
 'real_determinant':s.Matrix([[p+c,-q],[q,p-c]]).det()-(p*p+q*q-c*c),
 'projective_quadratic':lam*(z-1)/t*t*t-2*lam*z*t+lam*(z+1)*t,
}
result={}
for name,value in checks.items():
 entries=list(value) if isinstance(value,s.MatrixBase) else [value]
 residuals=[s.cancel(s.expand(e)) for e in entries]
 assert all(e==0 for e in residuals),(name,residuals)
 result[name]={'passed':True,'exact_residuals':[str(e) for e in residuals]}
print(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  'sympy':s.__version__,'checks':result},indent=2))
