"""Bounded first-reader source observations. No chapter dependency."""
from pathlib import Path
import hashlib,json
import sympy as s
import mpmath as mp
G,H=s.symbols('G H',nonzero=True)
assert s.simplify(H**2*(G/(1/G))**2-H**2*G**4)==0
G1,G3=s.symbols('G1 G3',nonzero=True)
assert s.simplify(G1/(1/G3)*(1/G1)/(1/G1)-G1*G3)==0
mp.mp.dps=75;la=mp.mpf(1)
gamma=lambda z:mp.gamma(z)/mp.gamma(1-z)
U=gamma(mp.mpf('.5')+1.5j*la)*gamma(mp.mpf('.5')+.5j*la)*(mp.gamma(1-1j*la)/mp.gamma(1+1j*la))**2
assert abs(abs(U)-1)<mp.mpf('1e-70')
expected=mp.log(mp.pi/(2*la))/(2*la)
for k in range(-4,5):
 actual=1j/(2*la)*(mp.log(-mp.pi*U/(2*la))+2j*mp.pi*k)
 assert abs(mp.im(actual)-expected)<mp.mpf('1e-70')
assert expected>0
paths=['external_sources/root_031/FiratTadpole2023v2.pdf','source/library/arXiv_2306.08599/lame.tex','tmp/031_primary/FiratTadpole2023v2_page12.png','tmp/031_primary/FiratTadpole2023v2_page26.png']
record={'status':'first-reader candidates; independent confirmation pending','reader':'root writer','date':'2026-12-04','records':[{'test':'two-cusp-argument-order','status':'PASS','exact_identity':'H^2(G/G^{-1})^2=H^2G^4','specialization':'lambda1=lambda;lambda2=lambda3=0','source':'v2 equations3.11and5.13'}, {'test':'equal-magnitude-Feynman-specialization','status':'PASS','exact_identity':'(G1/G3^{-1})(G1^{-1}/G1^{-1})=G1G3','source':'v2 equation3.11 at(lambda,lambda,-lambda)'},{'test':'misplaced-real-factor-obstruction','status':'PASS','exact_reason':'|U|=1 implies Re Log[-pi U/(2lambda)]=log(pi/(2lambda)) on every branch; atlambda1,pi>3>2makes imaginary part ofiLog/(2lambda)positive','numerical_value_lambda1':mp.nstr(expected,30),'branches_corroborated':9,'scope':'exact conjugation/branch argument; finite high-precision examples only corroborate it'}],'sources':[{'path':p,'sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest()} for p in paths]}
Path('book/checks/031_source_candidates.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
