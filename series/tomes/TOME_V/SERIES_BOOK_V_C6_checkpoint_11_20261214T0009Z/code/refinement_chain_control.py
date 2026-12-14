"""Independent definitions-based control for subdivision versus maximality.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6.
The weak support axiom uses a refining figure witness. An interior-lieu
variant is tested separately and is not silently identified with a manuscript.
"""
from itertools import combinations, product
from pathlib import Path
import datetime
import json

def powerset(values):
    values = tuple(values)
    return [frozenset(c) for n in range(len(values) + 1)
            for c in combinations(values, n)]

def inspect(chain, remove_delta=False):
    M = (0, 1)
    le = lambda x, y: x == y or (chain and x == 0 and y == 1)
    ref = le
    delta = lambda x, y: x != y and not remove_delta
    down = lambda y: frozenset(x for x in M if le(x, y))
    rho = lambda x, y: ref(x, y) and all(
        le(y, z) for z in down(y) if ref(x, z))
    comp = lambda x, y: all(delta(u, v)
                            for u in down(x) - down(y)
                            for v in down(y) - down(x))
    figures = [A for A in powerset(M)
               if all(down(x) <= A for x in A)
               and all(comp(x, y) for x in A for y in A)]
    compat = lambda A, B: all(comp(x, y) for x in A for y in B)
    orth = lambda A, B: compat(A, B) and not A.intersection(B)
    primitive_orth = lambda A, B: all(delta(x, y) for x in A for y in B)
    fref = lambda A, B: all(any(ref(x, y) for y in B) for x in A)
    restrict = lambda P, K: frozenset(x for x in P
                                     if any(ref(x, y) for y in K))
    lieux = frozenset(x for x in M if all(y == x for y in M if ref(y, x)))
    ell = lambda A: frozenset(p for p in lieux if any(ref(p, x) for x in A))
    interior = lambda x: frozenset(p for p in lieux if rho(p, x))
    polar = lambda A: frozenset(H for H in figures if orth(H, A))
    subdivision = lambda P, F: fref(P, F) and polar(P) == polar(F)
    maximal = lambda P, F: fref(P, F) and not any(
        P < Q and fref(Q, F) for Q in figures)
    order = lambda r: all(r(x, x) for x in M) and all(
        not (r(x, y) and r(y, x)) or x == y for x, y in product(M, repeat=2)) and all(
        not (r(x, y) and r(y, z)) or r(x, z) for x, y, z in product(M, repeat=3))
    checks = {}
    checks['Mag1'] = order(le) and order(ref) and all(
        not le(x, y) or ref(x, y) for x, y in product(M, repeat=2))
    checks['Mag2'] = all(any(all(le(c, z) for z in down(y) if ref(x, z))
                             for c in down(y) if ref(x, c))
                         for x, y in product(M, repeat=2) if ref(x, y))
    checks['Mag3'] = all(not delta(x, x) for x in M) and all(
        delta(x, y) == delta(y, x) for x, y in product(M, repeat=2)) and all(
        not (delta(x, y) and rho(u, x) and rho(v, y)) or delta(u, v)
        for x, y, u, v in product(M, repeat=4))
    checks['Mag4'] = all(delta(y, z) for x in M
                         for y in down(x) for z in down(x) if y != z)
    checks['figure_disjointness_matches_primitive_definition'] = all(
        orth(A, B) == primitive_orth(A, B) for A, B in product(figures, repeat=2))
    checks['bounded_joins'] = all(frozenset().union(*family) in figures
        for family in powerset(figures)
        if any(all(A <= F for A in family) for F in figures))
    checks['stratum_generation'] = all(frozenset().union(*(down(x) for x in A)) == A
                                      for A in figures)
    checks['pairwise_compatibility'] = all(
        compat(A, B) == any(A <= F and B <= F for F in figures)
        for A, B in product(figures, repeat=2))
    checks['L1'] = all(interior(x) for x in M)
    checks['L2'] = all(orth(down(x), down(y)) == all(
        orth(down(p), down(q)) for p in ell(down(x)) for q in ell(down(y)))
        for x, y in product(M, repeat=2))
    checks['L3'] = all(orth(down(p), down(q))
        for x, y in product(M, repeat=2) if comp(x, y) and x != y
        for p in interior(x) for q in interior(y))
    eligible = [(F, G, P, Q) for F, G, P, Q in product(figures, repeat=4)
                if compat(F, G) and fref(P, F) and fref(Q, G)]
    checks['C'] = all(not compat(restrict(P, F & G), restrict(Q, F & G))
                      or compat(P, Q) for F, G, P, Q in eligible)
    checks['D'] = all(not orth(restrict(P, F & G), restrict(Q, F & G))
                      or orth(P, Q) for F, G, P, Q in eligible)
    checks['D0'] = all(not orth(F, G) or orth(P, Q) for F, G, P, Q in eligible)
    weak = []
    strong = []
    for P, F in product(figures, repeat=2):
        if fref(P, F) and any(orth(H, P) and not orth(H, F) for H in figures):
            weak.append(any(fref(K, F) and orth(K, P) and not orth(K, F)
                            for K in figures))
    for x, P in product(M, figures):
        F = down(x)
        if fref(P, F) and any(orth(H, P) and not orth(H, F) for H in figures):
            strong.append(any(orth(down(p), P) and not orth(down(p), F)
                              for p in interior(x)))
    checks['At13_refining_figure_witness'] = all(weak)
    checks['interior_lieu_variant'] = all(strong)
    failures = [{'P': sorted(P), 'F': sorted(F), 'subdivision': subdivision(P, F),
                 'maximal': maximal(P, F)} for P, F in product(figures, repeat=2)
                if subdivision(P, F) != maximal(P, F)]
    return {'event_order': 'chain' if chain else 'antichain',
            'figures': [sorted(A) for A in figures],
            'lieux': sorted(lieux), 'interiors': {str(x): sorted(interior(x)) for x in M},
            'checks': checks, 'maximality_equivalence_failures': failures}

chain = inspect(True)
boolean = inspect(False)
broken = inspect(True, True)
assert all(value for name, value in chain['checks'].items()
           if name not in {'L1', 'interior_lieu_variant'})
assert not chain['checks']['L1']
assert not chain['checks']['interior_lieu_variant']
assert chain['maximality_equivalence_failures'] == [
    {'P': [0], 'F': [0, 1], 'subdivision': True, 'maximal': False}]
assert all(boolean['checks'].values())
assert not boolean['maximality_equivalence_failures']
assert not broken['checks']['Mag4']
result = {'checked_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'actor': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6; /root',
          'scope': 'Exhaustive finite checks of the displayed definitions; no assertion that the interior-lieu variant is the manuscript reading.',
          'chain': chain, 'boolean_positive_control': boolean,
          'negative_control_missing_primitive_pair_rejected': not broken['checks']['Mag4']}
out = Path(__file__).with_name('refinement_chain_control_results.json')
out.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
