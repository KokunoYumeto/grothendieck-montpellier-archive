"""Exact, independently written controls for the integral cubic comparison.

No inherited control is imported or executed.  Finite-ring computations support
the stated integral argument; they do not prove assertions about all profinite
automorphisms, geometric comparison maps, or the global character identity.
Run with Python 3; SymPy is used only for one symbolic matrix identity.
"""

from collections import Counter, deque
from itertools import product
from pathlib import Path
import json

from sympy import Matrix, symbols


# Reduced syllables of the free product C_2 * C_3.  A syllable is (factor, power).
ORDERS = {"s": 2, "r": 3}


def reduce_word(word):
    stack = []
    for factor, exponent in word:
        exponent %= ORDERS[factor]
        if not exponent:
            continue
        if stack and stack[-1][0] == factor:
            exponent = (stack.pop()[1] + exponent) % ORDERS[factor]
        if exponent:
            stack.append((factor, exponent))
    return tuple(stack)


def wm(*words):
    return reduce_word(syllable for word in words for syllable in word)


def wi(word):
    return reduce_word((factor, -exponent) for factor, exponent in reversed(word))


def wp(word, exponent):
    if exponent < 0:
        return wp(wi(word), -exponent)
    answer = ()
    for _ in range(exponent):
        answer = wm(answer, word)
    return answer


def wc(left, right):
    return wm(left, right, wi(left), wi(right))


I = (1, 0, 0, 1)


def mm(left, right, modulus=None):
    a, b, c, d = left
    e, f, g, h = right
    answer = (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)
    return tuple(x % modulus for x in answer) if modulus else answer


def det(matrix):
    a, b, c, d = matrix
    return a * d - b * c


def mi(matrix, modulus=None):
    a, b, c, d = matrix
    determinant = det(matrix)
    if modulus:
        scalar = pow(determinant, -1, modulus)
        return tuple((scalar * x) % modulus for x in (d, -b, -c, a))
    assert determinant in (-1, 1)
    return tuple(determinant * x for x in (d, -b, -c, a))


def mp(matrix, exponent, modulus=None):
    if exponent < 0:
        return mp(mi(matrix, modulus), -exponent, modulus)
    answer = I
    while exponent:
        if exponent & 1:
            answer = mm(answer, matrix, modulus)
        matrix = mm(matrix, matrix, modulus)
        exponent //= 2
    return answer


def comm(left, right, modulus=None):
    return mm(mm(mm(left, right, modulus), mi(left, modulus), modulus), mi(right, modulus), modulus)


def group_generated(generators, modulus):
    seen = {I}
    queue = deque([I])
    while queue:
        value = queue.popleft()
        for generator in generators:
            other = mm(value, generator, modulus)
            if other not in seen:
                seen.add(other)
                queue.append(other)
    return seen


def projective(matrix, modulus):
    value = tuple(x % modulus for x in matrix)
    negative = tuple(-x % modulus for x in matrix)
    return min(value, negative)


def eisenstein_multiply(left, right, modulus):
    # omega^2 + omega + 1 = 0, with coefficients in Z/modulus.
    a, b = left
    c, d = right
    return ((a * c - b * d) % modulus, (a * d + b * c - b * d) % modulus)


def conjugate(value, modulus):
    a, b = value
    return ((a - b) % modulus, -b % modulus)


def norm(value, modulus):
    a, b = value
    return (a * a - a * b + b * b) % modulus


def einverse(value, modulus):
    scalar = pow(norm(value, modulus), -1, modulus)
    return tuple(scalar * x % modulus for x in conjugate(value, modulus))


def epower(value, exponent, modulus):
    if exponent < 0:
        return epower(einverse(value, modulus), -exponent, modulus)
    answer = (1, 0)
    for _ in range(exponent):
        answer = eisenstein_multiply(answer, value, modulus)
    return answer


def hilbert90(value, modulus):
    return eisenstein_multiply(conjugate(value, modulus), einverse(value, modulus), modulus)


