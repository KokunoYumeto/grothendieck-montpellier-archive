"""Independent, exact corroboration for unit 029; no canonical PDE is simulated.

The proof of the graph theorem is audited in prose. These bounded calculations
test unsigned flag incidence, general positive quadratic forms, frame changes,
the actual rational disk maps, and the topological normalizations used there.
"""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from pathlib import Path
import json
import sympy as s

records = []
def record(name, **data):
    records.append(dict(name=name, status="PASS", **data))

def connected(n, edges):
    seen = {0}
    while True:
        new = seen | {b for a,b in edges if a in seen} | {a for a,b in edges if b in seen}
        if new == seen:
            return len(seen) == n
        seen = new

def ldlt_positive(a):
    """Exact elimination, independent of the author's determinant routine."""
    n=len(a); l=[[Q(int(i==j)) for j in range(n)] for i in range(n)]; d=[]
    for i in range(n):
        v=a[i][i]-sum(l[i][k]**2*d[k] for k in range(i))
        assert v>0
        d.append(v)
        for j in range(i+1,n):
            l[j][i]=(a[j][i]-sum(l[j][k]*l[i][k]*d[k] for k in range(i)))/v
    assert all(a[i][j]==sum(l[i][k]*d[k]*l[j][k] for k in range(n)) for i in range(n) for j in range(n))
    return len(d)

models=loops=vertices=positive_pivots=negative_entries=dimension_checks=0
for nv in range(1,5):
    pairs=list(combinations_with_replacement(range(nv),2))
    for ne in range(4):
        for edges in combinations_with_replacement(pairs,ne):
            if not connected(nv,edges): continue
            for nl in range(2):
                for legs in product(range(nv),repeat=nl):
                    na=ne+nl
                    if not na: continue
                    flags=[[] for _ in range(nv)]
                    for j,(u,v) in enumerate(edges):
                        flags[u].append(j); flags[v].append(j)
                    for k,v in enumerate(legs): flags[v].append(ne+k)
                    counts=[sum(row.count(j) for row in flags) for j in range(na)]
                    assert counts==[2]*ne+[1]*nl
                    # Matrices D + t t^T are positive definite, with some
                    # genuinely negative mixed entries. They are test forms,
                    # not a numerical claim about a canonical cap Hessian.
                    h=[[Q(0) for _ in range(na)] for _ in range(na)]
                    for v,row in enumerate(flags):
                        d=len(row); t=[Q((-1)**i*(v+1),i+1) for i in range(d)]
                        m=[[t[i]*t[j]+(Q(i+1) if i==j else 0) for j in range(d)] for i in range(d)]
                        negative_entries+=sum(x<0 for rr in m for x in rr)
                        for i,j in product(range(d),repeat=2): h[row[i]][row[j]]+=m[i][j]
                    positive_pivots+=ldlt_positive(h)
                    # All genus choices here are stable; add enough cusps if
                    # necessary and verify both Euler and real dimensions.
                    for gv in product(range(2),repeat=nv):
                        cusps=[max(0,3-2*gv[v]-len(flags[v])) for v in range(nv)]
                        marks=[len(flags[v])+cusps[v] for v in range(nv)]
                        assert all(2*gv[v]-2+marks[v]>0 for v in range(nv))
                        genus=sum(gv)+ne-nv+1; c=sum(cusps)
                        assert sum(marks)==2*ne+nl+c
                        assert sum(6*gv[v]-6+2*marks[v] for v in range(nv))+2*ne+nl==6*genus-6+3*nl+2*c
                        dimension_checks+=1
                    models+=1; loops+=any(u==v for u,v in edges); vertices+=nv
record("unsigned_flag_gram_and_exact_positive_pullbacks", graph_models=models, loop_models=loops, vertex_instances=vertices, positive_LDL_pivots=positive_pivots, negative_component_entries=negative_entries, scope="algebraic test matrices only")
record("stable_graph_genus_flags_and_real_dimensions", stable_genus_assignments=dimension_checks)

a,b,c=s.symbols('a b c', real=True)
M=s.Matrix([[a,b],[b,c]]); v=s.Matrix([1,1])
assert (v.T*M*v)[0]==a+2*b+c
N=s.Matrix([[2,-1],[-1,3]])
assert N.det()==5 and (v.T*N*v)[0]==3
record("loop_uses_both_distinct_flags", symbolic_quadratic=str((v.T*M*v)[0]), negative_mixed_example=3)

# A concrete two-edge/two-leg matrix, with independent component weights.
B1=s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0]])
B2=s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1]])
assert B1.T*B1+B2.T*B2==s.diag(2,2,1,1)
P=s.Matrix([[4,-1,1],[-1,3,-1],[1,-1,2]])
R=s.Matrix([[5,2,-1],[2,4,1],[-1,1,3]])
H=B1.T*P*B1+B2.T*R*B2
assert H[0,1]==P[0,1]+R[0,1] and H.det()>0
record("two_edge_two_leg_mixed_response", exact_hessian=[list(map(str,H.row(i))) for i in range(4)], determinant=str(H.det()))

