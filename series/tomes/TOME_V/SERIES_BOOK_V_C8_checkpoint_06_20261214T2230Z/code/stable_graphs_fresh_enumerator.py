"""Fresh finite stable-graph enumeration from vertex refinements.

Written 2026-12-09 by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
No inherited stable-graph proof or code was consulted.
Canonical graph = (weights, leg owners, sorted unordered edge endpoints).
"""
from __future__ import annotations

import itertools
import json
import sys
from collections import defaultdict
from functools import lru_cache


@lru_cache(maxsize=None)
def canonical(weights, legs, edges):
    n = len(weights)
    best = None
    # Enumerating every relabelling makes the isomorphism test transparent.
    for p in itertools.permutations(range(n)):
        ws = [0] * n
        for i, w in enumerate(weights):
            ws[p[i]] = w
        candidate = (tuple(ws), tuple(p[v] for v in legs),
                     tuple(sorted(tuple(sorted((p[u], p[v]))) for u, v in edges)))
        if best is None or candidate < best:
            best = candidate
    return best


def stable(weights, legs, edges):
    val = [0] * len(weights)
    for v in legs:
        val[v] += 1
    for u, v in edges:
        val[u] += 1
        val[v] += 1
    return all(2 * w - 2 + d > 0 for w, d in zip(weights, val))


def refinements(graph):
    weights, legs, edges = graph
    n = len(weights)
    ans = set()
    for v, w in enumerate(weights):
        # Reverse a loop contraction.
        if w:
            ws = list(weights)
            ws[v] -= 1
            es = tuple(edges) + ((v, v),)
            if stable(ws, legs, es):
                ans.add(canonical(tuple(ws), legs, tuple(sorted(es))))
        # Reverse a non-loop contraction, treating both flags of a loop separately.
        flags = [('l', i, 0) for i, x in enumerate(legs) if x == v]
        flags += [('e', i, side) for i, e in enumerate(edges)
                  for side in (0, 1) if e[side] == v]
        for a in range(w + 1):
            for mask in range(1 << len(flags)):
                ws = list(weights) + [w - a]
                ws[v] = a
                ls = list(legs)
                es = [list(e) for e in edges]
                for bit, (kind, i, side) in enumerate(flags):
                    owner = n if (mask >> bit) & 1 else v
                    if kind == 'l':
                        ls[i] = owner
                    else:
                        es[i][side] = owner
                es.append([v, n])
                es = tuple(sorted(tuple(sorted(e)) for e in es))
                if stable(ws, ls, es):
                    ans.add(canonical(tuple(ws), tuple(ls), es))
    return ans


def contract(graph, i):
    weights, legs, edges = graph
    a, b = edges[i]
    es = edges[:i] + edges[i + 1:]
    ws = list(weights)
    if a == b:
        ws[a] += 1
        return canonical(tuple(ws), legs, es)
    ws[a] += ws[b]
    del ws[b]
    def vertex(v):
        if v == b:
            return a
        return v - (v > b)
    ls = tuple(vertex(v) for v in legs)
    es = tuple(sorted(tuple(sorted((vertex(u), vertex(v)))) for u, v in es))
    return canonical(tuple(ws), ls, es)


def enumerate_graphs(g, m):
    if 2 * g - 2 + m <= 0:
        raise ValueError('unstable pair')
    bound = 3 * g - 3 + m
    one = canonical((g,), (0,) * m, ())
    layers = [{one}]
    for e in range(bound):
        nxt = set()
        for graph in layers[-1]:
            nxt.update(refinements(graph))
        layers.append(nxt)
    graphs = sorted(set.union(*layers), key=lambda h: (len(h[2]), h))
    where = {h: i for i, h in enumerate(graphs)}
    immediate = [set() for _ in graphs]
    contractions = [set() for _ in graphs]
    for i, graph in enumerate(graphs):
        immediate[i] = {where[contract(graph, j)] for j in range(len(graph[2]))}
        contractions[i] = {i}
        for j in immediate[i]:
            contractions[i].update(contractions[j])
    failures = []
    for a in range(len(graphs)):
        for b in range(a + 1, len(graphs)):
            common = {i for i, ds in enumerate(contractions) if a in ds and b in ds}
            coarsest = sorted(i for i in common if not (immediate[i] & common))
            if len(coarsest) > 1:
                failures.append({'pair': [a, b], 'coarsest_common_refinements': coarsest})
    return {'g': g, 'm': m, 'count': len(graphs),
            'layers': [len(s) for s in layers],
            'graphs': [{'id': i, 'weights': h[0], 'legs': h[1], 'edges': h[2],
                        'one_edge_contractions': sorted(immediate[i]),
                        'all_contractions': sorted(contractions[i])}
                       for i, h in enumerate(graphs)],
            'failures': failures}


if __name__ == '__main__':
    g, m = map(int, sys.argv[1:3])
    result = enumerate_graphs(g, m)
    destination = sys.argv[3] if len(sys.argv) > 3 else None
    if destination:
        with open(destination, 'w') as stream:
            json.dump(result, stream, indent=2)
    else:
        print(json.dumps(result, indent=2))
    print(json.dumps({k: result[k] for k in ('g', 'm', 'count', 'layers')}), file=sys.stderr)
    print('failure pairs:', len(result['failures']), file=sys.stderr)
