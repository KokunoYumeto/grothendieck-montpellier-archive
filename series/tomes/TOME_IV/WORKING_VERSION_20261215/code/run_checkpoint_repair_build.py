"""Observe one necessary checkpoint layout repair build, without changing its scope."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, subprocess, sys

B = Path('/workspace/scratch/349383e0536a')
T = B / 'SERIES_BOOK_IV_C7/TOME_IV'
number = int(sys.argv[1])
stem = f'cp{number:02d}'
mp = B / f'{stem}_run_metadata.json'
meta = json.loads(mp.read_text())
repair = json.loads((B / f'{stem}_layout_repair.json').read_text())
assert repair['checkpoint'] == f'CP{number:02d}'
assert meta['integration_complete']
with (T / 'INVENTORY.tsv').open() as f:
    rows = list(csv.DictReader(f, delimiter='\t'))
assert len(rows) == meta['expected_inventory']
last = max(int(r['row_id'].rsplit('-', 1)[1]) for r in rows
           if r['row_id'].startswith('IV-P-'))
assert last == meta['expected_last_formal']
started = datetime.now(timezone.utc)
meta['repair_build_started_utc'] = started.isoformat()
mp.write_text(json.dumps(meta, indent=2) + '\n')
command = ['python', str(T / 'code/build.py'), str(B / 'runtime_inputs_c7/TOME_IV')]
result = subprocess.run(command, cwd=B, text=True, stdout=subprocess.PIPE,
                        stderr=subprocess.STDOUT)
ended = datetime.now(timezone.utc)
output = B / f'{stem}_repair_build_stdout.txt'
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
    'build_check': json.loads(check.read_text())
}
(B / f'{stem}_repair_build_observation.json').write_text(
    json.dumps(observation, indent=2) + '\n')
meta = json.loads(mp.read_text())
meta['repair_build_completed_utc'] = ended.isoformat()
meta.setdefault('additional_review_evidence', {}).update({
    f'{stem}_repair_build_observation.json': 'repair_build_observation.json',
    f'{stem}_repair_build_stdout.txt': 'repair_build_stdout.txt',
    f'{stem}_layout_repair.json': 'layout_repair.json',
    f'{stem}_layout_repair.tex': 'layout_repair.tex'
})
mp.write_text(json.dumps(meta, indent=2) + '\n')
print(json.dumps({k:v for k,v in observation.items() if k != 'build_check'}, indent=2))
print(result.stdout)
sys.exit(result.returncode)
