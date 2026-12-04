"""Exact algebra and explicitly non-interval numerical examples for unit 033.

These checks supplement the written global convex proof; they do not certify
analytic existence, uniform recession or the infinite-grafting theorem.
"""
from pathlib import Path
from fractions import Fraction
from itertools import product, permutations
import hashlib
import json
import sympy as sp
import mpmath as mp

records=[]
def record(name,detail,kind='exact algebra'):
    records.append({'check':name,'kind':kind,'outcome':'PASS','detail':detail})

def matrices(e,l):
    p=sp.zeros(e+l,2*e+l);d=sp.zeros(e,2*e+l)
    for j in range(e):p[j,2*j]=p[j,2*j+1]=1;d[j,2*j]=1;d[j,2*j+1]=-1
    for j in range(l):p[e+j,2*e+j]=1
    return p,d

cases=0
for e,l in product(range(6),range(4)):
    if e+l==0:continue
    p,d=matrices(e,l);n=2*e+l
    assert p*d.T==sp.zeros(e+l,e)
    assert d*d.T==2*sp.eye(e)
    assert p*p.T==sp.diag(*([2]*e+[1]*l))
    assert p.rank()==e+l and n-p.rank()==e
    s=sp.Matrix([sp.Rational(j+1,j+2) for j in range(n)])
    x=(p*p.T).inv()*p*s;delta=d*s
    assert p.T*x+d.T*delta/2==s
    assert all(x[j]>abs(delta[j])/2 for j in range(e))
    cases+=1
record('All sum/difference identities, ranks and positive slice reconstruction',{'edge_leg_sizes':cases,'range':'E0..5,L0..3, nonempty'})

count=0
for e in range(1,5):
    p,d=matrices(e,2)
    for order in permutations(range(e)):
        for signs in product((-1,1),repeat=e):
            for legorder in permutations(range(2)):
                c=sp.zeros(2*e+2);q=sp.zeros(e+2);r=sp.zeros(e)
                for j,k in enumerate(order):
                    q[j,k]=1;r[j,k]=signs[j]
                    flip=0 if signs[j]==1 else 1
                    c[2*j,2*k+flip]=1;c[2*j+1,2*k+1-flip]=1
                for j,k in enumerate(legorder):q[e+j,e+k]=1;c[2*e+j,2*e+k]=1
                assert p*c==q*p and d*c==r*d
                count+=1
record('Orientation and edge/leg relabelling equivariance',{'signed_permutations':count})

cases=0
for e,l in product(range(4),range(3)):
    if e+l==0:continue
    p,d=matrices(e,l);n=2*e+l
    m=sp.Matrix(n,n,lambda i,j: ((i+1)*(j+2)+i-j)%5-2)
    j=m.T*m+sp.diag(*range(1,n+1))
    h=p*j*p.T
    assert h.det()>0
    full=(p*j).col_join(d)
    assert full.det()!=0
    # Differentiate the implicit equations at an arbitrary coupled SPD Hessian.
    invx=h.inv();dxdd=-invx*p*j*d.T/2
    dy=p.T*invx;dd=p.T*dxdd+d.T/2
    assert full*dy==sp.eye(e+l).col_join(sp.zeros(e,e+l))
    assert full*dd==sp.zeros(e+l,e).col_join(sp.eye(e))
    cases+=1
record('Coupled positive Hessians and exact local inverse',{'coupled_hessians':cases})

a=sp.symbols('a',positive=True);delta=sp.symbols('d',real=True)
x=(1+sp.sqrt(1+a*a*delta*delta/4))/a
assert sp.simplify(a*x*x-2*x-a*delta*delta/4)==0
assert sp.simplify(1/(x+delta/2)+1/(x-delta/2)-a)==0
assert sp.simplify((x+delta/2)-(x-delta/2)-delta)==0
model_count=0
for av,dv in product([sp.Rational(1,2),sp.Integer(1),sp.Integer(2),sp.Integer(5)], [sp.Rational(k,2) for k in range(-16,17)]):
    xx=x.subs({a:av,delta:dv})
    assert bool(xx>abs(dv)/2)
    other=(1-sp.sqrt(1+av*av*dv*dv/4))/av
    assert bool(other<=0)
    model_count+=1
record('Closed-form model minimizer and exclusion of other root',{'positive_parameter_pairs':model_count,'identity':'a*x^2-2*x-a*d^2/4=0'})