def norm_bits(odd_norm):
    return (((odd_norm * odd_norm - 1) // 8) % 2, ((odd_norm - 1) // 2) % 2)


def main():
    results = {"scope": "Exact word and integral matrix identities, and exhaustive finite-ring controls; no global profinite or geometric conclusion inferred."}
    r, s = (("r", 1),), (("s", 1),)
    u = wm(wi(r), s)
    k1, k2 = wc(s, r), wc(s, wp(r, 2))
    identities = {
        "r_k1_r_inverse": (wm(r, k1, wi(r)), wm(wi(k1), k2)),
        "r_k2_r_inverse": (wm(r, k2, wi(r)), wi(k1)),
        "s_k1_s": (wm(s, k1, s), wi(k1)),
        "s_k2_s": (wm(s, k2, s), wi(k2)),
        "u6_conjugated_commutator": (wp(u, 6), wm(wi(k2), wc(k1, k2), k2)),
    }
    a_star = wm(r, wp(u, -2))
    b_star = wm(wp(u, 4), r)
    identities.update({
        "u_a_star_u_inverse": (wm(u, a_star, wi(u)), wi(b_star)),
        "u_b_star_u_inverse": (wm(u, b_star, wi(u)), wm(b_star, a_star)),
        "r_a_star_u2": (r, wm(a_star, wp(u, 2))),
        "s_a_star_u3": (s, wm(a_star, wp(u, 3))),
        "boundary_star_basis": (wm(wc(a_star, b_star), wp(u, 6)), ()),
    })
    for name, (left, right) in identities.items():
        assert left == right, name
    omitted_cusp_conjugation = wp(u, 6) == wc(k1, k2)
    assert not omitted_cusp_conjugation
    results["free_product"] = {
        "algorithm": "Stack reduction of alternating nontrivial C2/C3 syllables.",
        "identities_verified": list(identities),
        "omitted_cusp_conjugation_fails": not omitted_cusp_conjugation,
        "u6_normal_form": wp(u, 6),
    }

    C = (-1, -1, 1, 0)
    J = (1, -1, 1, 2)
    J6 = (0, 1, -1, 1)
    assert det(J) == 3 and mp(C, 3) == I
    assert J == tuple(2 * x + y for x, y in zip(I, C))
    assert mm(C, J) == mm(J, C)
    assert mp(J6, 3) == (-1, 0, 0, -1)
    # Exact inverse coordinate formula proves the lattice index; the finite box
    # below checks its implementation without being used as the integral proof.
    lattice_checks = 0
    for m, n in product(range(-20, 21), repeat=2):
        condition = (m + 2 * n) % 3 == 0
        divisible = (2 * m + n) % 3 == 0 and (-m + n) % 3 == 0
        assert condition == divisible
        if condition:
            x, y = (2 * m + n) // 3, (-m + n) // 3
            assert (x - y, x + 2 * y) == (m, n)
            lattice_checks += 1
    assert ((J[0] + J[1]) % 3, (J[2] + J[3]) % 3) == (0, 0)
    results["lattices"] = {
        "C": C, "J": J, "J6": J6,
        "det_J": 3, "C_times_J": mm(C, J),
        "inverse_coordinates": ["(2m+n)/3", "(-m+n)/3"],
        "lattice_points_checked_in_box": lattice_checks,
        "negative_control_J_not_invertible_mod3": {"nonzero_kernel_vector": [1, 1]},
    }

    U, L = (1, 1, 0, 1), (1, 0, -1, 1)
    R_plus = mm(U, L)
    R = tuple(-x for x in R_plus)
    S = mm(R_plus, U)
    assert mm(mm(U, L), U) == mm(mm(L, U), L)
    assert mp(R, 3) == I and mp(R_plus, 3) == (-1, 0, 0, -1)
    assert mp(S, 2) == (-1, 0, 0, -1)
    X, Y = mp(U, 2), mp(L, 2)
    K = comm(X, Y)
    assert tuple(x % 8 for x in K) == (5, 0, 0, 5)
    H8 = group_generated([X, Y], 8)
    commutators = {comm(a, b, 8) for a, b in product(H8, repeat=2)}
    assert commutators == {I, (5, 0, 0, 5)}
    assert all(mm(a, b, 8) == mm(b, a, 8) for a in commutators for b in H8)
    beta = symbols("b")
    D_symbolic = Matrix([[1, beta], [0, 1]])
    R_symbolic = Matrix([[0, -1], [1, -1]])
    difference = D_symbolic * R_symbolic - R_symbolic * D_symbolic
    assert difference == Matrix([[beta, -beta], [0, -beta]])
    centralizing_b = [b for b in range(8) if mm((1, b, 0, 1), R, 8) == mm(R, (1, b, 0, 1), 8)]
    assert centralizing_b == [0]
    results["signed_braid_mod8"] = {
        "U": U, "L": L, "R_order3": R, "r_signed_lift_order6": R_plus, "S": S,
        "commutator_U2_L2_integral": K,
        "generated_group_mod8_order": len(H8),
        "commutator_values_mod8": sorted(commutators),
        "symbolic_D_R_minus_R_D": [["b", "-b"], ["0", "-b"]],
        "centralizing_unipotent_parameters_mod8": centralizing_b,
        "negative_control_omitting_minus_in_R_cubes_to_minus_I": True,
    }

    # The canonical signed lift of r for these words is UL, not -UL.
    A3 = mm(R_plus, mp(U, -2), 3)
    B3 = mm(mp(U, 4), R_plus, 3)
    S3 = tuple(x % 3 for x in S)
    assert A3 == S3 == (0, 1, 2, 0)
    assert B3 == (2, 2, 2, 1) and mp(U, 3, 3) == I
    signed_image = group_generated([A3, B3], 3)
    projective_image = {projective(a, 3) for a in signed_image}
    assert len(signed_image) == 8 and len(projective_image) == 4
    SL2_3 = [a for a in product(range(3), repeat=4) if det(a) % 3 == 1]
    centralizer_S3 = {a for a in SL2_3 if mm(a, S3, 3) == mm(S3, a, 3)}
    assert centralizer_S3 == {mp(S3, m, 3) for m in range(4)}
    coordinate_classes = {(a, b): projective(mm(mp(A3, a, 3), mp(B3, b, 3), 3), 3) for a, b in product(range(2), repeat=2)}
    assert len(set(coordinate_classes.values())) == 4
    for exponent in range(4):
        v = mp(S3, exponent, 3)
        assert projective(v, 3) == coordinate_classes[(exponent % 2, 0)]
        assert projective(mi(v, 3), 3) == coordinate_classes[(exponent % 2, 0)]
    mod4_solutions = {}
    for parity in range(2):
        target = (1 + 2 * parity) % 4
        solutions = [z for z in product(range(4), repeat=4)
                     if z[0] == target and z[2] == 0 and mm(z, J6, 4) == mm(J6, z, 4)]
        assert solutions == [(target, 0, 0, target)]
        mod4_solutions[str(parity)] = solutions
    assert U[0] == 1 and U[2] == 0 and U != I
    assert mm(U, J6, 4) != mm(J6, U, 4)
    results["a2_coefficient3_and_mod4"] = {
        "q3_a_star": A3, "q3_b_star": B3,
        "SL2_F3_order": len(SL2_3), "signed_image_order": len(signed_image),
        "projective_image_order": len(projective_image),
        "S_centralizer": sorted(centralizer_S3),
        "affine_column_plus_J6_commutation_solutions_mod4": mod4_solutions,
        "negative_control_projective_and_signed_image_orders_differ": True,
        "negative_control_without_J6_commutation": {"matrix": U, "first_column": [1, 0], "not_identity_mod4": True},
    }

    modulus = 16
    units = [v for v in product(range(modulus), repeat=2) if norm(v, modulus) % 2]
    torus = {z for z in product(range(modulus), repeat=2) if norm(z, modulus) == 1}
    choices = {}
    fibers = Counter()
    for v in units:
        z = hilbert90(v, modulus)
        bits = norm_bits(norm(v, modulus))
        choices.setdefault(z, set()).add(bits)
        fibers[z] += 1
    assert set(choices) == torus and all(len(bits) == 1 for bits in choices.values())
    characters = {z: next(iter(bits)) for z, bits in choices.items()}
    gamma = {z: (a + b) % 2 for z, (a, b) in characters.items()}
    for z, w in product(torus, repeat=2):
        zw = eisenstein_multiply(z, w, modulus)
        assert characters[zw] == tuple((a + b) % 2 for a, b in zip(characters[z], characters[w]))
        assert gamma[zw] == (gamma[z] + gamma[w]) % 2
    omega = (0, 1)
    mu6 = {eisenstein_multiply((sign % modulus, 0), epower(omega, k, modulus), modulus)
           for sign in (-1, 1) for k in range(3)}
    assert len(mu6) == 6 and all(gamma[z] == 0 for z in mu6)
    assert characters[(15, 0)] == (1, 1)
    assert all(gamma[z] == gamma[einverse(z, modulus)] for z in torus)
    principal = {z for z in torus if z[0] % 4 == 1 and z[1] % 4 == 0}
    assert all(characters[z][1] == 0 for z in principal)
    assert all(z[1] % 8 == 0 and gamma[z] == ((z[0] - 1) // 4) % 2 for z in principal)
    assert mu6 & principal == {(1, 0)}
    assert {eisenstein_multiply(e, z, modulus) for e, z in product(mu6, principal)} == torus
    principal_squares = {epower(z, 2, modulus) for z in principal}
    assert {z for z in torus if gamma[z] == 0} == {
        eisenstein_multiply(e, z, modulus) for e, z in product(mu6, principal_squares)}
    for a, b in product(range(4), repeat=2):
        v = ((1 + 4 * a) % modulus, (4 * b) % modulus)
        z = hilbert90(v, modulus)
        assert norm(v, modulus) % 8 == (1 + 4 * b) % 8
        assert z[0] % 8 == (1 - 4 * b) % 8 and z[1] % 8 == 0
        assert gamma[z] == b % 2
    witness_v = (1, 4)
    witness_z = hilbert90(witness_v, modulus)
    assert witness_z == (13, 8)
    z_inverse = einverse(witness_z, modulus)
    assert z_inverse == (5, 8) and epower(witness_z, 2, modulus) == (9, 0)
    assert not any(z_inverse == eisenstein_multiply(e, witness_z, modulus) for e in mu6)
    results["eisenstein_hilbert90_mod16"] = {
        "modulus": modulus, "unit_count": len(units), "torus_count": len(torus),
        "hilbert90_fiber_sizes": sorted(set(fibers.values())),
        "all_lifts_give_same_alpha_beta": True,
        "all_character_products_checked": len(torus) ** 2,
        "mu6": sorted(mu6), "gamma_kills_mu6": True, "gamma_inversion_invariant": True,
        "alpha_beta_minus_one": characters[(15, 0)],
        "principal_group": sorted(principal), "gamma_kernel_size": sum(value == 0 for value in gamma.values()),
        "principal_gamma_equals_scalar_bit_mod8": True,
        "orientation_counterexample": {"v": witness_v, "norm_v": 13, "z": witness_z, "z_inverse": z_inverse,
                                       "z_squared": epower(witness_z, 2, modulus), "z_squared_in_mu6": False,
                                       "gamma_z": gamma[witness_z], "gamma_inverse": gamma[z_inverse]},
        "negative_control_beta_alone_does_not_kill_mu6": True,
    }
    negative_controls = [
        "Omitting the conjugation in the cusp word",
        "Treating J as invertible modulo three",
        "Omitting the minus sign in the order-three matrix R",
        "Identifying the signed and projective coefficient-three images",
        "Omitting commutation with J6 in the modulo-four argument",
        "Replacing gamma by beta when killing mu6",
        "Absorbing coefficient conjugation into a mu6 factor",
    ]
    results["negative_controls"] = negative_controls
    results["outcome"] = "All asserted exact identities and finite controls passed; every deliberately false control failed as specified."
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps({"outcome": results["outcome"], "output": str(output),
                      "free_product_identities": len(identities), "mod8_group_order": len(H8),
                      "local_torus_order": len(torus), "negative_controls": len(negative_controls)}, indent=2))


if __name__ == "__main__":
    main()
