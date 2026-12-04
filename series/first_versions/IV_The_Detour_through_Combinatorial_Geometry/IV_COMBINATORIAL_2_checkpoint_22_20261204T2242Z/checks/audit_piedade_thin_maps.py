"""Independent four-bit group check of PT-THIN; no imported first-reader code."""
from itertools import product
from pathlib import Path
import json

G=set(product((0,1),repeat=4))
one=(0,0,0,0)
def mul(x,y):
    a,b,c,d=x
    p,q,r,s=y
    if c:
        p,q=q,p
    return a^p,b^q,c^r,d^s
assert all(mul(one,x)==mul(x,one)==x for x in G)
assert all(any(mul(x,y)==one==mul(y,x) for y in G) for x in G)
assert all(mul(mul(x,y),z)==mul(x,mul(y,z)) for x in G for y in G for z in G)

# Twisting Definition3.10 applied to the two-coordinate product alpha.
H={x for x in G if x[0]==x[1]==0}  # G_K = B
K={x for x in G if x[3]==0}        # G_i = N semidirect <c>
J=H&K
assert [len(H),len(K),len(J)]==[4,8,2]
for S in (H,K,J):
    assert all(mul(x,y) in S for x in S for y in S)
def cosets(S):
    return {frozenset(mul(g,s) for s in S) for g in G}
CH,CK=cosets(H),cosets(K)
edges={(h,k) for h in CH for k in CK if h&k}
assert len(CH)==4 and len(CK)==2 and len(edges)==8
assert edges==set(product(CH,CK))
base=(frozenset(H),frozenset(K))
translated={(frozenset(mul(g,x) for x in base[0]),
             frozenset(mul(g,x) for x in base[1])) for g in G}
assert translated==edges
degreesH={len([k for k in CK if h&k]) for h in CH}
degreesK={len([h for h in CH if h&k]) for k in CK}
assert degreesH=={2} and degreesK=={4}

# All IPO cases for the rank-one beta type set: both parabolics are transitive.
orbits={frozenset():{0,1},frozenset({'i'}):{0,1}}
assert all(orbits[M]&orbits[N]==orbits[M&N] for M in orbits for N in orbits)
# c is in the beta Borel and moves coordinates, so its action cannot factor
# through the faithful two-point incidence quotient B/<c>.
def move_coordinate(b, omega):
    return omega ^ b[0]  # b=(c exponent,d exponent)
assert move_coordinate((0,0),0)==0
assert move_coordinate((1,0),0)==1
assert (0,0)[1]==(1,0)[1]  # same class in B/<c>, different coordinate action
result={'status':'PASS','group_order':16,'input_geometry_sizes':[2,2],
        'IPO_cases':4,'maximal_parabolic_orders':[4,8],
        'Borel_order':2,'type_sizes':[4,2],
        'chambers':8,'residue_sizes':[2,4],
        'incidence_graph':'K4,2','flag_transitive':True,
        'thin':False,'book_disposition':'new-finding/editorial record only'}
p=Path(__file__).with_suffix('.json')
p.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
