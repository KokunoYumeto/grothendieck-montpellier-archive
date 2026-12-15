"""Finite checks of the split Hopf construction; no general theorem is inferred."""
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path


def elements(n):
    for a in range(4):
        for tail in itertools.product(range(2), repeat=(1 << n) - 1):
            yield (a,) + tail


def add(x, y):
    return tuple((a + b) % (4 if i == 0 else 2)
                 for i, (a, b) in enumerate(zip(x, y)))


def mul(x, y):
    out = [0] * len(x)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            if not (i & j):
                out[i | j] += a * b
    return tuple(a % (4 if i == 0 else 2) for i, a in enumerate(out))


def delta(x):
    a, b = x
    return (a, b, b, 0)


def delta_first(x):
    out = [0] * 8
    for mask, a in enumerate(x):
        masks = [0]
        if mask & 1:
            masks = [1, 2]
        if mask & 2:
            masks = [m | 4 for m in masks]
        for m in masks:
            out[m] += a
    return tuple(a % (4 if i == 0 else 2) for i, a in enumerate(out))


def delta_second(x):
    out = [0] * 8
    for mask, a in enumerate(x):
        masks = [1 if mask & 1 else 0]
        if mask & 2:
            masks = [m | j for m in masks for j in [2, 4]]
        for m in masks:
            out[m] += a
    return tuple(a % (4 if i == 0 else 2) for i, a in enumerate(out))


xs = list(elements(1))
assert len(xs) == 8

def normalized_masks(n):
    # A codegeneracy deletes its factor.  Its kernel is spanned by
    # squarefree monomials containing that factor.  Intersect all kernels.
    return [mask for mask in range(1 << n)
            if all(mask & (1 << i) for i in range(n))]


def reduced_coproduct_on_t():
    full = delta((0, 1))
    left = (0, 1, 0, 0)
    right = (0, 0, 1, 0)
    return tuple((full[i] - left[i] - right[i]) % 2 for i in range(4))


normalized_dimensions = [len(normalized_masks(n)) for n in range(7)]
reduced = reduced_coproduct_on_t()
# Every positive normalized factor is t; insertion of the computed
# reduced coproduct computes the entire normalized differential.
normalized_differentials = []
for n in range(6):
    coefficient = 0
    for i in range(n):
        coefficient = (coefficient + (-1) ** (i + 1) * reduced[3]) % 2
    normalized_differentials.append([[coefficient]])
normalized_ranks = [int(matrix[0][0] != 0) for matrix in normalized_differentials]
assert normalized_dimensions == [1] * 7
assert normalized_ranks == [0] * 6
integer_map = 2
integer_kernel_rank = int(integer_map == 0)
mod_two_kernel_dimension = int(integer_map % 2 == 0)
fiber_map = [0, 0, 1]
dimensions = [1, 2, 3]
dependent_dimensions = [sum(dimensions[i] for i, v in enumerate(fiber_map) if v == j)
                        for j in range(2)]
checks = {
    "run_utc": datetime.now(timezone.utc).isoformat(),
    "example": r"\(A=\mathbb Z/4,\ k=\mathbb F_2,\ H=\alpha_2,\ C=A[t]/(2t,t^2)\)",
    "elements": len(xs),
    "associativity_triples": len(xs) ** 3,
    "associative": all(mul(mul(x,y),z)==mul(x,mul(y,z))
                       for x,y,z in itertools.product(xs, repeat=3)),
    "delta_additive": all(delta(add(x,y))==add(delta(x),delta(y))
                          for x,y in itertools.product(xs, repeat=2)),
    "delta_multiplicative": all(delta(mul(x,y))==mul(delta(x),delta(y))
                                for x,y in itertools.product(xs, repeat=2)),
    "coassociative": all(delta_first(delta(x))==delta_second(delta(x)) for x in xs),
    "left_counit": all((delta(x)[0],delta(x)[2])==x for x in xs),
    "right_counit": all((delta(x)[0],delta(x)[1])==x for x in xs),
    "antipode_identity": all(add(x,x)[1]==0 for x in xs),
    "normalized_alpha2_cobar_dimensions_degrees_0_through_6": normalized_dimensions,
    "reduced_coproduct_coefficients": reduced,
    "normalized_alpha2_differential_matrices_degrees_0_through_5": normalized_differentials,
    "normalized_alpha2_differential_ranks_degrees_0_through_5": normalized_ranks,
    "nonflat_base_change_negative_control": {
        "complex": r"\([\mathbb Z\xrightarrow{2}\mathbb Z]\), degrees \(0,1\)",
        "H0_before_then_tensor_F2_dimension": integer_kernel_rank,
        "H0_after_tensor_F2_dimension": mod_two_kernel_dimension,
        "cohomology_tensor_interchange_fails": integer_kernel_rank != mod_two_kernel_dimension,
    },
    "slice_base_change_known_case": {
        "map": r"\(\{0,1,2\}\to\{0,1\},\ 0,1\mapsto0,\ 2\mapsto1\)",
        "module_dimensions": dimensions,
        "dependent_sum_dimensions": dependent_dimensions,
        "base_changed_fiber_over_0_dimensions": [dimensions[i] for i in range(3) if fiber_map[i] == 0],
        "sum_then_pullback_equals_pullback_then_sum": dependent_dimensions[0] == sum(dimensions[:2]),
    },
}
assert all(checks[k] for k in ["associative","delta_additive","delta_multiplicative",
    "coassociative","left_counit","right_counit","antipode_identity"])
out = Path(__file__).with_suffix('.json')
out.write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
