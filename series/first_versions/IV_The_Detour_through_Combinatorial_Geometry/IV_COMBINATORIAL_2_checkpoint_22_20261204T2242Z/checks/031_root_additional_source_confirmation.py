"""Independent local checks of two unused displays, from the actual primary v2."""
from pathlib import Path
import hashlib,json
import sympy as s
lam,c,delta,z=s.symbols('lambda c delta z',real=True)
pi=s.pi
wp=pi**2/s.sin(pi*z)**2-pi**2/3
accessory=delta*pi**2/3-2*pi**2*lam**2
derived=s.expand(delta*wp+accessory)
printed=delta*pi**2/s.sin(pi*z)**2-2*pi**2*lam
assert s.simplify(derived-(delta*pi**2/s.sin(pi*z)**2-2*pi**2*lam**2))==0
assert s.simplify((printed-derived).subs(lam,2))==4*pi**2
records=[{'id':'031-SF-additional-A','outcome':'SECOND CONFIRMED','scope':'Actual arXivv2 equation4.9 versus its own2.10,3.29,4.8; no journal/global-uniformization assertion','lambda2_printed_minus_derived':'4*pi^2'}]
residuals=[]
for eps in [-1,1]:
    alpha=(1+eps*s.I*lam)/2;delta0=(1+lam**2)/2
    assert s.simplify(alpha*(alpha-1)+delta0/2)==0
    recurrence=s.expand((alpha+2)*(alpha+1)+delta0/2)
    assert s.simplify(recurrence-2*(2+eps*s.I*lam))==0
    correct=-c/(4*(2+eps*s.I*lam))
    actual=-c/(4*(-2+eps*s.I*lam))
    assert s.simplify(recurrence*correct+c/2)==0
    residual=s.simplify(recurrence*actual+c/2)
    assert s.simplify(residual+2*c/(-2+eps*s.I*lam))==0
    value=s.simplify(residual.subs({lam:1,c:1}));assert value!=0
    residuals.append({'sign':eps,'lambda1_c1_residual':str(value)})
records.append({'id':'031-SF-additional-B','outcome':'SECOND CONFIRMED','scope':'Only the first formal local Frobenius correction in actualv2equation5.4','correct_a2':'-c/[4*(2 +/- i*lambda)]','residuals':residuals})
# The cubic scaled-ratio coefficient alone does not detect this common-real-part error.
oldplus=-c/(4*(-2+s.I*lam));oldminus=-c/(4*(-2-s.I*lam))
newplus=-c/(4*(2+s.I*lam));newminus=-c/(4*(2-s.I*lam))
assert s.simplify((oldplus-oldminus)-(newplus-newminus))==0
assert s.simplify((newplus-newminus)/(s.I*lam)-c/(2*(4+lam**2)))==0
records.append({'id':'031-SF-scope-control','outcome':'PASS','scope':'Both formulas give the same scaled-ratio cubic term; no downstream refutation inferred.'})
p=Path('external_sources/root_031/FiratTadpole2023v2.pdf')
out={'reviewer':'root, GPT-6 Astra Pro, inherited effort','date':'2026-12-04','actual_source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'actual_full_pages_read_and_viewed':[7,16,22,23,24],'records':records,'all_pass':True,'other_certificate_imported':False}
Path('book/checks/031_root_additional_source_confirmation.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
