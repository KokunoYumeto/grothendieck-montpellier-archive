"""Check the explicit odd Frobenius derivation for E times P1 over Q."""
from pathlib import Path
from datetime import datetime, timezone
import json
import hashlib
import sympy as sp

R = Path(__file__).resolve().parents[1]
basis = list(range(8))  # bits u,v,t; u,v exterior odd, t even with t^2=0.


def parity(a):
    return ((a & 1) != 0) ^ ((a & 2) != 0)


def mul(a, b):
    if a & b:
        return (0, 0)
    return (a | b, -1 if a & 2 and b & 1 else 1)


def prod(x, y):
    out = sp.zeros(8, 1)
    for a in basis:
        for b in basis:
            i, c = mul(a, b)
            out[i] += x[a] * y[b] * c
    return out


unit_vectors = [sp.eye(8)[:, i] for i in basis]
D = sp.zeros(8)
D[4, 2] = 1      # D(v)=t
D[5, 3] = -1     # D(uv)=-ut
P = sp.diag(*(1 if not parity(a) else -1 for a in basis))
trace = sp.zeros(1, 8)
trace[0, 7] = 1
gram = sp.zeros(8)
for a in basis:
    for b in basis:
        i, c = mul(a, b)
        gram[a, b] = c if i == 7 else 0
coevaluation = sp.Matrix(list(gram.inv()))
checks = []
for a in basis:
    for b in basis:
        x, y = unit_vectors[a], unit_vectors[b]
        lhs = D * prod(x, y)
        rhs = prod(D * x, y) + (-1 if parity(a) else 1) * prod(x, D * y)
        assert lhs == rhs
checks.append({'test': 'odd derivation identity on all ordered basis products', 'cases': 64, 'passed': True})
for name, z in [('unit', D * unit_vectors[0]), ('mark', D * unit_vectors[7]),
                ('trace', trace * D), ('square', D * D),
                ('coevaluation', (sp.kronecker_product(D, sp.eye(8)) +
                                    sp.kronecker_product(P, D)) * coevaluation)]:
    assert z == sp.zeros(*z.shape), name
    checks.append({'test': name + ' compatibility', 'passed': True})
assert P * D == -D * P
assert P * D != D * P
checks.append({'test': 'parity anticommutes and fails to commute with the nonzero odd derivation', 'passed': True})
wrong_sign = D.copy()
wrong_sign[5, 3] = 1
bad_rhs = prod(wrong_sign * unit_vectors[1], unit_vectors[2]) - prod(unit_vectors[1], wrong_sign * unit_vectors[2])
bad_constant = sp.zeros(8)
bad_constant[0, 2] = 1
bad_constant[1, 3] = -1
bad_constant[4, 6] = 1
bad_constant[5, 7] = -1
negative = [
    {'test': 'unsigned derivation on uv', 'rejected': wrong_sign * prod(unit_vectors[1], unit_vectors[2]) != bad_rhs},
    {'test': 'D(v)=1 preserves the marked top class', 'rejected': bad_constant * unit_vectors[7] != sp.zeros(8, 1)},
    {'test': 'parity belongs to the commutant of all marked-Frobenius automorphisms', 'rejected': P * D != D * P},
]
assert all(x['rejected'] for x in negative)
out = {'at_utc': datetime.now(timezone.utc).isoformat(),
       'actor': 'TOME_II_B/root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
       'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
       'ring': 'Lambda_Q(u,v) tensor Q[t]/(t^2), trace coefficient of uvt, mark uvt',
       'positive': checks, 'negative': negative,
       'limits': 'Exact algebraic decisive-step calculation. The realization by E times P1 and its algebraic parity are mathematical inputs, not computed Chow groups.'}
(R / 'records/CH03_PARITY_DERIVATION_CONTROL.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
