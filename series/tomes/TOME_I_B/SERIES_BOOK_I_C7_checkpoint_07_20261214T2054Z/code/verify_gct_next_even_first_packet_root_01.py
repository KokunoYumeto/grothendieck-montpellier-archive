#!/usr/bin/env python3
"""Bind the fully read FINAL20 and POST20 proofs and their actual root replays."""
from pathlib import Path
from datetime import datetime, timezone
import ast
import difflib
import hashlib
import json
import re

B = Path(__file__).resolve().parents[1]
R = B / 'records'
P = R / 'independent/GCT_NEXT_EVEN_BORDER_RESEARCH_20'
Q = P / 'POST_COMPARISON_01'
O = R / 'GCT_NEXT_EVEN_FIRST_PACKET_ROOT_VERIFICATION_01.json'
assert not O.exists()
started = datetime.now(timezone.utc).isoformat()
bindings = {}

# The already reviewed binder and independently applying diff parser have no
# module-level effects. Select their definitions, not the old verification.
template = B / 'code/verify_gct_border_first_packet_root_01.py'
names = {'bind', 'load', 'walk', 'lines', 'check_diff'}
tree = ast.parse(template.read_text())
definitions = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names]
assert {n.name for n in definitions} == names
exec(compile(ast.Module(body=definitions, type_ignores=[]), str(template), 'exec'))
bind(template)
for folder, names_to_load in [
    (P, ['INITIAL.seal.json', 'INITIAL_FREEZE_RECEIPT.json',
         'FINAL_MANIFEST.json', 'FINAL.seal.json', 'FINAL_FREEZE_RECEIPT.json',
         'FINAL_VERIFICATION.json', 'SOURCES_IMPORTS.json', 'EXPOSURE_FINAL.json',
         'FINAL_AUDIT_ATTEMPT_01_RECEIPT.json', 'FINAL_TEXT_AUDIT_ATTEMPT_01_RECEIPT.json']),
    (Q, ['POST_MANIFEST.json', 'POST.seal.json', 'POST_FREEZE_RECEIPT.json',
         'POST_VERIFICATION.json', 'POST_EXPOSURE.json', 'OPENING_EXPOSURE.json',
         'SCOPE_CORRECTION_RECEIPT.json', 'ROOT_SCOPE_MESSAGE_RECEIPT.json']),
]:
    for name in names_to_load:
        value = load(folder / name)
        walk(value)
        assert (folder / name).stat().st_mode & 0o222 == 0

initial_diff = check_diff(P / 'INITIAL.md', P / 'FINAL.md', P / 'INITIAL_TO_FINAL.diff')
assert (initial_diff['hunks'], initial_diff['added'], initial_diff['removed']) == (4, 235, 6)
scope_diff = check_diff(P / 'FINAL.md', Q / 'FINAL_SCOPE_CORRECTED.md',
                        Q / 'FINAL_TO_SCOPE_CORRECTED.diff')
assert (scope_diff['hunks'], scope_diff['added'], scope_diff['removed']) == (2, 5, 1)

def sections(path):
    text = bind(path).decode()
    parts = re.split(r'(?m)^## (\d+)\. ', text)
    return {int(parts[i]): parts[i+1] for i in range(1, len(parts), 2)}

initial, final = sections(P / 'INITIAL.md'), sections(P / 'FINAL.md')
for index in [2, 3, 4, 5, 6, 8, 9]:
    assert initial[index] == final[index]
old = 'Les entrées humaines héritées, à relire seulement après INITIAL, sont'
new = 'Les entrées humaines héritées, relues après INITIAL avec les directions précisées au §12, sont'
assert initial[7].count(old) == 1
assert initial[7].replace(old, new) == final[7]

final_replay = load(R / 'GCT_NEXT_EVEN_FIRST_FINAL_ROOT_REPLAY_01.json',
    '259ca6005dd902255e1c75168cabe35d18b93f83b5835293edd2175d95954f35')
assert final_replay['status'] == 'PASS'
assert len(final_replay['outputs']) == 2
assert all(x['all_nonclock_fields_identical'] for x in final_replay['outputs'])
walk(final_replay)
post_replay = load(R / 'GCT_NEXT_EVEN_FIRST_POST_ROOT_REPLAY_01.json',
    '5d03194a5db3fd75630de436d994f15bb2b47a00d4e1d6a071214dd2907efe35')
assert post_replay['status'] == 'PASS' and post_replay['all_nonclock_fields_identical']
walk(post_replay)
for name in [
    'GCT_NEXT_EVEN_ROOT_PRECOMPARISON_01.seal.json',
    'GCT_NEXT_EVEN_ROOT_CONTROLS_01.json',
    'GCT_NEXT_EVEN_CENTRAL_ROOT_CONTROLS_01.json',
    'GCT_NEXT_EVEN_CENTRAL_ROOT_COMPARISON_01.json',
    'GCT_NEXT_EVEN_FIRST_ROOT_CROSSCHECK_01.json',
    'GCT_NEXT_EVEN_OPERATOR_SCOPE_CORRECTION_01.seal.json',
    'GCT_NEXT_EVEN_FIRST_FINAL_ROOT_FREEZE_CHECK_01.json',
    'GCT_NEXT_EVEN_FIRST_POST_ROOT_FREEZE_CHECK_01.json',
    'GCT_ODD_BORDER_FIRST_PACKET_ROOT_VERIFICATION_01.json',
]:
    walk(load(R / name))
