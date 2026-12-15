#!/usr/bin/env python3
"""Exact independent checks for Originals 401, 403 and 404.

Only the earlier checked root coordinate graph/group is imported.
No matching new author proof or control is used. This checks each
specific finite assertion; the typed inverse constructions are analytic.
"""
from pathlib import Path
from datetime import datetime, timezone
from itertools import combinations, permutations
from collections import Counter
import hashlib
import json
import time
from c8_incidence_flags_coordinates_root import make_models, canonical, compose


def utc():
    return datetime.now(timezone.utc).isoformat()


def subset_image(x, p):
    return frozenset(p[v] for v in x)


def main():
    started = utc()
    tick = time.monotonic()
    model = make_models()[3]
    vertices = model['vertices']
    ns = model['neighbors']
    group = model['group']
    universe = frozenset(range(27))
    identity = tuple(range(27))
    square_data = {}
    for c in combinations(range(27), 4):
        cs = frozenset(c)
        if any(len(ns[v] & cs) != 2 for v in c):
            continue
        a = c[0]
        b, d = sorted(ns[a] & cs)
        e = next(iter(cs-{a,b,d}))
        cycle = (a,b,e,d)
        sides = []
        for i in range(4):
            common = ns[cycle[i]] & ns[cycle[(i+1)%4]]
            assert len(common) == 1
            sides.append(next(iter(common)))
        center = ns[sides[0]] & ns[sides[2]]
        assert len(center) == 1
        z = next(iter(center))
        envelope = cs | frozenset(sides) | {z}
        assert len(envelope) == 9
        square_data[cs] = (z, envelope)
    assert len(square_data) == 1080
    grids = set(e for _, e in square_data.values())
    assert len(grids) == 120
    standard_k = frozenset(i for i, v in enumerate(vertices) if v[0] == 'L')
    knesers = {subset_image(standard_k, p) for p in group}
    assert len(knesers) == 36

    ladders = set()
    for a in range(27):
        for b in sorted(ns[a]):
            if a >= b:
                continue
            upper = ns[a] - ns[b] - {b}
            lower = ns[b] - ns[a] - {a}
            for u in combinations(sorted(upper), 2):
                if u[1] in ns[u[0]]:
                    continue
                for v in combinations(sorted(lower), 2):
                    if v[1] in ns[v[0]]:
                        continue
                    if all(len(ns[x] & set(v)) == 1 for x in u) and all(
                            len(ns[y] & set(u)) == 1 for y in v):
                        ladder = frozenset((a,b)+u+v)
                        assert len(ladder) == 6
                        assert sorted(len(ns[x] & ladder) for x in ladder) == [2,2,2,2,3,3]
                        ladders.add(ladder)
    assert len(ladders) == 6480
    envelope_multiplicities = Counter()
    for ladder in ladders:
        squares = [frozenset(c) for c in combinations(sorted(ladder), 4)
                   if frozenset(c) in square_data]
        assert len(squares) == 2
        z0, x0 = square_data[squares[0]]
        z1, x1 = square_data[squares[1]]
        assert z0 == z1 and x0 != x1
        envelopes = [k for k in knesers if ladder <= k]
        assert len(envelopes) == 1
        assert x0 <= envelopes[0] and x1 <= envelopes[0]
        envelope_multiplicities[envelopes[0]] += 1
    assert set(envelope_multiplicities.values()) == {180}
    representative = min(ladders, key=lambda x:tuple(sorted(x)))
    assert {subset_image(representative, p) for p in group} == ladders
    stabilizer = sorted(p for p in group if subset_image(representative,p) == representative)
    kernel = [p for p in stabilizer if all(p[v] == v for v in representative)]
    assert len(stabilizer) == 8 and len(kernel) == 2
    assert all(compose(p,p) == identity for p in stabilizer)
    assert all(compose(p,q) == compose(q,p) for p in stabilizer for q in stabilizer)
    restrictions = {tuple(p[v] for v in sorted(representative)) for p in stabilizer}
    assert len(restrictions) == 4

    # Exhaust all fixed-edge P4 paths to verify the extension property used
    # in the analytic exclusion of a three-square ladder.
    paths = {(0,min(ns[0]))}
    extension_counts = {}
    while paths:
        n = len(next(iter(paths)))
        counts = Counter()
        nxt = set()
        for path in paths:
            forbidden = set(path)
            for v in path[:-1]:
                forbidden.update(ns[v])
            extensions = ns[path[-1]] - forbidden
            counts[len(extensions)] += 1
            nxt.update(path+(v,) for v in extensions)
        extension_counts[str(n)] = dict(counts)
        paths = nxt
    assert extension_counts['4'] == {1:32}
    assert extension_counts['5'] == {0:32}

    # The forty unordered partitions into three disjoint grids are complete.
    grid_list = sorted(grids, key=lambda x:tuple(sorted(x)))
    partitions = set()
    for i, a in enumerate(grid_list):
        for b in grid_list[i+1:]:
            c = universe-a-b
            if a.isdisjoint(b) and c in grids:
                partitions.add(tuple(sorted(tuple(sorted(x)) for x in (a,b,c))))
    assert len(partitions) == 40
    partition_orbits = {}
    for name, path in [('A2',(0,6)),('A3',(0,6,1))]:
        mark = frozenset(path)
        hh = [p for p in group if subset_image(mark,p) == mark]
        unseen = set(partitions)
        orbit_records = []
        while unseen:
            rep = min(unseen)
            orbit = {tuple(sorted(tuple(sorted(p[v] for v in x)) for x in rep)) for p in hh}
            assert orbit <= partitions
            unseen.difference_update(orbit)
            orbit_records.append({'representative':rep,'orbit_size':len(orbit)})
        assert all(r['orbit_size'] > 1 for r in orbit_records)
        partition_orbits[name] = {'mark':path,'stabilizer_order':len(hh),'orbits':orbit_records}

    clebsch_records = []
    for a in range(27):
        ts = sorted(t for t in model['triangles'] if a in t)
        assert len(ts) == 5
        sigmas = [canonical(t, model) for t in ts]
        word_permutations = {}
        for mask in range(32):
            p = identity
            for i, s in enumerate(sigmas):
                if mask & (1<<i):
                    p = compose(s,p)
            word_permutations[mask] = p
        assert word_permutations[31] == identity
        y = universe - ns[a] - {a}
        origin = min(y)
        reps = sorted({min(mask,mask^31) for mask in range(32)})
        image = {mask:word_permutations[mask][origin] for mask in reps}
        assert set(image.values()) == y and len(set(image.values())) == 16
        gen_classes = {min(1<<i,(1<<i)^31) for i in range(5)}
        for p, q in combinations(reps, 2):
            diff = min(p^q,p^q^31)
            assert ((image[q] in ns[image[p]]) == (diff in gen_classes))
        predicted_squares = set()
        predicted_cubes = set()
        for direction_count, target in ((2,predicted_squares),(3,predicted_cubes)):
            for directions in combinations(range(5), direction_count):
                offsets = [sum(((word>>j)&1)*(1<<i) for j,i in enumerate(directions))
                           for word in range(1<<direction_count)]
                for mask in reps:
                    cubical_vertices = [image[min(mask^o,mask^o^31)] for o in offsets]
                    assert len(set(cubical_vertices)) == 1<<direction_count
                    for u, v in combinations(range(len(offsets)), 2):
                        assert ((cubical_vertices[v] in ns[cubical_vertices[u]]) ==
                                ((u^v).bit_count() == 1))
                    target.add(frozenset(cubical_vertices))
        actual_squares = {c for c,(z,_) in square_data.items() if z == a}
        assert predicted_squares == actual_squares and len(actual_squares) == 40
        assert len(predicted_cubes) == 20
        clebsch_records.append({'center_index':a,'incident_triangles':ts,
                                'chosen_control_origin':origin,'coordinate_map':image,
                                'centered_squares':40,'three_direction_cubes':20})

    result = {'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, Tome IV / C8 / root',
              'started_at_utc':started,'finished_at_utc':utc(),
              'elapsed_seconds':time.monotonic()-tick,
              'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'model_dependency':'c8_incidence_flags_coordinates_root.py',
              'model_dependency_sha256':hashlib.sha256(Path(__file__).with_name(
                  'c8_incidence_flags_coordinates_root.py').read_bytes()).hexdigest(),
              'ladder_count':len(ladders),'ladders_per_kneser':180,
              'ladder_representative_indices':sorted(representative),
              'ladder_representative_vertices':[vertices[v] for v in sorted(representative)],
              'ladder_stabilizer_permutations':stabilizer,
              'ladder_pointwise_kernel_permutations':kernel,
              'ladder_restriction_order':len(restrictions),
              'all_ladders_have_unique_kneser':True,
              'all_ladder_square_centers_equal':True,
              'all_ladder_square_grids_distinct':True,
              'fixed_edge_path_extension_counts':extension_counts,
              'three_grid_partition_count':40,
              'mark_stabilizer_partition_orbits':partition_orbits,
              'clebsch_checks_at_every_vertex':clebsch_records,
              'all_assertions_passed':True,
              'limitations':'No canonical origin is part of the mathematical torsor. '
                            'The listed origins are only finite-control choices. '
                            'Twenty cubes per nonneighbor set is not a total ambient cube count.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in
                     ('ladder_stabilizer_permutations','ladder_pointwise_kernel_permutations',
                      'clebsch_checks_at_every_vertex','mark_stabilizer_partition_orbits')} | {
                      'partition_orbit_sizes':{k:[r['orbit_size'] for r in v['orbits']]
                                                for k,v in partition_orbits.items()}},indent=2))


if __name__ == '__main__':
    main()
