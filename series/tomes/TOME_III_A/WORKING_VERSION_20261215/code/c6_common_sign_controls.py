"""Exact finite controls for the common-sign statement.

Written directly from the defining matrices. The word patterns below
test necessary coefficient conditions; they are not GT realizations.
"""

import json
from pathlib import Path


def mul(a, b):
    return (
        (a[0] * b[0] + a[1] * b[2]) % 3,
        (a[0] * b[1] + a[1] * b[3]) % 3,
        (a[2] * b[0] + a[3] * b[2]) % 3,
        (a[2] * b[1] + a[3] * b[3]) % 3,
    )


def inv(a):
    assert (a[0] * a[3] - a[1] * a[2]) % 3 == 1
    return (a[3], -a[1] % 3, -a[2] % 3, a[0])


I = (1, 0, 0, 1)


def power(a, n):
    if n < 0:
        a, n = inv(a), -n
    ans = I
    while n:
        if n & 1:
            ans = mul(ans, a)
        a, n = mul(a, a), n >> 1
    return ans


def minus(a):
    return tuple(-x % 3 for x in a)


def comm(a, b):
    return mul(mul(a, b), mul(inv(a), inv(b)))


def generated(gens):
    seen, todo = {I}, [I]
    for a in todo:
        for b in gens:
            c = mul(a, b)
            if c not in seen:
                seen.add(c)
                todo.append(c)
    return seen


U = (1, 1, 0, 1)
L = (1, 0, 2, 1)
S = mul(mul(U, L), U)
minus_I = minus(I)
assert power(U, 3) == I and power(S, 2) == minus_I
SL = {(a, b, c, d) for a in range(3) for b in range(3)
      for c in range(3) for d in range(3) if (a * d - b * c) % 3 == 1}
assert generated([U, S]) == SL
Sj = [mul(mul(power(U, j), S), power(U, -j)) for j in range(3)]
Q8 = {I, minus_I, *Sj, *(minus(a) for a in Sj)}
assert len(Q8) == 8 and generated(Sj) == Q8
assert all(mul(a, b) in Q8 for a in Q8 for b in Q8)
assert all(power(a, 2) == minus_I for a in Sj)
assert mul(mul(Sj[0], Sj[1]), Sj[2]) == I
assert all(mul(Sj[j], Sj[(j + 1) % 3]) == minus(Sj[(j + 2) % 3])
           for j in range(3))
assert {comm(a, b) for a in Q8 for b in Q8} == {I, minus_I}
center = {a for a in SL if all(mul(a, b) == mul(b, a) for b in SL)}
assert center == {I, minus_I}
projective_Q8 = {min(a, minus(a)) for a in Q8}
assert len(projective_Q8) == 4
S_powers = [power(S, j) for j in range(4)]
assert {a for a in Q8 if mul(a, S) == mul(S, a)} == set(S_powers)

patterns = []
for k in range(4):
    # Schreier coefficients (2k,-k,-k), possibly a derived correction.
    base = mul(mul(power(Sj[0], 2 * k), power(Sj[1], -k)),
               power(Sj[2], -k))
    for correction in range(2):
        a = mul(base, power(comm(Sj[0], Sj[1]), correction))
        exponent = S_powers.index(a)
        assert exponent % 2 == k % 2
        assert (a in center) == (k % 2 == 0)
        patterns.append({"k_mod_4": k, "derived_correction": correction,
                         "S_exponent_mod_4": exponent, "central": a in center})

# Y_1 Y_2^{-1} lies in F' and has c_0=0, but violates integral symmetry.
bad = mul(Sj[1], inv(Sj[2]))
assert bad == S and bad not in center

result = {
    "scope": "Exact finite groups and coefficient-pattern words, not GT realizations",
    "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
    "modulus": 3,
    "U": U, "L": L, "S": S, "S_j": Sj,
    "SL2_order": len(SL), "quaternion_order": len(Q8),
    "projective_quaternion_order": len(projective_Q8),
    "center": sorted(center), "quaternion_commutators": sorted({I, minus_I}),
    "coefficient_patterns": patterns,
    "negative_control": {"word": "Y_1 Y_2^{-1}",
                         "Schreier_coefficients": [0, 1, -1],
                         "image": bad, "central": False,
                         "reason": "c_0=0 alone does not imply centrality for arbitrary words"},
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"output": str(output), "group_order": len(SL),
                  "quaternion_order": len(Q8), "patterns_checked": len(patterns),
                  "negative_control_detected": True}))