bp,bm,xx,dd=sp.symbols('bplus bminus x d',real=True)
shift=bp*(xx+dd/2)+bm*(xx-dd/2)-(bp+bm)*xx
assert sp.expand(shift-(bp-bm)*dd/2)==0
vv,ee,gg,nn=sp.symbols('V E sumg n',integer=True)
normal=6*gg-6*vv+2*(nn+2*ee)
genus=gg+ee-vv+1
assert sp.expand(normal-(6*genus-6+2*nn-2*ee))==0
assert sp.expand(normal+2*ee+sp.Symbol('L')+ee-(6*genus-6+2*nn+sp.Symbol('L')+ee))==0
record('Tangent-coordinate covariance and dimension formula',{'affine_objective_shift':'(bplus-bminus)*d/2, independent of x','graph_identity':'g=sumg+E-V+1, sum nv=n+2E'})

mp.mp.dps=80
def logr(s):
    x=mp.sqrt(s)/2
    phi=mp.im(mp.loggamma(1+1j*x)-mp.loggamma(mp.mpf('0.5')+1j*x))
    return mp.log(4)+(phi-mp.pi/4)/x

def actual_pair(rho,d):
    rho=mp.mpf(rho);d=mp.mpf(d);y=mp.log(rho)
    lo=abs(d)/2+mp.mpf('1e-65');hi=abs(d)/2+1
    def f(x):return logr(x+d/2)+logr(x-d/2)-y
    assert f(lo)<0
    while f(hi)<0:hi*=2
    for _ in range(260):
        mid=(lo+hi)/2
        if f(mid)<0:lo=mid
        else:hi=mid
    x=(lo+hi)/2;s1=x+d/2;s2=x-d/2
    assert s1>0 and s2>0
    r1=mp.exp(logr(s1));r2=mp.exp(logr(s2))
    ell1=2*mp.pi*mp.sqrt(s1);ell2=2*mp.pi*mp.sqrt(s2)
    assert abs(r1*r2-rho)<mp.mpf('1e-65')
    assert abs((ell1**2-ell2**2)/(4*mp.pi**2)-d)<mp.mpf('1e-65')
    return [s1,s2,r1,r2,ell1,ell2]

actual={}
for rho,d in product(['0.25','1','4','15'],[-4,-1,0,1,4]):
    actual[(rho,d)]=actual_pair(rho,d)
    reversed_pair=actual_pair(rho,-d)
    assert all(abs(actual[(rho,d)][j]-reversed_pair[j^1])<mp.mpf('1e-64') for j in range(6))
table=[]
for d in (0,1,4):
    s1,s2,r1,r2,l1,l2=actual[('1',d)]
    table.append({'d':d,'s_plus':mp.nstr(s1,30),'s_minus':mp.nstr(s2,30),'r_plus':mp.nstr(r1,30),'r_minus':mp.nstr(r2,30),'ell_plus':mp.nstr(l1,30),'ell_minus':mp.nstr(l2,30)})
record('Actual two-pants fixed-product fibers and displayed table',{'precision_digits':80,'models':len(actual),'orientation_reversals':len(actual),'residual_threshold':'1e-65','table':table},'arbitrary-precision floating computation; not interval certification')

old=mp.mp.dps;mp.mp.dps=110
for d in (0,1,4):
    high=actual_pair('1',d)
    assert all(abs(high[j]-actual[('1',d)][j])<mp.mpf('1e-65') for j in range(6))
mp.mp.dps=old
record('Independent precision refinement for every printed numeric row',{'lower_digits':80,'higher_digits':110,'matching_decimal_digits_at_least':65},'floating precision comparison; not interval certification')

rho='1';end=actual[(rho,0)];start=actual[(rho,4)];middle=actual[(rho,1)]
assert abs((1-mp.mpf('0.75'))*4-1)==0
mean=(start[0]+start[1])/2
arithmetic_product=mp.exp(2*logr(mean))
assert abs(arithmetic_product-1)>1
assert end[0]==end[1]
record('Balancing preserves the target by reconstruction, not by fixed mean',{'d4_at_u_three_quarters':1,'straight_mean_balancing_radius_product':mp.nstr(arithmetic_product,25),'reconstructed_balanced_product':'1'},'exact parameter identity and floating false control')

main=Path('book/chapters/033_convex_toric_fibers.tex')
report={'unit':'033','writer':'root','date':'2026-12-04','main_sha256':hashlib.sha256(main.read_bytes()).hexdigest(),'records':records,'all_pass':True,'global_analytic_proof':'Written proof and actual primary reading; not certified by finite tests','other_programs_imported':False}
Path('book/checks/033_toric_fibers.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
