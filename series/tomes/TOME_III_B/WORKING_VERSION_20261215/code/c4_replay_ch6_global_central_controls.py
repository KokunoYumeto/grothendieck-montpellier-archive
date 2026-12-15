"""Replay the two frozen Chapter 6 controls in isolated root folders.

The original worker scripts and outputs are never overwritten. These finite
controls do not establish the external interfaces or the universal theorems.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil
import subprocess
import sys

B = Path(__file__).resolve().parents[1]
WORKER = B / 'records/C4_workers/chapter6_fresh_reproof'
OUT = B / 'records/C4_root/chapter6_controls/global_central_replay'
IDENTITY = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C4 / TOME_III_B / root'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    assert not OUT.exists(), 'Inspect any existing replay; do not overwrite it.'
    tasks = [
        ('global_pair', 'GLOBAL_PAIR_FREEZE.json', 'global_pair_exact_controls.py', 'GLOBAL_PAIR_EXACT_CONTROLS.json'),
        ('central_onegen', 'CENTRAL_ONEGEN_FREEZE.json', 'central_onegen_exact_controls.py', 'CENTRAL_ONEGEN_EXACT_CONTROLS.json'),
    ]
    checked = []
    for name, freeze_name, script_name, result_name in tasks:
        freeze = json.loads((WORKER / freeze_name).read_text())
        byname = {Path(row['path']).name: row for row in freeze['artifacts']}
        for filename in (script_name, result_name):
            assert sha(WORKER / filename) == byname[filename]['sha256']
        checked.append((name, freeze_name, script_name, result_name))
    OUT.mkdir(parents=True)
    records = []
    for name, freeze_name, script_name, result_name in checked:
        folder = OUT / name
        folder.mkdir()
        script = folder / script_name
        shutil.copyfile(WORKER / script_name, script)
        execution = subprocess.run([sys.executable, str(script)], text=True, capture_output=True)
        (folder / 'stdout.txt').write_text(execution.stdout)
        (folder / 'stderr.txt').write_text(execution.stderr)
        assert execution.returncode == 0, execution.stderr
        historical = json.loads((WORKER / result_name).read_text())
        replayed = json.loads((folder / result_name).read_text())
        assert {k:v for k,v in historical.items() if k != 'created_utc'} == {k:v for k,v in replayed.items() if k != 'created_utc'}
        records.append(dict(procedure=name, freeze_sha256=sha(WORKER / freeze_name),
                            original_script_sha256=sha(WORKER / script_name),
                            replay_script_sha256=sha(script),
                            historical_output_sha256=sha(WORKER / result_name),
                            replay_output_sha256=sha(folder / result_name),
                            exact_nontimestamp_output_equality=True, returncode=execution.returncode,
                            original_worker_files_unchanged=True))
    receipt = dict(at_utc=datetime.now(timezone.utc).isoformat(), identity=IDENTITY,
                   script_sha256=sha(Path(__file__)), records=records,
                   code_read_by_root_before_execution=True, mathematical_proof_claim=False,
                   scope='Exact replay of finite controls; two existing substantive worker procedures, no additional independent re-proof count.')
    (OUT / 'ROOT_REPLAY_RECEIPT.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(receipt, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
