"""Compare the independently written hand tables with the fresh enumerator.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; 2026-12-09.
"""
import itertools
import json
from pathlib import Path
from stable_graphs_fresh_enumerator import canonical

ROOT = Path(__file__).parent


def graph(weights, legs, edges):
    return canonical(tuple(weights), tuple(legs), tuple(sorted(tuple(sorted(e)) for e in edges)))


def verify(g, m, models, immediate, expected_meets):
    data = json.loads((ROOT / f'stable_graphs_{g}_{m}.json').read_text())
    actual_models = {graph(x['weights'], x['legs'], x['edges']): x['id'] for x in data['graphs']}
    assert len(set(models.values())) == len(models)
    assert set(models.values()) == set(actual_models)
    identifiers = {name: actual_models[h] for name, h in models.items()}
    names = {i: name for name, i in identifiers.items()}
    for name, i in identifiers.items():
        actual = {names[j] for j in data['graphs'][i]['one_edge_contractions']}
        assert actual == set(immediate[name]), (name, actual, immediate[name])
    contractions = {names[x['id']]: {names[j] for j in x['all_contractions']} for x in data['graphs']}
    actual_meets = {}
    for a, b in itertools.combinations(sorted(models), 2):
        if a in contractions[b] or b in contractions[a]:
            continue
        common = {c for c, ds in contractions.items() if {a, b} <= ds}
        best = {c for c in common if not (set(immediate[c]) & common)}
        if common:
            assert len(best) == 1, (a, b, best)
            actual_meets[(a, b)] = best.pop()
    expected_meets = {tuple(sorted(pair)): meet for pair, meet in expected_meets.items()}
    assert actual_meets == expected_meets, (actual_meets, expected_meets)
    return {'g': g, 'm': m, 'complete_model_count': len(models),
            'one_edge_contraction_table_matches': True,
            'complete_incomparable_common_refinement_pairs': len(actual_meets),
            'all_listed_meets_match': True, 'name_to_enumerator_id': identifiers}


models = {
    'T': graph([1], [0, 0, 0], []),
    'A': graph([0], [0, 0, 0], [(0, 0)]),
    'B': graph([1, 0], [1, 1, 1], [(0, 1)]),
    'C': graph([0, 0], [1, 1, 1], [(0, 0), (0, 1)]),
    'H': graph([0, 0, 0], [0, 1, 2], [(0, 1), (1, 2), (0, 2)]),
}
immediate = {'T': [], 'A': ['T'], 'B': ['T'], 'C': ['A', 'B'], 'H': ['D1', 'D2', 'D3']}
meets = {('A', 'B'): 'C'}
for i in range(1, 4):
    legs2 = [0 if j == i else 1 for j in range(1, 4)]
    legs3 = [1 if j == i else 2 for j in range(1, 4)]
    models[f'B{i}'] = graph([1, 0], legs2, [(0, 1)])
    models[f'C{i}'] = graph([0, 0], legs2, [(0, 0), (0, 1)])
    models[f'D{i}'] = graph([0, 0], legs2, [(0, 1), (0, 1)])
    models[f'E{i}'] = graph([1, 0, 0], legs3, [(0, 1), (1, 2)])
    models[f'F{i}'] = graph([0, 0, 0], legs3, [(0, 0), (0, 1), (1, 2)])
    models[f'G{i}'] = graph([0, 0, 0], [0 if j == i else 2 for j in range(1, 4)],
                            [(0, 1), (0, 1), (1, 2)])
    immediate.update({f'B{i}': ['T'], f'C{i}': ['A', f'B{i}'], f'D{i}': ['A'],
                      f'E{i}': ['B', f'B{i}'], f'F{i}': ['C', f'C{i}', f'E{i}'],
                      f'G{i}': [f'C{i}', f'D{i}']})
    meets[('A', f'B{i}')] = f'C{i}'
    meets[('B', f'B{i}')] = f'E{i}'
    for a, b in [('A', f'E{i}'), ('B', f'C{i}'), (f'B{i}', 'C'),
                 ('C', f'C{i}'), ('C', f'E{i}'), (f'C{i}', f'E{i}')]:
        meets[(a, b)] = f'F{i}'
    meets[(f'B{i}', f'D{i}')] = f'G{i}'
    meets[(f'C{i}', f'D{i}')] = f'G{i}'
for i, j in itertools.combinations(range(1, 4), 2):
    meets[(f'D{i}', f'D{j}')] = 'H'
reports = [verify(1, 3, models, immediate, meets)]

models = {'T': graph([2], [], []), 'A': graph([1], [], [(0, 0)]),
          'B': graph([1, 1], [], [(0, 1)]), 'C': graph([0], [], [(0, 0), (0, 0)]),
          'D': graph([0, 1], [], [(0, 0), (0, 1)]),
          'F': graph([0, 0], [], [(0, 0), (0, 1), (1, 1)]),
          'G': graph([0, 0], [], [(0, 1), (0, 1), (0, 1)])}
immediate = {'T': [], 'A': ['T'], 'B': ['T'], 'C': ['A'], 'D': ['A', 'B'],
             'F': ['C', 'D'], 'G': ['C']}
reports.append(verify(2, 0, models, immediate,
                      {('A', 'B'): 'D', ('B', 'C'): 'F', ('C', 'D'): 'F'}))
report = {'checker': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
          'kind': 'fresh computation comparing hand-derived tables to fresh enumeration',
          'reports': reports}
(ROOT / 'stable_graph_hand_table_check.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
