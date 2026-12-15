#!/usr/bin/env python3
"""Replay only the retained original gluing-not-L3 certificate and its dependencies."""
import argparse
import ast
import contextlib
import copy
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path

EXPECTED_SOURCE_SHA256 = '47ae11874b015d5ebb56549f8635393435b017105c12f905bf030de2ff6bce52'
METHODS = {'__init__', 'fr', 'fc', 'fd', 'restriction',
           'subdivision', 'shadow', 'core', 'flags', 'carrier'}


def run(source, actor, exposure):
    data = source.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SOURCE_SHA256, 'The retained original source changed.'
    tree = ast.parse(data.decode('utf-8'), filename=str(source))
    body = []
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)) or (
                isinstance(node, ast.FunctionDef) and node.name == 'closure'):
            body.append(copy.deepcopy(node))
        if isinstance(node, ast.ClassDef) and node.name == 'Magasin':
            selected_class = copy.deepcopy(node)
            selected_class.body = [method for method in selected_class.body
                                   if isinstance(method, ast.FunctionDef)
                                   and method.name in METHODS]
            assert {method.name for method in selected_class.body} == METHODS
            body.append(selected_class)
    driver = next(node for node in tree.body
                  if isinstance(node, ast.FunctionDef) and node.name == 'run')
    selected = [copy.deepcopy(node) for node in driver.body
                if node.lineno >= 144 and node.end_lineno <= 159]
    assert min(node.lineno for node in selected) == 144
    assert max(node.end_lineno for node in selected) == 159
    module = ast.fix_missing_locations(ast.Module(body=body + selected, type_ignores=[]))
    namespace, stdout = {}, io.StringIO()
    started = datetime.now(timezone.utc).isoformat()
    with contextlib.redirect_stdout(stdout):
        exec(compile(module, str(source), 'exec'), namespace)
    flags = namespace['glue'].flags()
    assert flags == {'L1': True, 'L2': True, 'L3': False, 'CL_spac': True, 'At13': True}
    assert namespace['counts'] == 26
    finished = datetime.now(timezone.utc).isoformat()
    return {'status': 'PASS', 'actor': actor, 'exposure': exposure,
            'started_utc': started, 'finished_utc': finished,
            'source_path': str(source), 'source_sha256': digest,
            'runner_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'executed_scope': 'Original imports/closure4--12, constructor15--26, selected methods51--77 and exact target run-body nodes144--159 only; no full run() or unrelated source model.',
            'source_stdout': stdout.getvalue(), 'matching_assignments': namespace['counts'],
            'flags': flags,
            'extra_explicit_check': 'At13, computed by original flags() but not separately asserted on line145, is explicitly checked true.',
            'count_convention': '26 is the count of matching assignments over all distinct covers allowing zero members and the empty zero cover; it is not the number of covers.'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=Path(__file__).with_name('sa21_core_models.py'))
    parser.add_argument('--actor', required=True)
    parser.add_argument('--exposure', required=True)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    result = run(args.source, args.actor, args.exposure)
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({key: result[key] for key in ('status', 'actor', 'started_utc',
                     'finished_utc', 'matching_assignments', 'flags')}, indent=2))


if __name__ == '__main__':
    main()
