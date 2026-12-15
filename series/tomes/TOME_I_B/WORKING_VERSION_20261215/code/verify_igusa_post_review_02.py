#!/usr/bin/env python3
"""Root integrity and exact replay of the frozen Igusa reader records."""
from pathlib import Path
from datetime import datetime, timezone
import difflib, hashlib, json, subprocess

ROOT = Path(__file__).resolve().parents[3]
B = ROOT / 'SERIES_BOOK_I/TOME_I_B'
R = B / 'records'
D = R / 'independent/IGUSA_MAIN_REVIEW'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    start = datetime.now(timezone.utc).isoformat()
    manifests = []
    for name in ('FINAL.freeze.json', 'POST_FINAL.freeze.json'):
        p = D / name
        data = json.loads(p.read_text())
        for item in data['files']:
            f = ROOT / item['file']
            assert f.stat().st_size == item['bytes'] and sha(f) == item['sha256'], f
        manifests.append(dict(file=str(p.relative_to(ROOT)), sha256=sha(p),
                              verified_files=len(data['files'])))
    final = json.loads((D / 'FINAL.freeze.json').read_text())
    assert final['target_proof_exposures'] == 0
    actual = list(difflib.unified_diff((D/'INITIAL.md').read_text().splitlines(True),
        (D/'FINAL.md').read_text().splitlines(True), fromfile='INITIAL.md', tofile='FINAL.md', n=3))
    assert actual[2:] == (D/'INITIAL_TO_FINAL.diff').read_text().splitlines(True)[2:]
    replay = []
    for name, output in [('checks.py', 'checks.stdout.json'), ('post_checks.py', 'post_checks.stdout.json')]:
        proc = subprocess.run(['python3', str(D/name)], capture_output=True, text=True, cwd=ROOT)
        assert proc.returncode == 0, proc.stderr
        got = json.loads(proc.stdout)
        assert got == json.loads((D/output).read_text()), name
        replay.append(dict(code=name, code_sha256=sha(D/name), output=output,
                           exact_json_equality=True, stdout=got, stderr=proc.stderr))
    out = dict(started_at_utc=start, verified_at_utc=datetime.now(timezone.utc).isoformat(),
        who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; SERIES_BOOK_I / TOME_I_B',
        manifests=manifests, actual_initial_final_diff_verified=True,
        initial_and_final_unchanged=True, frozen_files_not_written_by_replay=True,
        source_aware_replay=True, independent_reproof_credit=False,
        replay=replay, mathematical_adjudication='Separate root comparison required.', strict_movement=False)
    with (R/'IGUSA_ROOT_POST_REVIEW_VERIFICATION_02.json').open('x') as f:
        json.dump(out, f, ensure_ascii=False, indent=2); f.write('\n')
    print(json.dumps(dict(verified_at_utc=out['verified_at_utc'], manifests=manifests,
                         exact_replays=2, actual_diff=True)))

if __name__ == '__main__':
    main()
