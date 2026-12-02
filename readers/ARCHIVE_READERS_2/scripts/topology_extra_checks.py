"""Small exact computations performed while checking flagged source formulas."""
from pathlib import Path
from fractions import Fraction
import json
D=Path('/workspace/scratch/11746215f628/final_work/reports')
p=D/'topology_LOCAL_CHECKS.json';r=json.loads(p.read_text())
r['148_scan033:13']={'members':[60,1*60,4*60],'equal':60==1*60==4*60}
assert not r['148_scan033:13']['equal']
r['148_scan033:37']={'members':[3*120,3*40,3*40],'equal':3*120==3*40==3*40}
assert not r['148_scan033:37']['equal']
a,b,c=6,1,1;weights=[Fraction(b+c-a,2),Fraction(a+c-b,2),Fraction(a+b-c,2)]
assert (a+b+c)%2==0 and weights==[-2,3,3]
r['148_scan067:298']={'prime_weights':[a,b,c],'sum_even':True,'reconstructed_weights':[str(x) for x in weights],'nonnegative':False}
# Exact linear coefficient vectors for (alpha-1)+(beta-1)+(gamma-1).
r['148_scan067:349']={'sum_coefficients':[1,1,1,-3],'printed_coefficients':[1,1,1,-2],'with_two_triangle_faces':[1,1,1,-1]}
chi=2-2*2;quotient_chi=Fraction(chi,2);quotient_genus=(2-quotient_chi)/2
assert quotient_genus.denominator==2
r['142_scan008:7']={'genus':2,'surface_euler_characteristic':chi,'free_degree_two_quotient_euler_characteristic':str(quotient_chi),'required_orientable_quotient_genus':str(quotient_genus),'integral_genus':False}
def comp(a,b):return tuple(a[b[i]] for i in range(len(a)))
def inv(a):return tuple(a.index(i) for i in range(len(a)))
sigma=(1,0,2);xi=(2,1,0);sigxi=comp(comp(sigma,xi),inv(sigma))
left=comp(inv(sigxi),xi);right=comp(xi,inv(sigxi))
assert left!=right
r['142_scan031:47']={'permutation_convention':'tuples act on {0,1,2}; multiplication is composition right to left','sigma_inner_automorphism_by':sigma,'xi':xi,'sigma_xi_inverse_times_xi':left,'xi_times_sigma_xi_inverse':right,'equal':False}
p.write_text(json.dumps(r,ensure_ascii=False,indent=2));print(json.dumps({k:r[k] for k in ['148_scan033:13','148_scan033:37','148_scan067:298','148_scan067:349','142_scan008:7','142_scan031:47']},indent=2))
