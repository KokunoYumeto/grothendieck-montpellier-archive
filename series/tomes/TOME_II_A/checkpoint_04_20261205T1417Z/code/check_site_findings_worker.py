#!/usr/bin/env python3
"""Fresh statement-only exact checks for U2-NF1..4.

Written from INVENTORY_CHAPTER02_INLINE_STATEMENTS.md and independent derivations.
No inherited mathematical program, source proof, or chapter draft is imported.
The finite checks supplement the proofs; they do not prove infinite assertions.
"""

from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
PACKET = ROOT / "deliverables/records/INVENTORY_CHAPTER02_INLINE_STATEMENTS.md"
EXPECTED_PACKET_SHA256 = "b2e3816a121944e1b8b71b3996e9be18118b9a2bc8a6ecc8d61d4c5176c47aa1"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def zero(expr) -> bool:
    return sp.cancel(expr) == 0


def rank_columns(columns: list[list], rows: int) -> int:
    if not columns or rows == 0:
        return 0
    return sp.Matrix.hstack(*(sp.Matrix(c) for c in columns)).rank()


def cusp_monomials(weight: int) -> list[tuple[int, int]]:
    if weight < 0:
        return []
    return [(a, b) for b in (0, 1) for a in range(weight // 2 + 1)
            if 2 * a + 3 * b == weight]


def cusp_piece(weight: int) -> dict:
    # A has basis u^a v^b, b=0,1, using v^2=u^3.
    a_basis = cusp_monomials(weight)
    raw_basis = [("du", a, b) for a, b in cusp_monomials(weight - 2)]
    raw_basis += [("dv", a, b) for a, b in cusp_monomials(weight - 3)]
    raw_index = {entry: i for i, entry in enumerate(raw_basis)}
    rows = len(raw_basis)
    rels = []
    for a, b in cusp_monomials(weight - 6):
        col = [sp.Integer(0)] * rows
        col[raw_index[("du", a + 2, b)]] = -3
        dv_monomial = (a, 1) if b == 0 else (a + 3, 0)
        col[raw_index[("dv", *dv_monomial)]] = 2
        rels.append(col)
    d0 = []
    for a, b in a_basis:
        col = [sp.Integer(0)] * rows
        if a:
            col[raw_index[("du", a - 1, b)]] += a
        if b:
            col[raw_index[("dv", a, b - 1)]] += b
        d0.append(col)
    # Omega^2 has basis du^dv in weight 5 and u du^dv in weight 7.
    two_a = {5: 0, 7: 1}.get(weight)
    two_dim = 0 if two_a is None else 1
    d1 = []
    if two_dim:
        for kind, a, b in raw_basis:
            coeff = 0
            if kind == "du" and b == 1 and a == two_a:
                coeff = -1
            if kind == "dv" and b == 0 and a - 1 == two_a:
                coeff = a
            d1.append(coeff)
        d1_matrix = sp.Matrix([d1])
        for col in rels + d0:
            check(d1_matrix * sp.Matrix(col) == sp.zeros(1, 1),
                  f"cusp d1 does not annihilate relations/d0 at weight {weight}")
        d1_rank = d1_matrix.rank()
    else:
        d1_rank = 0
    relation_rank = rank_columns(rels, rows)
    combined_rank = rank_columns(rels + d0, rows)
    d0_rank = combined_rank - relation_rank
    omega1_dim = rows - relation_rank
    return {
        "weight": weight,
        "A_dimension": len(a_basis),
        "Omega1_dimension": omega1_dim,
        "Omega2_dimension": two_dim,
        "H0_dimension": len(a_basis) - d0_rank,
        "H1_full_dimension": omega1_dim - d1_rank - d0_rank,
        "H2_full_dimension": two_dim - d1_rank,
        "H1_two_term_dimension": omega1_dim - d0_rank,
    }


def mod3(expr):
    # Each input lies in Z_(3)(lambda); reduce exact integer polynomials.
    expr = sp.cancel(expr)
    num, den = sp.fraction(expr)
    n = sp.Poly(num, lam, domain=sp.QQ)
    d = sp.Poly(den, lam, domain=sp.QQ)
    n_scale, n_int = n.clear_denoms(convert=True)
    d_scale, d_int = d.clear_denoms(convert=True)
    nn = sp.Poly(n_int.as_expr() * d_scale, lam, modulus=3)
    dd = sp.Poly(d_int.as_expr() * n_scale, lam, modulus=3)
    check(not dd.is_zero, "a denominator vanished identically modulo 3")
    return sp.cancel(nn.as_expr() / dd.as_expr(), modulus=3)


def mat3(matrix: sp.Matrix) -> sp.Matrix:
    return matrix.applyfunc(mod3)


def matrix_zero3(matrix: sp.Matrix) -> bool:
    return all(mod3(entry) == 0 for entry in matrix)


def matrix_zero0(matrix: sp.Matrix) -> bool:
    return all(zero(entry) for entry in matrix)


check(sha256(PACKET) == EXPECTED_PACKET_SHA256, "allowed packet changed")
x, t, u, v, lam = sp.symbols("x t u v lambda")

# U2-NF1: finite coefficient-level checks of the explicit primitive operation.
samples = [sp.Integer(1), x**7 - 2*x + 5,
           (1 + x**2) + t*(x**5 - 3) + t**2*x**11 + t**4*(x**19 + 1)]
for sample in samples:
    primitive = sp.integrate(sample, x)
    check(sp.expand(sp.diff(primitive, x) - sample) == 0,
          "coefficientwise rational polynomial integration failed")
    check(sp.expand(t * sp.diff(primitive, x) - t * sample) == 0,
          "t-scaled image check failed")
check((t * sp.diff(x, x)).subs(t, 0) == 0, "scaled image residue control failed")
check(sp.Integer(1).subs(t, 0) != 0, "nonzero cokernel witness control failed")
nf1 = {
    "primitive_sample_count": len(samples),
    "coefficient_integration": "pass",
    "scaled_image_has_zero_t_constant_coefficient": True,
    "dx_has_nonzero_t_constant_coefficient": True,
    "scope": "finite coefficient checks only; formal-series and derived assertions proved in record",
}

# U2-NF2: multiplication by epsilon in basis (1, epsilon).
epsilon = sp.Matrix([[0, 0], [1, 0]])
check(epsilon**2 == sp.zeros(2), "epsilon differential does not square to zero")
check(epsilon.rank() == 1, "epsilon image has wrong dimension")
kernel = sp.Matrix.hstack(*epsilon.nullspace())
image = sp.Matrix.hstack(*epsilon.columnspace())
check(kernel.rank() == image.rank() == sp.Matrix.hstack(kernel, image).rank() == 1,
      "epsilon kernel differs from epsilon image")
augmentation = sp.Matrix([[1, 0]])
check(augmentation * epsilon == sp.zeros(1, 2),
      "induced Hom differential on K is not zero")
hom_differentials = [sp.zeros(1, 1) for _ in range(14)]
ext_dimensions = [1-hom_differentials[n].rank()
                  -(hom_differentials[n-1].rank() if n else 0)
                  for n in range(13)]
check(ext_dimensions == [1]*13, "finite displayed Ext dimensions failed")
check((sp.eye(2)**2) != sp.zeros(2), "invalid differential negative control was missed")
nf2 = {
    "epsilon_square_zero": True,
    "kernel_equals_image": True,
    "Hom_differential_on_K": 0,
    "Ext_dimension_each_checked_degree_0_through_12": ext_dimensions,
    "negative_control_identity_differential_rejected": True,
    "scope": "matrix structure is characteristic independent; infinite repetition justified in record",
}

# U2-NF3: exact rational graded-piece ranks, including the truncation control.
cusp_rows = [cusp_piece(w) for w in range(41)]
for row in cusp_rows:
    check(row["H0_dimension"] == (1 if row["weight"] == 0 else 0), "cusp H0 rank failed")
    check(row["H1_full_dimension"] == 0, "cusp full H1 rank failed")
    check(row["H2_full_dimension"] == 0, "cusp full H2 rank failed")
check([(r["weight"], r["H1_two_term_dimension"]) for r in cusp_rows
       if r["H1_two_term_dimension"]] == [(5, 1), (7, 1)],
      "two-term truncation control failed")
tau_du, tau_dv = 3*v, -2*u
dtau = sp.diff(tau_dv, u) - sp.diff(tau_du, v)
dutau = sp.diff(u*tau_dv, u) - sp.diff(u*tau_du, v)
check(dtau == -5 and dutau == -7*u, "cusp differential coefficients failed")
check(dtau != 5, "cusp sign negative control was missed")
s = sp.symbols("s")
pullback = tau_du.subs({u:s**2, v:s**3}) * 2*s
pullback += tau_dv.subs({u:s**2, v:s**3}) * 3*s**2
check(sp.expand(pullback) == 0, "cusp normalization pullback failed")
nf3 = {
    "checked_weights": [0, 40],
    "full_positive_cohomology_dimensions": "all zero in checked weights",
    "two_term_H1_nonzero_weights": [[5, 1], [7, 1]],
    "d_tau_coefficient": str(dtau),
    "d_u_tau_coefficient": str(dutau),
    "normalization_pullback_zero": True,
    "wrong_sign_negative_control_rejected": True,
    "graded_rank_rows": cusp_rows,
    "scope": "finite exact rank checks supplement the all-weight Euler contraction proof",
}

# U2-NF4: use y^2=F to compare coefficients of dx/y exactly.
F = x * (x-1) * (x-lam)
lhs_coeff = 3*lam*(1-lam)/(4*(x-lam)**2) + (1-2*lam)/(2*(x-lam)) - sp.Rational(1, 4)
# g=y/(2(x-lambda)^2); dg / (dx/y) follows by differentiating y^2=F.
rhs_coeff = sp.diff(F, x)/(4*(x-lam)**2) - F/(x-lam)**3
check(zero(lhs_coeff-rhs_coeff), "Legendre rational differential identity failed")
check(not zero(lhs_coeff+sp.Rational(1,2)-rhs_coeff), "Picard-Fuchs sign control was missed")
common_numerator = sp.cancel(lhs_coeff * 4*(x-lam)**2)
check(sp.expand(common_numerator - (-x**2+2*(1-lam)*x+lam)) == 0,
      "Legendre common numerator failed")

# Integral basis (omega, eta=x omega), with only 2 and lambda(1-lambda) inverted.
a = 1/(2*(1-lam))
b = -1/(2*lam*(1-lam))
G = sp.Matrix([[a, a], [b, -a]])
P = sp.Matrix([[1, a], [0, b]])
A = sp.Matrix([[0, 1/(4*lam*(1-lam))], [1, -(1-2*lam)/(lam*(1-lam))]])
check(matrix_zero0(P.inv()*(G*P + P.diff(lam))-A), "connection basis change failed")
q = lam*(lam-1)
h = lam+1
A3 = mat3(A)
check(matrix_zero3(A3-sp.Matrix([[0, -1/q], [1, h/q]])), "characteristic-three A reduction failed")
M2 = mat3(A3.diff(lam)+A3*A3)
M3 = mat3(M2.diff(lam)+A3*M2)
expected_M2 = sp.Matrix([[-1/q, h/q**2], [h/q, -h**2/q**2]])
expected_psi = sp.Matrix([[h, 1], [-h**2, -h]]) / q**2
check(matrix_zero3(M2-expected_M2), "second connection iterate failed")
check(matrix_zero3(M3-expected_psi), "p-curvature formula failed")
expanded_formula = A3.diff(lam, 2) + A3.diff(lam)*A3 + 2*A3*A3.diff(lam) + A3**3
check(matrix_zero3(expanded_formula-M3), "two p-curvature computations disagree")
check(not matrix_zero3(M3), "p-curvature unexpectedly zero")
check(matrix_zero3(M3*M3), "p-curvature square not zero")
check(mod3(M3.det()) == 0 and mod3(M3[0,1]) != 0, "p-curvature rank-one check failed")
# A concrete column-convention negative control.
wrong_A = A3.T
wrong_M2 = mat3(wrong_A.diff(lam)+wrong_A*wrong_A)
wrong_M3 = mat3(wrong_M2.diff(lam)+wrong_A*wrong_M2)
check(not matrix_zero3(wrong_M3-expected_psi), "transpose convention control was missed")
nf4 = {
    "rational_differential_identity": "pass",
    "common_numerator": str(common_numerator),
    "integral_basis_change": "pass",
    "A_mod_3": [[str(A3[i,j]) for j in range(2)] for i in range(2)],
    "second_iterate": [[str(M2[i,j]) for j in range(2)] for i in range(2)],
    "p_curvature": [[str(M3[i,j]) for j in range(2)] for i in range(2)],
    "two_iterate_methods_agree": True,
    "nonzero": True,
    "square_zero": True,
    "generic_rank": 1,
    "wrong_Picard_Fuchs_sign_rejected": True,
    "wrong_transpose_convention_rejected": True,
    "scope": "exact rational-function identities, then exact reduction over F_3(lambda)",
}

result = {
    "status": "PASS",
    "execution_kind": "fresh statement-only worker program",
    "allowed_input": str(PACKET.relative_to(ROOT)),
    "allowed_input_sha256": sha256(PACKET),
    "program_sha256": sha256(Path(__file__)),
    "python_version": platform.python_version(),
    "sympy_version": sp.__version__,
    "source_or_inherited_programs_opened": [],
    "U2-NF1": nf1,
    "U2-NF2": nf2,
    "U2-NF3": nf3,
    "U2-NF4": nf4,
}
print(json.dumps(result, indent=2, sort_keys=True))
