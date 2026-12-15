#!/usr/bin/env python3
"""Independent coverage replay for the bounded B676 pair-image census.

Brute-forces the 16-element H subsets, tests affine origins over Q by
exact elimination, then extends all 54 bad H tables without symmetry
pruning.  Symmetries are used only after the exhaustive construction.
No producer module is imported and no producer result is overwritten.
"""
import hashlib
import itertools
import json
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "code/c7_b676_four_rows_pair_image"
OUT = ROOT / "work_notes/c7_b676_residual_coverage_consumer_report.json"
data = json.loads((SRC / "actors.json").read_text())
actors = [(tuple(x), tuple(y)) for x, y in data["actors"]]
lookup = {value: i for i, value in enumerate(actors)}


def compose(f, g):
    return tuple(f[x] for x in g)


table = [[lookup[(compose(f, g), compose(v, u))]
          for g, v in actors] for f, u in actors]
assert table == data["product"]


def has_affine_origin(h):
    equations = []
    for a in h:
        f = actors[a][0]
        for i in range(4):
            equations.append([Fraction(int(f[j] == i) - int(i == j))
                              for j in range(4)] + [Fraction(0)])
    equations.append([Fraction(1)] * 5)
    rank = 0
    for j in range(4):
        pivot = next((i for i in range(rank, len(equations))
                      if equations[i][j]), None)
        if pivot is None:
            continue
        equations[rank], equations[pivot] = equations[pivot], equations[rank]
        scale = equations[rank][j]
        equations[rank] = [v / scale for v in equations[rank]]
        for i in range(len(equations)):
            if i != rank and equations[i][j]:
                scale = equations[i][j]
                equations[i] = [a - scale*b for a, b in zip(equations[i], equations[rank])]
        rank += 1
    return not any(all(v == 0 for v in row[:4]) and row[4] != 0
                   for row in equations)


all_h, bad_h = [], []
for size in range(1, 8):
    for tail in itertools.combinations(range(1, 16), size - 1):
        h = (0,) + tail
        members = set(h)
        if any(table[a][b] not in members for a in h for b in h):
            continue
        all_h.append(h)
        if not has_affine_origin(h):
            bad_h.append(h)
assert len(all_h) == 159 and len(bad_h) == 54


def bounded_closure(seed):
    members = set(seed)
    if len(members) > 7:
        return None
    while True:
        new = {table[a][b] for a in members for b in members
               if table[a][b] < 72} - members
        if not new:
            return tuple(sorted(members))
        members.update(new)
        if len(members) > 7:
            return None


raw = set()
for h in bad_h:
    todo, seen = [h], {h}
    while todo:
        current = todo.pop()
        for a in range(16, 72):
            if a in current:
                continue
            nxt = bounded_closure(current + (a,))
            if nxt is None:
                continue
            assert tuple(x for x in nxt if x < 16) == h
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    raw.update(seen)

# Derive actual conjugations independently, then quotient the full raw list.
syms = []
for p in itertools.permutations(range(4)):
    if {p[0], p[1]} not in ({0, 1}, {2, 3}):
        continue
    inv = tuple(p.index(i) for i in range(4))
    for q in ((0, 1), (1, 0)):
        syms.append([lookup[(tuple(p[f[inv[i]]] for i in range(4)),
                             tuple(q[g[q[j]]] for j in range(2)))]
                     for f, g in actors])
assert len(syms) == 16


def canonical(s):
    return min(tuple(sorted(g[a] for a in s)) for g in syms)


representatives = {canonical(s) for s in raw}
stored = {tuple(x) for x in json.loads((SRC / "candidates.json").read_text())}
assert representatives == stored
assert len(representatives) == 345
counts = {str(n): sum(len(s) == n for s in representatives) for n in range(3, 8)}
report = {
    "utc_completed": datetime.now(timezone.utc).isoformat(),
    "method": "All identity-containing H subsets of size at most seven; exact rational affine-origin equations; unpruned flat-extension closure for all 54 bad H sets; actual conjugation quotient only afterward.",
    "all_H_submonoids": len(all_h), "H_without_affine_origin": len(bad_h),
    "raw_pair_images": len(raw), "pair_image_representatives": len(representatives),
    "outside_distribution": counts, "matches_every_stored_candidate": True,
    "consumer_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "actors_sha256": hashlib.sha256((SRC / "actors.json").read_bytes()).hexdigest(),
    "candidates_sha256": hashlib.sha256((SRC / "candidates.json").read_bytes()).hexdigest(),
    "producer_outputs_unchanged": True, "result": "pass"
}
OUT.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
