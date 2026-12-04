"""Independent exact and numerical controls for the entire toric-fiber unit.

No writer implementation is imported. Global convex compactness and analytic
family arguments are checked in the written audit, not proved by sampling.
"""
from pathlib import Path
from itertools import product, combinations_with_replacement
from fractions import Fraction as Q
import json
import sympy as S
import mpmath as M

records=[]
def rec(name,**kw):records.append(dict(name=name,status='PASS',**kw))

def partitions(vertices):
    if not vertices:
        yield [],[];return
    first,*rest=vertices
    for pairs,legs in partitions(rest):yield pairs,[first]+legs
    for j,second in enumerate(rest):
        for pairs,legs in partitions(rest[:j]+rest[j+1:]):yield [(first,second)]+pairs,legs

def matrices(n,pairs,legs):
    P=S.zeros(len(pairs)+len(legs),n);D=S.zeros(len(pairs),n)
    for i,(a,b) in enumerate(pairs):P[i,a]=P[i,b]=1;D[i,a]=1;D[i,b]=-1
    for i,a in enumerate(legs,len(pairs)):P[i,a]=1
    return P,D

configs=0;basis_tests=0
for n in range(7):
    for pairs,legs in partitions(list(range(n))):
        for flips in product([False,True],repeat=len(pairs)):
            oriented=[pair[::-1] if flip else pair for pair,flip in zip(pairs,flips)]
            P,D=matrices(n,oriented,legs);e=len(pairs);l=len(legs)
            assert P*D.T==S.zeros(e+l,e)
            assert D*D.T==2*S.eye(e)
            assert P*P.T==S.diag(*([2]*e+[1]*l))
            if n:
                W=S.diag(*([S.Rational(1,2)]*e+[1]*l))
                inverse_identity=P.T*W*P+D.T*D/2
                assert inverse_identity==S.eye(n)
                sv=S.Matrix([S.Rational(j+1,j+2) for j in range(n)])
                means=W*P*sv;diff=D*sv
                assert P.T*means+D.T*diff/2==sv
                assert all(means[i]>abs(diff[i])/2 for i in range(e))
                assert all(means[i]>0 for i in range(e,e+l))
                basis_tests+=n
            assert n-(e+l)==e
            configs+=1
rec('All oriented partial flag pairings through six flags',configurations=configs,exact_basis_reconstruction_coordinates=basis_tests,includes_empty_graph=True)

# Fully coupled Hessians; no incidence-pattern diagonal assumption.
coupled=[]
for n in range(1,9):
    pairs=[(j,j+1) for j in range(0,n-1,2)];legs=([n-1] if n%2 else [])
    P,D=matrices(n,pairs,legs)
    C=S.Matrix(n,n,lambda i,j:S.Rational((i+1)*(j+2)%7-3,i+j+2))
    J=C.T*C+S.diag(*[S.Rational(i+1,i+2) for i in range(n)])
    pulled=P*J*P.T
    assert all(pulled[:k,:k].det()>0 for k in range(1,pulled.rows+1))
    block=(P*J).col_join(D)
    assert block.rows==n and block.det()!=0
    coupled.append(dict(flags=n,restricted_determinant=str(pulled.det()),full_determinant=str(block.det())))
P,D=matrices(2,[(0,1)],[]);bad=S.diag(1,-1)
assert P*bad*P.T==S.zeros(1)
assert (P*bad).col_join(D).det()==0
rec('Positive coupled Hessians and the full output Jacobian',models=coupled,indefinite_control_is_singular=True)

x,d,a=S.symbols('x d a',real=True)
quadratic=a*x*x-2*x-a*d*d/4
root=(1+S.sqrt(1+a*a*d*d/4))/a
assert S.simplify(quadratic.subs(x,root))==0
model_cases=0
for aa,dd in product([S.Rational(j,3) for j in range(1,8)],[S.Rational(j,2) for j in range(-8,9)]):
    rr=root.subs({a:aa,d:dd});sp=rr+dd/2;sm=rr-dd/2
    assert sp>0 and sm>0
    assert S.simplify(1/sp+1/sm-aa)==0
    other=(1-S.sqrt(1+aa*aa*dd*dd/4))/aa
    assert other<=0
    model_cases+=1
rec('Entire displayed logarithmic-barrier model and rejection of the other root',exact_parameter_pairs=model_cases)

