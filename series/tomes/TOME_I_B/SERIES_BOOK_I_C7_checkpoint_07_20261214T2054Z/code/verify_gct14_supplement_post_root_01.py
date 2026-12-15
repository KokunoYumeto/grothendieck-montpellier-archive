#!/usr/bin/env python3
"""Root read-only replay of the frozen GCT14 supplement and both confrontations."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import ast
import contextlib
import difflib
import io
import json
import re
import sys

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parents[1]
REC = BASE / 'records'
A = REC / 'independent/GCT_PADDED_MULTI_SECANT_REVIEW_14'
S = A / 'SUPPLEMENT_Q5_01'
P = A / 'POST_COMPARISON_01'
Q = A / 'POST_Q5_01'
START = datetime.now(timezone.utc).isoformat()
bindings = {}

def bind(path):
    p = Path(path)
    b = p.read_bytes()
    result = {'path': str(p), 'bytes': len(b), 'sha256': sha256(b).hexdigest()}
    old = bindings.get(str(p))
    assert old is None or old == result, str(p)
    bindings[str(p)] = result
    return result

def check_tree(value):
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and 'sha256' in value:
            actual = bind(value['path'])
            assert actual['sha256'] == value['sha256'], value['path']
            if 'bytes' in value:
                assert actual['bytes'] == value['bytes'], value['path']
        for v in value.values():
            check_tree(v)
    elif isinstance(value, list):
        for v in value:
            check_tree(v)

def load(path):
    bind(path)
    return json.loads(Path(path).read_text())

expected = {
    A/'FINAL_MANIFEST.json': 'c25ca7f902ef7ad12370569f2c8355b84d88daac1229f8b21b4c612fee7a1039',
    A/'FINAL.seal.json': '54aea93da87a9ffbeb78efe49a498324099b88fd2d4b17ea637d4aabed6aaa0a',
    P/'POST_MANIFEST.json': '20199795059940478b1890b3d3a18c10a04886aa537350c0b3b23c4def7806f4',
    P/'POST.seal.json': '17fe831ebeeb3345e5c0dab83436618ba74e45387df4e815e105c0f75f5af122',
    S/'SUPPLEMENT_MANIFEST.json': '09b12e68b74049b1cf310046de2a48c8cf449b64bf2ac1fdb59eb84abc227936',
    S/'SUPPLEMENT.seal.json': 'bc6b214cb6ff3064b861571ba8e186dff7250710839fe02c81336400a746f65a',
    Q/'POST_Q5_MANIFEST.json': 'bc33ec435bca6096f5d863dc5bb06f541cbe2f0d46e5f8ef572d783d2674ba19',
    Q/'POST_Q5.seal.json': '4f2265d6f144e3c5e8ff0b8e618dfd485237fef9d84eb4dfe1b0ff35c29ca3ad',
}
for path, digest in expected.items():
    assert bind(path)['sha256'] == digest
    check_tree(load(path))

# Regenerate the literal diff, then apply every hunk with both counts checked.
old = (S/'INITIAL.md').read_text().splitlines(keepends=True)
new = (S/'SUPPLEMENT.md').read_text().splitlines(keepends=True)
diff = (S/'INITIAL_TO_SUPPLEMENT.diff').read_text()
assert diff == ''.join(difflib.unified_diff(old, new, fromfile='INITIAL.md', tofile='SUPPLEMENT.md', n=3))
lines = diff.splitlines(keepends=True)
i, cursor, hunks, added, removed = 2, 0, 0, 0, 0
rebuilt = []
while i < len(lines):
    match = re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n', lines[i])
    assert match, lines[i]
    start, count, nstart, ncount = int(match[1])-1, int(match[2] or 1), int(match[3])-1, int(match[4] or 1)
    assert start >= cursor
    rebuilt += old[cursor:start]
    cursor = start
    assert len(rebuilt) == nstart
    i += 1
    hunks += 1
    oc = nc = 0
    while i < len(lines) and not lines[i].startswith('@@ '):
        mark, body = lines[i][0], lines[i][1:]
        assert mark in ' +-'
        if mark in ' -':
            assert old[cursor] == body
            cursor += 1
            oc += 1
        if mark in ' +':
            rebuilt.append(body)
            nc += 1
        added += mark == '+'
        removed += mark == '-'
        i += 1
    assert (oc, nc) == (count, ncount)
rebuilt += old[cursor:]
assert ''.join(rebuilt).encode() == (S/'SUPPLEMENT.md').read_bytes()
assert (hunks, added, removed) == (4, 101, 6)

volatile = {'started_at_utc','finished_at_utc','compared_at_utc','replayed_at_utc','verified_at_utc','checked_at_utc'}
def canonical(value):
    return json.loads(json.dumps(value))
def stable(value):
    value = canonical(value)
    if isinstance(value, dict):
        return {k: stable(v) for k, v in value.items() if k not in volatile}
    if isinstance(value, list):
        return [stable(v) for v in value]
    return value

def replay_comparison(path, writer):
    """Replace only the documented serializer by an in-memory collector."""
    tree = ast.parse(path.read_text(), str(path))
    matches = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == writer]
    assert len(matches) == 1
    body = [n for n in tree.body if n is not matches[0]]
    captured = {}
    def collect(name, value):
        assert name not in captured
        captured[name] = canonical(value)
    ns = {'__file__': str(path), '__name__': 'root_read_only_replay', writer: collect}
    module = ast.Module(body=body, type_ignores=[])
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(module, str(path), 'exec'), ns)
    for name, value in captured.items():
        assert stable(value) == stable(load(path.parent/name)), (str(path), name)
    return {'program': bind(path), 'serialization_replaced_by_memory_collector': writer,
            'all_mathematical_nodes_and_assertions_executed': True,
            'output_files_matched': sorted(captured), 'volatile_timestamp_keys_only_ignored': sorted(volatile),
            'replay_ast_sha256': sha256(ast.dump(module).encode()).hexdigest(),
            'central_and_frozen_writers_executed': False}

def replay_prefix(path, output, stop_name=None):
    tree = ast.parse(path.read_text(), str(path))
    body = []
    stopped = False
    for node in tree.body:
        stop = (stop_name is not None and isinstance(node, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == stop_name for t in node.targets))
        stop = stop or (stop_name is None and isinstance(node, ast.Expr)
                       and isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Attribute)
                       and node.value.func.attr == 'write_text')
        if stop:
            stopped = True
            break
        body.append(node)
    assert stopped
    ns = {'__file__': str(path), '__name__': 'root_read_only_prefix'}
    module = ast.Module(body=body, type_ignores=[])
    exec(compile(module, str(path), 'exec'), ns)
    assert stable(ns['result']) == stable(load(output)), str(output)
    return {'program': bind(path), 'output': bind(output),
            'stopped_before': stop_name or 'first top-level write_text expression',
            'all_result_fields_equal_except_fresh_timestamps': True,
            'replay_ast_sha256': sha256(ast.dump(module).encode()).hexdigest(),
            'frozen_writer_executed': False}

replays = [
    replay_comparison(P/'compare_all.py', 'dump'),
    replay_prefix(S/'check_witness_initial.py', S/'INITIAL_WITNESS_OUTPUT.json'),
    replay_prefix(S/'check_import_normalization.py', S/'IMPORT_NORMALIZATION_OUTPUT.json', 'target'),
    replay_comparison(Q/'compare_q5.py', 'write'),
]
for p in [REC/'GCT_PADDED_DEGREE_FIVE_ROOT_WITNESS_01.json',
          REC/'GCT_PADDED_FIRST_ROOT_PACKET_VERIFICATION_01.json',
          REC/'IKENMEYER_PROPAGATION_NORMALIZATION_01.md',
          REC/'IKENMEYER_PROPAGATION_NORMALIZATION_ROOT_CHECK_01.json']:
    bind(p)
for item in list(bindings.values()):
    assert bind(item['path']) == item
record = {
    'started_at_utc': START, 'verified_at_utc': datetime.now(timezone.utc).isoformat(),
    'credit': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode', 'effort': 'non exposé ; aucune inférence',
    'status': 'PASS',
    'exposure': 'Root knew the first q>=6 proof and controls, supplied the q=5 route and degree-11 witness, and wrote the fresh q=5 calculation and normalization check before reading the corresponding author programs. These are targeted checks, not blind discovery.',
    'root_reading': {'supplement_initial_and_final_full': True, 'both_post_reports_full': True,
                     'all_four_replayed_programs_full': True,
                     'primary_propagation_paper_full_and_appendix_pages_visually_read': True},
    'diff': {'regenerated_exactly': True, 'applied_to_exact_final_bytes': True,
             'hunks': hunks, 'added_lines': added, 'removed_lines': removed},
    'read_only_replays': replays,
    'q_ge_6_post': {'exact_terms': 4224, 'all_three_HW_kernel_spaces_equal': True,
                    'ordered_kernel_bases_equal': True, 'variable_tau_determinants': 6,
                    'all_predicate_differences_accounted_for': True},
    'q5_post': {'exact_terms': 5568, 'root_predicates': 60, 'Npar_table_entries': 450,
                'H5_options': 18, 'H5': [787,1768], 'H6': [3139,4708]},
    'normalization': {'three_literal_tensor_checks_replayed': True,
                      'root_separate_full_matrix_checks_bound': True,
                      'correct_composition_denominator': 'D^2',
                      'printed_D_times_D_minus_1_formula_is_not_the_literal_composition': True,
                      'commutation_and_propagation_injectivity_preserved': True},
    'human_CIM_seed_large_computation_rerun': False,
    'permanent_multiplicities_computed': False,
    'central_admission_made': False,
    'distinct_binding_count': len(bindings),
    'bindings': sorted(bindings.values(), key=lambda x:x['path']),
    'code_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
}
target = REC/'GCT14_SUPPLEMENT_POST_ROOT_VERIFICATION_01.json'
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n')
target.chmod(0o444)
print(json.dumps({'status':record['status'], 'bindings':record['distinct_binding_count'],
                  'replayed_outputs':sum(len(x.get('output_files_matched', [x.get('output')])) for x in replays),
                  'record':bind(target)}, ensure_ascii=False, indent=2))
