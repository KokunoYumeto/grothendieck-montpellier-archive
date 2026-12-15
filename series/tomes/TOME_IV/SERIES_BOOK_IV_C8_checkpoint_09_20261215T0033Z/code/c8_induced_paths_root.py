#!/usr/bin/env python3
"""Independent finite exploration of induced paths in the 27-point model.

The graph and full group are the previously checked root coordinate model.
No new source argument, matching path proof or matching control is used.
Orbits are reduced at one ordered edge using its exact stabilizer.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import time
from c8_incidence_flags_coordinates_root import make_models


def utc():
    return datetime.now(timezone.utc).isoformat()


def main():
    started = utc()
    tick = time.monotonic()
    model = make_models()[3]
    ns = model['neighbors']
    group = sorted(model['group'])
    vertices = model['vertices']
    first = 0
    second = min(ns[first])
    edge_stab = [p for p in group if p[first] == first and p[second] == second]
    assert len(group) == 51840 and len(edge_stab) == 192
    prefixes = {(first, second)}
    levels = []
    while prefixes:
        unseen = set(prefixes)
        orbit_records = []
        while unseen:
            representative = min(unseen)
            orbit = {tuple(p[v] for v in representative) for p in edge_stab}
            assert orbit <= prefixes
            unseen.difference_update(orbit)
            stabilizer = [p for p in edge_stab
                          if all(p[v] == v for v in representative)]
            assert len(orbit) * len(stabilizer) == len(edge_stab)
            reversal = [p for p in group
                        if p[first] == representative[-1]
                        and p[second] == representative[-2]
                        and all(p[v] == w for v, w in
                                zip(representative, reversed(representative)))]
            assert len(reversal) in (0, len(stabilizer))
            orbit_records.append({
                'representative_indices': representative,
                'representative_vertices': [vertices[i] for i in representative],
                'prefix_orbit_size': len(orbit),
                'ordered_full_orbit_size': len(group)//len(stabilizer),
                'pointwise_stabilizer_order': len(stabilizer),
                'reversal_exists': bool(reversal),
                'setwise_stabilizer_order': len(stabilizer)+len(reversal),
                'reversal_witness': reversal[0] if reversal else None,
                'pointwise_stabilizer_permutations': stabilizer,
            })
        levels.append({
            'vertices_in_path': len(next(iter(prefixes))),
            'edges_in_path': len(next(iter(prefixes)))-1,
            'paths_with_fixed_ordered_edge': len(prefixes),
            'ordered_path_count': 270*len(prefixes),
            'unoriented_path_count': 135*len(prefixes),
            'ordered_orbits': orbit_records,
        })
        next_prefixes = set()
        for path in prefixes:
            forbidden = set(path)
            for v in path[:-1]:
                forbidden.update(ns[v])
            for v in ns[path[-1]] - forbidden:
                next_prefixes.add(path+(v,))
        prefixes = next_prefixes
    result = {
        'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, Tome IV / C8 / root',
        'started_at_utc':started,
        'finished_at_utc':utc(),
        'elapsed_seconds':time.monotonic()-tick,
        'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'model_dependency':'c8_incidence_flags_coordinates_root.py',
        'model_dependency_sha256':hashlib.sha256(Path(__file__).with_name(
            'c8_incidence_flags_coordinates_root.py').read_bytes()).hexdigest(),
        'fixed_edge_indices':[first,second],
        'fixed_edge_vertices':[vertices[first],vertices[second]],
        'edge_stabilizer_order':len(edge_stab),
        'group_order':len(group),
        'graph_vertices':vertices,
        'levels':levels,
        'maximum_induced_path_vertices':levels[-1]['vertices_in_path'],
        'scope':'All induced paths in the concrete 27-point graph, using '
                'admitted transitivity on ordered edges; no new source claim '
                'is inferred from the index title alone.',
        'all_assertions_passed':True,
    }
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({
        'started_at_utc':started,'finished_at_utc':result['finished_at_utc'],
        'elapsed_seconds':result['elapsed_seconds'],
        'program_sha256':result['program_sha256'],
        'maximum_vertices':result['maximum_induced_path_vertices'],
        'levels':[{k:v for k,v in level.items() if k != 'ordered_orbits'} | {
            'orbits':[{k:v for k,v in orbit.items() if k not in
                       ('pointwise_stabilizer_permutations','reversal_witness')}
                      for orbit in level['ordered_orbits']]}
                  for level in levels]
    },indent=2))


if __name__ == '__main__':
    main()
