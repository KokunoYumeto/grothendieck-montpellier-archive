#!/usr/bin/env python3
"""Read-only replay and binding audit of the first Q-Cartier Picard packet.

The symbolic checks do not certify the geometric arguments.  Those arguments
are compared in the root precomparison and in the subsequent primary reading.
No author file, earlier receipt, or central register is rewritten.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import sympy as sp

BASE = Path('/workspace/scratch/318630248380')
TOME = BASE / 'SERIES_BOOK_I/TOME_I_B'
RECORDS = TOME / 'records'
PACKET = RECORDS / 'independent/PICARD_HIGHER_DIMENSION_SECOND_REVIEW_03/HIGHER_NEXT_01'
OUT = RECORDS / 'PICARD_QFACTORIAL_FIRST_PACKET_ROOT_VERIFICATION_01.json'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def apply_unified(old, diff):
    original = old.splitlines(keepends=True)
    lines = diff.splitlines(keepends=True)
    assert lines[:2] == ['--- INITIAL.md\n', '+++ FINAL.md\n']
    cursor = 0
    result = []
    hunks = additions = deletions = 0
    index = 2
    while index < len(lines):
        match = re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n', lines[index])
        assert match, (index, lines[index])
        old_start, old_n, new_start, new_n = (int(match[1]), int(match[2] or 1), int(match[3]), int(match[4] or 1))
        result.extend(original[cursor:old_start-1])
        cursor = old_start-1
        assert len(result) == new_start-1
        used_old = used_new = 0
        index += 1
        hunks += 1
        while index < len(lines) and not lines[index].startswith('@@ '):
            line = lines[index]
            assert line[:1] in (' ', '+', '-')
            if line[:1] != '+':
                assert original[cursor] == line[1:], (cursor, line)
                cursor += 1
                used_old += 1
            if line[:1] != '-':
                result.append(line[1:])
                used_new += 1
            additions += line[:1] == '+'
            deletions += line[:1] == '-'
            index += 1
        assert (used_old, used_new) == (old_n, new_n)
    result.extend(original[cursor:])
    return ''.join(result), {'hunks': hunks, 'added': additions, 'removed': deletions}


def main():
    assert not OUT.exists(), OUT
    began = dt.datetime.now(dt.timezone.utc).isoformat()
    bindings = {}

    def bind(path, wanted=None):
        path = Path(path)
        actual = sha(path)
        if wanted is not None:
            assert actual == wanted, (str(path), wanted, actual)
        key = str(path.relative_to(BASE))
        if key in bindings:
            assert bindings[key]['sha256'] == actual
        bindings[key] = {'sha256': actual, 'bytes': path.stat().st_size}
        return actual

    receipt = json.loads((PACKET / 'FINAL_FREEZE.json').read_text())
    bind(PACKET / 'FINAL_FREEZE.json', '1068e23858ececd8b1b582d11a69ce2a0abf52a6acccb1abb0ca16fb314232ef')
    for name, wanted in receipt['payload_sha256'].items():
        bind(PACKET / name, wanted)
    bind(PACKET / 'SHA256SUMS', receipt['manifest_sha256'])
    for line in (PACKET / 'SHA256SUMS').read_text().splitlines():
        wanted, name = line.split(None, 1)
        bind(PACKET / name.lstrip('* '), wanted)
    initial_receipt = json.loads((PACKET / 'INITIAL_FREEZE.json').read_text())
    bind(PACKET / 'INITIAL.md', initial_receipt['sha256'])
    assert initial_receipt['sha256'] == receipt['initial_sha256']
    bind(PACKET / 'FINAL.md', receipt['final_sha256'])
    source_data = json.loads((PACKET / 'SOURCES_HASHES.json').read_text())
    source_count = 0
    for kind in ('human_provided_editions', 'ai_statement_and_manuscript', 'retained_web_text_retrievals'):
        for row in source_data[kind]:
            bind(row['path'], row['sha256'])
            assert Path(row['path']).stat().st_size == row['bytes']
            source_count += 1
    assert source_count == 24

    initial = (PACKET / 'INITIAL.md').read_text()
    final = (PACKET / 'FINAL.md').read_text()
    actual_diff = (PACKET / 'INITIAL_TO_FINAL.diff').read_text()
    diff_run = subprocess.run(['diff', '-u', '--label', 'INITIAL.md', '--label', 'FINAL.md', str(PACKET/'INITIAL.md'), str(PACKET/'FINAL.md')], capture_output=True, text=True)
    assert diff_run.returncode == 1 and not diff_run.stderr
    regenerated = diff_run.stdout
    assert actual_diff == regenerated
    applied, diff_counts = apply_unified(initial, actual_diff)
    assert applied == final
    assert diff_counts == {'hunks': 1, 'added': 443, 'removed': 36}

    replay_start = dt.datetime.now(dt.timezone.utc).isoformat()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    replay = subprocess.run([sys.executable, str(PACKET / 'CHECKS.py')], capture_output=True, text=True, check=True, env=env)
    replay_finish = dt.datetime.now(dt.timezone.utc).isoformat()
    assert not replay.stderr, replay.stderr
    assert replay.stdout.encode() == (PACKET / 'CHECKS_RESULTS.json').read_bytes()
    checks = json.loads(replay.stdout)
    assert checks['passed'] == 29 and checks['failed'] == 0
    for name, wanted in checks['previous_frozen_file_bindings'].items():
        bind(PACKET.parent / name, wanted)
    assert len(checks['previous_frozen_file_bindings']) == 22

    root_control = RECORDS / 'PICARD_QFACTORIAL_ROOT_CONTROLS_01.json'
    bind(root_control, 'b64d7b3b1d54b6d252b100d0c55ad3d8528218cc0373df3c470d078aefda330a')
    root_data = json.loads(root_control.read_text())
    bind(TOME / 'code/verify_picard_qfactorial_root_controls_01.py', root_data['code_sha256'])
    root_proof = RECORDS / 'PICARD_QFACTORIAL_ROOT_PRECOMPARISON_01.md'
    bind(root_proof, 'db3dfffe7164b74043ae34d1229060552a4a732e47851d11a214cada510c1234')
    u, t, n = sp.symbols('u t n')
    root_checks = root_data['checks']
    discr = sp.sympify(root_checks['legendre_discriminant'], locals={'u': u})
    j = sp.sympify(root_checks['legendre_j'], locals={'u': u})
    short_a = -(u*u-u+1)/3
    short_b = -(u+1)*(2*u-1)*(u-2)/27
    assert sp.cancel(discr + 16*(4*short_a**3+27*short_b**2)) == 0
    assert sp.cancel(j-1728*4*short_a**3/(4*short_a**3+27*short_b**2)) == 0
    difference = sp.sympify(root_checks['j_difference_factored'], locals={'t': t})
    assert sp.cancel(j.subs(u,2+t)-1728-difference) == 0
    assert sp.limit(difference/t**2,t,0) == 1296
    special_gram = sp.Matrix(root_checks['special_intersection_matrix_U_V_Delta'])
    generic_gram = sp.Matrix(root_checks['generic_intersection_matrix_U_V'])
    assert special_gram.det() == 2 and generic_gram == sp.Matrix([[0,1],[1,0]])
    assert (sp.Matrix([n,n]).T*generic_gram*sp.Matrix([n,n]))[0] == 2*n*n
    assert special_gram[2,2] == 0 and list(special_gram[2,:2]) == [1,1]
    assert root_checks['vertical_B_degrees']['line_on_B'] == -1
    assert root_checks['vertical_B_degrees']['exceptional_curve_on_A'] == -1
    # These last two degree values require the written Rees-bundle proof.
    # The cohomology values in the earlier control record are bookkeeping,
    # not outputs of a computation of sheaf cohomology, and are not used here.

    for name, wanted in receipt['payload_sha256'].items():
        bind(PACKET / name, wanted)
    bind(Path(__file__))
    result = {
        'began_at_utc': began,
        'recorded_at_utc': dt.datetime.now(dt.timezone.utc).isoformat(),
        'credit': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; SERIES_BOOK_I / TOME_I_B',
        'reasoning_effort': 'not exposed; not inferred',
        'status': 'PASS of first packet audit; second independent FINAL and POST still required for admission',
        'distinct_binding_count': len(bindings), 'bindings': bindings,
        'source_bindings': source_count,
        'diff': dict(diff_counts, regenerated_exactly=True, applied_exactly=True),
        'replay': {'program': str(PACKET/'CHECKS.py'), 'started_at_utc': replay_start, 'finished_at_utc': replay_finish, 'output_byte_identical': True, 'checks_passed':29, 'checks_failed':0, 'old_frozen_files_unchanged':22},
        'own_controls_compared': ['c4/Delta route versus short Weierstrass route', 'nonconstant j and leading coefficient', 'generic axes Gram matrix', 'special diagonal Gram matrix', 'square contradiction for every nonzero multiple', 'exceptional degree signs, with geometric proof required'],
        'scope_limits': ['Symbolic controls do not prove normality, projectivity, cohomology, representability, or descent.', 'The H2 values in the old root control record were stated geometric bookkeeping, not computed cohomology. The first written proof uses only semicontinuity and H2>=1.', 'The optional product examples remain inside the already admitted E=V domain and are not separate movements.'],
        'exposure': 'Root precomparison and exact controls were frozen before first FINAL/CHECKS and before the fresh second INITIAL were read; first INITIAL, status descriptions, and root suggestion of the varying elliptic blowup were already known. This audit is explicitly post-exposure.',
        'audit_development_note': 'The first attempt compared the GNU unified diff with Python difflib output; their different alignments of repeated lines did not give identical bytes. No output receipt was written. Regeneration now uses the declared GNU diff method; a separately written parser still applies every hunk and verifies every context/deletion line against INITIAL and the result against FINAL.',
        'central_registers_modified': False
    }
    with OUT.open('x') as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    OUT.chmod(0o444)
    print(json.dumps({'record':str(OUT), 'sha256':sha(OUT), 'bindings':len(bindings), 'checks':29, 'status':'PASS'},ensure_ascii=False))


if __name__ == '__main__':
    main()
