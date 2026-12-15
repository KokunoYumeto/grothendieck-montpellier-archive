"""Independent exact checks for the finite-CW reverse-excision witness.

Hatcher's Example 2.38 supplies the human source.  This program checks
the integer chain boundary and a nontrivial permutation representation;
the topological argument is in source_review.md. No source text is copied.
"""
import json

E = tuple(range(5))


def mul(p, q):
    return tuple(p[q[i]] for i in range(5))


def power(p, n):
    result = E
    for _ in range(n):
        result = mul(result, p)
    return result


def generated_group(generators):
    seen = {E}
    todo = [E]
    while todo:
        old = todo.pop()
        for g in generators:
            new = mul(old, g)
            if new not in seen:
                seen.add(new)
                todo.append(new)
    return seen


a = (2, 3, 4, 0, 1)  # cycle (1 3 5 2 4)
b = (1, 2, 0, 3, 4)  # cycle (1 2 3)
boundary = [[5, -2], [-3, 1]]
det = boundary[0][0] * boundary[1][1] - boundary[0][1] * boundary[1][0]
checks = {
    "a_order_5": power(a, 5) == E and a != E,
    "b_order_3": power(b, 3) == E and b != E,
    "ab_order_2": power(mul(a, b), 2) == E and mul(a, b) != E,
    "relations_a5_equals_b3_equals_ab2": power(a, 5) == power(b, 3) == power(mul(a, b), 2),
    "boundary_is_unimodular": abs(det) == 1,
    "nontrivial_representation": len(generated_group([a, b])) > 1,
    "control_identity_b_rejected": power(a, 5) != power(mul(a, E), 2),
    "control_changed_boundary_not_unimodular": abs(4 * 1 - (-2) * (-3)) != 1,
}
assert all(checks.values()), checks
print(json.dumps({
    "permutations_zero_based": {"a": a, "b": b, "ab": mul(a, b)},
    "boundary_matrix": boundary,
    "boundary_determinant": det,
    "permutation_image_order": len(generated_group([a, b])),
    "checks": checks,
    "scope": "Exact finite arithmetic only; not a formal certificate of the topological argument."
}, indent=2))
