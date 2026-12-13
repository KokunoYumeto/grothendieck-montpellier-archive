"""Exact controls for ordinary mixed orbit relations and Frobenius projectors.

These are finite algebra controls, not proofs of Chow vanishing and not
assertions that the toy tensor or Jordan models are geometric cohomology.
"""
import json
from pathlib import Path
import sympy as sp

root = Path(__file__).resolve().parents[1]
checks = []


def check(name, condition, kind="positive"):
    checks.append({"name": name, "kind": kind, "passed": bool(condition)})
    if not condition:
        raise AssertionError(name)


# Full five-tensor tuple on a one-dimensional ordinary realization.
g, h, z, w, mu, eta, tau, mark, gamma = sp.symbols(
    "g h z w mu eta tau mark gamma")
coordinates = (mu, eta, tau, mark, gamma)
orbit_equations = [g*h-1, z*w-1, mu-h, eta-g, tau-z*h,
                   mark-g*w, gamma-g*g*w]
orbit_basis = sp.groebner(orbit_equations, g, h, z, w, *coordinates,
                         order="lex", domain=sp.QQ)
retained = [p.as_expr() for p in orbit_basis.polys
            if not (p.as_expr().free_symbols & {g, h, z, w})]
expected = [mu*eta-1, tau*mark-1, mu*gamma-mark]
retained_basis = sp.groebner(retained, *coordinates, order="lex", domain=sp.QQ)
expected_basis = sp.groebner(expected, *coordinates, order="lex", domain=sp.QQ)
check("full_five_tensor_orbit_kernel", retained_basis == expected_basis)
check("inverse_pairing_trace_contraction",
      expected_basis.reduce(tau*gamma-eta)[1] == 0)
check("mark_inverse_pairing_identity",
      expected_basis.reduce(gamma-eta*mark)[1] == 0)
for gv, zv in [(2, 3), (-3, 5), (sp.Rational(1, 3), sp.Rational(7, 2))]:
    point = {mu:1/gv, eta:gv, tau:zv/gv, mark:gv/zv,
             gamma:gv*gv/zv}
    point = {key:sp.Rational(value) for key,value in point.items()}
    # Use exact rationals from the original values, not float quotients.
    gv,zv=sp.Rational(gv),sp.Rational(zv)
    point={mu:1/gv,eta:gv,tau:zv/gv,mark:gv/zv,gamma:gv*gv/zv}
    check(f"orbit_sample_{gv}_{zv}",
          all(sp.expand(f.subs(point)) == 0 for f in expected))
sample={mu:sp.Rational(1,2),eta:2,tau:sp.Rational(3,2),
        mark:sp.Rational(2,3),gamma:sp.Rational(4,3)}
check("negative_wrong_Tate_contraction_detected",
      (mu*gamma-eta).subs(sample) != 0, "negative")
omitted = sp.groebner([mu*eta-1, mu*gamma-mark], *coordinates,
                      order="lex", domain=sp.QQ)
check("negative_missing_inverse_relation_detected",
      omitted.reduce(tau*mark-1)[1] != 0, "negative")
check("negative_unconstrained_inverse_matrix_detected",
      (g*h-1).subs({g:0,h:0}) != 0, "negative")

# CRT projectors must annihilate the full characteristic-polynomial powers.
t = sp.symbols("t")
even_polynomial=(t-4)**2
odd_polynomial=(t-2)**2
projector = sp.rem(sp.invert(odd_polynomial, even_polynomial)*odd_polynomial,
                   even_polynomial*odd_polynomial, t)
check("CRT_even_congruence", sp.rem(projector-1,even_polynomial,t)==0)
check("CRT_odd_congruence", sp.rem(projector,odd_polynomial,t)==0)
check("CRT_idempotence_mod_annihilator",
      sp.rem(projector**2-projector,even_polynomial*odd_polynomial,t)==0)
F = sp.diag(sp.Matrix([[4,1],[0,4]]), sp.Matrix([[2,1],[0,2]]))


def evaluate_matrix(polynomial, matrix):
    result=sp.zeros(matrix.rows)
    identity=sp.eye(matrix.rows)
    for coefficient in sp.Poly(polynomial,t).all_coeffs():
        result=result*matrix+coefficient*identity
    return result


P=evaluate_matrix(projector,F)
target=sp.diag(1,1,0,0)
check("CRT_nondiagonalizable_matrix_projector", P==target)
check("CRT_parity_involution", (2*P-sp.eye(4))**2==sp.eye(4))
wrong=evaluate_matrix((t-2)/2,F)
check("negative_eigenvalue_only_interpolation_detected",
      wrong**2 != wrong, "negative")
check("negative_assumed_semisimple_matrix_detected",
      evaluate_matrix((t-4)*(t-2),F) != sp.zeros(4), "negative")

output={
    "scope":"Finite exact algebra controls only; no geometric Chow or cohomology-model assertion",
    "ordinary_orbit_ideal":[str(p.as_expr()) for p in retained_basis.polys],
    "CRT_projector":str(projector),
    "positive":sum(c["kind"]=="positive" for c in checks),
    "negative":sum(c["kind"]=="negative" for c in checks),
    "all_passed":all(c["passed"] for c in checks),
    "checks":checks,
}
destination=root / "records/CH03_EARLIER_ROUTES_EXACT_CONTROLS.json"
destination.write_text(json.dumps(output,indent=2)+"\n")
print(json.dumps({key:output[key] for key in ["positive","negative","all_passed"]}))
