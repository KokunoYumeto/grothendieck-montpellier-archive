"""Bounded source-estimate candidate, findings only; independent confirmation pending."""
from pathlib import Path
import hashlib,json
import sympy as s
z,zb,t=s.symbols('z zb t');n=s.symbols('n',integer=True,positive=True)
mu=t/n
f=(z+mu*zb)/(1+mu)
theta=s.diff(f,t).subs(t,0)
assert s.simplify(theta-(zb-z)/n)==0
assert s.simplify(f.subs({z:0,zb:0}))==0
assert s.simplify(f.subs({z:1,zb:1})-1)==0
left=s.diff(-theta,zb)
assert s.simplify(left+1/n)==0
out={'status':'exact candidate calculation PASS; independent source confirmation pending','scope':'One displayed continuity estimate in actual arXiv2410.06175v2 p.9, proof of Lemma2.9; no refutation of TheoremA.','records':[{'name':'normalized affine Beltrami family','pass':True,'family':str(f)},{'name':'changing direction derivative','pass':True,'theta_n':str(theta)},{'name':'nonzero left side with zero printed right side','pass':True,'L0(theta0-theta_n)':str(left),'printed_rhs':0,'missing_direction_difference':'1/n'}],'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print({'records':3,'status':'candidate arithmetic verified; independent review pending'})
