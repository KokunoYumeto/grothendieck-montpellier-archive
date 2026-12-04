#!/usr/bin/env python3
"""Bounded new positivity observation; not a theorem used in the chapter."""
from pathlib import Path
import sympy as s,json
alpha=(s.sqrt(5)-1)/2
lo=(2-alpha)/3;hi=(2+alpha)/3
z,L=s.symbols('z L')
P0=s.diag(1,0);P1=s.Matrix([[z,1],[z*(1-z),1-z]])
T0=s.eye(2)+(L-1)*P0;T1=s.eye(2)+(L-1)*P1
# Reduction in Q[z,L]/(L²+L+1), after clearing the unit determinant.
def red(expr):
 return s.rem(s.together(expr).as_numer_denom()[0],L**2+L+1,L).expand()
first=s.trace(T0*T1)**2-( (2-3*z)**2 )*(T0*T1).det()
second=s.trace(T0**2*T1)**2-((3*z-1)**2)*(T0**2*T1).det()
results={
 'first_projective_trace_identity':red(first)==0,
 'powered_projective_trace_identity':red(second)==0,
 'both_roots_positive':bool(0<lo<hi<1),
 'same_five_prime_invariant':all(s.simplify((2-3*t)**2-2-(-1-alpha))==0 for t in (lo,hi)),
 'lower_root_powered_invariant':s.simplify((3*lo-1)**2-2+3*alpha)==0,
 'upper_root_powered_invariant':s.simplify((3*hi-1)**2-2-alpha)==0,
 'lower_power_not_exceptional':all(s.simplify(-3*alpha-t)!=0 for t in (-2,-1,0,alpha,-1-alpha)),
 'projectors_do_not_commute':s.simplify(P0*P1-P1*P0)!=s.zeros(2),
}
assert all(results.values()),results
out={'scope':__doc__,'results':results,'lower':str(lo),'upper':str(hi),'lower_powered_invariant':str(-3*alpha),'all_passed':True}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'checks':len(results),'all_passed':True}))
