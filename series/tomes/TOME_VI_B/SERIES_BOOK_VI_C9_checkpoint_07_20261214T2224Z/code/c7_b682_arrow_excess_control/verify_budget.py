#!/usr/bin/env python3
"""Fresh arithmetic audit for the B682 proof; no category census or target import."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json

started = datetime.now(timezone.utc).isoformat()
profiles = [(d,p,r) for d in range(9) for p in range(9) for r in range(9)
            if d+p+r <= 8]
assert len(profiles) == 165
nonsemisimple = [(d,p,r) for d,p,r in profiles if d >= 2 and p >= 1]
assert all(r <= 5 for d,p,r in nonsemisimple)
long_odd_cycle = [(d,p,r) for d,p,r in nonsemisimple if p >= 5]
assert all(r <= 1 for d,p,r in long_odd_cycle)
triangle = [(d,p,r) for d,p,r in nonsemisimple if p >= 3 and r >= 1]
assert len(triangle) == 10
assert all(d <= 4 and r <= 3 for d,p,r in triangle)
assert [x for x in triangle if x[2] == 3] == [(2,3,3)]
assert all(d <= 3 for d,p,r in triangle if r == 2)
assert all(6+d+p <= 13 for d,p,r in triangle)
assert all(9+d+p <= 15 for d,p,r in triangle if r == 2)
assert all(3+d+p <= 11 for d,p,r in profiles)
five_chain = [(d,p,r) for d,p,r in profiles if p >= 1 and r >= 6]
assert all(d+p <= 2 for d,p,r in five_chain)

large = []
for m in range(5,10):
    for degree in range(1,6):
        for r in range(9):
            rest = 8-(m-1)-degree-r
            if rest < 0:
                continue
            assert degree <= 4 and r <= 4-degree
            if degree >= 2:
                assert m <= 7
                if m >= 6:
                    assert rest <= 1
                if r > 0:
                    assert rest <= 1
            if degree == 4:
                assert (m,r,rest) == (5,0,0)
            if degree == 3 and r == 1:
                assert (m,rest) == (5,0)
            large.append(dict(m=m,degree=degree,R=r,max_other_corner_and_parallel_excess=rest))

leaf_arms = []
for m in range(5,10):
    for neighbor in range(1,10):
        for states in range(2,10):
            local_excess=(m-1)+(neighbor-1)+(states-1)
            if local_excess > 8:
                continue
            assert m+neighbor+states <= 11
            assert neighbor <= 4
            remaining_excess_bound=8-(m+states-2)
            assert remaining_excess_bound <= 3
            leaf_arms.append(dict(m=m,neighbor=neighbor,states=states,
                                  arrows=m+neighbor+states,
                                  remaining_excess_bound=remaining_excess_bound))
assert all(d <= 3 for d,p,r in profiles if d+p+r <= 3)
assert not [(d,p,r) for d,p,r in profiles if d+p+r <= 3 and p >= 3 and r >= 1]

out=Path(__file__).resolve().parent
result=dict(
    scope="Arithmetic exhaustion of the D+P+R≤8 cases used in the statement-first proof. This does not enumerate categories, prove input lemmas, or compute the full target theorem.",
    started_utc=started,completed_utc=datetime.now(timezone.utc).isoformat(),
    original_B682_proof_read=False,success=True,
    all_budget_profile_count=len(profiles),
    nonsemisimple_positive_parallel_profile_count=len(nonsemisimple),
    possible_fully_parallel_triangle_profiles=[dict(D=d,P=p,R=r) for d,p,r in triangle],
    possible_five_chain_budget_profiles=[dict(D=d,P=p,R=r) for d,p,r in five_chain],
    large_corner_degree_profiles=large,
    leaf_arm_profiles=leaf_arms,
    producer=dict(file="verify_budget.py",bytes=Path(__file__).stat().st_size,
                  sha256=sha256(Path(__file__).read_bytes()).hexdigest()))
p=out/"budget_report.json";tmp=p.with_suffix(".json.tmp")
tmp.write_text(json.dumps(result,indent=2)+"\n");tmp.replace(p)
print(json.dumps({k:result[k] for k in ["success","started_utc","completed_utc",
    "all_budget_profile_count","nonsemisimple_positive_parallel_profile_count",
    "possible_fully_parallel_triangle_profiles","possible_five_chain_budget_profiles",
    "producer"]},indent=2))

