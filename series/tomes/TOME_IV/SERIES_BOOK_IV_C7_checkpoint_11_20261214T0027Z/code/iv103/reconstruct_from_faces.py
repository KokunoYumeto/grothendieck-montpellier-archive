"""Finite controls from maximal faces, with exact comparison maps and rejected controls."""
from pathlib import Path
from datetime import datetime, timezone
from itertools import combinations, permutations, product
import hashlib
import json

if not __debug__:
    raise RuntimeError('Assertions are part of this computation.')
D = Path(__file__).resolve().parent
W = D.parents[1]
ACTOR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; SERIES_BOOK_IV_C6; /root'
checks = 0


def require(statement):
    global checks
    checks += 1
    assert statement


def subsets(s):
    return [frozenset(t) for k in range(len(s) + 1) for t in combinations(s, k)]


def pin(p):
    b = p.read_bytes()
    return {'path': str(p.relative_to(W)), 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()}


def classes(values):
    return frozenset(frozenset(i for i, x in enumerate(values) if x == value) for value in set(values))


def cycle_classes(p):
    result = set()
    for i in range(len(p)):
        orbit, t = set(), i
        while t not in orbit:
            orbit.add(t)
            t = p[t]
        require(t == i)
        result.add(frozenset(orbit))
    return frozenset(result)


def all_graph_automorphisms(vertices, faces, neighbors):
    order = sorted(vertices, key=lambda v: (-len(neighbors[v]), v))
    images = {}
    used = set()
    result = set()

    def visit(k):
        if k == len(vertices):
            p = tuple(images[v] for v in vertices)
            require(frozenset(frozenset(p[v] for v in f) for f in faces) == faces)
            result.add(p)
            return
        v = order[k]
        for w in vertices:
            if w in used or len(neighbors[v]) != len(neighbors[w]):
                continue
            if not all((u in neighbors[v]) == (images[u] in neighbors[w]) for u in images):
                continue
            images[v] = w
            used.add(w)
            visit(k + 1)
            used.remove(w)
            del images[v]

    visit(0)
    return result


def rejected(label, false_claim, witness):
    require(not false_claim)
    return {'claim': label, 'outcome': 'REJECTED by exact definition-level evaluation', 'witness': witness}


