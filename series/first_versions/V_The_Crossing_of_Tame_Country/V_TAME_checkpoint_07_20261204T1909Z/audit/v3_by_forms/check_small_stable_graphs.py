"""Independent exact enumeration of the four positive stable-graph cases.

This verifies the finite contraction certificate, not the infinite families
or the mathematical interpretation as stable-curve closures.
"""
from itertools import product, permutations, combinations_with_replacement
import json


def canonical(weights, legs, edges):
    n = len(weights)
    rows = []
    for perm in permutations(range(n)):
        new_weights = [0] * n
        for old, new in enumerate(perm):
            new_weights[new] = weights[old]
        rows.append((tuple(new_weights), tuple(perm[v] for v in legs),
                     tuple(sorted(tuple(sorted((perm[a], perm[b]))) for a, b in edges))))
    return min(rows)


def connected(n, edges):
    seen = {0}
    while True:
        previous = set(seen)
        for a, b in edges:
            if a in seen or b in seen:
                seen.update((a, b))
        if seen == previous:
            return len(seen) == n


def enumerate_graphs(genus, marks):
    found = set()
    for n in range(1, 2 * genus - 2 + marks + 1):
        pairs = [(a, b) for a in range(n) for b in range(a, n)]
        for weights in product(range(genus + 1), repeat=n):
            if sum(weights) > genus:
                continue
            edge_count = genus + n - 1 - sum(weights)
            for edges in combinations_with_replacement(pairs, edge_count):
                if not connected(n, edges):
                    continue
                for legs in product(range(n), repeat=marks):
                    degree = [0] * n
                    for a, b in edges:
                        degree[a] += 1
                        degree[b] += 1
                    for a in legs:
                        degree[a] += 1
                    if all(2 * weights[a] - 2 + degree[a] > 0 for a in range(n)):
                        found.add(canonical(weights, legs, edges))
    return sorted(found, key=lambda row: (len(row[2]), row))


def contract(row, index):
    weights, legs, edges = row
    a, b = edges[index]
    rest = edges[:index] + edges[index + 1:]
    if a == b:
        new_weights = list(weights)
        new_weights[a] += 1
        return canonical(new_weights, legs, rest)
    survivors = [v for v in range(len(weights)) if v != b]
    remap = {v: survivors.index(a if v == b else v) for v in range(len(weights))}
    new_weights = [weights[v] for v in survivors]
    new_weights[remap[a]] += weights[b]
    return canonical(new_weights, [remap[v] for v in legs],
                     [(remap[x], remap[y]) for x, y in rest])


def check(genus, marks):
    rows = enumerate_graphs(genus, marks)
    indices = {row: i + 1 for i, row in enumerate(rows)}
    parents = [set(indices[contract(row, k)] for k in range(len(row[2]))) for row in rows]
    ancestors = []
    for i, ps in enumerate(parents, 1):
        value = {i}
        for p in ps:
            assert p < i
            value.update(ancestors[p - 1])
        ancestors.append(value)
    counts = dict(empty=0, greatest=0, failure=0)
    for i in range(1, len(rows) + 1):
        for j in range(i + 1, len(rows) + 1):
            common = {k + 1 for k, a in enumerate(ancestors) if {i, j} <= a}
            if not common:
                counts['empty'] += 1
                continue
            possible = set(common)
            for k in common:
                possible.intersection_update(ancestors[k - 1])
            counts['greatest' if len(possible) == 1 else 'failure'] += 1
    return dict(type=[genus, marks], rows=rows,
                contractions=[sorted(p) for p in parents], counts=counts)


if __name__ == '__main__':
    output = [check(g, m) for g, m in [(1, 1), (1, 2), (2, 0), (1, 3)]]
    print(json.dumps(output, indent=2))
