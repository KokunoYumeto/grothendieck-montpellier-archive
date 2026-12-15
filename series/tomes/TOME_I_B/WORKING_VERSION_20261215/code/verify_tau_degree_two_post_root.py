#!/usr/bin/env python3
"""Root replay of the sealed comparison, without changing a reader's files."""
import contextlib
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path('/workspace/scratch/318630248380')
B = BASE / 'SERIES_BOOK_I/TOME_I_B'
P = B / 'records/independent/TAU_DEGREE_TWO_SECOND_REVIEW'

def binding(path):
    data = path.read_bytes()
    return {'path': str(path), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}

verified = []
def verify(record):
    p = Path(record['path'])
    if not p.is_absolute():
        p = BASE / p
    now = binding(p)
    assert now['sha256'] == record['sha256'], str(p)
    if 'bytes' in record:
        assert now['bytes'] == record['bytes'], str(p)
    verified.append(now)

manifest = json.loads((P/'POST_COMPARISON_MANIFEST.json').read_text())
seal = json.loads((P/'POST_COMPARISON.seal.json').read_text())
for record in manifest['files'] + manifest['comparison_input_records']:
    verify(record)
for key in ['prior_FINAL_seal', 'prior_manifest']:
    verify(manifest[key])
for key in ['report', 'manifest']:
    verify(seal[key])
prior = json.loads((P/'MANIFEST.json').read_text())
for record in prior['files']:
    verify(record)
assert binding(P/'FINAL.md')['sha256'] == seal['prior_FINAL_sha256']
assert datetime.fromisoformat(manifest['first_target_opened_at_utc']) > datetime.fromisoformat(json.loads((P/'FINAL.seal.json').read_text())['sealed_at_utc'])

source = (P/'post_comparison_checks.py').read_text()
marker = "out=Path('/workspace/scratch/318630248380/SERIES_BOOK_I/TOME_I_B/records/independent/TAU_DEGREE_TWO_SECOND_REVIEW/POST_COMPARISON_CHECKS.json')"
assert source.count(marker) == 1
namespace = {'__name__': '__root_replay__'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(source.split(marker)[0], str(P/'post_comparison_checks.py'), 'exec'), namespace)
replay = namespace['result']
saved = json.loads((P/'POST_COMPARISON_CHECKS.json').read_text())
new_time = replay.pop('executed_at_utc')
old_time = saved.pop('executed_at_utc')
assert replay == saved
assert replay['all_assertions_passed']

report = {
    'verified_at_utc': datetime.now(timezone.utc).isoformat(),
    'credit': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
    'reader': '/root',
    'phase': 'Root verification of POST_COMPARISON',
    'all_assertions_passed': True,
    'file_bindings_verified': verified,
    'number_of_file_bindings': len(verified),
    'replay_equal_except_execution_time': True,
    'original_execution_time': old_time,
    'root_replay_time': new_time,
    'replay': replay,
    'primary_sources_opened_and_read_by_root': [
        {'tag': tag, 'url': 'https://stacks.math.columbia.edu/tag/'+tag}
        for tag in ['00MG', '01V9', '09CC', '09MQ', '01VT']
    ],
    'limits': [
        'This is a root replay of the second reader own comparison code, not another independent reconstruction.',
        'Full mathematical reading of FINAL and POST_COMPARISON is recorded separately.',
        'The first degree-two proof is a recovered transcription; no missing FINAL or diff is certified.',
        'No central mathematical or provenance status is changed by this script.'
    ]
}
target = B/'records/TAU_DEGREE_TWO_ROOT_POST_REVIEW_VERIFICATION_02.json'
assert not target.exists(), 'Immutable report already exists'
target.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
target.chmod(0o444)
print(json.dumps({'report': binding(target), 'bindings_verified': len(verified), 'pass': True}, indent=2))
