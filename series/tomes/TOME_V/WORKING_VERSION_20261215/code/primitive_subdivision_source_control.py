#!/usr/bin/env python3
"""Replay only the retained original identity-subdivision-chain certificate."""
import argparse
import ast
import contextlib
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
    imports = [node for node in tree.body if isinstance(node, (ast.Import, ast.ImportFrom))]
    assert [(node.lineno, node.end_lineno) for node in imports] == [(5, 5), (6, 6)]
    target = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                  and node.name == 'identity_subdivision_chain')
    assert (target.lineno, target.end_lineno) == (73, 104)
    module = ast.fix_missing_locations(ast.Module(body=imports + [target], type_ignores=[]))
    namespace, stdout = {}, io.StringIO()
    started = datetime.now(timezone.utc).isoformat()
    with contextlib.redirect_stdout(stdout):
        exec(compile(module, str(source), 'exec'), namespace)
        namespace['identity_subdivision_chain']()
    output = stdout.getvalue()
    assert 'run' not in namespace
    assert output.rstrip().endswith('gluing diagrams 8')
    finished = datetime.now(timezone.utc).isoformat()
    return {'status': 'PASS', 'actor': actor, 'exposure': exposure,
            'started_utc': started, 'finished_utc': finished,
            'source_path': str(source), 'source_sha256': digest,
            'runner_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'executed_scope': 'Original imports5--6 and complete identity_subdivision_chain73--104 only. The unrelated run() and original main block are not compiled or executed.',
            'source_stdout': output, 'gluing_diagrams': 8,
            'direct_assertion_scope': 'C6 restriction existence/uniqueness and stratum formula; all C7 extension inputs; all distinct-cover C8 matching assignments and unique extensions; equal nonzero cosupport and failed strict primitive subdivision.',
            'banner_qualification': 'The original prints C1--C8 including C6abc, but this selected function does not explicitly enumerate C6(c) join families or individually assert every advertised clause. The separate definition control checks all14 join families and the complete written proof supplies every clause.',
            'count_convention': 'Distinct-cover members, zero allowed, empty cover of zero included. All8 local primitive assignments are matching.'}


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
                     'finished_utc', 'gluing_diagrams')}, indent=2))


if __name__ == '__main__':
    main()