started = datetime.now(timezone.utc).isoformat()
records = []
controls = []
for n in range(3, 21):
    vertices = tuple(range(n + 2))
    apices = frozenset((0, 1))
    ring = frozenset(range(2, n + 2))
    triangles = {frozenset((p, i + 2, (i + 1) % n + 2)) for p in apices for i in range(n)}
    faces = frozenset(f for triangle in triangles for f in subsets(tuple(triangle)))
    edges = frozenset(f for f in faces if len(f) == 2)
    neighbors = tuple(frozenset(u for u in vertices if u != t and frozenset((t, u)) in edges) for t in vertices)
    links = tuple(frozenset(f - {t} for f in triangles if t in f) for t in vertices)
    values = tuple(zip(neighbors, links))
    fibers = classes(values)
    neighbor_fibers = classes(neighbors)
    require(fibers == neighbor_fibers)
    expected = {apices}
    expected.update((frozenset((2, 4)), frozenset((3, 5))) if n == 4 else (frozenset((v,)) for v in ring))
    require(fibers == frozenset(expected))
    full_to_neighbors = {value: value[0] for value in values}
    neighbors_to_full = {neighbor: value for neighbor, value in zip(neighbors, values)}
    require(len(full_to_neighbors) == len(neighbors_to_full) == len(fibers))
    for value in set(values):
        require(neighbors_to_full[full_to_neighbors[value]] == value)
    for neighbor in set(neighbors):
        require(full_to_neighbors[neighbors_to_full[neighbor]] == neighbor)

    relation = frozenset((t, u) for t in vertices for u in vertices if values[t] == values[u])
    fixed = frozenset((t, u) for t in vertices for u in vertices if values[0] == values[u])
    require(fixed == frozenset(product(vertices, apices)))
    require(fixed == frozenset((t, u) for t in vertices for u in vertices if (0, u) in relation))
    require(relation & fixed == frozenset(product(apices, apices)))
    require(fixed - relation == frozenset(product(ring, apices)))
    require(relation - fixed == frozenset((t, u) for block in fibers if block != apices for t in block for u in block))
    require(all((u, z) not in fixed or (t, z) in fixed for t, u in fixed for z in vertices))

    unrestricted = tuple(frozenset(frozenset((u, v)) for u in vertices for v in vertices if frozenset((t, u, v)) in faces) for t in vertices)
    old_values = tuple(zip(neighbors, unrestricted))
    require(len(set(old_values)) == len(vertices))
    old_to_new = {}
    for t in vertices:
        second = frozenset(frozenset((t, u)) for u in neighbors[t])
        third = frozenset(frozenset((u,)) for u in neighbors[t] | {t})
        require(not (links[t] & second or links[t] & third or second & third))
        require(unrestricted[t] == links[t] | second | third)
        center = frozenset().union(*unrestricted[t]) - neighbors[t]
        require(center == {t})
        recovered = frozenset(e for e in unrestricted[t] if len(e) == 2 and t not in e)
        require(recovered == links[t])
        require(recovered | second | third == unrestricted[t])
        old_to_new[old_values[t]] = (neighbors[t], recovered)
    for value in set(values):
        inverse_fiber = frozenset(old for old, new in old_to_new.items() if new == value)
        require(inverse_fiber == frozenset(old_values[t] for t in vertices if values[t] == value))
        require(len(inverse_fiber) == len(frozenset(t for t in vertices if values[t] == value)))

    blocks = tuple(sorted((tuple(sorted(f)) for f in fibers)))
    preserving = set()
    for block_images in product(*(tuple(permutations(f)) for f in blocks)):
        p = list(vertices)
        for domain, target in zip(blocks, block_images):
            for t, u in zip(domain, target):
                p[t] = u
        p = tuple(p)
        require(all(values[p[t]] == values[t] for t in vertices))
        require(frozenset(frozenset(p[t] for t in f) for f in faces) == faces)
        preserving.add(p)
    full_orbits = {p for p in preserving if cycle_classes(p) == fibers}
    require(len(preserving) == (8 if n == 4 else 2))
    require(len(full_orbits) == 1)
    unique = next(iter(full_orbits))
    require(all(unique[unique[t]] == t for t in vertices))

    ambient = all_graph_automorphisms(vertices, faces, neighbors)
    explicit = set()
    if n != 4:
        for flip, sign, shift in product((0, 1), (-1, 1), range(n)):
            explicit.add((flip, 1 - flip) + tuple((shift + sign * i) % n + 2 for i in range(n)))
    else:
        pair_list = ((0, 1), (2, 4), (3, 5))
        for sigma, bits in product(permutations(range(3)), product((0, 1), repeat=3)):
            p = list(vertices)
            for i in range(3):
                for sign in range(2):
                    p[pair_list[i][sign]] = pair_list[sigma[i]][sign ^ bits[i]]
            explicit.add(tuple(p))
    require(ambient == explicit)
    require(preserving <= ambient)
    require(len(ambient) == (48 if n == 4 else 4 * n))

    controls.append(rejected(r'The fixed relation is reflexive on \(S_n\).', (2, 2) in fixed, rf'\(n={n}\): \((v_0,v_0)\notin L_n\).'))
    controls.append(rejected(r'The fixed relation is symmetric on \(S_n\).', ((2, 0) in fixed) == ((0, 2) in fixed), rf'\(n={n}\): \((v_0,a)\in L_n\), \((a,v_0)\notin L_n\).'))
    controls.append(rejected(r'The unrestricted draft data have the same unmarked fibers as the corrected link data.', classes(old_values) == fibers, rf'\(n={n}\): the draft data recover each center, while \(E_n(a)=E_n(b)\).'))
    controls.append(rejected(r'The identity permutation realizes the full star fibers as its cyclic orbits.', cycle_classes(vertices) == fibers, rf'\(n={n}\): the apex fiber has \(2\) elements.'))
    records.append({'model': rf'\(B_{n}\)', 'vertices': rf'\({len(vertices)}\)', 'faces_including_empty': rf'\({len(faces)}\)', 'star_fibers': [[('a' if v == 0 else 'b' if v == 1 else rf'v_{{{v-2}}}') for v in sorted(f)] for f in sorted(fibers, key=lambda x: tuple(sorted(x)))], 'preserving_group_order': rf'\({len(preserving)}\)', 'ambient_group_order': rf'\({len(ambient)}\)', 'unique_cyclic_realizer': list(unique), 'comparison': 'PASS exact complete finite set comparisons, inverse composites and fibers'})

