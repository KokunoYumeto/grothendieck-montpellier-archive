"""Independent, exact dimension control for two bounded arXiv-v1 labels."""
from pathlib import Path
from itertools import product
import json
import sympy as s

V = s.Matrix.hstack(*(s.Matrix(v) for v in product((-1, 1), repeat=3)))
H = s.Matrix.hstack(*(sign * s.eye(3)[:, i] for i in range(3) for sign in (-1, 1)))
d, n, m = 3, V.cols, H.cols
S = s.ones(n, m) - V.T * H
W = s.Matrix.vstack(s.Matrix([[1, 0, 0, 0]]), s.ones(n, 1).row_join(V.T), s.ones(m, 1).row_join(-H.T))
X = W * W.T
assert (d, n, m) == (3, 8, 6)
assert H.shape == (3, 6) and (H.T * H).shape == (6, 6)
assert s.ones(n, n).shape != (H.T * H).shape
assert X.shape == (15, 15) and X.rank() == 4
assert S.rank() == 4 and sum(v == 0 for v in S) == 24
assert set(S) == {0, 2}
assert all(X[1+i, 1+i] == 4 for i in range(n))
records = [
    {"id": "v1-p3-constant-vector", "status": "PASS", "dimension": d, "facets": m,
     "required_entries": m, "printed_final_index": d},
    {"id": "v1-p7-gram-block", "status": "PASS", "normal_gram_shape": [m, m],
     "printed_ones_shape": [n, n], "correct_gram_shape": list(X.shape),
     "correct_rank": int(X.rank()), "zero_slacks": 24},
]
out = Path(__file__).with_suffix('.json')
out.write_text(json.dumps({"scope": "Chen et al. arXiv:2502.01878v1 only; no published-version claim", "records": records}, indent=2) + '\n')
print(f'{len(records)} exact dimension records PASS')
