#!/usr/bin/env python3
"""Verify immutable review artifacts and replay one independent arithmetic suite."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import subprocess

B = Path(__file__).resolve().parents[1]
R = B / 'records'
I = R / 'independent'

def digest(p):
    data = p.read_bytes()
    return {'path': str(p.relative_to(B)), 'bytes': len(data),
            'sha256': hashlib.sha256(data).hexdigest()}

def main():
    destination = R / 'GCT_ROOT_POST_REVIEW_VERIFICATION_06.json'
    assert not destination.exists()
    records = []
    for folder, names in [
        ('GCT_WEIGHTED_THIRD_REVIEW', ['FINAL_SEAL.json']),
        ('GCT_CENTERED_THIRD_REVIEW', ['FINAL_SEAL.json', 'POST_FINAL_SEAL.json']),
        ('GCT_REFINEMENTS_FOURTH_REVIEW', ['FINAL_FREEZE.json', 'POST_FINAL_FREEZE.json'])
    ]:
        for name in names:
            p = I / folder / name
            seal = json.loads(p.read_text())
            entries = seal['files']
            if isinstance(entries, dict):
                entries = [dict(path=k, **v) for k, v in entries.items()]
            verified = []
            for entry in entries:
                f = p.parent / entry['path']
                d = digest(f)
                assert d['sha256'] == entry['sha256'], f
                assert d['bytes'] == entry['bytes'], f
                verified.append(d)
            records.append({'seal': digest(p), 'verified_files': verified})
    script = I / 'GCT_REFINEMENTS_FOURTH_REVIEW' / 'POST_FINAL_checks_own.py'
    start = datetime.now(timezone.utc).isoformat()
    result = subprocess.run(['python3', str(script)], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    replay = json.loads(result.stdout)
    assert replay['all_checks_passed'] is True
    replay_path = R / 'GCT_ROOT_REPLAY_06.json'
    with replay_path.open('x') as h:
        h.write(result.stdout)
    record = {
        'verified_at_utc': datetime.now(timezone.utc).isoformat(),
        'replay_started_utc': start,
        'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B',
        'sealed_reviews': records,
        'replayed_program': digest(script), 'replay_output': digest(replay_path),
        'stderr': result.stderr,
        'mathematical_admission': False, 'strict_movement': False,
        'scope': 'Integrity of five immutable seals and one exact source-aware replay; root mathematical comparison remains a separate record.'
    }
    with destination.open('x') as h:
        json.dump(record, h, ensure_ascii=False, indent=2)
        h.write('\n')
    print(json.dumps({'verified_at_utc': record['verified_at_utc'],
                      'seals': len(records),
                      'files': sum(len(x['verified_files']) for x in records),
                      'replay_passed': True, 'mathematical_admission': False}))

if __name__ == '__main__':
    main()
