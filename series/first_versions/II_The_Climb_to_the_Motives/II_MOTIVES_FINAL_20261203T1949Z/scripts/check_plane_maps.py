"""Replay the finite-dimensional correspondence identities used in the exposition.

This verifies the matrix calculation, not existence of geometric projectors.
"""
import json
from pathlib import Path
import sympy as s

out = []
for d in (1, 3):
    F = s.diag(1, -1)
    u = s.Matrix([[0, -d], [1, 0]])
    E = (s.eye(2) + F) / 2
    b = s.diag(1, d)
    inclusions = [E, u * E]
    retractions = [E, -s.Rational(1, d) * E * u]
    assert F * u == -u * F
    assert u * u == -d * s.eye(2)
    assert F.T * b == b * F
    assert u.T * b == -b * u
    for a in range(2):
        for j in range(2):
            assert retractions[a] * inclusions[j] == (E if a == j else s.zeros(2))
    assert sum((inclusions[a] * retractions[a] for a in range(2)), s.zeros(2)) == s.eye(2)
    out.append({"d": d, "relations": "passed", "retractions": "passed", "tensor_gram": [1, d, d, d*d]})

path = Path(__file__).resolve().parents[1] / "audit" / "plane_maps_check.json"
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps({"scope": "matrix identities only", "results": out}, indent=2) + "\n")
print(path.read_text())