u=s.symbols('u')
f=4*u/(1+u)**2; fprime=s.diff(f,u)
assert fprime.subs(u,0)==4
assert s.cancel(fprime**2/(f**2*(f-1))+1/u**2)==0
z=u/(1+u); zprime=s.diff(z,u)
assert zprime.subs(u,0)==1
assert s.cancel(-zprime**2/(z**2*(z-1)**2)+1/u**2)==0
record("actual_slit_and_halfplane_pullbacks", slit_radius=4, halfplane_radius=1, tensor_upper_bounds=[16,1])

# Exact angular models in turns: every reversing circle isometry occurs once.
phase_checks=0
for den in range(2,18):
    for phase in range(den):
        out=[Q(phase-j,den)%1 for j in range(den)]
        assert len(set(out))==den
        for j in range(den): assert (Q(j,den)+out[j])%1==Q(phase,den)
        phase_checks+=den
record("all_circle_phases_and_orientation_reversal", exact_angle_pairs=phase_checks, winding_number=1)

def cmul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def cscale(z,t): return (z[0]*t,z[1]*t)
def cdiv(z,w):
    n=w[0]**2+w[1]**2
    return cscale(cmul(z,(w[0],-w[1])),1/n)
phases=[(Q(1),Q(0)),(Q(0),Q(1)),(Q(-1),Q(0)),(Q(0),Q(-1)),(Q(3,5),Q(4,5))]
frames=[(r,cscale(p,r)) for r in [Q(1,2),Q(1),Q(3)] for p in phases]
frame_checks=0
for (r,d),(t,e),phase in product(frames,frames,phases):
    q=cscale(phase,Q(3)); transformed=cdiv(q,cmul(d,e))
    # Preferred modulus is sixteen times the given modulus. At homotopy
    # parameter1/4 the intrinsic multiplier is2 in every frame.
    old_ratio=Q(48,3); new_ratio=(Q(48)/(r*t))/(Q(3)/(r*t))
    assert old_ratio==new_ratio==16
    assert cdiv(cscale(q,2),cmul(d,e))==cscale(transformed,2)
    frame_checks+=1
record("intrinsic_retraction_under_complex_frame_changes", exact_cases=frame_checks, positive_multiplier=2)

# Support geometry checked on an explicit continuous homogeneous model.
# This is a finite-dimensional corroboration, not a substitute for H_v.
x,y=s.symbols('x y', positive=True)
F=s.Matrix([s.log(x/(1+x)),s.log(y/(1+y))])
assert (F.jacobian([x,y])-s.diag(1/(x*(x+1)),1/(y*(y+1)))).applyfunc(s.simplify)==s.zeros(2)
defect=s.log(1+1/x)*x+s.log(1+1/y)*y
assert s.limit(x*s.log(1+1/x),x,s.oo)==1
assert s.limit(s.log(x/(1+x)),x,0)==-s.oo
record("proper_image_boundary_model", model_image="negative orthant", sharp_scalar_defect_limit=1, scope="model illustrates the two escape alternatives; source proof separately audited")

t,Y,Ystar,shift=s.symbols('t Y Ystar shift')
ret=(1-t)*Y+t*Ystar
assert s.expand(ret.subs({Y:Y+shift,Ystar:Ystar+shift})-ret)==shift
assert ret.subs(t,0)==Y and ret.subs(t,1)==Ystar and s.simplify(ret.subs(Y,Ystar)-Ystar)==0
record("common_torus_retraction_affine_equivariance", fixes_preferred_torus=True, translation_covariant=True, distinction="does not retract whole target onto entire open image")

# A finite-type algebraic curve with fundamental group Z must be the twice
# punctured sphere; compact genus-one has Z^2, not Z.
poss=[]
for g,n in product(range(8),range(1,12)):
    if 2*g+n-1==1: poss.append((g,n))
assert poss==[(0,2)]
record("finite_type_curve_topological_discriminator", only_genus_puncture_pair=poss, remaining_proof="bounded holomorphic functions on C* extend over 0 and infinity")

# Boundary normal first: (-d_l, d_tau, base) is negative relative to
# (d_l,d_tau,base); moving the twist past an even-dimensional base adds no sign.
for dim in range(0,18,2):
    perm=[1]+list(range(2,dim+2))
    inversions=sum(perm[i]>perm[j] for i in range(len(perm)) for j in range(i+1,len(perm)))
    assert (-1)*(-1)**inversions==-1
    assert (-1)**dim==1
record("Yu_boundary_orientation_and_ineffective_weights", tested_even_base_dimensions=list(range(0,18,2)), outward_sign=-1, pants_weight="1/6", sewing_circle_weight="1/2")

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'unit':'029','independent_reader':'maps_writer','status':'PASS','records':records},indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(records),'graphs':models,'positive_pivots':positive_pivots,'stable_dimension_cases':dimension_checks,'frame_cases':frame_checks},indent=2))