# Every subgroup of the exceptional independent-swap group, from subset closure.
pairs = ((0, 1), (2, 4), (3, 5))
exceptional_subgroups = []
surjective = []
for mask in range(256):
    subgroup = frozenset(x for x in range(8) if mask >> x & 1)
    if 0 not in subgroup or any(x ^ y not in subgroup for x in subgroup for y in subgroup):
        continue
    exceptional_subgroups.append(subgroup)
    if all(any(x >> i & 1 for x in subgroup) for i in range(3)):
        surjective.append(subgroup)
    for support in subsets((0, 1, 2)):
        bitmask = sum(1 << i for i in support)
        projected = frozenset(x & bitmask for x in subgroup)
        signs = frozenset(x for x in range(8) if x & ~bitmask == 0)
        cosets = frozenset(frozenset(x ^ h for h in projected) for x in signs)
        require(len(cosets) * len(projected) == len(signs) == 2 ** len(support))
        faces_here = {frozenset(pairs[i][x >> i & 1] for i in support): x for x in signs}
        actual_orbits = set()
        for face, sign in faces_here.items():
            orbit = frozenset(frozenset(pairs[i][(sign ^ h) >> i & 1] for i in support) for h in subgroup)
            actual_orbits.add(orbit)
            require(len(orbit) == len(projected))
            require(frozenset(faces_here[f] for f in orbit) == frozenset(sign ^ h for h in projected))
        require(len(actual_orbits) == len(cosets))
require(len(exceptional_subgroups) == 16 and len(surjective) == 6)
predicted_surjective = {frozenset((0, 7)), frozenset(range(8))}
predicted_surjective.update(frozenset(x for x in range(8) if (x & normal).bit_count() % 2 == 0) for normal in (3, 5, 6, 7))
require(frozenset(surjective) == frozenset(predicted_surjective))
controls.append(rejected(r'The exceptional preserving group has only the identity and the full-fiber involution.', len(frozenset(range(8))) == 2, r'For \(n=4\), the complete independent-swap group has \(8\) elements.'))

for r in records:
    r['star_fibers'] = [r'\(\{' + ','.join(block) + r'\}\)' for block in r['star_fibers']]
    r['unique_cyclic_realizer'] = r'\(' + ','.join(map(str, r['unique_cyclic_realizer'])) + r'\)'
finished = datetime.now(timezone.utc).isoformat()
result = {'actor': ACTOR, 'started_at_utc': started, 'completed_at_utc': finished, 'status': 'PASS finite controls from complete face definitions', 'source': pin(Path(__file__).resolve()), 'exposure': 'Root authored and read the separate source-exposed symbolic proofs and read the frozen worker proofs before this computation. No cold or independent-of-proof-exposure claim is made. The computational reconstruction starts from the maximal faces and unordered subsets; expected symbolic formulas are compared only after the data are constructed.', 'scope': r'All \(18\) models with \(3\leq n\leq20\); every subgroup of the exceptional independent-swap group; no replacement of the already written all-parameter symbolic proofs.', 'assertions_executed': checks, 'models': records, 'exceptional_subgroup_count': r'\(16\)', 'exceptional_subgroups_with_all_coordinate_projections_surjective': [r'\(\{' + ','.join(map(str, sorted(s))) + r'\}\)' for s in sorted(surjective, key=lambda s: (len(s), tuple(sorted(s))))], 'negative_controls': controls, 'canonical_changes': [], 'publication_readiness_claimed': False}
out = D / 'FINITE_CONTROL_RESULT.json'
with out.open('x') as f:
    f.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'result': pin(out), 'status': result['status'], 'assertions': checks, 'negative_controls': len(controls), 'completed_at_utc': finished}))
