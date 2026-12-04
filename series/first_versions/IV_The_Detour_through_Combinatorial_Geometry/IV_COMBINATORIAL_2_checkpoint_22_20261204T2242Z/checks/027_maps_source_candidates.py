"""Bounded source-display checks; deliberately separate from chapter content."""
from pathlib import Path
import json
import sympy as s

records=[]
x,y,t,n=s.symbols('x y t n',real=True,positive=True)
z=x+s.I*y; zb=x-s.I*y
f=(z+(t/n)*zb)/(1+t/n)
theta=s.simplify(s.diff(f,t).subs(t,0))
assert s.simplify(theta-(zb-z)/n)==0
assert s.simplify(f.subs({x:0,y:0}))==0
assert s.simplify(f.subs({x:1,y:0}))==1
def dbar(g):return s.simplify((s.diff(g,x)+s.I*s.diff(g,y))/2)
left=dbar(-theta)
assert left==-1/n
records.append({'source':'El Emam–Sagman 2410.06175v2, PDF/printed p. 9, Lemma 2.9',
                'status':'CONFIRMED_BOUNDED_DISPLAY_SLIP',
                'theta_n':str(theta),'actual_left_operator':str(left),
                'actual_L2_norm_squared_on_unit_disk':'pi/n^2',
                'printed_right_hand_side':0,
                'scope':'The direction-difference term is missing in one estimate; corrected product estimates retain convergence and Theorem A.'})

N=s.Rational(1,2)
assert N>N*N
records.append({'source':'Arbarello–Cornalba 2010, printed p. 146/PDF p. 32, Lemma 29 (24)',
                'status':'CONFIRMED_BOUNDED_DISPLAY_SLIP_TWO_READERS',
                'specialization':'F=identity, mu=0; positive weight scaling makes N=sum a_i^2 M(Omega_i)=1/2',
                'printed_left':str(N),'printed_right':str(N*N),
                'correct_squared_left':str(N*N),
                'proof_locator':'Printed p. 147/PDF p. 33 derives the corrected squared inequality.',
                'scope':'A missing square in the statement; the printed proof and following extremal conclusion retain the correct homogeneous estimate.'})
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'unit':'027','reviewer':'maps_writer','records':records},indent=2)+'\n')
print(json.dumps({'records':len(records),'status':'PASS','output':str(out)}))
