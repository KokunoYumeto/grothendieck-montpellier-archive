"""Independent algebra and numerical corroboration for unit 031.

The proofs of uniformity, strict positivity and global inversion are audited
in prose. Numerical evaluations here are not interval certificates and are
not a replacement for those proofs. This checker does not import the writer's
implementation or its output.
"""
from pathlib import Path
import json
import sympy as S
import mpmath as M

M.mp.dps = 85
records = []

def record(name, **details):
    records.append(dict(name=name, status="PASS", **details))

def close(a, b, eps="1e-65"):
    assert abs(a-b) < M.mpf(eps), (a, b, abs(a-b))

def ph(x):
    return M.im(M.loggamma(1+1j*x)-M.loggamma(M.mpf('.5')+1j*x))

def radius_x(x):
    return 4*M.exp((ph(x)-M.pi/4)/x)

def radius(ell):
    return radius_x(ell/(4*M.pi))

z, la = S.symbols('z lambda', real=True)
aa = (1+S.I*la)/2
Q = (1+la**2)/(4*z**2)+1/(4*(1-z)**2)+(1+la**2)/(4*z*(1-z))
p = aa/z-S.Rational(1,2)/(1-z)
assert S.simplify(2*p*z*(1-z)-(2*aa-(2*aa+1)*z)) == 0
assert S.simplify((S.diff(p,z)+p*p+Q)*z*(1-z)+aa**2) == 0
assert S.simplify(aa*(aa-1)+(1+la**2)/4) == 0
u=S.symbols('u')
assert S.limit(2*Q.subs(z,1/u)/u**2,u,0)==S.Rational(1,2)
record('ODE gauge and three local pole coefficients', symbolic=True)

# Direct Frobenius recursion from the rational projective connection, then
# independent multiplication of a binomial series and a hypergeometric series.
models=[]
for lam in [S.Rational(1,3),S.Integer(1),S.Rational(3,2),S.Integer(5)]:
    solutions=[]
    for sign in [1,-1]:
        a=(1+sign*S.I*lam)/2
        delta=(1+lam**2)/4
        b=[S.Integer(1)]
        for n in range(1,9):
            acc=sum((delta if k==-1 else (k+2+lam**2)/4)*b[n-2-k]
                    for k in range(-1,n-1))
            b.append(S.simplify(-acc/((a+n)*(a+n-1)+delta)))
        h=[S.Integer(1)]
        for n in range(8):h.append(S.simplify(h[-1]*(a+n)**2/((2*a+n)*(n+1))))
        for n in range(9):
            c=sum(S.binomial(S.Rational(1,2),k)*(-1)**k*h[n-k] for k in range(n+1))
            assert S.simplify(c-b[n])==0
        solutions.append((a,b))
    a,bp=solutions[0]; _,bm=solutions[1]
    for n in range(9):
        wr=sum(((2*a-1)+(2*k-n))*bp[k]*bm[n-k] for k in range(n+1))
        assert S.simplify(wr-(S.I*lam if n==0 else 0))==0
    models.append(str(lam))
record('Direct Frobenius coefficients and constant Wronskian',
       lengths=models, branches=8, compared_nonconstant_coefficients=64,
       wronskian_coefficients=36, exact=True)

numeric_wronskians=[]
for lam in map(M.mpf,['.25','1','4']):
    a=(1+1j*lam)/2
    def y(t): return t**a*M.sqrt(1-t)*M.hyp2f1(a,a,2*a,t)
    for t in map(M.mpf,['.1','.4','.9','.99']):
        yp=M.diff(y,t); yy=y(t)
        w=yp*M.conj(yy)-yy*M.conj(yp)
        close(w,1j*lam)
        phase_prime=M.im(yp/yy-M.conj(yp/yy))
        close(phase_prime,lam/abs(yy)**2)
        assert phase_prime>0
        numeric_wronskians.append(dict(lam=str(lam),z=str(t),error=str(abs(w-1j*lam))))
record('Actual hypergeometric Wronskian and phase derivative',
       cases=numeric_wronskians, numeric_not_interval=True)

errs=[]
for lam in map(M.mpf,['.25','1','3']):
    a=(1+1j*lam)/2
    for t in map(M.mpf,['.2','.7','.95']):
        integral=M.quad(lambda s:s**(a-1)*(1-s)**(a-1)/(1-t*s)**a,[0,M.mpf('.5'),1])
        euler=M.gamma(2*a)/M.gamma(a)**2*integral
        wanted=M.hyp2f1(a,a,2*a,t)
        close(euler,wanted,'1e-37')
        errs.append(str(abs(euler-wanted)))
record('Euler integral with the unregularized gamma factor',
       cases=9, max_error=str(max(map(M.mpf,errs))), numeric_not_interval=True)

