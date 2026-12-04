"""Bounded literal checks on the actual arXiv:2306.08599v2.

The first two records independently confirm root's source observations.
The last two are additional local display candidates awaiting a second reader.
No global torus-uniformization or journal-version claim is made.
"""
from pathlib import Path
import json
import sympy as S

L=S.symbols('lambda',positive=True)
c,theta=S.symbols('c theta',real=True)
k=S.symbols('k',integer=True)
a=(1+S.I*L)/2
gamma=lambda z:S.gamma(z)/S.gamma(1-z)
G=S.gamma(1-S.I*L)**2/S.gamma(1+S.I*L)**2
specialized=G*(gamma(a)/gamma(1-a))**2
assert S.cancel(specialized-G*gamma(a)**4)==0
records=[dict(id='TADPOLE-5.13-ARGUMENT-ORDER',status='SECOND_READER_CONFIRMED',
              exact=True, observed_argument='first',correct_specialization='R(lambda,0,0)',
              frame='r_u=2*pi*r_z',source='printed25/PDF26 after5.13; printed11/PDF12,3.11')]

bad=S.I/(2*L)*(S.log(S.pi/(2*L))+S.I*(theta+(2*k+1)*S.pi))
imag=S.simplify(S.im(S.expand(bad)))
assert S.simplify(imag-S.log(S.pi/(2*L))/(2*L))==0
assert S.diff(imag,k)==0
assert S.simplify(imag.subs(L,1)-S.log(S.pi/2)/2)==0
records.append(dict(id='TADPOLE-5.17-LOG-PREFACTOR',status='SECOND_READER_CONFIRMED',
                    exact=True,imaginary_part=str(imag),
                    nonzero_witness='lambda=1; log(pi/2)/2>0 since pi>2',
                    source='printed25/PDF26,5.17; printed11/PDF12,3.11'))

delta,v=S.symbols('delta v')
wp=S.pi**2*v-S.pi**2/3
cF=delta*S.pi**2/3-2*S.pi**2*L**2
derived=S.expand(delta*wp+cF)
printed=delta*S.pi**2*v-2*S.pi**2*L
diff=S.factor(printed-derived)
assert diff==2*S.pi**2*L*(L-1)
assert diff.subs(L,2)==4*S.pi**2
records.append(dict(id='TADPOLE-4.9-LENGTH-SQUARE',status='FIRST_READER_CANDIDATE',
                    exact=True,printed_minus_derived=str(diff),
                    nonzero_witness='lambda=2 gives4*pi^2',
                    source='printed6/PDF7,2.10; printed15/PDF16,3.29; printed21-22/PDF22-23,4.8-4.9'))

residuals=[]
for sign in [1,-1]:
    alpha=(1+sign*S.I*L)/2
    delta=(1+L**2)/2
    D=S.simplify((alpha+2)*(alpha+1)+delta/2)
    assert S.simplify(D-2*(2+sign*S.I*L))==0
    printed_a2=-c/(4*(-2+sign*S.I*L))
    corrected_a2=-c/(4*(2+sign*S.I*L))
    residual=S.simplify(D*printed_a2+c/2)
    assert S.simplify(residual+2*c/(-2+sign*S.I*L))==0
    assert S.simplify(D*corrected_a2+c/2)==0
    assert S.simplify(residual.subs({L:1,c:1}))!=0
    residuals.append(str(residual))
records.append(dict(id='TADPOLE-5.4-FROBENIUS-SIGN',status='FIRST_READER_CANDIDATE',
                    exact=True,leading_ODE_residuals=residuals,
                    correction='a2=-c/[4*(2 plus-or-minus i*lambda)]',
                    scope='Formal local Lamé series with c nonzero; not a constructed global torus counterexample',
                    source='printed22-23/PDF23-24,5.2-5.4'))
out=dict(source='arXiv:2306.08599v2',reviewer='maps_writer',records=records,
         exact_records=4,scope='Findings-only, separate from unit031')
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',records=len(records))))
