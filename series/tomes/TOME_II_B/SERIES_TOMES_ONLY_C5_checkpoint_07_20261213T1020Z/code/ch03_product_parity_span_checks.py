#!/usr/bin/env python3
"""Complementary exact span and odd-scalar controls for the product example.

Post-comparison exposed referee calculation.  The root's separate program
checks the derivation on all 64 products; this program does not repeat that
test.  It checks the degree-zero span and the two scalar-extension signs.
"""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import sympy as sp

# Basis 1,u,v,uv,t,ut,vt,uvt.  These are diagonal action vectors.
identity = sp.ones(8, 1)
bottom = sp.zeros(8, 1)
bottom[0] = 1
top = sp.zeros(8, 1)
top[7] = 1
parity = sp.Matrix([1, -1, -1, 1, 1, -1, -1, 1])
span = sp.Matrix.hstack(identity, bottom, top)
augmented = sp.Matrix.hstack(span, parity)

# Tiny exact exterior extension: masks have generators u,v,epsilon in this
# order; t is central and square-zero.  A basis index is (mask,t exponent).
def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
        if not out[k]:
            del out[k]
    return out
def scale(c, a):
    return {k: c*v for k, v in a.items() if c*v}
def mul(a, b):
    out = {}
    for (m, j), x in a.items():
        for (n, k), y in b.items():
            if m & n or j+k > 1:
                continue
            inversions = sum(1 for i in range(3) for h in range(3)
                             if i > h and (m >> i) & 1 and (n >> h) & 1)
            z = x*y*(-1 if inversions % 2 else 1)
            out = add(out, {(m | n, j+k): z})
    return out
def degree(index):
    m, j = index
    return (m & 1) + ((m >> 1) & 1) - ((m >> 2) & 1) + 2*j
one, u, v, epsilon, t = [{index: 1} for index in [(0,0),(1,0),(2,0),(4,0),(0,1)]]
def P(a, total=False):
    out = {}
    for (m, j), c in a.items():
        odd = (m & 1) + ((m >> 1) & 1)
        if total:
            odd += (m >> 2) & 1
        out[(m, j)] = c*(-1 if odd % 2 else 1)
    return out

uv, ut = mul(u, v), mul(u, t)
Fv = add(v, mul(epsilon, t))
Fuv = add(uv, scale(-1, mul(epsilon, ut)))
PFv = P(Fv)
FPv = scale(-1, Fv)
checks = []
def positive(name, condition):
    checks.append({"name": name, "kind": "positive", "passed": bool(condition)})
def negative(name, false_claim):
    checks.append({"name": name, "kind": "negative_control", "passed": not bool(false_claim)})

positive("identity_and_endpoint_span_has_rank_3", span.rank() == 3)
positive("adjoining_parity_has_rank_4", augmented.rank() == 4)
positive("epsilon_has_degree_minus_1_and_Fv_is_degree_1", degree((4,0)) == -1 and all(degree(k) == 1 for k in Fv))
positive("odd_epsilon_sign_makes_F_multiplicative_on_uv", mul(u, Fv) == Fuv)
positive("scalar_extended_parity_fixes_epsilon", P(epsilon) == epsilon)
positive("commutator_is_twice_epsilon_t", add(PFv, scale(-1, FPv)) == scale(2, mul(epsilon, t)))
positive("total_parity_commutes_on_the_witness_but_is_not_scalar_linear",
         P(Fv, total=True) == FPv and P(epsilon, total=True) != mul(epsilon, P(one, total=True)))
negative("parity_is_in_the_three_dimensional_span", augmented.rank() == span.rank())
negative("epsilon_can_be_moved_past_u_without_its_sign", mul(epsilon, u) == mul(u, epsilon))
negative("total_parity_is_the_scalar_extension_of_original_parity", P(epsilon, total=True) == P(epsilon))

assert all(c["passed"] for c in checks), checks
out = {
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "model": "Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
    "provenance": "Exposed mathematical referee after the root prose and canonical product proof were read",
    "code_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "basis": ["1", "u", "v", "uv", "t", "ut", "vt", "uvt"],
    "span_rank": int(span.rank()),
    "span_with_parity_rank": int(augmented.rank()),
    "positive_count": sum(c["kind"] == "positive" for c in checks),
    "negative_count": sum(c["kind"] == "negative_control" for c in checks),
    "all_passed": all(c["passed"] for c in checks),
    "checks": checks,
    "limits": "Exact rational linear algebra and a graded scalar-extension witness; not a computation of geometric Chow groups. The separate root control supplies the complete derivation/Frobenius checks.",
}
destination = Path(__file__).resolve().parents[1] / "records/CH03_PRODUCT_PARITY_SPAN_CHECKS.json"
destination.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({k: out[k] for k in ["span_rank", "span_with_parity_rank", "positive_count", "negative_count", "all_passed"]}))
