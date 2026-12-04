#!/usr/bin/env python3
"""Reproduce finite algebra and illustrative numerics in the surgery chapter.

These are checks of displayed identities, not a proof-assistant verification
of inverse grafting, the radius-domain theorem, or the nonlinear PDE argument.
Run from the deliverable root with: python code/surgery_checks.py
Outputs are deterministic JSON and a scientific plot, with no network access.
"""
from pathlib import Path
from fractions import Fraction
import json
import sympy as sp
import mpmath as mp


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "records" / "surgery"
FIG = ROOT / "figures"
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)
checks = []


def zero(name, expr):
    value = sp.factor(sp.trigsimp(expr))
    if value != 0:
        raise AssertionError((name, value))
    checks.append({"name": name, "method": "exact symbolic algebra", "passed": True})


z, b, c, A, A1, Ai = sp.symbols("z b c A A1 Ai")
w = z + b*z**2 + c*z**3
sw = sp.diff(w,z,3)/sp.diff(w,z) - sp.Rational(3,2)*(sp.diff(w,z,2)/sp.diff(w,z))**2
connection = sw + A*(sp.diff(w,z)/w)**2
series = sp.series(connection,z,0,1).removeO().expand()
zero("cap simple pole", series.coeff(z,-1)-2*A*b)
zero("cap constant term", series.coeff(z,0)-((4*A+6)*c-(A+6)*b*b))
bcap = (A+A1-Ai)/(2*A)
ccap = (A+2*A1-Ai+(A+6)*bcap*bcap)/(4*A+6)
zero("three-puncture cap simple pole", 2*A*bcap-(A+A1-Ai))
zero("three-puncture cap constant", (4*A+6)*ccap-(A+6)*bcap*bcap-(A+2*A1-Ai))
assert bcap.subs({A:1,A1:1,Ai:1}) == sp.Rational(1,2)
assert bcap.subs({A:1,A1:sp.Rational(5,2),Ai:1}) == sp.Rational(5,4)

m = sp.symbols("m")
zero("sextic zero coefficient", m*(m-1)/2-sp.Rational(5,8)*m*m+m*(m+4)/8)

t,a1,a2,b1,b2 = sp.symbols("t a1 a2 b1 b2")
q = 2*a1*a1-b1
B3 = q*t**3
B2 = -a1*t**2-3*a2*q*t**3
Aone = (b2-a2*a2)*t**2
Bone = t+2*a1*a2*t*t+((6*a2*a2-3*b2)*q+(b2-a2*a2)*(b1-a1*a1))*t**3
Azero = a2*t+a1*(4*a2*a2-3*b2)*t*t
zero("plumbing cubic matching", B3-q*t**3)
zero("plumbing quadratic matching", B2+3*a2*B3+a1*t*t)
zero("plumbing linear matching", Bone+2*a2*B2+3*b2*B3-t-t*(b1-a1*a1)*Aone)
zero("plumbing constant matching through degree two",
     sp.series(Azero+a1*Aone-a2*Bone-(2*b2-a2*a2)*B2,t,0,3).removeO())
numer = Bone+B2+B3
denom = 1+Azero+Aone
ratio = sp.series(numer/denom,t,0,4).removeO().subs({a1:sp.Rational(1,2),a2:sp.Rational(1,2)}).expand()
cubic = sp.Rational(9,16)-sp.Rational(5,4)*(b1+b2)+4*b1*b2
zero("cross-ratio quadratic", ratio.coeff(t,2)+sp.Rational(1,2))
zero("cross-ratio cubic", ratio.coeff(t,3)-cubic)
l1,l2 = sp.symbols("lambda1 lambda2")
beta1 = sp.Rational(5,16)+1/(16*(l1*l1+4))
beta2 = sp.Rational(5,16)+1/(16*(l2*l2+4))
canonical = sp.Rational(11,64)+1/(64*(l1*l1+4)*(l2*l2+4))
zero("canonical cubic specialization", cubic.subs({b1:beta1,b2:beta2})-canonical)
assert canonical.subs({l1:1,l2:1}) == sp.Rational(69,400)

tt,kk = sp.symbols("t k", real=True)
mode = sp.exp(-kk*tt)*(kk-sp.tan(tt))
zero("exact hyperbolic collar mode", sp.diff(mode,tt,2)-(kk*kk+2/sp.cos(tt)**2)*mode)
zero("collar mode boundary value", mode.subs(tt,0)-kk)
zero("collar mode boundary derivative", sp.diff(mode,tt).subs(tt,0)+(kk*kk+1))

