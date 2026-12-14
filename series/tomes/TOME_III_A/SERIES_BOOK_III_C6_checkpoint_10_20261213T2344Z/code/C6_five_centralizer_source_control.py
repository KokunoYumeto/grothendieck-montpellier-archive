"""One exact integer-matrix control for the arbitrary-ring centralizer lemma.

No finite-ring sampling is used: the displayed identities are checked over Z
and then have their stated base-change interpretation in the accompanying proof.
"""
import itertools
import json


def add(a, b):
    return [[x + y for x, y in zip(row, col)] for row, col in zip(a, b)]


def scale(k, a):
    return [[k * x for x in row] for row in a]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4))
             for j in range(4)] for i in range(4)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def power(a, n):
    result = [[int(i == j) for j in range(4)] for i in range(4)]
    for _ in range(n):
        result = mul(result, a)
    return result


def det(a):
    value = 0
    for perm in itertools.permutations(range(4)):
        inversions = sum(perm[i] > perm[j] for i in range(4) for j in range(i+1, 4))
        term = (-1)**inversions
        for i in range(4):
            term *= a[i][perm[i]]
        value += term
    return value


def main():
    I = [[int(i == j) for j in range(4)] for i in range(4)]
    zero = [[0] * 4 for _ in range(4)]
    J = [[0, 1, 0, 0], [-1, 0, 1, 0], [0, -1, 0, 1], [0, 0, -1, 0]]
    Jinv = [[0, -1, 0, -1], [1, 0, 0, 0], [0, 0, 0, -1], [1, 0, 1, 0]]
    assert det(J) == 1 and mul(J, Jinv) == I and mul(Jinv, J) == I
    C = I
    for i in range(4):
        N = [[J[i][j] if row == i else 0 for j in range(4)] for row in range(4)]
        T = add(I, N)
        assert mul(N, N) == zero
        assert mul(T, add(I, scale(-1, N))) == I
        assert mul(mul(transpose(T), J), T) == J
        C = mul(C, T)
    expected = [[0, 0, 0, 1], [-1, 0, 0, 1], [0, -1, 0, 1], [0, 0, -1, 1]]
    assert C == expected
    D = scale(-1, C)
    columns = [[power(D, j)[i][0] for j in range(4)] for i in range(4)]
    assert columns == I
    phi_D = zero
    phi_C = zero
    for j in range(5):
        phi_D = add(phi_D, power(D, j))
        phi_C = add(phi_C, power(C, j))
    assert phi_D == zero and power(D, 5) == I and power(C, 5) == scale(-1, I)
    assert mul(mul(transpose(C), J), C) == J
    adjoint_D = mul(mul(Jinv, transpose(D)), J)
    assert adjoint_D == power(D, 4)
    assert mul(adjoint_D, D) == I
    # One sign-sensitive adverse check, still over the integers.
    assert phi_C != zero
    print(json.dumps({
        'status': 'PASS',
        'coefficient_ring_checked': 'Z; exact identities, no finite-ring sampling',
        'J_determinant': det(J),
        'C_from_ordered_transvections': C,
        'cyclic_basis_for_minus_C': columns,
        'Phi5_minus_C_is_zero': True,
        'C_fifth_power_is_minus_identity': True,
        'adjoint_minus_C_equals_its_inverse': True,
        'adverse_unsigned_Phi5_C_is_nonzero': True,
        'scope': 'Matrix identities only; the accompanying cyclic-basis proof establishes all commutative rings.'
    }, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
