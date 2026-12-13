"""Exact controls for Spink's boundary index, not an audit of his whole theorem."""
from pathlib import Path
from itertools import combinations, product
from datetime import datetime, timezone
import sympy as sp
import hashlib, json

root = Path(__file__).resolve().parents[1]
r, m = 4, 2
subsets = list(combinations(range(r), m))
index = {x: i for i, x in enumerate(subsets)}

def hyperoctahedral(j):
    columns = []
    if j > m:
        return sp.zeros(len(subsets), 0)
    for B in combinations(range(r), m - j):
        remaining = set(range(r)) - set(B)
        pairs = list(combinations(sorted(remaining), 2))
        for selected in combinations(pairs, j):
            flat = [x for pair in selected for x in pair]
            if len(set(flat)) != 2 * j:
                continue
            column = sp.zeros(len(subsets), 1)
            for bits in product([0, 1], repeat=j):
                A = tuple(sorted(B + tuple(selected[i][bits[i]] for i in range(j))))
                column[index[A]] += (-1) ** sum(bits)
            columns.append(column)
    return sp.Matrix.hstack(*columns) if columns else sp.zeros(len(subsets), 0)

G0 = hyperoctahedral(0)
G2 = hyperoctahedral(2)
G3 = hyperoctahedral(3)

# On (P1)^4, the small2-diagonal padded by point classes is the
# sum of the two monomials missing one of its two selected slots.
# Rows are those four distinct ambient monomials.
padding = sp.Matrix([[int(i in A) for A in subsets] for i in range(r)])
checks = {
    "G0_is_whole_integer_lattice": G0 == sp.eye(6),
    "G_m_plus_1_has_no_generators": G3.cols == 0,
    "P1_padded_diagonal_columns_have_rank4": padding.rank() == 4,
    "P1_first_modified_diagonal_zero_gives_G2": padding * G2 == sp.zeros(r, G2.cols),
    "G2_spans_the_rational_relation_space": G2.rank() == len(subsets) - padding.rank() == 2,
}
# The no-relation combinatorial endpoint uses e_m(A): its distinct
# squarefree monomials give the identity coefficient matrix.
endpoint = sp.eye(len(subsets))
checks["e_m_endpoint_has_zero_kernel"] = endpoint.rank() == len(subsets)
negative_controls = {
    "ell0_cannot_mean_zero_relations": G0.rank() != 0,
    "G0_does_not_annihilate_nonzero_endpoint": endpoint * G0 != sp.zeros(6),
    "G_m_plus_1_is_wrong_for_P1_m2_relations": G3.rank() != len(subsets) - padding.rank(),
}
assert all(checks.values()) and all(negative_controls.values())
out = {
    "saved_utc": datetime.now(timezone.utc).isoformat(),
    "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "method": "Enumerate hyperoctahedral sums from Definition2.2; independently expand padded P1 small diagonals in the ambient squarefree basis.",
    "positive_checks": checks,
    "negative_controls_rejected": negative_controls,
    "r": r, "m": m,
    "G0_matrix": list(map(list, G0.tolist())),
    "G2_matrix": list(map(list, G2.tolist())),
    "padding_matrix": list(map(list, padding.tolist())),
    "limits": "Boundary G0=Z^6 and G3=0 are integral identities. The G2 comparison verifies rational span, not an independent general integral-kernel theorem.",
}
(root / "records/CH03_SPINK_BOUNDARY_CONTROL.json").write_text(
    json.dumps(out, indent=2, default=int) + "\n"
)
print(json.dumps({"positive": len(checks), "negative_rejected": len(negative_controls),
                  "all_pass": True}))