error1 = Fraction(100000003,10**10)
error2 = Fraction(10000000750000027,8*10**28)
assert error1 < Fraction(11,1000)
assert error2 < Fraction(1,10**12)
assert 1-error1-error2 > Fraction(98,100)
assert -4000+2*Fraction(45002,25)+1 == -Fraction(9971,25)
checks.append({"name":"fixed collar rational error budget",
               "method":"exact rational arithmetic","passed":True,
               "normal_margin":str(1-error1-error2),
               "interior_L_bound":str(-Fraction(9971,25))})

mp.mp.dps = 60


def radius(length):
    xi = mp.mpf(length)/(4*mp.pi)
    phase = mp.im(mp.loggamma(1+1j*xi)-mp.loggamma(mp.mpf("0.5")+1j*xi))
    return 4*mp.exp((phase-mp.pi/4)/xi)


def rlambda(lam):
    return radius(2*mp.pi*lam)


rho = rlambda(1)**2
bunequal = mp.findroot(lambda x: rlambda(2)*rlambda(x)-rho,(mp.mpf(".5"),mp.mpf(".9")))
c0 = mp.mpf(69)/400
c1 = mp.mpf(11)/64+1/(64*8*(bunequal*bunequal+4))
assert 0 < bunequal < 1 and c1 < c0
samples = []
for ell in [mp.mpf(".5"),1,2,4,8,16,32,64]:
    rv = radius(ell)
    derivative = mp.diff(radius,ell)
    assert 0 < rv < 4 and derivative > 0
    samples.append({"length":str(ell),"radius":mp.nstr(rv,30),
                    "derivative":mp.nstr(derivative,30)})
checks.append({"name":"gamma radius and unbalanced fiber illustration",
              "method":"60-digit numerical evaluation; not a global proof",
              "passed":True,"rho":mp.nstr(rho,40),"unequal_b":mp.nstr(bunequal,40),
              "cubic_balanced":mp.nstr(c0,40),"cubic_unbalanced":mp.nstr(c1,40),
              "samples":samples})

payload = {"date":"2026-12-03","script":"code/surgery_checks.py",
           "scope":"Finite symbolic and rational checks; illustrative high-precision samples. No formal certification of the analytic theorems.",
           "checks":checks,"passed":len(checks)}
(OUT/"COMPUTATION_RESULTS.json").write_text(json.dumps(payload,indent=2)+"\n")

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,
                    "axes.spines.top":False,"axes.spines.right":False})
lam = np.geomspace(.08,12,240)
rad = np.array([float(rlambda(v)) for v in lam])
fig, ax = plt.subplots(1,2,figsize=(10,3.8),layout="constrained")
ax[0].plot(lam,rad,color="#155b80",lw=2)
ax[0].axhline(4,color="#a75526",ls="--",lw=1.2,label="Strebel limit 4")
ax[0].set(xlabel=r"Boundary length $\ell/(2\pi)$",ylabel="Full cap radius",
          ylim=(0,4.35),title="Finite length never reaches the slit disk")
ax[0].legend(frameon=False,loc="lower right")
angle=np.linspace(0,2*np.pi,400)
ax[1].fill(16*np.cos(angle),16*np.sin(angle),color="#e8f2f6")
ax[1].plot(16*np.cos(angle),16*np.sin(angle),ls="--",color="#a75526",lw=1.2)
for v in [.5,1,2,4]:
    rr=float(rlambda(v)**2)
    ax[1].plot(rr*np.cos(angle),rr*np.sin(angle),color="#155b80",alpha=.7,lw=.8)
ax[1].plot(0,0,"o",markerfacecolor="white",markeredgecolor="#155b80",ms=5)
ax[1].set(xlabel=r"$\operatorname{Re}q$",ylabel=r"$\operatorname{Im}q$",
          title=r"Exact tensor image: $0<|q|<16$",aspect="equal",
          xlim=(-18,18),ylim=(-18,18))
for ext in ["pdf","png"]:
    fig.savefig(FIG/f"surgery_radius.{ext}",dpi=180)
print(json.dumps({"passed":len(checks),"unequal_b":mp.nstr(bunequal,18),
                  "report":str(OUT/"COMPUTATION_RESULTS.json"),
                  "figure":str(FIG/"surgery_radius.pdf")}))
