"""Findings-only exact local discriminators; no theorem refutation is claimed."""
from pathlib import Path
import json
import sympy as s

r=[]
def check(name,condition,evidence):
    assert condition,name
    r.append(dict(check=name,status='PASS',evidence=evidence))

check('printed energy-gap order',1-2<0 and 2-1>0,
      {'E_h':1,'E_kappa':2,'printed_radicand':-1,'correct_radicand':1})
N=s.symbols('N',positive=True)
check('growing normalization cannot bound a growing density',
      s.limit((1+N*N)*N,N,s.oo)==s.oo,
      {'lower_bound_if_4H_over_N2_has_nonzero_limit':'rho >= c*N on a fixed disk in L-infinity',
       'printed_multiplier_lower_bound':'c*N*(1+N^2)',
       'scope':'Scaling contradiction only; not a full replacement proof.'})
phi=s.Integer(1);H=N*N/4;beta=s.Integer(0);S=2*beta-2*H
check('missing perimeter square',s.simplify(2*S+N*N*phi)==0 and s.simplify(2*S+phi)==1-N*N,
      {'intended_error':0,'printed_error':'1-N^2','scope':'Algebraic display discriminator.'})

w=s.symbols('w',positive=True);exponent=s.symbols('a')
def schwarz(f):
    return s.simplify(s.diff(f,w,3)/s.diff(f,w)-s.Rational(3,2)*(s.diff(f,w,2)/s.diff(f,w))**2)
pw=schwarz(w**exponent);cusp=schwarz(s.log(w));ell=s.symbols('ell',positive=True)
relative=s.simplify(pw.subs(exponent,s.I*ell/(2*s.pi))-cusp)
check('actual fixed-cusp Schwarzian leading coefficient',
      s.simplify(pw-(1-exponent**2)/(2*w*w))==0
      and cusp==1/(2*w*w)
      and s.simplify(2*relative-ell**2/(4*s.pi**2*w*w))==0,
      {'power_developer':'w^(i ell/(2*pi))','cusp_developer':'log(w)',
       'coefficient_of_2S':'ell^2/(4*pi^2)',
       'source_convention':'Mondello printed 664 and explicit fixed punctured Poincare baseline on 667.'})

m=s.symbols('m',positive=True)
Nm=m**4; p1=s.Rational(1,3)+1/m;p2=s.Rational(1,3)-1/m;p3=s.Rational(1,3)
defect=s.expand((Nm*p1)**2-Nm**2/s.Integer(9))
check('fixed-limiting-direction O(N) rate fails',
      s.simplify(p1+p2+p3-1)==0
      and defect==s.Rational(2,3)*m**7+m**6
      and s.limit(defect/Nm,m,s.oo)==s.oo,
      {'m_range':'integers m>=4, all three ratios positive',
       'perimeter':'m^4','error_double_pole':'((2/3)m^7+m^6)/(4*pi^2)',
       'norm_argument':'A double-pole coefficient is a continuous linear functional on the fixed finite-dimensional H0(K^2(2P)); every fixed interior compact-set L1 norm is a norm there.',
       'compatible_limit':'error/N^2 tends to zero; only the claimed O(N) rate relative to the fixed limiting direction fails.'})

dz,db=s.symbols('dz db')
projection=s.expand(((dz+db)/2)**2)
check('additional flat-cylinder Hopf aside',projection.coeff(dz,2)==s.Rational(1,4),
      {'printed_Mondello_665':'H(kappa)=dz^2 on a Euclidean flat cylinder',
       'standard_pullback_2_0':'[dx^2]^(2,0)=dz^2/4',
       'comparison':'Dumas2006v6 p15 and Mondello Theorem5.12(a) use the quarter convention.',
       'status':'Second-reader confirmation requested separately for this extra aside.'})
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(dict(status='PASS',scope='findings only',records=r,record_count=len(r)),indent=2)+'\n')
print(json.dumps(dict(status='PASS',records=len(r))))
