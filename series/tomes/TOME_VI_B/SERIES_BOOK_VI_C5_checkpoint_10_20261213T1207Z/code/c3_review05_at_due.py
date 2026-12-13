#!/usr/bin/env python3
"""Execute Review05 at the fixed active-work schedule; no early review."""
from datetime import datetime, timezone
from pathlib import Path
import json, subprocess, sys, time
B = Path(__file__).resolve().parents[1]
P = B / 'records/C3_REVIEW_05_PREPARATION'
due = datetime(2026, 12, 12, 12, 18, 51, tzinfo=timezone.utc)
def now(): return datetime.now(timezone.utc)
print('Waiting for scheduled Review05; the review validates a stable input snapshot.', flush=True)
while now() < due:
    time.sleep(0.25)
started = now().isoformat()
with (P/'EXECUTION.stdout.log').open('w') as stream:
    run = subprocess.run([sys.executable, str(B/'code/c3_review05.py')], cwd=B,
                         stdout=stream, stderr=subprocess.STDOUT)
receipt = dict(scheduled_at_utc=due.isoformat(), started_at_utc=started,
               finished_at_utc=now().isoformat(), exit_code=run.returncode,
               validation='Review script captures all inputs and rejects a changing snapshot before output.')
(P/'EXECUTION.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps(receipt), flush=True)
raise SystemExit(run.returncode)
