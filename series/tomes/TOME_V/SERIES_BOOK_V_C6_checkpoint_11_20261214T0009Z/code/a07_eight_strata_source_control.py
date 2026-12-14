"""Focused replay of the exact inherited SA21-A07 eight-stratum certificate.

The full symbolic proof preceded this source-exposed wrapper.  Only the
selected source helpers, the original L4 construction/assertions219--223,
and its ortholattice check are executed.  No source main/census or other
model is invoked.  Additional full-list/clique checks concern this same
witness and the explicitly written stronger clique calculation.
"""
import argparse
import ast
from datetime import datetime, timezone
import hashlib
from itertools import combinations, product
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--executor', default='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6; /root/boundary_connectivity')
    parser.add_argument('--output')
    args = parser.parse_args()
    project = Path(__file__).resolve().parents[1]
    core = project / 'code/sa21_supports_core.py'
    checker = project / 'code/sa21_check_supports.py'
    original = project.parent.parent / 'inputs/TOME_V/stratified/returns/RESEARCH_SA21/RESEARCH_SA21/code'
    assert core.read_bytes() == (original / 'supports_core.py').read_bytes()
    assert checker.read_bytes() == (original / 'check_supports.py').read_bytes()
    started = datetime.now(timezone.utc).isoformat()
    core_tree = ast.parse(core.read_text())
    check_tree = ast.parse(checker.read_text())
    helper_names = {'bits', 'Orthoset', 'magasin', 'incidence', 'figures', 'supp1_witness'}
    selected_core = [node for node in core_tree.body
                     if isinstance(node, (ast.FunctionDef, ast.ClassDef))
                     and node.name in helper_names]
    assert {node.name for node in selected_core} == helper_names
    lattice_check = next(node for node in check_tree.body
                         if isinstance(node, ast.FunctionDef)
                         and node.name == 'check_ortholattice')
    source_main = next(node for node in check_tree.body
                       if isinstance(node, ast.FunctionDef) and node.name == 'main')
    selected_witness = [node for node in source_main.body if 219 <= node.lineno <= 223]
    assert [node.lineno for node in selected_witness] == [219, 220, 221, 222, 223]
    module = ast.Module(body=selected_core + [lattice_check] + selected_witness,
                        type_ignores=[])
    selected_hash = hashlib.sha256(ast.dump(module, include_attributes=True).encode()).hexdigest()
    namespace = {'combinations': combinations, 'product': product}
    exec(compile(module, 'inherited_SA21_A07_only', 'exec'), namespace)
    graph = namespace['g']
    lattice = namespace['check_ortholattice'](graph)
    assert lattice == dict(subsets=256, closed=20, closed_pairs=400,
                           orthomodular=False, Boolean=False)
    assert graph.n == 8
    closed = graph.closed()
    points = [i for i, name in enumerate(graph.names) if name[0] == 'P']
    expected = {0, graph.full} | {1 << i for i in range(graph.n)}
    expected |= {(1 << i) | (1 << j) for i, j in combinations(points, 2)}
    expected |= {graph.adj[i] for i in points}
    assert set(closed) == expected and len(expected) == 20
    assert graph.close(1) == 1 and graph.close(3) == 3
    assert 3 & graph.polar(1) == 0 and graph.join(1, 3 & graph.polar(1)) != 3
    clique = lambda mask: all(graph.adj[i] >> j & 1
                              for i, j in combinations(namespace['bits'](mask), 2))
    cliques = [mask for mask in range(1 << graph.n) if clique(mask)]
    figures = namespace['figures'](graph)
    maximal = list(graph.maximal_cliques())
    assert len(cliques) == 25 and len(figures) == 13 and len(maximal) == 4
    assert namespace['supp1_witness'](graph, cliques) is None
    assert namespace['supp1_witness'](graph, figures) is None
    pairs = list(combinations(range(graph.n), 2))
    nonedges = [(i, j) for i, j in pairs if not (graph.adj[i] >> j & 1)]
    for triangle in maximal:
        assert triangle.bit_count() == 3
        for i, j in pairs:
            if triangle & ~(graph.adj[i] | graph.adj[j]) == 0:
                assert graph.adj[i] >> j & 1
    assert len(pairs) == 28 and len(nonedges) == 16
    finished = datetime.now(timezone.utc).isoformat()
    result = dict(
        result='PASS', executor=args.executor, started_at=started, completed_at=finished,
        attribution='Inherited exact SA21 source helpers/assertions; current source-exposed focused wrapper and stronger same-witness clique/list checks.',
        proof_before_source='records/work_in_progress/a07_eight_strata_boundary_statement_first.tex completed2026-12-13T21:37:23.416562+00:00; source/helper comparison complete by observed21:38:27.',
        source_blocks={'supports_core.py': ['bits10--14', 'Orthoset17--112', 'magasin136--144', 'incidence147--148', 'figures158--169', 'supp1_witness172--180'],
                       'check_supports.py': ['check_ortholattice23--45', 'exact main219--223']},
        source_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (core, checker)},
        original_byte_identity=True,
        program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        selected_ast_sha256=selected_hash,
        counts=dict(vertices=graph.n, edges=len(pairs)-len(nonedges), subsets=256,
                    supports=len(closed), support_pairs=400, cliques=len(cliques),
                    figures=len(figures), maximal_cliques=len(maximal),
                    clique_subset_inputs=sum(1 << mask.bit_count() for mask in cliques),
                    figure_subset_inputs=sum(1 << mask.bit_count() for mask in figures),
                    sumner_all_distinct_pair_inputs=len(maximal)*len(pairs),
                    sumner_nonedge_pair_inputs=len(maximal)*len(nonedges)),
        lattice=lattice, model=graph.describe(),
        figures=[graph.decode(mask) for mask in figures],
        maximal_cliques=[graph.decode(mask) for mask in maximal],
        all_subset_closures=[graph.close(mask) for mask in range(1 << graph.n)],
        support_operation_masks=[dict(a=a, b=b, meet=a & b, join=graph.join(a,b))
                                 for a,b in product(closed,repeat=2)],
        excluded='Original main routine, graph census, other witnesses, check_identity_magasin, actual-magazine relation tests224--231, top-level imports and their side effects.')
    output = Path(args.output) if args.output else project / 'records/work_in_progress/a07_eight_strata_source_control_results.json'
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key:result[key] for key in ['result','started_at','completed_at','program_sha256','counts']},indent=2))


if __name__ == '__main__':
    main()