# A different convex model has a finite boundary value, so it directly tests
# the endpoint step that cannot be tested by an infinite logarithmic barrier.
t=S.symbols('t',positive=True)
f=t*S.log(t)-(1+t)*S.log(1+t)
assert S.simplify(S.diff(f,t)-S.log(t/(1+t)))==0
assert S.simplify(S.diff(f,t,2)-1/(t*(1+t)))==0
assert S.limit(f,t,0,dir='+')==0
assert S.limit(S.diff(f,t),t,0,dir='+')==-S.oo
assert S.limit(f/t,t,S.oo)==0
phi=2*f+S.log(2)*t
assert S.limit(phi/t,t,S.oo)==S.log(2)
assert S.simplify(phi.subs(t,1)+3*S.log(2))==0
assert -3*S.log(2)<0
finite_boundary=[]
for sp,sm in product(range(1,9),repeat=2):
    kk=S.Rational(sp*sm,(1+sp)*(1+sm));dd=S.Integer(sp-sm)
    mean=(kk+S.sqrt(kk+(1-kk)**2*dd*dd/4))/(1-kk)
    assert S.simplify(mean-S.Rational(sp+sm,2))==0
    assert mean>abs(dd)/2
    finite_boundary.append((sp,sm))
# Holding the mean fixed while balancing changes the prescribed output.
assert S.Rational(3,4)*S.Rational(2,3)==S.Rational(1,2)
assert S.Rational(5,7)**2-S.Rational(1,2)==S.Rational(1,98)
rec('Finite-boundary convex model, negative inward derivative and mean compensation',exact_slice_pairs=len(finite_boundary),finite_boundary_value='0',recession='log(2)>0',interior_value_at_one='-3log(2)',fixed_mean_balancing_changes_output=True)

# Tangent-coordinate covariance on a two-edge/one-leg slice.
P,D=matrices(5,[(0,1),(2,3)],[4])
xs=S.Matrix(S.symbols('x0:3'));ds=S.Matrix(S.symbols('d0:2'));bs=S.Matrix(S.symbols('b0:5'))
sv=P.T*xs+D.T*ds/2
shift=(bs.T*sv)[0]-((P*bs).T*xs)[0]
assert S.expand(shift-(bs.T*D.T*ds)[0]/2)==0
assert all(S.diff(shift,z)==0 for z in xs)
phase_cases=0
for aa,bb in product([1+S.I,2-S.I,-3,1-2*S.I],repeat=2):
    ra=S.sqrt(aa*S.conjugate(aa));rb=S.sqrt(bb*S.conjugate(bb))
    transformed=(aa/ra)*(bb/rb)*ra*rb
    assert S.simplify(transformed-aa*bb)==0;phase_cases+=1
rec('Frame changes preserve the minimizer and transform the tensor coefficient',symbolic_slice=True,complex_phase_cases=phase_cases)

