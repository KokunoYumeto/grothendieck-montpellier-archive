"""Exact controls for the classical integral calculations in unit105.

The all-degree arguments are in the exposition. This program checks
their displayed identities, including prime-power units and integral
coprime tensor bases; it does not generate reading records.
"""
from pathlib import Path
from math import gcd
import json
import sympy as s

z,U=s.symbols('z U')
C={0:s.Integer(2),1:U}
for j in range(2,65):
    C[j]=s.expand(U*C[j-1]-C[j-2])

def trace_poly(n):
    phi=s.Poly(s.cyclotomic_poly(n,z),z)
    d=phi.degree()//2
    return s.Poly(phi.nth(d)+sum(phi.nth(d+j)*C[j]
                               for j in range(1,d+1)),U)

quadratic_checks=[]
for n in range(3,51):
    phi=s.Poly(s.cyclotomic_poly(n,z),z)
    psi=trace_poly(n)
    d=psi.degree()
    assert s.expand(z**d*psi.as_expr().subs(U,z+1/z)-phi.as_expr())==0
    assert psi.LC()==1 and psi.degree()*2==phi.degree()
    quadratic_checks.append(n)

primepower_checks=[]
for q in range(3,50):
    factors=s.factorint(q)
    if len(factors)!=1:
        continue
    p,a=next(iter(factors.items()))
    phi=s.Poly(s.cyclotomic_poly(q,z),z)
    e=phi.degree()
    shifted=s.Poly(phi.as_expr().subs(z,z+1),z)
    assert shifted.nth(0)==p
    assert all(shifted.nth(j)%p==0 for j in range(e))
    assert shifted.nth(0)%p**2!=0
    pi_power=s.rem((z-1)**e,phi.as_expr(),z)
    unit=s.Poly(pi_power/p,z)
    assert all(c.q==1 for c in unit.all_coeffs())
    assert s.resultant(phi.as_expr(),unit.as_expr(),z)==1
    psi=trace_poly(q);d=psi.degree()
    assert psi.eval(2)==p
    norm_delta=s.resultant(psi.as_expr(),U-2,U)
    assert norm_delta==(-1)**d*p
    delta_power=s.rem((U-2)**d,psi.as_expr(),U)
    trace_unit=s.Poly(delta_power/p,U)
    assert all(c.q==1 for c in trace_unit.all_coeffs())
    assert s.resultant(psi.as_expr(),trace_unit.as_expr(),U)==(-1)**(d*d)
    primepower_checks.append({'q':q,'p':int(p),'exponent':a,'norm_delta':int(norm_delta)})

tensor_checks=[]
for m in range(2,10):
    for n in range(m+1,11):
        if gcd(m,n)!=1:
            continue
        dm,dn=int(s.totient(m)),int(s.totient(n))
        phi=s.Poly(s.cyclotomic_poly(m*n,z),z)
        d=phi.degree()
        assert dm*dn==d
        cols=[]
        for i in range(dm):
            for j in range(dn):
                poly=s.Poly(s.rem(z**(n*i+m*j),phi.as_expr(),z),z)
                cols.append(s.Matrix([poly.nth(k) for k in range(d)]))
        mat=s.Matrix.hstack(*cols)
        determinant=int(mat.det())
        assert abs(determinant)==1
        tensor_checks.append({'m':m,'n':n,'rank':d,'determinant':determinant})

psi5=trace_poly(5).as_expr()
assert s.rem((U-2)**2-5*(1-U),psi5,U)==0
assert s.rem((1-U)*(2+U)-1,psi5,U)==0
assert s.rem((U-2)*(-3-U)-5,psi5,U)==0

report={
    'status':'PASS',
    'quadratic_trace_presentations':quadratic_checks,
    'primepower_eisenstein_norm_unit_checks':primepower_checks,
    'coprime_integral_tensor_basis_checks':tensor_checks,
    'worked_trace_five_example':'all three displayed identities pass',
    'scope':'Exact bounded controls for the written integral arguments; no claim of proving normality by finite enumeration.'
}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({
    'status':'PASS','trace_presentations':len(quadratic_checks),
    'primepowers':len(primepower_checks),'coprime_tensor_bases':len(tensor_checks)
}))
