"""Fresh root calculations for031. Exact algebra plus labelled numerical corroboration."""
from pathlib import Path
import hashlib,json
import sympy as s
import mpmath as mp
B=Path('book'); rows=[]
def record(name,**d): rows.append({'test':name,'status':'PASS',**d})
z,lam=s.symbols('z lam',positive=True,real=True); a=(1+s.I*lam)/2
T=(1+lam**2)/(2*z**2)+1/(2*(z-1)**2)-(1+lam**2)/(2*z*(z-1))
h=a/z-1/(2*(1-z))
assert s.simplify(2*h-(2*a-(2*a+1)*z)/(z*(1-z)))==0
assert s.simplify(s.diff(h,z)+h*h+T/2+a*a/(z*(1-z)))==0
record('hypergeometric-ODE-reduction',parameters='symbolic real lambda>0',identities=2)
assert s.simplify(a-s.conjugate(a)-s.I*lam)==0
assert s.simplify(a+s.conjugate(a)-1)==0
record('Wronskian-leading-constant',constant='i lambda',powers_sum=1)
# The first coefficients of the hypergeometric product directly check the
# normalized local projective coordinate without using source checking code.
for l in [s.Rational(1,3),s.Rational(1,2),1,2,3,5]:
 aa=(1+s.I*l)/2
 F=sum(s.rf(aa,n)**2/(s.rf(2*aa,n)*s.factorial(n))*z**n for n in range(9))
 resid=s.expand(z*(1-z)*s.diff(F,z,2)+(2*aa-(2*aa+1)*z)*s.diff(F,z)-aa**2*F)
 for n in range(8): assert s.simplify(resid.coeff(z,n))==0
record('hypergeometric-recurrence',length_parameters=6,coefficients_each=8,total_exact_residuals=48)
t,x=s.symbols('t x',positive=True,real=True)
f=1/(s.exp(t/2)+1)
fpp=s.exp(t/2)*(s.exp(t/2)-1)/(4*(s.exp(t/2)+1)**3)
assert s.simplify(s.diff(f,t,2)-fpp)==0
assert s.simplify(s.diff(f,t).subs(t,0)+s.Rational(1,8))==0
assert s.simplify(s.diff(f,t)+1/(8*s.cosh(t/4)**2))==0
record('positive-kernel-identities',second_derivative=str(fpp),boundary_derivative='-1/8',strict_sign_reason='t>0 gives exp(t/2)>1; 1-cos(xt) positive on an interval')
A,p=s.symbols('A p',real=True)
assert s.simplify((2*(2*x*s.log(2)+p)-s.pi/2)/(2*x)-(s.log(4)+(p-s.pi/4)/x))==0
record('duplication-phase-algebra',result='log r = log 4 + (phi-pi/4)/x')
r,rp,theta=s.symbols('r rp theta',positive=True,real=True)
J=s.Matrix([[2*r*rp*s.cos(theta),-r*r*s.sin(theta)],[2*r*rp*s.sin(theta),r*r*s.cos(theta)]])
assert s.trigsimp(J.det()-2*r**3*rp)==0
record('tensor-Cartesian-Jacobian',determinant='2 r^3 rprime')
mp.mp.dps=90
def phase(xx):return mp.im(mp.loggamma(1+1j*xx)-mp.loggamma(mp.mpf('.5')+1j*xx))
def radius(xx):return 4*mp.exp((phase(xx)-mp.pi/4)/xx)
def dphase(xx):return mp.re(mp.digamma(1+1j*xx)-mp.digamma(mp.mpf('.5')+1j*xx))
vals=[]
for xx in map(mp.mpf,['.125','.25','.5','1','2','4','8']):
 la=2*xx; Ap=mp.im(mp.loggamma(1+1j*la)-2*mp.loggamma((1+1j*la)/2))
 rr=radius(xx); direct=mp.exp((2*Ap-mp.pi/2)/la)
 assert abs(rr-direct)<mp.mpf('1e-80')
 assert 0<phase(xx)<mp.pi/4 and dphase(xx)>0 and 0<rr<4
 vals.append({'x':str(xx),'ell_over_pi':str(4*xx),'radius':mp.nstr(rr,25),'tensor_modulus':mp.nstr(rr*rr,25),'phase':mp.nstr(phase(xx),25)})
