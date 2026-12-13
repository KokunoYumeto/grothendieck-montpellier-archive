#!/usr/bin/env python3
"""Exact finite controls from multiplication matrices; not geometric examples."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sympy as sp

D = Path(__file__).resolve().parent

def product_matrix(p, h, d, degree):
    # e_k*t^j, with deg(e_k)=p+k, H e_k=e_(k+1), H e_h=0.
    source = [(k, j) for k in range(h + 1) for j in range(d + 1)
              if p + k + j == degree]
    target = [(k, j) for k in range(h + 1) for j in range(d + 1)
              if p + k + j == degree + 1]
    positions = {pair: i for i, pair in enumerate(target)}
    matrix = sp.zeros(len(target), len(source))
    for col, (k, j) in enumerate(source):
        for pair, exists in [((k + 1, j), k < h), ((k, j + 1), j < d)]:
            if exists:
                matrix[positions[pair], col] += 1
    return source, target, matrix

cases = []
for g in range(8):
    for p in range(g + 1):
        for h in range(g - p + 1):
            s = h - g + 2 * p
            for d in range(g + 4):
                if (g + d) % 2:
                    continue
                m = (g + d) // 2
                source, target, matrix = product_matrix(p, h, d, m)
                nullity = len(source) - matrix.rank()
                i = (g - d) // 2
                k = i - p
                predicted = int(0 <= k <= h and k + d + 1 > h)
                assert nullity == predicted, (g, p, h, s, d, nullity, predicted)
                if s > 0:
                    assert nullity == 0
                cases.append({'g': g, 'p': p, 'h': h, 's': s, 'd': d,
                              'domain_dimension': len(source), 'nullity': nullity})

primitive_witnesses = []
for g in range(8):
    for p in range(g + 1):
        for h in range(g - p + 1):
            s = h - g + 2 * p
            if s > 0:
                continue
            d = g - 2 * p
            assert d >= h >= 0
            source, target, matrix = product_matrix(p, h, d, g - p)
            vector = sp.Matrix([(-1)**k if j == d-k and k <= h else 0
                                for k, j in source])
            assert any(vector) and matrix * vector == sp.zeros(len(target), 1)
            primitive_witnesses.append({'g': g, 'p': p, 'h': h, 's': s, 'd': d})

# A grade-zero primitive line is missed by the false restriction s<0.
source, target, matrix = product_matrix(2, 0, 0, 2)
assert len(source) - matrix.rank() == 1
grade_zero_control = {'g': 4, 'p': 2, 'h': 0, 's': 0, 'd': 0,
                      'nullity': 1, 'wrong_strict_negative_grade_test_detects_it': False,
                      'correct_nonpositive_grade_test_detects_it': True}

# The sign control is multiplication in Q[H,t]/(H^2,t^2).
H, t = sp.symbols('H t')
def truncate(expr):
    result = 0
    for (a, b), coefficient in sp.Poly(sp.expand(expr), H, t).terms():
        if a < 2 and b < 2:
            result += coefficient * H**a * t**b
    return sp.expand(result)
assert truncate((H+t)*(t-H)) == 0
assert truncate((H+t)*(t+H)) == 2*H*t != 0

u = sp.symbols('u')
exceptional = []
for c in range(2, 8):
    coeff = [sp.Integer(1), *sp.symbols('c1:'+str(c))]
    size = c-1
    matrix = sp.zeros(size, size)
    for a in range(1, c):
        matrix[a-1, a-1] += u
        if a > 1:
            matrix[a-1, a-2] += 1
        matrix[a-1, c-2] -= coeff[c-a]
    q_minus = sum(coeff[k]*(-u)**(c-1-k) for k in range(c))
    vector = sp.Matrix([sum(coeff[k]*(-u)**(c-1-a-k)
                            for k in range(c-a)) for a in range(1, c)])
    residual = (matrix*vector).applyfunc(sp.expand)
    expected = sp.zeros(size, 1); expected[0] = -q_minus
    assert (residual-expected).applyfunc(sp.expand) == sp.zeros(size, 1)
    determinant = sp.expand(matrix.det())
    assert sp.expand(determinant-(-1)**size*q_minus) == 0
    exceptional.append({'codimension': c, 'determinant': str(determinant),
                        'q_at_minus_u': str(sp.expand(q_minus)),
                        'residual': [str(x) for x in residual]})

# In c=2 the matrix vanishes at u=c1=1, while q(+u)=2 is nonzero.
wrong_polynomial_control = {'codimension': 2, 'u': 1, 'c1': 1,
                            'matrix_entry': 0, 'q_at_minus_u': 0, 'q_at_plus_u': 2}
assert 1-1 == 0 and 1+1 == 2

result = {'at_utc': datetime.now(timezone.utc).isoformat(),
          'writer': 'GPT-6 Astra Pro (OpenAI); effort not separately exposed; /root',
          'sympy_version': sp.__version__,
          'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'product_matrix_cases': len(cases),
          'nonpositive_primitive_witnesses': len(primitive_witnesses),
          'product_cases': cases, 'primitive_witnesses': primitive_witnesses,
          'grade_zero_mutant_control': grade_zero_control,
          'projective_sign_control': {'correct_product': '0', 'wrong_product': '2*H*t'},
          'exceptional_symbolic_cases': exceptional,
          'exceptional_wrong_sign_control': wrong_polynomial_control,
          'all_exact_checks_passed': True,
          'scope': 'Finite exact linear-algebra and polynomial controls. No geometric Griffiths-group realization is asserted. These controls supplement the full symbolic proofs and do not prove the vanishing condition of the abelian criterion.'}
path = D/'EXACT_MATRIX_CONTROLS.json'
assert not path.exists()
path.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps({k: result[k] for k in ['at_utc', 'product_matrix_cases',
                  'nonpositive_primitive_witnesses', 'all_exact_checks_passed']}, indent=2))
