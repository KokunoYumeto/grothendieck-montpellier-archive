#!/usr/bin/env python3
"""Root material verification and actual unchanged replay after FINAL40 exposure."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import difflib, json, re, stat, subprocess, sys

B = Path(__file__).resolve().parents[1]
R = B / 'records'
P = R / 'independent/PICARD_NEW_DOMAIN_RESEARCH_40'
D = R / 'derived/PICARD_RESEARCH40_ROOT_REPLAY_47'
OUT = R / 'PICARD_RESEARCH40_ROOT_VERIFICATION_47.json'
assert not OUT.exists() and not D.exists()
started = datetime.now(timezone.utc).isoformat()
bindings = []

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

def bind(p, expected=None, readonly=False):
    p = Path(p)
    b = {'path': str(p), 'bytes': p.stat().st_size, 'sha256': digest(p),
         'mode': oct(stat.S_IMODE(p.stat().st_mode))}
    if expected:
        assert b['sha256'] == expected['sha256'], p
        if 'bytes' in expected:
            assert b['bytes'] == expected['bytes'], p
    if readonly:
        assert p.stat().st_mode & 0o222 == 0, p
    bindings.append(b)
    return b

manifest = json.loads((P / 'FINAL40.manifest.json').read_text())
seal = json.loads((P / 'FINAL40.seal.json').read_text())
bind(P / 'FINAL40.manifest.json', seal['manifest'], True)
bind(P / 'FINAL40.seal.json', {'sha256': '736298f1241d58e7ef2dc4afac4e35fe65082c46111fda5b18cac567e7cd93ad'}, True)
assert manifest['file_count'] == len(manifest['files']) == 34
assert sum(x['bytes'] for x in manifest['files']) == manifest['total_bytes']
for x in manifest['files']:
    bind(P / x['path'], x, True)
for number in range(1, 5):
    pre = json.loads((P / f'PRE_PUBLIC_{number:02d}.seal.json').read_text())
    source = json.loads((P / f'SOURCE_{number:02d}_CAPTURE_RECEIPT.json').read_text())
    assert datetime.fromisoformat(pre['frozen_at_utc']) < datetime.fromisoformat(source['started_at_utc'])
    for item in pre['files']:
        assert digest(P / item['path']) == item['sha256']
        assert (P / item['path']).stat().st_size == item['bytes']
for name in ['INITIAL_DOCUMENT_BINDINGS_01.json', 'INITIAL_DOCUMENT_BINDINGS_02.json']:
    values = json.loads((P / name).read_text())
    for value in values if isinstance(values, list) else [values]:
        bind(value['path'], value, True)
for item in json.loads((P / 'PUBLIC_WORK_BINDINGS_40.json').read_text())['files']:
    assert not Path(item['path']).is_relative_to(B.parents[0])
    bind(item['path'], item)

old = (P / 'PRE_PUBLIC_01.md').read_text().splitlines(keepends=True)
new = (P / 'FINAL_RESEARCH_40.md').read_text().splitlines(keepends=True)
diff = (P / 'PRE_PUBLIC_01_to_FINAL_40.diff').read_text()
assert diff == ''.join(difflib.unified_diff(old, new, fromfile='PRE_PUBLIC_01.md', tofile='FINAL_RESEARCH_40.md'))
lines = diff.splitlines(keepends=True)
assert lines[:2] == ['--- PRE_PUBLIC_01.md\n', '+++ FINAL_RESEARCH_40.md\n']
position = 0
applied = []
i = 2
hunks = 0
while i < len(lines):
    m = re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@.*\n', lines[i])
    assert m, lines[i]
    old_start, old_count, new_start, new_count = [int(x) if x is not None else 1 for x in m.groups()]
    start = old_start - 1 if old_count else old_start
    assert position <= start
    applied.extend(old[position:start]); position = start
    assert len(applied) == (new_start - 1 if new_count else new_start)
    old_seen = new_seen = 0
    i += 1; hunks += 1
    while i < len(lines) and not lines[i].startswith('@@ '):
        line = lines[i]
        assert line[:1] in (' ', '-', '+')
        if line[0] in (' ', '-'):
            assert old[position] == line[1:]
            position += 1; old_seen += 1
        if line[0] in (' ', '+'):
            applied.append(line[1:]); new_seen += 1
        i += 1
    assert (old_seen, new_seen) == (old_count, new_count)
applied.extend(old[position:])
assert applied == new

D.mkdir(parents=True)
program = D / 'verify_witness_40.py'
program.write_bytes((P / program.name).read_bytes()); program.chmod(0o444)
bind(program, {'sha256': digest(P / program.name)}, True)
run_start = datetime.now(timezone.utc).isoformat()
run = subprocess.run([sys.executable, str(program)], capture_output=True)
run_finish = datetime.now(timezone.utc).isoformat()
(D / 'stdout.log').write_bytes(run.stdout)
(D / 'stderr.log').write_bytes(run.stderr)
assert run.returncode == 0 and run.stderr == b''
original = json.loads((P / 'WITNESS_EXACT_CHECKS_40.json').read_text())
replayed = json.loads((D / 'WITNESS_EXACT_CHECKS_40.json').read_text())
assert run.stdout == (D / 'WITNESS_EXACT_CHECKS_40.json').read_bytes()
assert original.keys() == replayed.keys()
changed = [k for k in original if original[k] != replayed[k]]
assert set(changed) == {'started_at_utc', 'finished_at_utc'}
for k in original:
    if k not in changed:
        assert original[k] == replayed[k]
root = json.loads((R / 'PICARD_PERSISTENT_COMPONENTS_ROOT_EXACT_CONTROLS_43.json').read_text())
assert int(root['weierstrass']['initial_t2_coefficient']) == replayed['leading_series_coefficient'] == 1296
assert root['numerical_obstruction']['special_U_V_diagonal_intersection_matrix'] == replayed['special_axis_diagonal_gram']
assert root['numerical_obstruction']['special_three_class_determinant'] == replayed['gram_determinant'] == 2
assert sum(x['contribution'] for x in replayed['all_determinant_terms']) == 2
for p in D.iterdir():
    p.chmod(0o444)
    if p != program:
        bind(p, readonly=True)
D.chmod(0o555)
for name in ['PICARD_PERSISTENT_COMPONENTS_ROOT_EXACT_CONTROLS_43.json', 'PICARD_PERSISTENT_COMPONENTS_ROOT_PRIMARY_READING_43.json']:
    bind(R / name, readonly=True)
bind(R / 'drafts/PICARD_PERSISTENT_COMPONENTS_ROOT_PRECOMPARISON_43.md', {'sha256': 'bbdb7812cbb8c43d5d42d611462c00303e724368d28204b481674b53daac5443'}, True)

record = {
    'started_at_utc': started, 'completed_at_utc': datetime.now(timezone.utc).isoformat(),
    'status': 'PASS', 'credit': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed',
    'scope': 'Exposed root verification of FINAL40, historical seals, source provenance, exact diff, and actual unchanged finite-arithmetic replay; no admission.',
    'frozen_payload_files': 34, 'frozen_files_with_manifest_and_seal': 36,
    'source_captures_follow_their_actual_pre_reports': True,
    'true_diff_regenerated_and_applied_exactly': True, 'diff_hunks': hunks,
    'actual_replay': {'started_at_utc': run_start, 'finished_at_utc': run_finish, 'returncode': run.returncode,
                      'only_changed_fields': changed, 'all_mathematical_fields_equal': True,
                      'historic_phase_string_retained_in_unchanged_program_output': True,
                      'current_phase': 'root exposed POST-FINAL40 verification'},
    'root43_arithmetic_comparison': {'initial_t2_coefficient': 1296, 'gram_determinant': 2, 'matrix_exact': True},
    'root_read_scope': ['Entire PRE_PUBLIC_01 and FINAL_RESEARCH_40', 'Entire PRE_PUBLIC_02 through 04 and four source audits',
                        'Entire verify_witness_40.py', 'Kleiman actual arXiv v1 pages36,74-77, including stated proofs; previous root43 reading preserved separately'],
    'mathematical_assessment': {'N40_cycle_multiplicities_and_lower_dimensional_supports_checked': True,
        'C40_finite_list_of_proper_morphisms_not_necessarily_finite_morphisms': True,
        'all_base_tests_and_fppf_representatives_checked': True,
        'witness_dimension_two_nonnormal_E_not_V_checked': True,
        'old_domains_checked_from_prior_root_readings': True,
        'own_preproof43_structural_sequence_typo': 'Use i0_* O_Y direct sum i1_* O_Y and j_* O_D as sheaves on X; frozen preproof unchanged; correction owed in derived FINAL with actual diff.',
        'reader46_initial_final_post_not_yet_examined': True},
    'no_independence_or_historical_priority_claim': True,
    'central_admission': False, 'counter_mutation': False,
    'bindings': bindings, 'distinct_binding_count': len({x['path'] for x in bindings})}
OUT.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n'); OUT.chmod(0o444)
print(json.dumps({'status': 'PASS', 'distinct_bindings': record['distinct_binding_count'], 'verification_sha256': digest(OUT), 'actual_replay_changed_fields': changed}))
