#!/usr/bin/env python3
"""Post-FINAL comparison only. Never rewrites frozen isolated records."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
from math import comb
import csv
import json

ROOT = Path(__file__).resolve().parents[3]
REC = ROOT / "SERIES_BOOK_I/TOME_I_B/records/independent"
RAW = ROOT / "work/tome_b_gct_isolated"
SOURCE_PATHS = [
    "SERIES_BOOK_I/TOME_I_B/records/INITIAL_OPEN_QUESTION_SCOPES.json",
    "SERIES_BOOK_I/TOME_I_B/records/INITIAL_QUESTION_GROUPS.tsv",
    "inputs/TOME_I_B/index/AG_OPEN_RECORDS.md",
    "inputs/TOME_I_B/index/STACKS_INTEGRATION.jsonl",
    "inputs/TOME_I_B/our_papers/prepared/E_GCT_MULTIPLICITY/paper.tex",
    "inputs/TOME_I_B/our_papers/prepared/E_GCT_PADDED/paper.tex",
]


def sizes(m):
    h = m - 1
    rows = []
    for b in range(1, m + 1):
        q, s = divmod(h, b)
        old = b*m - b*(b-1)//2 + (q+2)*h - b*q*(q+1)//2
        new = b*m - b*(b-1)//2 + (q+1)*m - b*q*(q+1)//2 + (b-1)*q - 1
        assert old - new == s
        rows.append(dict(b=b, q=q, remainder=s, B_b=old, N_b=new))
    B = min(r["B_b"] for r in rows)
    N = min(r["N_b"] for r in rows)
    return dict(m=m, B4=B, N=N, improvement=B-N,
                old_minimizers=[r["b"] for r in rows if r["B_b"] == B],
                new_minimizers=[r["b"] for r in rows if r["N_b"] == N])


def mixed_size(m, k, s):
    R = 5-k
    candidates = []
    for p in range(k-1):
        q = k-2-p
        for u in range(s):
            v = s-1-u
            S = comb(m+p, p)*comb(R+u, u) + comb(m+q, q)*comb(R+v, v)-1
            candidates.append((S, p, q, u, v))
    S, p, q, u, v = min(candidates)
    if k == 2:
        a = (s-1)//2
        assert S == comb(a+3, 3) + comb(s-1-a+3, 3)-1
    if k == 4:
        assert S == min((m+1)*(s+1)-1, comb(m+2, 2)+s-1)
    return dict(S=S, p=p, q=q, u=u, v=v)


def main():
    now = datetime.now(timezone.utc).isoformat()
    source_hashes = []
    for rel in SOURCE_PATHS:
        b = (ROOT / rel).read_bytes()
        source_hashes.append(dict(path=rel, sha256=sha256(b).hexdigest(), bytes=len(b)))
    target = "AG:E:map-complexity-20261124:NK-3"
    with (ROOT / SOURCE_PATHS[1]).open() as f:
        groups = list(csv.DictReader(f, delimiter="\t"))
    group_matches = [r for r in groups if any(target in v for v in r.values())]
    assert not group_matches
    table = [sizes(m) for m in range(17, 101)]
    assert table[0]["B4"] == 115 and table[0]["N"] == 114
    assert sizes(25)["B4"] == sizes(25)["N"] == 202
    assert sizes(100)["B4"] == 1528 and sizes(100)["N"] == 1527
    assert all(r["N"] <= r["B4"] for r in table)
    # Must-fail claims: global equality and global strict improvement are both false.
    controls = {
        "claim_N_always_equals_B4_rejected_at_17": sizes(17)["N"] != sizes(17)["B4"],
        "claim_N_always_strictly_less_than_B4_rejected_at_25": sizes(25)["N"] == sizes(25)["B4"],
        "compressed_lambda2_does_not_imply_lambda4_bound_example": {
            "lambda": [114, 26, 26, 2], "lambda4_at_most_3": True,
            "lambda2_above_compressed_bound_4_at_n24": True,
        },
    }
    mixed_table = {str(k): {str(s): mixed_size(17,k,s) for s in range(1,10)} for k in (2,3,4)}
    for m in (17,24,34,50,100):
        for s in range(1,31):
            for k in (2,3,4):
                mixed_size(m,k,s)
    result = dict(created_at_utc=now,
        status="Post-FINAL inherited comparison; no central adjudication",
        source_hashes=source_hashes,
        baseline_group_exact_target_matches=len(group_matches),
        old_new_size_table=table,
        m17_mixed_tree_thresholds=mixed_table,
        controls=controls,
        caveat="Finite calculations illustrate exact formulas; all-m conclusions use the algebraic identities in the comparison report.")
    out = REC / "GCT_FOUR_ROW_ISOLATED_POST_FINAL_COMPARISON_DATA.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    raw = dict(created_at_utc=now, authorization="Parent explicitly authorized inherited B proof reading after FINAL freeze.", source_hashes=source_hashes)
    (RAW / "postfinal_source_hash_receipt.json").write_text(json.dumps(raw, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps(dict(output=str(out), sha256=sha256(out.read_bytes()).hexdigest(), timestamp=now, controls=controls), indent=2))


if __name__ == "__main__":
    main()
