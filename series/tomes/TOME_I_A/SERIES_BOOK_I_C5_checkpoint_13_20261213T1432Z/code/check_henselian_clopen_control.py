#!/usr/bin/env python3
"""Exact truncated idempotent controls, independent of the geometric proof."""
from pathlib import Path
from fractions import Fraction
import datetime, hashlib, json

R = Path(__file__).resolve().parents[1]
OUT = R / 'records/HENSELIAN_A_CLOPEN_CONTROL.json'
assert not OUT.exists()
def mul(a,b,n):
    c = [Fraction(0)] * n
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<n: c[i+j] += x*y
    return c
def add(a,b,n): return [a[i]+b[i] for i in range(n)]
def sub(a,b,n): return [a[i]-b[i] for i in range(n)]
def inv(a,n):
    assert a[0]
    b = [Fraction(0)] * n; b[0] = 1/a[0]
    for k in range(1,n): b[k] = -sum(a[i]*b[k-i] for i in range(1,k+1))/a[0]
    return b

checks=[]
for n in range(1,13):
    root = [Fraction(0)] * n
    if n>1: root[1] = -1
    for k in range(2,n): root[k] = sum(root[i]*root[k-i] for i in range(1,k))
    one = [Fraction(1)] + [Fraction(0)]*(n-1)
    t = [Fraction(0)] * n
    if n>1: t[1] = 1
    assert sub(sub(mul(root,root,n),root,n),t,n) == [0]*n
    denom = sub(one,[2*x for x in root],n)
    b = inv(denom,n)
    a = [-x for x in mul(root,b,n)]
    const_error = sub(add(mul(a,a,n),mul(t,mul(b,b,n),n),n),a,n)
    linear_error = sub(add([2*x for x in mul(a,b,n)],mul(b,b,n),n),b,n)
    assert const_error == linear_error == [0]*n
    assert a[0] == 0 and b[0] == 1
    naive_error = t
    assert (naive_error == [0]*n) == (n == 1)
    checks.append({'modulus_power':n,'henselian_lift_idempotent':True,
                   'residue_idempotent':'s','naive_lift_idempotent':n==1,
                   'root_coefficients':[str(x) for x in root]})

obj={'recorded_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
     'algebra':r'\(\mathbf Q[t,s]/(t^N,s^2-s-t)\)',
     'construction':r'\(r^2-r-t=0,\ r\equiv0\pmod t;\ e=(s-r)/(1-2r)\)',
     'tested_orders':checks,
     'negative_control':r'The naive lift \(s\) has \(s^2-s=t\), nonzero for every tested \(N\geq2\). Over \(\mathbf Q[t]_{(t)}\), the connected quadratic algebra has no nontrivial idempotent, although its special fibre has two components. The rational discriminant has a simple zero, so the connectedness argument is mathematical, not inferred from finite truncations.',
     'limits':'Finite exact symbolic control only. Does not certify the geometric theorem, arbitrary rings, an infinite series identity, or any formal proof assistant result.',
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
OUT.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'orders_checked':len(checks),'failed_assertions':0,'receipt_sha256':hashlib.sha256(OUT.read_bytes()).hexdigest()}))
