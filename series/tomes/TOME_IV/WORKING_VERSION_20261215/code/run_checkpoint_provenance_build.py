"""Observe the necessary build after a checked printed-provenance correction."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, subprocess, sys

B = Path('/workspace/scratch/349383e0536a')
T = B / 'SERIES_BOOK_IV_C7/TOME_IV'
number = int(sys.argv[1])
stem = f'cp{number:02d}'
mp = B / f'{stem}_run_metadata.json'
meta = json.loads(mp.read_text())
correction = B / 'source_checks_hua_provenance/documentary_correction.json'
assert correction.is_file()
assert meta['integration_complete']
with (T / 'INVENTORY.tsv').open() as f:
    rows = list(csv.DictReader(f, delimiter='\t'))
assert len(rows) == meta['expected_inventory']
last = max(int(r['row_id'].rsplit('-', 1)[1]) for r in rows
           if r['row_id'].startswith('IV-P-'))
assert last == meta['expected_last_formal']
started = datetime.now(timezone.utc)
meta['provenance_build_started_utc'] = started.isoformat()
mp.write_text(json.dumps(meta, indent=2) + '\n')
command = ['python', str(T / 'code/build.py'), str(B / 'runtime_inputs_c7/TOME_IV')]
result = subprocess.run(command, cwd=B, text=True, stdout=subprocess.PIPE,
                        stderr=subprocess.STDOUT)
ended = datetime.now(timezone.utc)
output = B / f'{stem}_provenance_build_stdout.txt'
output.write_text(result.stdout)
check = T / 'records/build/BUILD_CHECK.json'
observation = {
    'checkpoint': f'CP{number:02d}', 'command': command,
    'started_at_utc': started.isoformat(), 'ended_at_utc': ended.isoformat(),
    'elapsed_seconds': (ended-started).total_seconds(),
    'return_code': result.returncode, 'included_through': meta['integrated_through'],
    'last_formal': last, 'stdout_path': str(output),
    'stdout_sha256': hashlib.sha256(output.read_bytes()).hexdigest(),
    'build_check_sha256': hashlib.sha256(check.read_bytes()).hexdigest(),
    'build_check': json.loads(check.read_text()),
    'correction_path': str(correction),
    'correction_sha256': hashlib.sha256(correction.read_bytes()).hexdigest(),
}
(B / f'{stem}_provenance_build_observation.json').write_text(
    json.dumps(observation, indent=2) + '\n')
meta = json.loads(mp.read_text())
meta['provenance_build_completed_utc'] = ended.isoformat()
meta.setdefault('additional_review_evidence', {}).update({
    f'{stem}_provenance_build_observation.json': 'provenance_build_observation.json',
    f'{stem}_provenance_build_stdout.txt': 'provenance_build_stdout.txt',
    f'{stem}_before_provenance_render_hashes.json': 'before_provenance_render_hashes.json',
})
mp.write_text(json.dumps(meta, indent=2) + '\n')
print(json.dumps({k:v for k,v in observation.items() if k != 'build_check'}, indent=2))
print(result.stdout)
sys.exit(result.returncode)
