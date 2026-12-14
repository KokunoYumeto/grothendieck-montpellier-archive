"""Replay only the original O6/C5 loop entries and their reachable checks."""
import argparse
import ast
from datetime import datetime, timezone
import hashlib
from itertools import combinations, product
import json
from pathlib import Path


def selected_function(tree, name):
    return next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)


def selected_class(tree, name, methods):
    node = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == name)
    node.body = [n for n in node.body if isinstance(n, ast.FunctionDef) and n.name in methods]
    assert {n.name for n in node.body} == methods
    return node


def run():
    here = Path(__file__).resolve().parent
    paths = [here/'sa21_core_models.py', here/'sa21_supports_core.py', here/'sa21_check_supports.py']
    core, support, checks = [ast.parse(p.read_text()) for p in paths]
    magazine = selected_class(core, 'Magasin', {
        '__init__','magaxioms','fr','fc','fd','shadow','core','flags'})
    orthoset = selected_class(support, 'Orthoset', {
        '__init__','polar','close','closed','join','om_witness','om_equation_witness',
        'boolean_witness','maximal_cliques','dacey_witness','decode','describe'})
    main = selected_function(checks, 'main')
    loop = next(n for n in main.body if isinstance(n, ast.For) and n.lineno == 236)
    assert isinstance(loop.iter, ast.List)
    selected_entries = [n for n in loop.iter.elts
                        if isinstance(n, ast.Tuple) and isinstance(n.elts[0], ast.Constant)
                        and n.elts[0].value in {'O6','C5'}]
    assert [n.elts[0].value for n in selected_entries] == ['O6','C5']
    loop.iter.elts = selected_entries
    nodes = [selected_function(core, 'closure'), magazine,
             selected_function(support, 'bits'), orthoset,
             selected_function(support, 'supp1_witness'),
             selected_function(checks, 'check_ortholattice'),
             selected_function(checks, 'check_identity_magasin'), loop]
    namespace = {'combinations': combinations, 'product': product, 'out': {}}
    exec(compile(ast.fix_missing_locations(ast.Module(body=nodes, type_ignores=[])),
                 'focused_original_O6_C5_checks', 'exec'), namespace)
    out = namespace['out']
    assert set(out) == {'O6','C5'}
    assert out['O6']['lattice']['closed'] == 6 and out['C5']['lattice']['closed'] == 12
    assert out['O6']['axioms']['figures'] == 8 and out['C5']['axioms']['figures'] == 11
    assert not out['O6']['axioms']['old_absorption'] and out['C5']['axioms']['old_absorption']
    assert all(out[n]['supp1_witness'] for n in out)
    return dict(status='PASS', models=out,
                scope='Original check_ortholattice23--45,check_identity_magasin48--66,main236--245 restricted to its unchanged O6/C5 entries and body; reachable methods explicitly selected.',
                excluded='Original main/run and other models,census,ten-element/eight-stratum examples,external supports,correspondences,weak-Atspat model and all filesystem/import side effects.',
                inherited_relative_D_enumeration=False,
                inherited_bounded_family_primeness_enumeration=False,
                additional_definition_control='support_counterexamples_control.py explicitly enumerates these quantifiers; full symbolic proof handles every asserted axiom.',
                original_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--executor', required=True)
    p.add_argument('--exposure', required=True)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    started = datetime.now(timezone.utc).isoformat()
    result = run()
    result.update(executor=args.executor, exposure=args.exposure, started_at=started,
                  completed_at=datetime.now(timezone.utc).isoformat(),
                  runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['status','started_at','completed_at']}, indent=2))
    print(json.dumps({n:dict(figures=m['axioms']['figures'],supports=m['lattice']['closed'],
                            closed_pairs=m['lattice']['closed_pairs'])
                      for n,m in result['models'].items()}, indent=2))
