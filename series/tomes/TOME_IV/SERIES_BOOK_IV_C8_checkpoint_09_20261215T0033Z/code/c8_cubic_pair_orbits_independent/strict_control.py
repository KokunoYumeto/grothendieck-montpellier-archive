"""Complete independent W(E6) relative-position calculation for Original 365.

Inputs are only the 27 integral line vectors, the six simple reflections,
and the already proved configuration definitions.  No other workspace code,
proof, certificate, or root computation is loaded.
"""
from collections import Counter, deque
from itertools import combinations
from pathlib import Path
import json


def dot(x, y):
    return x[0]*y[0]-sum(a*b for a, b in zip(x[1:], y[1:]))


def reflect(x, r):
    a = dot(x, r)
    return tuple(v+a*w for v, w in zip(x, r))


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    result = [0]*len(p)
    for i, j in enumerate(p):
        result[j] = i
    return tuple(result)


def closure(generators):
    identity = tuple(range(len(generators[0])))
    seen, queue = {identity}, deque([identity])
    while queue:
        p = queue.popleft()
        for g in generators:
            gp = compose(g, p)
            if gp not in seen:
                seen.add(gp)
                queue.append(gp)
    return tuple(sorted(seen))


e = [tuple([0]+[int(i == j) for j in range(6)]) for i in range(6)]
ell = {(i, j): tuple([1]+[-int(k in (i, j)) for k in range(6)])
       for i, j in combinations(range(6), 2)}
q = [tuple([2]+[-int(k != i) for k in range(6)]) for i in range(6)]
lines = tuple(e+list(ell.values())+q)
names = ([f'E{i+1}' for i in range(6)]
         + [f'L{i+1}{j+1}' for i, j in ell]
         + [f'Q{i+1}' for i in range(6)])
line_index = {v: i for i, v in enumerate(lines)}
name_index = {v: i for i, v in enumerate(names)}
adj = [frozenset(j for j, y in enumerate(lines) if i != j and dot(x, y) == 1)
       for i, x in enumerate(lines)]
universe = frozenset(range(27))


def independent(s):
    return all(j not in adj[i] for i, j in combinations(s, 2))


triangles = tuple(t for t in combinations(range(27), 3)
                  if all(j in adj[i] for i, j in combinations(t, 2)))
sixers = tuple(t for t in combinations(range(27), 6) if independent(t))
triads = tuple(t for t in combinations(range(27), 3) if independent(t))
grids = set()
for t in triads:
    ts = frozenset(t)
    grid = ts | {v for v in universe-ts if len(adj[v] & ts) == 2}
    assert len(grid) == 9
    grids.add(tuple(sorted(grid)))
grids = tuple(sorted(grids))
double_sixes = set()
for a in sixers:
    aset = frozenset(a)
    opposite = [frozenset(b) for b in sixers if not aset.intersection(b)
                and all(len(adj[x].intersection(b)) == 5 for x in a)
                and all(len(adj[y] & aset) == 5 for y in b)]
    assert len(opposite) == 1
    double_sixes.add(tuple(sorted(aset | opposite[0])))
knesers = tuple(sorted(tuple(sorted(universe-set(d))) for d in double_sixes))
catalog = {'T': triangles, 'G': grids, 'K': knesers, 'S': sixers}
assert {k: len(v) for k, v in catalog.items()} == {'T': 45, 'G': 120, 'K': 36, 'S': 72}
catalog_index = {k: {v: i for i, v in enumerate(values)} for k, values in catalog.items()}
canonical_names = {
    'T': ['E1', 'L12', 'Q2'],
    'G': ['E1', 'E2', 'E3', 'L12', 'L13', 'L23', 'Q1', 'Q2', 'Q3'],
    'K': [name for name in names if name.startswith('L')],
    'S': [f'E{i}' for i in range(1, 7)],
}
canonical = {k: tuple(sorted(name_index[n] for n in ns)) for k, ns in canonical_names.items()}
for k in catalog:
    assert canonical[k] in catalog_index[k]

basis = [tuple(a-b for a, b in zip(e[i], e[i+1])) for i in range(5)]
basis.append((1, -1, -1, -1, 0, 0, 0))
generators = [tuple(line_index[reflect(x, r)] for x in lines) for r in basis]
W = closure(generators)
assert len(W) == 51840


def image(g, subset):
    return tuple(sorted(g[x] for x in subset))


stabilizers = {k: tuple(g for g in W if image(g, canonical[k]) == canonical[k]) for k in catalog}
assert {k: len(v) for k, v in stabilizers.items()} == {'T': 1152, 'G': 432, 'K': 1440, 'S': 720}
transporters = {}
for kind, objects in catalog.items():
    trans = {}
    for g in W:
        target = image(g, canonical[kind])
        assert target in catalog_index[kind]
        trans.setdefault(target, g)
    assert set(trans) == set(objects)
    transporters[kind] = trans


