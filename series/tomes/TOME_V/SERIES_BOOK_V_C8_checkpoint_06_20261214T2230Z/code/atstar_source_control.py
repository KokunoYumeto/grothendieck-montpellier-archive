"""Focused replay of the retained At-star witnesses; no other model runs."""
import argparse
import ast
import copy
import hashlib
import io
import json
from contextlib import redirect_stdout
from datetime import datetime, timezone
from itertools import product
from pathlib import Path


def load_tree(path):
    return ast.parse(path.read_text(), filename=str(path))


def named(tree, kind, name):
    return next(node for node in tree.body if isinstance(node, kind) and node.name == name)


def main(executor, exposure, output):
    started = datetime.now(timezone.utc).isoformat()
    folder = Path(__file__).parent
    files = {name: folder / name for name in (
        'sa21_literal_systems.py', 'sa21_core_models.py', 'sa21_finite_axioms.py')}
    trees = {name: load_tree(path) for name, path in files.items()}
    closure = copy.deepcopy(named(trees['sa21_core_models.py'], ast.FunctionDef, 'closure'))
    full_class = named(trees['sa21_finite_axioms.py'], ast.ClassDef, 'SetFigures')
    methods = [copy.deepcopy(n) for n in full_class.body
               if isinstance(n, ast.FunctionDef) and n.name in {'residual', 'admissible', 'refine'}]
    assert {n.name for n in methods} == {'residual', 'admissible', 'refine'}
    narrow_class = copy.deepcopy(full_class)
    narrow_class.body = methods
    m3 = copy.deepcopy(named(trees['sa21_literal_systems.py'], ast.FunctionDef, 'm3'))
    # 10--34 are the whole early-atelier check. 42 is the prime-failure
    # assertion; 44 prints only the explicit deployment inequality.
    # The unrelated later Mag/atlas block35--41 and its broad banner43
    # are deliberately not executed.
    m3.body = [n for n in m3.body if n.end_lineno <= 34 or n.lineno in {42, 44}]
    assert len(m3.body) > 10
    missing = copy.deepcopy(named(trees['sa21_literal_systems.py'], ast.FunctionDef, 'missing_membership'))
    selected = ast.fix_missing_locations(ast.Module(
        body=[closure, narrow_class, m3, missing], type_ignores=[]))
    namespace = {'product': product}
    exec(compile(selected, '<selected retained At-star source>', 'exec'), namespace)
    stdout = io.StringIO()
    with redirect_stdout(stdout):
        namespace['m3']()
        namespace['missing_membership']()
    result = {
        'status': 'PASS', 'executor': executor, 'exposure': exposure,
        'started_utc': started, 'finished_utc': datetime.now(timezone.utc).isoformat(),
        'source_sha256': {name: hashlib.sha256(path.read_bytes()).hexdigest()
                          for name, path in files.items()},
        'runner_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'selection': {
            'sa21_literal_systems.py': 'm3:10--34,42,44; missing_membership:46--68 whole function',
            'sa21_core_models.py': 'closure:7--12 only',
            'sa21_finite_axioms.py': 'SetFigures static residual/admissible/refine:28--34,39--47 only',
        },
        'stdout': stdout.getvalue(),
        'limits': 'No literal main(), no nontransitive_internal(), no M3 later Mag/atlas35--41, no SetFigures.check(), no Sigma constructor. This replay covers the two finite At-star boundaries, not the general equivalence.'
    }
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps({k: result[k] for k in ('status', 'started_utc', 'finished_utc')}))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--executor', required=True)
    parser.add_argument('--exposure', required=True)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('atstar_source_control_results.json'))
    args = parser.parse_args()
    main(args.executor, args.exposure, args.output)
