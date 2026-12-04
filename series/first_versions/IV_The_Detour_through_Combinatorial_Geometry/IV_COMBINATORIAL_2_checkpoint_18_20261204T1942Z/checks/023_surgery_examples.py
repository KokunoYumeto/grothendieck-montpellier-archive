"""Exact checks of the displayed examples in unit 023.

These are checks of finite/symbolic computations, not a numerical substitute
for the analytic proof of CAP-biAC or the external welding theorems.
"""
from fractions import Fraction as Q
from pathlib import Path
import json
import sympy as s

events = []

def checked(name, condition, evidence):
    assert condition, name
    events.append({'name': name, 'evidence': evidence})

# Compute a ternary Cantor value without encoding the two desired answers.
# On the middle third the staircase is constant, including its endpoints.
def cantor(q):
    if q == 0:
        return Q(0)
    if q == 1:
        return Q(1)
    if Q(1,3) <= q <= Q(2,3):
        return Q(1,2)
    if q < Q(1,3):
        return cantor(3*q)/2
    return Q(1,2)+cantor(3*q-2)/2

a,b=Q(2,9),Q(1,3)
ca,cb=cantor(a),cantor(b)
ha,hb=(a+ca)/2,(b+cb)/2
checked('Cantor interior values', (ca,cb)==(Q(1,4),Q(1,2)),
        {'C(2/9)':str(ca),'C(1/3)':str(cb)})
checked('Singular increment', hb-ha==Q(13,72) and (b-a)/2==Q(4,72),
        {'actual_increment':str(hb-ha),'derivative_integral':str((b-a)/2),
         'singular_difference':str(hb-ha-(b-a)/2)})
grid=[Q(j,81) for j in range(82)]
values=[(q+cantor(q))/2 for q in grid]
checked('Monotonicity and inverse bound on the ternary partition',
        all(values[i+1]-values[i]>=(grid[i+1]-grid[i])/2 for i in range(81)),
        {'intervals':81,'endpoint_values':[str(values[0]),str(values[-1])]})
checked('Polygonal graph length bound via Manhattan increments',
        sum(grid[i+1]-grid[i]+values[i+1]-values[i] for i in range(81))==2,
        'The exact horizontal-plus-vertical sum is two; Euclidean chords are smaller.')

t,d=s.symbols('t d',positive=True)
ratio=s.factor(((t+d)**2-t**2)/(t**2-(t-d)**2))
checked('One-bank square ratio',s.simplify(ratio-(2*t+d)/(2*t-d))==0,str(ratio))
r=s.symbols('r',nonnegative=True)
checked('Upper ratio bound when t=d+r',s.simplify((3-ratio).subs(t,d+r))==4*r/(d+2*r),
        str(s.factor((3-ratio).subs(t,d+r))))
checked('Full-fold inverse relation',s.simplify(s.sqrt(t**2)-t)==0,
        'For positive t, H(-t^2)=sqrt(t^2)=t; the negative branch is analogous.')
checked('Cross-tip distortion',s.simplify(s.sqrt(d)/d**2-d**s.Rational(-3,2))==0,
        'The ratio is d^(-3/2), unbounded as d tends to zero.')

G,N=s.symbols('G N',integer=True)
double_genus=2*G+N-1
checked('Double Euler characteristic',s.expand(2-2*double_genus-2*(2-2*G-N))==0,
        'The doubled Euler characteristic is twice that of the bordered surface.')
checked('Disk annulus pants doubles',[double_genus.subs({G:0,N:n}) for n in (1,2,3)]==[0,1,2],
        {'input_types':[[0,1],[0,2],[0,3]],'double_genera':[0,1,2]})
internal=3*G-3+N
checked('Pants coordinate counts',s.expand(2*internal+N-(6*G-6+3*N))==0,
        'Two coordinates per internal cuff plus one length per exterior boundary.')
checked('Pants and once-bordered torus dimensions',
        [(2*internal+N).subs({G:g,N:n}) for g,n in [(0,3),(1,1)]]==[3,3],
        'Three cuff lengths for pants; one internal length, twist and exterior length for (1,1).')

cut_models=[
    ('essential torus cycle',1,1,[(0,2)]),
    ('tree in a genus-three surface',3,0,[(3,1)]),
    ('genus-two bouquet spine',2,4,[(0,1)]),
    ('separating genus-two cycle',2,1,[(1,1),(1,1)]),
]
for name,g,lam,pieces in cut_models:
    rhs=sum(2*gf-2+nf for gf,nf in pieces)+lam-1
    checked('Euler cut: '+name,rhs==2*g-2,
            {'genus':g,'cycle_rank':lam,'pieces':pieces,'both_sides':rhs})

# A concrete cell-incidence quotient for the star. Splitting the central
# vertex removes its three endpoint identifications while preserving each
# edge and its outer endpoint.
endpoints=[(i,j) for i in range(3) for j in range(2)]
unsplit={e:('center' if e[1]==0 else ('outer',e[0])) for e in endpoints}
split={e:(('center_bank',e[0]) if e[1]==0 else ('outer',e[0])) for e in endpoints}
checked('Star incidence splitting',len(set(unsplit.values()))==4 and len(set(split.values()))==6,
        {'vertices_before':4,'vertices_after':6,'central_preimages':3,'edge_components_after':3})

w,z0,z1=s.symbols('w z0 z1')
log_derivative=s.diff(s.log((w-z1)/(w-z0)),w)
checked('Logarithmic jump derivative',
        s.simplify(log_derivative-(z1-z0)/((w-z1)*(w-z0)))==0,
        'Derivative equals the chord divided by the product of the two pole distances.')
for chord in [s.Integer(3)+4*s.I,s.Integer(-5)+12*s.I,s.Integer(1)-s.I]:
    tau=chord/s.Abs(chord)
    checked('Conjugate direction converts chord to length: '+str(chord),
            s.simplify(s.conjugate(tau)*chord-s.Abs(chord))==0,str(s.Abs(chord)))
record={'status':'pass','checks':len(events),'events':events,
        'limits':'No analytic existence theorem or infinite-dimensional operator theorem is certified by this script.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'status':'pass','checks':len(events)},indent=2))
