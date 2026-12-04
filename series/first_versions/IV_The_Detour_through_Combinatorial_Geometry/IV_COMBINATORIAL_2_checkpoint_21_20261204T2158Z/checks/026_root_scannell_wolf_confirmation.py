"""Findings-only algebraic prefactor check; no nonzero global deformation is asserted."""
from pathlib import Path
import sympy as s,json,hashlib
hm,hp,Vm,Vp,jm,jp=s.symbols('hm hp Vm Vp jm jp')
E=hm*(-jm)+hp*jp
sub=s.expand(E.subs({jm:-2*Vm,jp:-2*Vp}))
B=hm*Vm-hp*Vp
assert s.expand(sub-2*B)==0
assert s.expand(sub/2-B)==0
assert s.expand(2*sub-B)==3*B
D=-B/2
assert s.expand(sub+4*D)==0
records=[{'name':'source jump substitution at both outward normals','pass':True,'energy':str(sub)},{'name':'correct leading one-half factor','pass':True,'residual':str(s.expand(sub/2-B))},{'name':'printed leading two factor has formal residual','pass':True,'formal_residual':str(s.expand(2*sub-B))},{'name':'correct second-energy cancellation','pass':True,'residual':str(s.expand(sub+4*D))}]
Path(__file__).with_suffix('.json').write_text(json.dumps({'status':'independently confirmed bounded algebraic normalization mismatch','scope':'Published Scannell--Wolf2002 equations3.2.1 and3.2.3 relative to2.4.6 and the preceding Green equalities; no global nonzero kernel witness or theorem refutation.','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'records':records},indent=2)+'\n')
print({'records':len(records),'status':'bounded prefactor independently confirmed'})
