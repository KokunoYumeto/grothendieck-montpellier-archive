"""Finite algebra for common-sign conjugation; no GT realizations are inferred."""

import json
from pathlib import Path


def mm(a, b):
    return tuple(sum(a[2*i+k] * b[2*k+j] for k in range(2)) % 3
                 for i in range(2) for j in range(2))


I = (1, 0, 0, 1)


def inverse(a):
    det = (a[0]*a[3] - a[1]*a[2]) % 3
    di = pow(det, -1, 3)
    return tuple(di*x % 3 for x in (a[3], -a[1], -a[2], a[0]))


def exponent(a, n):
    if n < 0:
        return exponent(inverse(a), -n)
    r = I
    for _ in range(n):
        r = mm(r, a)
    return r


def conjugate(a, b):
    return mm(mm(a, b), inverse(a))


def tr(a):
    return (a[0] + a[3]) % 3


U = (1, 1, 0, 1)
L = (1, 0, 2, 1)
S = mm(mm(U, L), U)
P = (2, 0, 0, 1)
Sj = [conjugate(exponent(U, j), S) for j in range(3)]
Q8 = {I, (2, 0, 0, 2), *Sj,
      *(tuple(-x % 3 for x in a) for a in Sj)}
SL = {(a,b,c,d) for a in range(3) for b in range(3)
      for c in range(3) for d in range(3) if (a*d-b*c) % 3 == 1}
assert len(SL) == 24 and len(Q8) == 8
assert exponent(U, 3) == exponent(mm(U, S), 3) == I
assert conjugate(P, U) == inverse(U)
assert conjugate(P, S) == inverse(S)

rows = []
admissible_count = 0
covariance_count = 0
missing_inner_correction_failures = 0
for alpha in [1, -1]:
    for beta in [1, -1]:
        target = exponent(mm(U, S), alpha)
        target_class = {conjugate(a, target) for a in SL}
        for C in sorted(Q8):
            S_image = conjugate(inverse(C), S)
            t = 1 if S_image == S else -1
            assert S_image == exponent(S, t)
            boundary = mm(exponent(U, alpha),
                          conjugate(inverse(C), exponent(S, beta)))
            trace_condition = tr(boundary) == tr(target)
            finite_peripheral_condition = boundary in target_class
            assert trace_condition == finite_peripheral_condition == (t == alpha*beta)
            if not finite_peripheral_condition:
                continue
            admissible_count += 1
            assert conjugate(inverse(C), exponent(S, beta)) == exponent(S, alpha)
            for m in range(4):
                induced = conjugate(C, exponent(S, alpha*m))
                assert induced == exponent(S, beta*m)
                covariance_count += 1
                if exponent(S, alpha*m) != exponent(S, beta*m):
                    missing_inner_correction_failures += 1
            rows.append({"lambda_mod_3_sign": alpha, "lambda_mod_4_sign": beta,
                         "C": C, "conjugation_sign_t": t})

assert admissible_count == 16 and covariance_count == 64
assert missing_inner_correction_failures == 16
result = {
    "scope": "All finite data satisfying the peripheral condition; not assertions of GT realization",
    "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
    "U": U, "S": S, "P": P,
    "U_order": 3, "S_order": 4, "US_order": 3,
    "data_examined": 32, "finite_peripheral_data": admissible_count,
    "conjugation_checks": covariance_count,
    "negative_control_missing_inner_correction_failures": missing_inner_correction_failures,
    "admissible_data": rows,
}
out = Path(__file__).with_suffix('.json')
out.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({"output": str(out), "finite_peripheral_data": admissible_count,
                  "conjugation_checks": covariance_count,
                  "missing_inner_correction_detected": missing_inner_correction_failures}))
