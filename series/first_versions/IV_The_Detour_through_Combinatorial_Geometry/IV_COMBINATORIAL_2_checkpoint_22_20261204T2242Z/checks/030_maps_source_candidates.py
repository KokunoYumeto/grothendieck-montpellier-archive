"""Bounded source-label checks, kept separate from the chapter certificate."""
from pathlib import Path
import json
import sympy as s

x=s.symbols('x',real=True);y=s.symbols('y',positive=True);z,k=s.symbols('z k')
Dz=lambda f:(s.diff(f,x)-s.I*s.diff(f,y))/2
Dbar=lambda f:(s.diff(f,x)+s.I*s.diff(f,y))/2
phi=s.log(4)-2*s.log(y)
T=s.simplify(-Dz(phi)**2/2+Dz(Dz(phi)))
lhs=s.simplify(Dz(Dbar(phi)));rhs=s.simplify(s.exp(phi)/2)
assert T==0 and lhs==1/(2*y*y) and rhs==2/(y*y)
f=z**k
Sch=s.simplify(s.diff(f,z,3)/s.diff(f,z)-s.Rational(3,2)*(s.diff(f,z,2)/s.diff(f,z))**2)
assert s.simplify(Sch-(1-k*k)/(2*z*z))==0
printed=s.simplify(Sch.subs(k,-1));descended=s.simplify(Sch.subs(k,-1/(2*s.pi)))
assert printed==0 and s.simplify(descended*z*z-(4*s.pi*s.pi-1)/(8*s.pi*s.pi))==0
assert s.exp(-2*s.pi*s.I)==1
lognorm2=s.log(2)**2+s.pi**2/4
assert s.simplify(lognorm2-s.log(2)**2)==s.pi**2/4
psi_plus=z;psi_minus=s.Integer(1)
actual=s.diff(psi_plus,z)*psi_minus-psi_plus*s.diff(psi_minus,z)
literal=s.diff(psi_plus,z)*psi_minus-psi_plus*s.diff(psi_plus,z)
assert actual==1 and literal==1-z and literal.subs(z,s.Rational(1,2))==s.Rational(1,2)
records=[
 {'name':'Firat printed p7 literal stress converse','status':'PASS','independent_control':'phi=log(4)-2log(y), so T=0 but Liouville sides are 1/(2y^2) and 2/y^2','scope':'negative constant curvature also needs the fixed-curvature normalization'},
 {'name':'Ghosh–Gupta printed p4800 cusp exponential','status':'PASS','alpha':'1','printed_cover_multiplier':'1','required_multiplier':'exp(-i), not 1','printed_power_Schwarzian':'0','descended_power_coefficient':str(s.simplify(descended*z*z))},
 {'name':'Ghosh–Gupta printed p4805 boundary length','status':'PASS','multiplier':'2i','real_translation_length':'log(2)','principal_complex_log_norm_squared':str(lognorm2),'strict_squared_gap':'pi^2/4'},
 {'name':'Firat printed p8 equation2.7 derivative label','status':'PASS','solutions':['z','1'],'actual_Wronskian':'1','printed_expression':'1-z','at_z_one_half':'1/2','second_reader_status':'pending root'},
]
Path(__file__).with_suffix('.json').write_text(json.dumps({'scope':'three second-reader confirmations and one new bounded editorial candidate; none in exposition','records':records},indent=2)+'\n')
print('4 bounded source records PASS; the new Wronskian label awaits a second source reader')
