#!/usr/bin/env python3
"""Literal three-point augmentation matrices; no census data is an input.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.
Basis: [1]-[0], [2]-[0]. The first basis line is invariant.
"""
from itertools import product
from pathlib import Path
import json

BASE = Path(__file__).resolve().parent


def matrix(f):
    return (int(f[1] == 1) - int(f[0] == 1),
            int(f[2] == 1) - int(f[0] == 1),
            int(f[1] == 2) - int(f[0] == 2),
            int(f[2] == 2) - int(f[0] == 2))


def main():
    lifts = {}
    for f in product(range(3), repeat=3):
        a, b, c, d = matrix(f)
        if c == 0:
            lifts.setdefault((a, b, d), []).append(f)
    mats = sorted(lifts)
    index = {x: i for i, x in enumerate(mats)}
    multiplication = [[index[(a * aa, a * bb + b * dd, d * dd)]
                       for aa, bb, dd in mats] for a, b, d in mats]
    zero = index[(0, 0, 0)]
    identity = index[(1, 0, 1)]
    swap = index[(-1, -1, 1)]  # (0 1) on the three points
    result = dict(
        attribution="GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6",
        definition="All transformations of {0,1,2} preserving Q([1]-[0]) on augmentation; constants identified.",
        matrices=[dict(index=i, upper_triangular=list(x), transformations=lifts[x])
                  for i, x in enumerate(mats)],
        multiplication=multiplication, zero=zero, identity=identity, swap=swap,
        transformations=sum(map(len, lifts.values())), matrix_count=len(mats),
    )
    (BASE / "row_actions.json").write_text(json.dumps(result, indent=2) + "\n")
    lines = [f"{len(mats)} {zero} {identity} {swap}"]
    lines += [" ".join(map(str, x)) for x in mats]
    lines += [" ".join(map(str, row)) for row in multiplication]
    (BASE / "row_actions.txt").write_text("\n".join(lines) + "\n")
    print(json.dumps({k: result[k] for k in ("transformations", "matrix_count", "zero", "identity", "swap")}))


if __name__ == "__main__":
    main()
