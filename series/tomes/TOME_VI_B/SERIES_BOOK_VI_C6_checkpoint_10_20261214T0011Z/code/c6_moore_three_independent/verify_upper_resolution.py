#!/usr/bin/env python3
"""Exact certificate for the independently constructed 17-element model.

This verifies the short integral projective resolution, not a truncated
bar calculation.  No historical/source Moore-model file is read.
"""
from pathlib import Path
import json
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from form_hulls import mul, aug

HERE = Path(__file__).resolve().parent
ONE = ((0, 1, 2), (0, 1, 2, 3))
K = [((i, i, i), (j, j, j, j)) for i in range(3) for j in range(4)]
AA = [((0, 0, 1), (i, i, i, (i + 1) % 3)) for i in range(3)]
P = ((0, 0, 2), (0, 1, 2, 0))
ACTORS = [ONE] + K + AA + [P]
lookup = {x: i for i, x in enumerate(ACTORS)}
assert len(lookup) == 17
table = [[lookup[mul(x, y)] for y in ACTORS] for x in ACTORS]
assert all(mul(mul(x, x), x) == mul(x, x) for x in ACTORS)
assert mul(P, P) == P
for i, a in enumerate(AA):
    assert mul(a, P) == a
    for j, b in enumerate(AA):
        assert mul(P, b) == K[j]
        assert mul(a, b) == K[j]

# Cp has basis p,a0,a1,a2. Cf has basis f=1-p.  The augmentation
# module U has basis u1,u2.  Q is the surjection Cp -> U.
Q = Matrix([[0, 1, 1, 1], [1, 0, 0, 0]])
J = Matrix([[0, 0], [-1, 0], [1, -1], [0, 1]])
assert Q * J == Matrix.zeros(2, 2)
assert Q.rank() == 2 and J.rank() == 2
# These explicit splittings prove the lattice kernel, not just its Q-rank.
for x in ((0, -1, 1, 0), (0, 0, -1, 1)):
    assert Q * Matrix(x) == Matrix.zeros(2, 1)
assert Q[:, :2].det() == -1
assert J[1:3, :].det() == 1
for a in AA:
    assert aug(a[0]) == ((0, 1), (0, 0))
assert aug(P[0]) == ((0, 0), (0, 1))

# On the right column augmentation, Vf = Z v3 and Vp = Z{v1,v2}.
v3_ai = [list(Matrix(aug(a[1]))[:, 2]) for a in AA]
assert v3_ai == [[1, 0, 0], [-1, 1, 0], [0, -1, 0]]
D = Matrix.hstack(Matrix(v3_ai[1]) - Matrix(v3_ai[0]),
                  Matrix(v3_ai[2]) - Matrix(v3_ai[1]))[:2, :]
assert D == Matrix([[-2, 1], [1, -2]])
S = smith_normal_form(D, domain=ZZ)
assert [abs(int(S[i, i])) for i in range(2)] == [1, 3]

out = {
    "scope": "Complete short integral projective resolution certificate for the selected 17-element monoid",
    "order": 17,
    "minimal_band_shape": [3, 4],
    "actors": ACTORS,
    "table": table,
    "aperiodic_identity": "x^2=x^3 for every actor",
    "Cp_to_U": Q.tolist(),
    "Cf_squared_to_Cp": J.tolist(),
    "tensor_differential": D.tolist(),
    "tensor_smith_diagonal": [1, 3],
    "tensor_differential_determinant": int(D.det()),
    "integral_reduced_homology": {"degree_2": "Z/3", "all_other_degrees": "0"},
    "all_degree_reason": "The displayed exact projective resolution has length one and its tensor differential is injective",
    "recognition": "Simply connected CW space with this integral homology is homotopy equivalent to M(Z/3,2) by the Hurewicz extension and homological Whitehead theorem"
}
(HERE / "upper_resolution.json").write_text(json.dumps(out, indent=2, default=int) + "\n")
print(json.dumps({k: v for k, v in out.items() if k not in ("actors", "table")}, indent=2, default=int))
