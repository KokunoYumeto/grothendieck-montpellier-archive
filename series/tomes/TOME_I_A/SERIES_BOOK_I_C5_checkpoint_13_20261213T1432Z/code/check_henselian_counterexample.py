"""Exact finite controls for the independently reconstructed monomial example.

The exhaustive spectrum argument is a proof in the research record. These
checks test its formulas and controls; they do not certify an infinite family.
All arithmetic is rational. The polynomial implementation is independent of
the closed-form valuations against which it is compared.
"""
from fractions import Fraction as Q
from math import comb, gcd
from pathlib import Path
from datetime import datetime, timezone
import json

ROOT = Path(__file__).resolve().parents[1]

def initial(poly, t):
    weights = {m: Q(m[0])*t+m[1] for m,c in poly.items() if c}
    v = min(weights.values())
    return v, {m:Q(poly[m]) for m,w in weights.items() if w == v}

def value(numerator, denominator, t):
    return initial(numerator,t)[0] - initial(denominator,t)[0]

def constant_residue(numerator, denominator, t):
    vp, ip = initial(numerator,t)
    vq, iq = initial(denominator,t)
    if vp > vq:
        return Q(0)
    if vp < vq:
        return "outside valuation ring"
    if set(ip) != set(iq):
        return "nonconstant"
    ratios = {ip[m]/iq[m] for m in ip}
    return ratios.pop() if len(ratios) == 1 else "nonconstant"

weights = sorted({Q(a,b) for a in range(1,25) for b in range(1,25)})
one = {(0,0):1}
x = {(1,0):1}
y = {(0,1):1}
x_plus_y = {(1,0):1,(0,1):1}
checks = 0
for t in weights:
    assert value(x, x_plus_y, t) == max(t-1,0)
    assert value(y, x_plus_y, t) == max(1-t,0)
    assert min(value(x,x_plus_y,t),value(y,x_plus_y,t)) == 0
    expected_x = "nonconstant" if t == 1 else Q(1) if t < 1 else Q(0)
    assert constant_residue(x,x_plus_y,t) == expected_x
    checks += 4

# Failure control: intersection of valuation rings is larger than intersection
# of their constant-residue pullbacks.
assert all(value(x,x_plus_y,t) >= 0 for t in weights)
assert constant_residue(x,x_plus_y,Q(1)) == "nonconstant"

# Almost integrality witness: xy*(x/(x+y))^n has strictly positive value at
# every positive real weight by the accompanying closed-form proof. Test all
# coefficients from binomial expansion against that closed expression.
for n in range(65):
    denominator = {(j,n-j):comb(n,j) for j in range(n+1)}
    numerator = {(n+1,1):1}
    for t in weights:
        v = value(numerator,denominator,t)
        assert v == t+1+n*max(t-1,0)
        assert v > 0
        assert constant_residue(numerator,denominator,t) == 0
        checks += 3

# Omission control: removing a slope a/b admits u=y^a/(x^b+y^a).
# At each other slope u has residue 0 or 1; at a/b the residue is nonconstant.
# Both u and 1-u are nonunits in the omitted-slope intersection, so that ring
# is nonlocal. The finite calculations are backed by a three-region identity.
omissions=[]
for a,b in [(1,1),(1,2),(2,1),(2,3),(3,2),(5,7)]:
    assert gcd(a,b)==1
    slope=Q(a,b)
    denominator={(b,0):1,(0,a):1}
    numerator={(0,a):1}
    complement={(b,0):1}
    assert constant_residue(numerator,denominator,slope) == "nonconstant"
    for t in weights:
        expected = "nonconstant" if t==slope else Q(0) if b*t<a else Q(1)
        assert constant_residue(numerator,denominator,t)==expected
        assert value(numerator,denominator,t)==max(a-b*t,0)
        assert value(complement,denominator,t)==max(b*t-a,0)
        checks += 3
    assert constant_residue(numerator,denominator,slope/2)==0
    assert constant_residue(complement,denominator,slope*2)==0
    omissions.append(str(slope))

# Exact squared comparisons avoid floating point sqrt(2) in Nagata's endpoints.
assert Q(2)**2 > 2
assert Q(7,4)**2 > 2
assert Q(1)**2 < 2
assert Q(7,8)**2 < 2
assert Q(8,4)-Q(7,4)==Q(1,4)

out={
    "recorded_at_utc":datetime.now(timezone.utc).isoformat(),
    "worker":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/inventory_continue",
    "method":"Independent exact polynomial minima and initial forms, compared with closed-form piecewise-linear identities",
    "rational_weight_count":len(weights),
    "individual_assertion_batches":checks,
    "powers_checked":"0 through 64",
    "omitted_slopes_checked":omissions,
    "outcome":"pass",
    "positive_control":"xy*z^n has positive value and zero residue at every tested weight",
    "failure_controls":["z=x/(x+y) belongs to every tested valuation ring but not to its constant-residue pullback at equal weights","Omitting one rational slope admits u and 1-u as nonunits whose sum is 1"],
    "scope_limit":"Finite exact controls supplement the written all-positive-real-weight proof; no claim of a formal proof or exhaustive rational-function enumeration",
}
target=ROOT/"records/HENSELIAN_B_COMPUTATION.json"
target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(out,ensure_ascii=False,indent=2))
