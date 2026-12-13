#!/usr/bin/env python3
"""Exact finite controls for identities used in the separate infinite proof."""
from pathlib import Path
import datetime, hashlib, json, math
import sympy as S
R=Path(__file__).resolve().parents[1]
out=R/'records/POWER_SERIES_CHAR0_CONTROL.json'
assert not out.exists(), 'Keep earlier controls immutable'
t,u=S.symbols('t u')
checks=[]
for N in range(1,6):
    f=sum(t**math.factorial(j) for j in range(1,N+1))
    for r in range(1,10):
        q=sum(c*t**m[0] for m,c in S.Poly(f,t).terms() if m[0]<r)
        h=S.cancel((f-q)/t**r)
        assert S.denom(h)==1
        assert S.expand(f-q-t**r*h)==0
        assert S.expand(S.diff(f,t)-S.diff(q,t)-r*t**(r-1)*h-t**r*S.diff(h,t))==0
        checks.append({'partial_sum_index':N,'divisibility_exponent':r,'identity_verified':True})
thresholds=[]
for d in range(1,9):
    for e in range(9):
        N=next(n for n in range(2,20) if math.factorial(n+1)>e+d*math.factorial(n))
        assert all(math.factorial(n+1)>e+d*math.factorial(n) for n in range(N,21))
        thresholds.append({'Y_degree':d,'coefficient_degree_bound':e,'first_tested_sufficient_N':N})
inseparable=[]
for p in (2,3,5,7):
    coeff=S.Poly(S.diff(u**p-t,u),u,t, modulus=p)
    assert coeff.is_zero
    assert S.Poly(S.diff(u**p-t,t),u,t,modulus=p).as_expr()==-1 or p==2
    inseparable.append({'p':p,'u_derivative_mod_p':'0','forced_derivative_of_relation_if_delta_t_1':'-1, nonzero'})
obj={'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
     'method':'Exact polynomial arithmetic over the integers/rationals and finite prime fields, from the displayed finite identities.',
     'finite_identity_checks':checks,'degree_gap_controls':thresholds,
     'known_positive_case':'For a polynomial f, finite Leibniz expansion gives df=f\u2032dt in the ordinary polynomial differential module, so the proposed obstruction is zero. The control never treats formal differentiation as ordinary differentiation of an infinite series.',
     'adverse_case':'In characteristic p, a derivation with delta(t)=1 cannot extend across u^p=t; applying it to the relation gives -1. Thus the characteristic-zero extension argument has an essential separability hypothesis.',
     'inseparability_controls':inseparable,
     'negative_polynomial_gap_control':'The partial sums of a polynomial eventually coincide. They cannot supply infinitely many distinct roots; a degree-gap calculation alone does not establish transcendence.',
     'limits':'These finite controls establish neither transcendence of the infinite series nor nonzero ordinary Kähler differential, projectivity obstruction, or universal lifting failure. Those are proved in the frozen argument and checked separately.',
     'formal_verification':False}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'identity_checks':len(checks),'degree_gap_controls':len(thresholds),'inseparable_controls':len(inseparable),'receipt_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}))
