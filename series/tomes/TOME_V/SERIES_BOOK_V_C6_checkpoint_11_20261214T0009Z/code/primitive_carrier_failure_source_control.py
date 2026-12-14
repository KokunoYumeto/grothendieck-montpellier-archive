#!/usr/bin/env python3
"""Replay the original six-figure model's assigned primitive assertions only."""
import argparse
import ast
import contextlib
import copy
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path

EXPECTED_SOURCE_SHA256 = '5a041274c99a97446a3dd375daa956a1158bea048b9e5e1cb39107772a0f55e5'


def run(source, actor, exposure):
    data = source.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SOURCE_SHA256, 'The retained original source changed.'
    tree = ast.parse(data.decode('utf-8'), filename=str(source))
    imports = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom))]
    assert [(n.lineno, n.end_lineno) for n in imports] == [(5, 5), (6, 6)]
    target = copy.deepcopy(next(n for n in tree.body if isinstance(n, ast.FunctionDef)
                                and n.name == 'run'))
    assert (target.lineno, target.end_lineno) == (8, 71)
    target.body = [n for n in target.body if (n.lineno >= 9 and n.end_lineno <= 54)
                   or (n.lineno >= 66 and n.end_lineno <= 68)]
    assert min(n.lineno for n in target.body) == 9
    assert max(n.end_lineno for n in target.body) == 68
    target.body.append(ast.parse('return {"restrictions": len(pulls), "carrier_candidates": carriers}').body[0])
    module = ast.fix_missing_locations(ast.Module(body=imports + [target], type_ignores=[]))
    namespace, stdout = {}, io.StringIO()
    started = datetime.now(timezone.utc).isoformat()
    with contextlib.redirect_stdout(stdout):
        exec(compile(module, str(source), 'exec'), namespace)
        observed = namespace['run']()
    assert 'identity_subdivision_chain' not in namespace
    assert observed == {'restrictions': 28, 'carrier_candidates': [2, 3]}
    finished = datetime.now(timezone.utc).isoformat()
    return {'status': 'PASS', 'actor': actor, 'exposure': exposure,
            'started_utc': started, 'finished_utc': finished,
            'source_path': str(source), 'source_sha256': digest,
            'runner_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'source_stdout': stdout.getvalue(), 'observed': observed,
            'executed_scope': 'Original imports5--6 and complete run-body nodes9--54 plus output66--68 only. The wrapper appends a return of two computed values without changing source assertions. Additional same-model clauses55--65, identity_subdivision_chain73--104 and original main are not compiled or executed.',
            'direct_assertion_scope': 'Primitive/refinement partial orders; closed subfamily and C3; C5; every C6 restriction/formula/join family; every C7 extension; C8_0; exact no-least-carrier and matching-but-incompatible final-C8 witness. Prime generation and C4bis are additionally proved and checked in the separate definition control.'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=Path(__file__).with_name('sa21_legacy_subdivision.py'))
    parser.add_argument('--actor', required=True)
    parser.add_argument('--exposure', required=True)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    result = run(args.source, args.actor, args.exposure)
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({key: result[key] for key in ('status', 'actor', 'started_utc',
                     'finished_utc', 'observed')}, indent=2))


if __name__ == '__main__':
    main()