def graph_data(vertices):
    vertices = tuple(sorted(vertices))
    local = {v: i for i, v in enumerate(vertices)}
    local_adj = [frozenset(local[w] for w in adj[v] if w in local) for v in vertices]
    seen, components = set(), []
    for i in range(len(vertices)):
        if i in seen:
            continue
        todo, component = [i], set()
        while todo:
            j = todo.pop()
            if j in component:
                continue
            component.add(j)
            todo.extend(local_adj[j]-component)
        seen |= component
        components.append(tuple(sorted(component)))
    edges = [(i, j) for i in range(len(vertices)) for j in local_adj[i] if i < j]
    triangles_count = sum(j in local_adj[i] and k in local_adj[i] and k in local_adj[j]
                          for i, j, k in combinations(range(len(vertices)), 3))
    return {
        'vertices': [names[v] for v in vertices],
        'edges': [[names[vertices[i]], names[vertices[j]]] for i, j in edges],
        'local_adjacency': [sorted(s) for s in local_adj],
        'vertex_count': len(vertices),
        'edge_count': len(edges),
        'degree_sequence': sorted(len(s) for s in local_adj),
        'component_sizes': sorted(len(c) for c in components),
        'triangle_count': triangles_count,
    }


def isomorphism(a, b):
    """Complete backtracking over degree-compatible graph bijections."""
    n = len(a)
    if n != len(b):
        return None
    if sorted(map(len, a)) != sorted(map(len, b)):
        return None
    mapping, used = {}, set()

    def search():
        if len(mapping) == n:
            return tuple(mapping[i] for i in range(n))
        best = None
        best_candidates = None
        for x in range(n):
            if x in mapping:
                continue
            candidates = [y for y in range(n) if y not in used and len(a[x]) == len(b[y])
                          and all((u in a[x]) == (v in b[y]) for u, v in mapping.items())]
            if not candidates:
                return None
            if best_candidates is None or len(candidates) < len(best_candidates):
                best, best_candidates = x, candidates
        for y in best_candidates:
            mapping[best] = y
            used.add(y)
            result = search()
            if result is not None:
                return result
            used.remove(y)
            del mapping[best]
        return None

    return search()


def signature(data):
    return (data['vertex_count'], data['edge_count'], tuple(data['degree_sequence']),
            tuple(data['component_sizes']), data['triangle_count'])


intersection_types = []


def attach_intersection_type(data):
    local_adj = tuple(frozenset(s) for s in data['local_adjacency'])
    for typ in intersection_types:
        if signature(typ['representative_graph']) != signature(data):
            continue
        witness = isomorphism(local_adj, tuple(frozenset(s) for s in typ['representative_graph']['local_adjacency']))
        if witness is not None:
            return typ['id'], witness
    typ = {'id': f'J{len(intersection_types)+1:02}', 'representative_graph': data}
    intersection_types.append(typ)
    return typ['id'], tuple(range(data['vertex_count']))


primary_problems = [(a, b) for a in ('T', 'G', 'K') for b in ('T', 'G', 'K')]
primary_problems += [('S', b) for b in ('T', 'G', 'K')]
reverse_sixer_problems = [(a, 'S') for a in ('T', 'G', 'K')]
problems = primary_problems + reverse_sixer_problems
results, membership = {}, {}
records_by_id = {}
for a, b in problems:
    remaining = set(catalog[b])
    records = []
    member_to_orbit = {}
    global_covered = set()
    while remaining:
        rep = min(remaining)
        orbit = {image(g, rep) for g in stabilizers[a]}
        assert orbit <= remaining
        remaining -= orbit
        orbit_id = f'{a}{b}-{len(records)+1:02}'
        for obj in orbit:
            member_to_orbit[obj] = orbit_id
        pair_stab = [g for g in stabilizers[a] if image(g, rep) == rep]
        assert len(pair_stab)*len(orbit) == len(stabilizers[a])
        full_orbit = {(image(g, canonical[a]), image(g, rep)) for g in W}
        assert all(x in catalog_index[a] and y in catalog_index[b]
                   for x, y in full_orbit)
        assert len(full_orbit) == len(catalog[a])*len(orbit)
        assert not (global_covered & full_orbit)
        global_covered |= full_orbit
        aa, bb = set(canonical[a]), set(rep)
        intersection = graph_data(aa & bb)
        typ, witness = attach_intersection_type(intersection)
        record = {
            'id': orbit_id,
            'first_type': a,
            'second_type': b,
            'first_representative': [names[x] for x in canonical[a]],
            'second_representative': [names[x] for x in rep],
            'second_representative_catalog_index': catalog_index[b][rep],
            'suborbit_size': len(orbit),
            'full_ordered_pair_orbit_size': len(full_orbit),
            'pair_stabilizer_order': len(pair_stab),
            'intersection_type': typ,
            'intersection': intersection,
            'intersection_isomorphism_to_type_representative': witness,
            'cross_degrees_first_only_to_second_only': sorted(len(adj[x] & (bb-aa)) for x in aa-bb),
            'cross_degrees_second_only_to_first_only': sorted(len(adj[y] & (aa-bb)) for y in bb-aa),
            'second_object_suborbit_catalog_indices': sorted(catalog_index[b][o] for o in orbit),
        }
        records.append(record)
        records_by_id[orbit_id] = record
    assert len(member_to_orbit) == len(catalog[b])
    assert len(global_covered) == len(catalog[a])*len(catalog[b])
    results[a+b] = records
    membership[a, b] = member_to_orbit

