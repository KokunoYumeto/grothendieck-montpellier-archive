"""Create the unique scheduled archive after all project writers reached a stable boundary."""
from pathlib import Path
from datetime import datetime, timezone
import json, subprocess, sys

root = Path(__file__).resolve().parents[1]
base = Path('/dev/shm/tome_ii_b_checkpoints')
base.mkdir(parents=True, exist_ok=True)
assert datetime.now(timezone.utc) >= datetime.fromisoformat('2026-12-05T23:12:03.286299+00:00')
assert (root / 'records/CHECKPOINT_16_CONSTRUCTION_STATE.json').exists()
archive = base / 'TOME_II_B_checkpoint_16.zip'
result = base / 'TOME_II_B_checkpoint_16_package_result.json'
assert not archive.exists() and not result.exists()
with result.open('x') as out:
    completed = subprocess.run([sys.executable, str(root / 'code/package.py'),
                                str(root.parent / 'source'), str(archive),
                                '--source-overlay', str(root.parent / 'source_updates/TOME_II_B_in_001/extracted')],
                               stdout=out, check=False)
if completed.returncode:
    raise SystemExit(completed.returncode)
print(result.read_text())