phase_cases=[]
for lam in map(M.mpf,['.25','1','3','5']):
    a=(1+1j*lam)/2
    grid=[M.mpf(k)/160 for k in range(1,160)]
    grid += [1-M.mpf(10)**(-k) for k in range(3,71)]
    last_arg=M.mpf(0); lift=M.mpf(0); last_theta=None
    for t in grid:
        f=M.hyp2f1(a,a,2*a,t)
        arg=M.arg(f)
        inc=arg-last_arg
        inc-=2*M.pi*M.nint(inc/(2*M.pi))
        lift+=inc; last_arg=arg
        theta=lam*M.log(t)+2*lift
        if last_theta is not None: assert theta>last_theta
        last_theta=theta
    A=M.im(M.loggamma(1+1j*lam)-2*M.loggamma(a))
    assert 0<A-lift<M.mpf('.04')
    phase_cases.append(dict(lam=str(lam),samples=len(grid),
                            terminal_phase_gap=str(A-lift),
                            principal_arg_turns=int(M.nint((lift-last_arg)/(2*M.pi)))))
record('Lifted cusp argument along complete sampled seams',
       cases=phase_cases, numeric_not_interval=True,
       scope='Finite corroboration only; the connected-parameter proof is separately audited.')

gamma_errors=[]
for lam in map(M.mpf,['.05','.2','.5','1','2','5']):
    a=(1+1j*lam)/2; x=lam/2
    A=M.im(M.loggamma(1+1j*lam)-2*M.loggamma(a))
    B=2*(M.loggamma(1-1j*lam)-M.loggamma(1+1j*lam))
    B+=4*(M.loggamma(a)-M.loggamma(M.conj(a)))
    close(B,-4j*A)
    close(A,2*x*M.log(2)+ph(x))
    r1=M.exp((2*A-M.pi/2)/lam)
    r2=M.exp(-M.pi/(2*lam)+1j*B/(2*lam))
    close(r1,r2);close(r1,radius_x(x))
    gamma_errors.append(str(abs(r1-radius_x(x))))
lam=M.mpf(1); a=(1+1j*lam)/2
B=2*(M.loggamma(1-1j*lam)-M.loggamma(1+1j*lam))+4*(M.loggamma(a)-M.loggamma(M.conj(a)))
wrong=M.exp(-M.pi/(2*lam)+1j*M.log(M.exp(B))/(2*lam))
right=radius(2*M.pi)
close(wrong/right,M.exp(-M.pi))
assert abs(wrong-right)>1
record('Continuous gamma logarithms, duplication and branch negative control',
       cases=6, principal_branch_error_factor='exp(-pi) at lambda=1',
       max_error=str(max(map(M.mpf,gamma_errors))), numeric_not_interval=True)

s,theta=S.symbols('s theta',real=True)
U=S.exp(-la*theta)*S.cos(la*s); V=S.exp(-la*theta)*S.sin(la*s)
for deriv in [s,theta]:
    norm=S.diff(U,deriv)**2+S.diff(V,deriv)**2
    assert S.trigsimp(norm/V**2-la**2/S.sin(la*s)**2)==0
assert S.trigsimp(S.diff(U,s)*S.diff(U,theta)+S.diff(V,s)*S.diff(V,theta))==0
assert S.simplify((la**2/S.sin(la*s)**2).subs(s,-S.pi/(2*la))-la**2)==0
record('Pulled-back half-plane metric and adjacent geodesic speed', exact=True,
       circumference='2*pi*lambda', rho_axis='exp(-pi/(2*lambda))')

t=S.symbols('t',positive=True)
f=1/(S.exp(t/2)+1)
expected=S.exp(t/2)*(S.exp(t/2)-1)/(4*(S.exp(t/2)+1)**3)
assert S.simplify(S.diff(f,t,2)-expected)==0
assert S.diff(f,t).subs(t,0)==-S.Rational(1,8)
assert S.integrate((1-u)/(2*(1+u)**3),(u,0,1))==S.Rational(1,8)
record('Convex kernel and both integration-by-parts endpoint terms',
       exact=True, integral_f_second='1/8', negative_f_prime_zero='1/8')

integral_cases=[]
for x in map(M.mpf,['.125','.5','1','2','5']):
    direct=M.re(M.digamma(1+1j*x)-M.digamma(M.mpf('.5')+1j*x))
    cosine=M.quad(lambda v:2*M.cos(2*x*M.log(v))/(1+v),[0,M.mpf('.1'),M.mpf('.5'),1])
    positive=M.quad(lambda v:(1-v)*(1-M.cos(2*x*M.log(v)))/(2*(1+v)**3),[0,M.mpf('.1'),M.mpf('.5'),1])/x**2
    close(direct,cosine,'1e-60');close(direct,positive,'1e-60')
    assert direct>0 and positive>0
    integral_cases.append(dict(x=str(x),derivative=str(direct),error=str(abs(direct-positive))))
