"""Isolated root replay of an already read coefficient program; no freshness credit."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys

A = Path(__file__).resolve().parents[1]
F = A / 'records/C5_workers/a_cubic_divisibility_fresh/freeze_cubic_01'
R = A / 'records/C5_root/cubic_first_nonwriter_review_01'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
manifest_path = F / 'FREEZE_MANIFEST.json'
assert sha(manifest_path) == '47d51965d84efae7552c1ef7e17dc0867bf91092b883cbcfb75afbde946ffe0f'
manifest = json.loads(manifest_path.read_text())
before = {item['relative_path']: sha(F/item['relative_path']) for item in manifest['files']}
assert all(before[item['relative_path']] == item['sha256'] for item in manifest['files'])
assert not R.exists()
R.mkdir(parents=True)
code = F / 'CUBIC_PARITY_CONTROL.py'
shutil.copy2(code, R/code.name)
started = datetime.now(timezone.utc).isoformat()
result = subprocess.run([sys.executable, '-B', str(R/code.name)], cwd=R,
                        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
finished = datetime.now(timezone.utc).isoformat()
(R/'replay.stdout.json').write_bytes(result.stdout)
(R/'replay.stderr').write_bytes(result.stderr)
after = {item['relative_path']: sha(F/item['relative_path']) for item in manifest['files']}
assert before == after
assert sha(manifest_path) == '47d51965d84efae7552c1ef7e17dc0867bf91092b883cbcfb75afbde946ffe0f'
actual = json.loads(result.stdout)
expected = json.loads((F/'control_attempt01/stdout.json').read_text())
assert result.returncode == 0 and not result.stderr
assert actual == expected
assert actual['status'] == 'PARITY_CERTIFICATE_FOUND'
assert actual['mod_two_sum'] == [1,0,0,0,0,0]
receipt = {
    'started_at_utc': started, 'finished_at_utc': finished,
    'identity': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root',
    'review_type': 'Source-aware nonwriter replay, after full proof and program reading.',
    'frozen_manifest_sha256': sha(manifest_path), 'frozen_files_checked_unchanged': before,
    'command': [sys.executable, '-B', str(R/code.name)], 'returncode': result.returncode,
    'code_sha256': sha(code), 'stdout_sha256': sha(R/'replay.stdout.json'),
    'stderr_sha256': sha(R/'replay.stderr'), 'exact_full_output_match': True,
    'nonzero_integer_rows': actual['nonzero_integer_rows'],
    'mod_two_rank': actual['mod_two_rank'],
    'certificate_integer_sum': actual['integer_sum'],
    'negative_controls_in_this_frozen_program': 0,
    'postfreeze_negative_control_addendum_not_credited_by_this_replay': True,
    'new_independent_procedure_credit': 0,
    'universal_actual_group_reduction_is_a_separately_read_proof': True,
    'canonical_mutations': False
}
(R/'REPLAY_RECEIPT.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps({'receipt':str(R/'REPLAY_RECEIPT.json'),
                  'sha256':sha(R/'REPLAY_RECEIPT.json'),
                  'exact_output_match':True,'frozen_payloads_unchanged':len(before)},indent=2))