# Graph dimension formulas are checked on actual connected multigraphs,
# with loops and stable vertices, rather than on uncorrelated integer counts.
graph_models=0;loop_models=0
for nv in [1,2,3]:
    edge_types=list(combinations_with_replacement(range(nv),2))
    for ne in range(4):
        for edge_ids in combinations_with_replacement(range(len(edge_types)),ne):
            edges=[edge_types[k] for k in edge_ids]
            reached={0}
            while True:
                new=reached|{b for a,b in edges if a in reached}|{a for a,b in edges if b in reached}
                if new==reached:break
                reached=new
            if len(reached)!=nv:continue
            degree=[sum((a==v)+(b==v) for a,b in edges) for v in range(nv)]
            for genera in product(range(2),repeat=nv):
                for marks in product(range(4),repeat=nv):
                    nvi=[degree[i]+marks[i] for i in range(nv)]
                    if any(2*genera[i]-2+nvi[i]<=0 for i in range(nv)):continue
                    genus=sum(genera)+ne-nv+1;n=sum(marks)
                    base=sum(6*genera[i]-6+2*nvi[i] for i in range(nv))
                    assert base==6*genus-6+2*n-2*ne
                    for nl in sorted({0,n//2,n}):
                        source=base+2*ne+nl+ne;target=base+ne+nl+ne
                        assert source==6*genus-6+2*n+nl+ne
                        assert target==6*genus-6+2*n+nl
                        assert source-target==ne
                        graph_models+=1
                        loop_models+=any(a==b for a,b in edges)
rec('Stable connected multigraph dimensions including inactive marks and loops',cases=graph_models,loop_cases=loop_models)

assert abs(1)==abs(-1) and abs(1+1)!=abs(-1+1)
for dd,uu in product([Q(j,3) for j in range(-9,10)],[Q(j,4) for j in range(5)]):
    assert (1-uu)*(-dd)==-((1-uu)*dd)
    assert abs((1-uu)*dd)==(1-uu)*abs(dd)
rec('Coarse half-line quotient and equivariant strong contraction',addition_is_not_well_defined_on_reflection_orbits=True,exact_contraction_cases=95)

M.mp.dps=70
def radius(ell):
    xx=ell/(4*M.pi)
    phase=M.im(M.loggamma(1+1j*xx)-M.loggamma(M.mpf('.5')+1j*xx))
    return 4*M.exp((phase-M.pi/4)/xx)
def lengths(rho,dd):
    flip=dd<0;dd=abs(dd)
    def upper(low):return M.sqrt(low*low+4*M.pi**2*dd)
    def output(low):return radius(low)*radius(upper(low))
    lo=M.mpf('0');hi=M.mpf('1')
    while output(hi)<rho:hi*=2
    for _ in range(230):
        mid=(lo+hi)/2
        if output(mid)<rho:lo=mid
        else:hi=mid
    low=(lo+hi)/2;up=upper(low)
    return (low,up) if flip else (up,low)
actual=[]
for rho,dd in product(map(M.mpf,['.125','.5','1','4','15.5']),map(M.mpf,['0','.33333333333333333333','1','4'])):
    up,lo=lengths(rho,dd);rp,rm=radius(up),radius(lo)
    assert abs(rp*rm-rho)<M.mpf('1e-55')
    assert abs((up*up-lo*lo)/(4*M.pi**2)-dd)<M.mpf('1e-55')
    inv=lengths(rho,-dd)
    assert abs(inv[0]-lo)<M.mpf('1e-55') and abs(inv[1]-up)<M.mpf('1e-55')
    actual.append(dict(rho=str(rho),d=str(dd),ell_plus=M.nstr(up,30),ell_minus=M.nstr(lo,30),r_plus=M.nstr(rp,30),r_minus=M.nstr(rm,30)))
printed={0:['3.805462','3.805462','1.000000','1.000000'],1:['6.858923','2.750711','2.504470','.399286'],4:['12.812907','2.501385','3.523876','.283778']}
for dd,values in printed.items():
    up,lo=lengths(M.mpf(1),M.mpf(dd));observed=[up,lo,radius(up),radius(lo)]
    assert all(abs(a-M.mpf(b))<=M.mpf('.0000005') for a,b in zip(observed,values))
assert (1-Q(3,4))*4==1
rec('Actual one-seam gamma-radius fibers by independent length-variable bisection',cases=actual,orientation_reversals=len(actual),printed_rows=3,numerical_not_interval=True,scope='The full analytic range/monotonicity proof is independently audited in031; finite computations only corroborate these examples.')

# A conformal radius does not determine the embedded cap domain.
z,w=S.symbols('z w');rr=S.Rational(1,10);ee=S.Rational(1,4)
f=lambda z,sgn:rr*(z+sgn*ee*z*z)
assert S.expand(f(z,1)-f(w,1)-rr*(z-w)*(ee*z+ee*w+1))==0
assert S.diff(f(z,1),z).subs(z,0)==S.diff(f(z,-1),z).subs(z,0)==rr
assert S.diff(f(z,1),z,2).subs(z,0)!=S.diff(f(z,-1),z,2).subs(z,0)
assert 2*ee<1 and rr*(1+ee)<1
rec('Equal-radius embedded-disk control retains different higher coefficients',radius='1/10',quadratic_parameters=['1/4','-1/4'],scope='The factorization proves univalence on the unit disk; this is an admissible disk example, not an assertion that both maps are canonical caps.')

Path(__file__).with_suffix('.json').write_text(json.dumps(dict(unit='033',reviewer='maps_writer',status='PASS',records=records,scope='Exact algebra and labelled high-precision numerical corroboration; global proof and source limitations are in the independent written audit.'),indent=2)+'\n')
print(json.dumps(dict(status='PASS',records=len(records),flag_configurations=configs,stable_graph_cases=graph_models,actual_numeric_fibers=len(actual))))