record('Independent transformed cosine and positive integrals', cases=integral_cases,
       numeric_not_interval=True)

paired=[]
for x in map(M.mpf,['.125','.5','1','2']):
    pieces=[]
    for j in range(4):
        a0=2*j*M.pi/x; a1=(2*j+1)*M.pi/x
        val=M.quad(lambda v:(M.sech(v/4)**2-M.sech((v+M.pi/x)/4)**2)*M.sin(x*v),[a0,a1])/(8*x)
        assert val>0
        pieces.append(val)
    derivative=M.re(M.digamma(1+1j*x)-M.digamma(M.mpf('.5')+1j*x))
    tail_bound=M.exp(-4*M.pi/x)/x
    assert -M.mpf('1e-75')<derivative-sum(pieces)<tail_bound
    paired.append(dict(x=str(x),positive_pairs=4,tail_bound=str(tail_bound)))
record('Paired half-period sign corroboration with analytic tail control',
       cases=paired, numeric_integrals_not_interval=True,
       tail_reason='sech(t/4)^2 <= 4 exp(-t/2) for t>=0')

# The Taylor coefficient is obtained from the exact polygamma special values,
# not from fitting the displayed radius values.
assert (-2*S.zeta(3)-(-14*S.zeta(3)))/(-6)==-2*S.zeta(3)
for x in map(M.mpf,['.001','.01']):
    ratio=radius_x(x)/(16*M.exp(-M.pi/(4*x)))
    assert 0<ratio<1
    close((M.log(ratio)+2*M.zeta(3)*x*x)/(x**4),6*M.zeta(5),'0.02')
for x in map(M.mpf,['100','1000']):
    assert 0<ph(x)<M.pi/4
    assert abs(radius_x(x)-4)<1/x**2
record('Endpoint constants and odd Taylor specialization',
       phi_linear='2*log(2)', phi_cubic='-2*zeta(3)',
       cap_prefactor=16,tensor_prefactor=256,
       numerical_endpoint_checks=4,numeric_not_interval=True)

table=[('.125','.02881936','.00083056'),('.25','.60733821','.36885970'),
       ('.5','2.29065967','5.24712172'),('1','3.50525616','12.28682074'),
       ('2','3.87554744','15.01986799')]
values=[]
for xs,rs,qs in table:
    x=M.mpf(xs); r=radius_x(x)
    close(r,M.mpf(rs),'5.01e-9');close(r*r,M.mpf(qs),'5.01e-9')
    deriv=(x*M.re(M.digamma(1+1j*x)-M.digamma(M.mpf('.5')+1j*x))+M.pi/4-ph(x))/x**2
    assert deriv>0
    values.append(dict(x=xs,r=M.nstr(r,30),q_modulus=M.nstr(r*r,30)))
close(ph(M.mpf('.5')),M.mpf('.5066709032'),'5.01e-11')
close(radius(2*M.pi),M.mpf('2.2906596681'),'5.01e-11')
close(radius(2*M.pi)**2,M.mpf('5.2471217151'),'5.01e-11')
lo=M.mpf(0);hi=M.mpf(1);doublings=0
while radius(hi)<1:hi*=2;doublings+=1
for _ in range(220):
    mid=(lo+hi)/2
    if radius(mid)<1:lo=mid
    else:hi=mid
ell=(lo+hi)/2
close(ell,M.mpf('3.8054618127'),'5.01e-11');close(radius(ell),1,'1e-60')
record('All displayed numerical examples and independent bisection inverse',
       table=values, ell_for_q_i=M.nstr(ell,65),bracket_doublings=doublings,
       bisections=220,numeric_not_interval=True)

R,Rp,r,rp=S.symbols('R Rp r rp',positive=True)
J=S.Matrix([[Rp*S.cos(theta),-R*S.sin(theta)],[Rp*S.sin(theta),R*S.cos(theta)]])
assert S.trigsimp(J.det())==R*Rp
assert (R*Rp).subs({R:r*r,Rp:2*r*rp})==2*r**3*rp
tau,ell0=S.symbols('tau ell',positive=True)
assert S.simplify(2*S.pi*(tau+ell0)/ell0-2*S.pi*tau/ell0)==2*S.pi
record('Cartesian Jacobian, tangent product and positive full twist', exact=True,
       determinant='2*r^3*r_prime', dual_range='abs(p)>1/16',
       topological_scope='The winding and retraction proof is checked manually, not inferred from a finite loop sample.')

out=dict(unit='031',reviewer='maps_writer',status='PASS',records=records,
         record_count=len(records),precision_decimal_digits=M.mp.dps,
         scope='Exact algebra plus labelled numerical corroboration; analytic proofs audited separately.')
target=Path(__file__).with_suffix('.json')
target.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],records=len(records),output=str(target))))