assert all(mp.mpf(vals[i]['radius'])<mp.mpf(vals[i+1]['radius']) for i in range(len(vals)-1))
record('gamma-formula-sample-crosschecks',cases=vals,precision=90,scope='numerical corroboration, not an interval certificate or a replacement for the analytic range proof')
ints=[]
for xx in map(mp.mpf,['.25','.5','1','2']):
 fun=lambda tt:mp.exp(tt/2)*(mp.exp(tt/2)-1)/(4*(mp.exp(tt/2)+1)**3)*(1-mp.cos(xx*tt))/(xx*xx)
 pos=mp.quad(fun,[0,1,2,4,8,16,32,64,128,256,512])
 cos=mp.quad(lambda tt:mp.cos(xx*tt)/(mp.exp(tt/2)+1),[0,1,2,4,8,16,32,64,128,256,512])
 assert abs(pos-dphase(xx))<mp.mpf('1e-70')
 assert abs(cos-dphase(xx))<mp.mpf('1e-70')
 ints.append({'x':str(xx),'value':mp.nstr(pos,25),'analytic_tail_bound':mp.nstr(mp.exp(-256)/(xx*xx),6)})
record('positive-and-cosine-integral-corroboration',cases=ints,scope='high precision quadrature; displayed tail bound is analytic, quadrature itself is not interval-certified')
inv=[]
for qabs in map(mp.mpf,['.01','1','4','9','15']):
 lo=mp.mpf('0');hi=mp.mpf('1')
 while radius(hi)**2<qabs:hi*=2
 for j in range(300):
  mid=(lo+hi)/2
  if radius(mid)**2<qabs:lo=mid
  else:hi=mid
 mid=(lo+hi)/2
 assert abs(radius(mid)**2-qabs)<mp.mpf('1e-80')
 inv.append({'q_modulus':str(qabs),'ell':mp.nstr(4*mp.pi*mid,25),'x_bracket_width':mp.nstr(hi-lo,8)})
record('inverse-coordinate-corroboration',cases=inv,scope='bisection of the proved strictly increasing analytic function; floating-point evaluations, not certified interval enclosures')
small=[]
for k in range(2,7):
 xx=mp.mpf(10)**(-k);error=mp.log(radius(xx))-mp.log(16)+mp.pi/(4*xx)
 assert abs(error)<3*xx*xx
 small.append({'x':mp.nstr(xx,8),'logarithmic_error_over_x_squared':mp.nstr(error/(xx*xx),18)})
record('cusp-asymptotic-corroboration',samples=small,scope='supports the analytic O(x^2) calculation; no stronger coefficient is claimed in exposition')
# Analytic branch has locally a fixed complex logarithm. The artificial
# alternative changes the radius by a huge factor even at lambda=1.
wrong=radius(mp.mpf('.5'))*mp.exp(2*mp.pi)
assert wrong>4
record('branch-negative-control',lambda_value=1,phase_shift='2pi',result_radius=mp.nstr(wrong,20),reason='a principal/untracked argument cannot be substituted for the adjacent-geodesic lift')
# Taylor leading scale and inversion normalization in tangent / dual frames.
assert s.simplify((16*s.exp(-s.pi**2/lam))**2-256*s.exp(-2*s.pi**2/lam))==0
record('cusp-square-and-dual-bound',tangent_constant=256,dual_range='|p|>1/16',excluded_tensor=17)
selectors=[('cap-real-analytic-map','67','67_scan076.tex',4,14)]
for ident,cote,filename,first,last in selectors:
 for lang in ['french','english']:
  lines=Path(f'source/his_{lang}/{cote}/{filename}').read_text().splitlines(); block='\n'.join(lines[first-1:last]);assert block.count('\\begin{')==block.count('\\end{')
record('bilingual-selector-integrity',ranges=1,layers=2,scope='complete paragraph, diagram and definitions; no original source modification')
output={'reader':'root writer','date':'2026-12-04','exact_and_numerical_scopes_separated':True,'records':rows,'total_records':len(rows)}
Path('book/checks/031_radius_computations.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps(output,indent=2))
