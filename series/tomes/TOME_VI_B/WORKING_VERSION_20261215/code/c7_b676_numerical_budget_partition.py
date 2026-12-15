#!/usr/bin/env python3
"""Exact integer-budget control for the completed B676 proof assembly.

This program enumerates necessary Rees cardinality parameters, not finite
monoids or actions.  Named proof branches are mathematical inputs.  The
only upper-model check here counts its literal domains and codomains.
It does not recompute the model's homotopy type, Tor groups, or cups.
"""

from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "code/c6_cp2_category22_independent/category22_definition.json"
OUTPUT = ROOT / "work_notes/c7_b676_numerical_budget_partition.json"


def rees_parameters(m):
    """All positive r,c,g with t=m-rcg>=0 and the unital t=0 rule."""
    for r in range(1, m + 1):
        for c in range(1, m // r + 1):
            for g in range(1, m // (r * c) + 1):
                t = m - r * c * g
                # If the whole monoid is completely simple, its identity
                # forces one row and one column.  It is then a group.
                if t == 0 and (r != 1 or c != 1):
                    continue
                yield r, c, g, t


def proof_branch(case, omit_last_four_row_case=False):
    m, s, r, c, g, t = case
    assert m >= 1 and s >= 1 and m + s <= 20
    assert r >= 1 and c >= 1 and g >= 1 and t >= 0
    assert m == r * c * g + t
    if s <= 4:
        return "ordinary_states_at_most_four_B874_complete_argument"
    if m <= 12:
        return "sources_at_most_twelve_arbitrary_states"
    assert 13 <= m <= 15 and 5 <= s <= 20 - m
    if r <= 2:
        return "two_minimal_rows_arbitrary_groups"
    if c == 1:
        return "one_column_actual_fixed_state_quotient"
    assert t >= 1
    if g > 1:
        if (r, c, g) == (3, 2, 2) and 1 <= t <= 3:
            return "three_rows_at_most_four_outside_arbitrary_groups"
        return None
    if r == 3 and c == 2:
        return "three_rows_two_columns_integral_parity"
    if r == 3 and c in (3, 4) and t <= 4:
        return "three_rows_at_most_four_outside_arbitrary_groups"
    if r == 3 and c == 3 and (t, s) in ((5, 5), (5, 6), (6, 5)):
        return "three_rows_three_columns_actual_fold_or_compression"
    if r == 4 and c == 2 and 5 <= t <= 7 and 5 <= s <= 12 - t:
        if omit_last_four_row_case and (r, c, g, t, s) == (4, 2, 1, 7, 5):
            return None
        return "four_rows_two_columns_corrected_residual"
    if r == 4 and c == 3 and 1 <= t <= 3 and 5 <= s <= 7:
        return "four_rows_three_columns_actual_fold_or_full_core"
    if r >= 5 and c == 2 and t <= 4:
        return "two_columns_projective_full_core_and_five_outside_bound"
    if (r, c, t, s) == (5, 2, 5, 5):
        return "five_row_five_outside_five_state_endpoint"
    return None


def record(case):
    return dict(zip(("m", "s", "r", "c", "g", "t"), case))


budget_pairs = [(m, s) for m in range(1, 21) for s in range(21 - m)]
empty_pairs = [(m, s) for m, s in budget_pairs if s == 0]
positive_pairs = [(m, s) for m, s in budget_pairs if s > 0]
assert len(empty_pairs) == 20 and len(positive_pairs) == 190
cases = [(m, s, r, c, g, t)
         for m, s in positive_pairs
         for r, c, g, t in rees_parameters(m)]
assert len(cases) == len(set(cases))
assert set((m, s) for m, s, *_ in cases) == set(positive_pairs)
covered = [(case, proof_branch(case)) for case in cases]
uncovered = [record(case) for case, branch in covered if branch is None]
assert uncovered == []

negative_uncovered = [record(case) for case in cases
                      if proof_branch(case, omit_last_four_row_case=True) is None]
assert negative_uncovered == [{"m": 15, "s": 5, "r": 4, "c": 2, "g": 1, "t": 7}]

reduced_cases = [(case, branch) for case, branch in covered
                 if case[0] >= 13 and case[1] >= 5 and case[2] >= 3 and case[3] >= 2]
parameter_rows = sorted({(r, c, g) for (m, s, r, c, g, t), _ in reduced_cases})
assert parameter_rows == [(3, 2, 1), (3, 2, 2), (3, 3, 1), (3, 4, 1),
                          (4, 2, 1), (4, 3, 1), (5, 2, 1), (6, 2, 1), (7, 2, 1)]

model_bytes = MODEL.read_bytes()
model = json.loads(model_bytes)
assert model["objects"] == [0, 1]
assert len(model["source"]) == len(model["target"]) == len(model["arrow_names"])
hom_counts = Counter(zip(model["source"], model["target"]))
assert hom_counts == {(0, 0): 18, (1, 1): 1, (0, 1): 3}
assert len(model["identities"]) == 2
for obj, identity in zip(model["objects"], model["identities"]):
    assert model["source"][identity] == obj == model["target"][identity]
assert sum(hom_counts.values()) == 22 == 18 + 3 + 1

result = {
    "author": "GPT-6 Astra Pro; /root/four_state_reproof; reasoning effort not exposed",
    "utc_completed": datetime.now(timezone.utc).isoformat(),
    "scope": "Exact necessary-integer Rees budget coverage and the literal upper-model arrow count only. No monoid/action census, homotopy computation, or historical replay.",
    "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "budget": "m>=1, s>=0, m+s+1<=21; r,c,g>=1, t=m-rcg>=0; t=0 requires r=c=1",
    "all_state_source_budget_pairs": len(budget_pairs),
    "empty_state_pairs_disconnected": len(empty_pairs),
    "positive_state_source_pairs": len(positive_pairs),
    "necessary_positive_Rees_parameter_cases": len(cases),
    "proof_branch_case_counts": dict(sorted(Counter(branch for _, branch in covered).items())),
    "uncovered": uncovered,
    "reduced_orders_13_through_15_cases": [dict(record(case), proof_branch=branch) for case, branch in reduced_cases],
    "negative_control": {
        "mutation": "Remove only the four-row/two-column/g=1/outside=7/five-state branch instance.",
        "expected_failure_detected": True,
        "uncovered": negative_uncovered,
    },
    "upper_model": {
        "path": str(MODEL.relative_to(ROOT)),
        "sha256": hashlib.sha256(model_bytes).hexdigest(),
        "source_corner_arrows": hom_counts[(0, 0)],
        "sink_corner_arrows": hom_counts[(1, 1)],
        "crossing_arrows": hom_counts[(0, 1)],
        "reverse_arrows": hom_counts[(1, 0)],
        "identities_included": len(model["identities"]),
        "total_arrows": sum(hom_counts.values()),
        "scope": "Domains, codomains, identities, and cardinalities read from the existing literal definition; associativity and homotopy type are established prerequisites, not rerun here.",
    },
    "result": "pass",
}
with OUTPUT.open("x") as output:
    json.dump(result, output, indent=2)
    output.write("\n")
print(json.dumps({key: value for key, value in result.items()
                  if key != "reduced_orders_13_through_15_cases"}, indent=2))