for name in ['verify_gct_next_even_root_controls_01.py',
             'verify_gct_next_even_central_root_01.py',
             'compare_gct_next_even_first_root_controls_01.py',
             'replay_gct_next_even_first_final_root_01.py',
             'replay_gct_next_even_first_post_root_01.py']:
    bind(B / 'code' / name)

post = load(Q / 'COMPARISON_OUTPUT.json')
assert post['all_assertions_passed']
assert post['all_nine_HW_operator_entries'] == 18268
assert post['central_matrix_entries'] == 1100
assert len(post['all_nine_HW_comparisons']) == 9
assert sum(x['kernel_dimension'] for x in post['all_three_central_comparisons']) == 65
assert len(post['all_1344_signed_cycle_contributions']) == 1344
assert post['ambient_multiplicity'] == 19230457487013713665271
correction = load(Q / 'SCOPE_CORRECTION_RECEIPT.json')
assert correction['reverse_reconstruction_of_frozen_FINAL_exact']
assert not correction['detection_theorem_or_threshold_changed']

for name in ['INITIAL.md', 'FINAL.md']:
    text = bind(P / name).decode()
    assert text.count(r'\(') == text.count(r'\)')
    assert text.count(r'\[') == text.count(r'\]')
    assert '$' not in text
    assert not any(ord(c) < 32 and c not in '\n\t' for c in text)
for name in ['POST_COMPARISON.md', 'FINAL_SCOPE_CORRECTED.md']:
    text = bind(Q / name).decode()
    assert text.count(r'\(') == text.count(r'\)')
    assert text.count(r'\[') == text.count(r'\]')
    assert '$' not in text
    assert not any(ord(c) < 32 and c not in '\n\t' for c in text)

bind(__file__)
for item in list(bindings.values()):
    bind(item['path'], item['sha256'], item['bytes'])
record = {
    'started_at_utc': started, 'verified_at_utc': datetime.now(timezone.utc).isoformat(),
    'credit': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B',
    'effort': 'not exposed',
    'status': 'PASS first FINAL20 and POST20; second reconstruction21 still required',
    'distinct_verified_artifacts': len(bindings),
    'bindings': sorted(bindings.values(), key=lambda x: x['path']),
    'actual_INITIAL_FINAL_diff': initial_diff,
    'actual_FINAL_scope_correction_diff': scope_diff,
    'INITIAL_sections_2_6_and_8_9_byte_unchanged': True,
    'section7_only_temporal_phrase_changed': True,
    'author_FINAL_two_auditors_replayed': True,
    'author_POST_full_comparison_replayed': True,
    'counts': {'complete_profiles': 57, 'profile_entries': 755910,
        'complete_HW_spaces': 9, 'HW_matrix_entries': 18268,
        'central_matrix_entries': 1100, 'central_rational_models': 65,
        'cycle_contributions': 1344, 'root_predicates': 36, 'author_predicates': 43},
    'full_reading_scope': 'Entire INITIAL; all changed FINAL sections and actual four-hunk diff; five initial mathematics programs, both FINAL auditors and FINAL builder; complete POST text, exposure, comparison code, correction code, seal code and actual two-hunk derived diff. All new mathematical content has been read. Primary import readings retain their exact earlier root scopes; no whole-paper reading is inferred from a hash.',
    'proof_conclusion': 'For s>=3 and K=2s+4 the central quotient modulo the at-most-three-active-factor part embeds in Sym^(2s+2)W tensor Sym^2W. The cubic part and quotient have no HW with third transverse part positive. Hence the whole restriction is injective for lambda4>0, all exterior degrees, and every n>=s.',
    'scope_correction': 'Only translation derivatives and transverse GL(W) operators preserve the finite level. L_i raises the cap. The binary quartic counterfamily has exact maximum level K and top coefficient2, so its presence requires n>=K; the injection theorem does not. Original FINAL unchanged, correction credited to root after its freeze.',
    'exposure_qualification': 'Root preproof followed the author-announced route. Root first six HW computations preceded reading INITIAL20; central models were written after reading INITIAL20 but before its code; full cross-comparison followed code exposure. No independent discovery of the central structure is claimed.',
    'limits': ['Second21 proof and POST not yet available', 'No surjectivity of central projection claimed',
               's=2 counterexample retained', 'No permanent multiplicity computed',
               'Finite checks do not prove the uniform theorem'],
    'central_admission': False, 'strict_movement_added': 0,
}
O.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
O.chmod(0o444)
print(json.dumps({'status': record['status'], 'bindings': len(bindings),
                  'sha256': hashlib.sha256(O.read_bytes()).hexdigest()}, indent=2))
