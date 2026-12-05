#!/usr/bin/env python3
"""Check both kernel action conventions in exact elliptic-curve cohomology.

Each elliptic-curve factor has exterior basis x,y and trace integral(x*y)=1.
All pushforward shifts are even. Negative controls deliberately omit a needed
tensor sign or reverse the odd-kernel composition order.
"""

import json
from pathlib import Path


def clean(v):
    return {m: c for m, c in v.items() if c}


def multiply(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            if ma & mb:
                continue
            inversions = sum(
                (mb & ((1 << i) - 1)).bit_count()
                for i in range(ma.bit_length()) if ma & (1 << i)
            )
            m = ma | mb
            out[m] = out.get(m, 0) + (-1) ** inversions * ca * cb
    return clean(out)


def scale(c, v):
    return clean({m: c * x for m, x in v.items()})


def embed(v, indices):
    # All embeddings used below preserve order, so no additional sign occurs.
    assert indices == sorted(indices)
    return {sum(1 << indices[i] for i in range(len(indices)) if m & (1 << i)): c
            for m, c in v.items()}


def push_even_block(v, indices, total_dimension):
    assert len(indices) % 2 == 0
    assert indices == list(range(indices[0], indices[-1] + 1))
    full = sum(1 << i for i in indices)
    retained = [i for i in range(total_dimension) if i not in indices]
    out = {}
    for m, c in v.items():
        if m & full == full:
            target = sum(1 << j for j, i in enumerate(retained) if m & (1 << i))
            out[target] = out.get(target, 0) + c
    return clean(out)


def action(kernel, a, convention):
    lifted = embed(a, [0, 1])
    product = multiply(lifted, kernel) if convention == 'input_left' else multiply(kernel, lifted)
    return push_even_block(product, [0, 1], 4)


def external(a, b):
    return multiply(embed(a, [0, 1]), embed(b, [2, 3]))


inputs = [{m: 1} for m in range(4)]
kernels = [{m: 1} for m in range(16)]
tensor_cases = 0
tensor_nonzero = 0
tensor_without_sign_failures = {'input_left': 0, 'kernel_left': 0}

for km, K in enumerate(kernels):
    for lm, L in enumerate(kernels):
        M = multiply(embed(K, [0, 1, 4, 5]), embed(L, [2, 3, 6, 7]))
        for am, alpha in enumerate(inputs):
            for bm, beta in enumerate(inputs):
                tensor_cases += 1
                paired_input = external(alpha, beta)
                T_lhs = push_even_block(multiply(paired_input, M), [0, 1, 2, 3], 8)
                U_lhs = push_even_block(multiply(M, paired_input), [0, 1, 2, 3], 8)
                T_rhs = external(action(K, alpha, 'input_left'), action(L, beta, 'input_left'))
                U_rhs = external(action(K, alpha, 'kernel_left'), action(L, beta, 'kernel_left'))
                assert T_lhs == scale((-1) ** (km.bit_count() * bm.bit_count()), T_rhs)
                assert U_lhs == scale((-1) ** (lm.bit_count() * am.bit_count()), U_rhs)
                tensor_nonzero += bool(T_rhs)
                tensor_without_sign_failures['input_left'] += T_lhs != T_rhs
                tensor_without_sign_failures['kernel_left'] += U_lhs != U_rhs

composition_cases = 0
composition_nonzero = 0
wrong_kernel_left_order_failures = 0
first_wrong_order_example = None
for km, K in enumerate(kernels):
    for lm, L in enumerate(kernels):
        K_lift = embed(K, [0, 1, 2, 3])
        L_lift = embed(L, [2, 3, 4, 5])
        earlier_left = push_even_block(multiply(K_lift, L_lift), [2, 3], 6)
        later_left = push_even_block(multiply(L_lift, K_lift), [2, 3], 6)
        for am, alpha in enumerate(inputs):
            composition_cases += 1
            T_composite = action(L, action(K, alpha, 'input_left'), 'input_left')
            U_composite = action(L, action(K, alpha, 'kernel_left'), 'kernel_left')
            assert action(earlier_left, alpha, 'input_left') == T_composite
            assert action(later_left, alpha, 'kernel_left') == U_composite
            composition_nonzero += bool(U_composite)
            wrong = action(earlier_left, alpha, 'kernel_left')
            if wrong != U_composite:
                wrong_kernel_left_order_failures += 1
                assert km.bit_count() % 2 == lm.bit_count() % 2 == 1
                if first_wrong_order_example is None:
                    first_wrong_order_example = {
                        'K_basis_mask': km, 'L_basis_mask': lm, 'input_basis_mask': am,
                        'correct_output': U_composite, 'wrong_order_output': wrong,
                    }

assert tensor_cases == 4096
assert composition_cases == 1024
assert all(n > 0 for n in tensor_without_sign_failures.values())
assert wrong_kernel_left_order_failures > 0
result = {
    'status': 'PASS',
    'model': 'exact rational exterior algebra of elliptic-curve powers',
    'tensor_cases_per_convention': tensor_cases,
    'tensor_nonzero_cases_per_convention': tensor_nonzero,
    'input_left_tensor_sign': '(-1)^(degree(K)*degree(beta))',
    'kernel_left_tensor_sign': '(-1)^(degree(L)*degree(alpha))',
    'counterexamples_to_omitting_tensor_sign': tensor_without_sign_failures,
    'composition_cases_per_convention': composition_cases,
    'composition_nonzero_cases_per_convention': composition_nonzero,
    'input_left_composition_order': 'earlier kernel K, then later kernel L',
    'kernel_left_composition_order': 'later kernel L, then earlier kernel K',
    'counterexamples_to_wrong_kernel_left_composition_order': wrong_kernel_left_order_failures,
    'first_wrong_order_example': first_wrong_order_example,
}
output = Path(__file__).resolve().parents[1] / 'records' / 'STRUCTURAL_KERNEL_SIGN_CONVENTIONS_TEST.json'
output.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
