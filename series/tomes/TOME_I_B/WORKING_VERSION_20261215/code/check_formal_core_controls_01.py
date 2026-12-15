#!/usr/bin/env python3
"""Exact finite controls for the one-dimensional formal-group audit.

These are rational-arithmetic examples, not a formal verification or an
all-orders proof. The source-aware mathematical proof review is separate.
"""
from datetime import datetime, timezone
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import hashlib
import json

OUT = Path(__file__).resolve().parent.parent / 'records/FORMAL_CORE_CONTROLS_01.json'

def vp(n, p):
    if n == 0:
        return None
    n = abs(n)
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out

def vq(a, p):
    return None if a == 0 else vp(a.numerator, p) - vp(a.denominator, p)

def vf(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total

def eh(n, p, h):
    total, j, denominator = 0, 1, p
    while denominator <= n:
        if j % h:
            total += n // denominator
        denominator *= p
        j += 1
    return total

def ceil(a):
    return -((-a.numerator) // a.denominator)

def poly_mul(a, b, degree):
    out = [F(0)] * (degree + 1)
    for i, x in enumerate(a[:degree+1]):
        if x:
            for j, y in enumerate(b[:degree-i+1]):
                if y:
                    out[i+j] += x*y
    return out

def logarithm(p, q, degree):
    # Solve L(pT+T^q)=pL(T), with L'(0)=1, coefficient by coefficient.
    a = [F(0)] * (degree+1)
    a[1] = F(1)
    for n in range(2, degree+1):
        rhs = F(int(n == q))
        for k in range(2, n):
            if (n-k) % (q-1) == 0:
                j = (n-k)//(q-1)
                if j <= k:
                    rhs += a[k]*comb(k,j)*p**(k-j)
        a[n] = rhs/F(p-p**n)
    return a

def exp_power_coefficient(log, n, m):
    # Lagrange inversion: [z^n] E(z)^m = m/n [t^(n-m)] (t/L(t))^n.
    if m == 0:
        return F(int(n == 0))
    if m > n:
        return F(0)
    degree = n-m
    h = list(log[1:degree+2])
    h[0] -= 1
    term = [F(1)] + [F(0)]*degree
    total = term[degree]
    for k in range(1, degree+1):
        term = poly_mul(term, h, degree)
        total += (-1)**k*comb(n+k-1,k)*term[degree]
    return F(m,n)*total

def residue(a,p):
    assert a.denominator % p
    return a.numerator * pow(a.denominator,-1,p) % p

def main():
    if OUT.exists():
        raise SystemExit('Refusing to overwrite the frozen finite-control receipt.')
    started = datetime.now(timezone.utc).isoformat()
    factorial_checks = 0
    bk_checks = 0
    recursion_checks = 0
    for p in (2,3,5,7):
        for h in (1,2,3,4):
            q = p**h
            slope = F(1,p-1)-F(1,q-1)
            B = (q-1)//(p-1)-1
            b=[]
            for n in range(1001):
                f = vf(n,p)
                assert f == vp(factorial(n),p)
                factorial_checks += 1
                bound = max(eh(n,p,h),ceil(slope*n-(h-1)),0)
                assert bound >= 0
                b.append(f if n<q else B+min(b[n-q+1],1+b[n-q]))
                assert b[n] >= ceil(slope*n-(h-1))
                if h == 2:
                    assert b[n] == bound == max(0,ceil(slope*n)-1)
                recursion_checks += 1
                for e in range(1,p+3):
                    simple = F(n,p-1)-F(n,e*(q-1))-h+F(1,e)
                    full = simple+(n//q)*(F(1,e)-F(1,p-1)+F(1,e*(q-1)))+vf(n//q,p)
                    assert f >= full
                    assert (f == full) == (e == h == 1 or n%q == q-1)
                    if e <= p-1 or n<q:
                        assert f >= simple
                        assert (f == simple) == (n == q-1 or (e == h == 1 and n<p))
                    bk_checks += 1
    derivative_cases=[]
    for p,h,max_n in [(2,1,18),(3,1,18),(2,2,32),(3,2,27),(2,3,32)]:
        q=p**h
        log=logarithm(p,q,max_n)
        slope=F(1,p-1)-F(1,q-1)
        count=0
        sharp=[]
        for n in range(1,max_n+1):
            target=max(eh(n,p,h),ceil(slope*n-(h-1)),0)
            for m in range(1,n+1):
                value=factorial(n)*exp_power_coefficient(log,n,m)
                valuation=vq(value,p)
                assert valuation is None or valuation >= target
                count+=1
            j=0
            while p**j<n:j+=1
            if p**j==n:
                r,s=divmod(j,h)
                m=p**s
                value=factorial(n)*exp_power_coefficient(log,n,m)
                assert vq(value,p)==eh(n,p,h)
                unit_m=factorial(m)//p**vf(m,p)
                unit_q=factorial(q)//p**vf(q,p)
                expected=unit_m*pow(-unit_q,m*(q**r-1)//(q-1),p)%p
                actual=residue(value/p**eh(n,p,h),p)
                assert actual==expected
                sharp.append({'n':n,'m':m,'valuation':vq(value,p),'normalized_residue':actual})
        derivative_cases.append({'p':p,'h':h,'max_n':max_n,'evaluations':count,'sharp_power_cases':sharp})
    controls={
        'known_additive': 'For the additive law, D^n(t^n)(0)=n!; identity used exactly.',
        'known_multiplicative': 'For D=(1+t)d/dt, D^n(1+t)=1+t for every n; height-one positive divisibility must fail.',
        'must_fail_unqualified_katz': {'p':2,'h':2,'n':3,'factorial_valuation':1,'incorrect_all_function_bound':2,'failed_as_required':True},
        'must_fail_bk_without_e_restriction': {'p':2,'h':1,'e':3,'i':3,'factorial_valuation':1,'incorrect_lower_bound':'4/3','failed_as_required':True},
        'must_fail_ramified_height_only': 'Lubin-Tate Proposition1.1 permits the first coefficient varpi: v_p(D^p t(0))=1/e<1 for e>1. Existence is a human theorem, not certified by this finite program.'
    }
    assert vf(3,2)<F(3*2,4-1).__floor__()
    assert vf(3,2)<F(4,3)
    result={'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
            'worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B',
            'status':'PASS finite exact controls; no all-orders or Lean certificate',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'factorial_formula_cases':factorial_checks,'BK_inequality_cases':bk_checks,
            'recursion_cases':recursion_checks,'derivative_cases':derivative_cases,'controls':controls}
    OUT.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:result[k] for k in ['status','finished_at_utc','factorial_formula_cases','BK_inequality_cases','recursion_cases']},indent=2))

if __name__ == '__main__':main()