# Reversal is certified by an explicit transporter to the chosen first object.
for a, b in problems:
    for record in results[a+b]:
        rep = catalog[b][record['second_representative_catalog_index']]
        transporter = inverse(transporters[b][rep])
        assert image(transporter, rep) == canonical[b]
        reverse_second = image(transporter, canonical[a])
        reverse_id = membership[b, a][reverse_second]
        record['reversed_orbit_id'] = reverse_id
        record['reversal_transport_permutation'] = transporter
for record in records_by_id.values():
    rev = records_by_id[record['reversed_orbit_id']]
    assert rev['reversed_orbit_id'] == record['id']
    assert rev['full_ordered_pair_orbit_size'] == record['full_ordered_pair_orbit_size']
    assert rev['pair_stabilizer_order'] == record['pair_stabilizer_order']

summary = {
    'status': 'all assertions passed',
    'W_order': len(W),
    'configuration_counts': {k: len(v) for k, v in catalog.items()},
    'canonical_first_objects': {k: [names[x] for x in v] for k, v in canonical.items()},
    'first_stabilizer_orders': {k: len(v) for k, v in stabilizers.items()},
    'primary_problem_count': len(primary_problems),
    'primary_orbit_count': sum(len(results[a+b]) for a, b in primary_problems),
    'reverse_sixer_problem_count': len(reverse_sixer_problems),
    'all_problem_orbit_count': sum(len(results[a+b]) for a, b in problems),
    'primary_ordered_pair_count': sum(len(catalog[a])*len(catalog[b])
                                      for a, b in primary_problems),
    'all_ordered_pair_count': sum(len(catalog[a])*len(catalog[b]) for a, b in problems),
    'ordered_pair_cases': {
        a+b: [{k: r[k] for k in ('id','suborbit_size','full_ordered_pair_orbit_size',
                                'pair_stabilizer_order','intersection_type',
                                'second_representative','reversed_orbit_id')}
              | {'intersection_vertices': r['intersection']['vertex_count'],
                 'intersection_edges': r['intersection']['edge_count'],
                 'intersection_degrees': r['intersection']['degree_sequence']}
              for r in results[a+b]] for a, b in problems},
    'intersection_types': intersection_types,
}
certificate = {
    'scope': 'All 9 ordered T/G/K type pairs and S times T/G/K; reversed sixer pairs additionally included.',
    'line_names': names,
    'line_vectors': lines,
    'W_simple_reflection_generators': generators,
    'configuration_catalog': {k: [[names[x] for x in v] for v in values] for k, values in catalog.items()},
    'canonical_first_objects': {k: [names[x] for x in v] for k, v in canonical.items()},
    'first_stabilizer_orders': {k: len(v) for k, v in stabilizers.items()},
    'orbits': results,
    'intersection_types': intersection_types,
}
root = Path(__file__).resolve().parent
(root/'strict_summary.json').write_text(json.dumps(summary, indent=2)+'\n')
(root/'strict_certificate.json').write_text(json.dumps(certificate, indent=2)+'\n')
for a, b in problems:
    print(a+b, 'orbits=',len(results[a+b]), 'suborbits=',[r['suborbit_size'] for r in results[a+b]])
    for r in results[a+b]:
        print(r['id'], 'm=',r['suborbit_size'], '|O|=',r['full_ordered_pair_orbit_size'],
              '|stab|=',r['pair_stabilizer_order'], 'intersection=',r['intersection_type'],
              'n=',r['intersection']['vertex_count'], 'e=',r['intersection']['edge_count'],
              'deg=',r['intersection']['degree_sequence'],
              'rep=',','.join(r['second_representative']), 'reverse=',r['reversed_orbit_id'])
print('INTERSECTION TYPES')
for t in intersection_types:
    print(t['id'], json.dumps(t['representative_graph']))
print('PRIMARY ORBIT TOTAL',summary['primary_orbit_count'])
