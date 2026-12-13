#!/usr/bin/env python3
"""Run the scheduled review and snapshot after the root's actual pause receipt."""
from datetime import datetime, timezone
from pathlib import Path
import json, subprocess, sys, time
B = Path(__file__).resolve().parents[1]
P = B / 'records/C3_CHECKPOINT08_PREPARATION'
due = datetime(2026, 12, 12, 11, 18, 51, tzinfo=timezone.utc)
pause = P / 'WRITERS_PAUSED.json'
def now(): return datetime.now(timezone.utc)
print('Timer waiting for scheduled cut and actual writer-pause receipt.', flush=True)
while now() < due or not pause.exists():
    time.sleep(0.25)
started = now().isoformat()
receipt = json.loads(pause.read_text())
assert receipt['all_active_writers_paused'] is True
assert datetime.fromisoformat(receipt['at_utc']) <= now()
runs = []
for name in ['c3_review04.py', 'c3_snapshot08.py']:
    log = P / (name + '.stdout.log')
    at = now().isoformat()
    with log.open('w') as stream:
        run = subprocess.run([sys.executable, str(B/'code'/name)], cwd=B,
                             stdout=stream, stderr=subprocess.STDOUT)
    runs.append(dict(script=name, started_at_utc=at, finished_at_utc=now().isoformat(),
                     exit_code=run.returncode, log=str(log.relative_to(B))))
    print(json.dumps(runs[-1]), flush=True)
    if run.returncode:
        raise SystemExit(run.returncode)
out = dict(scheduled_at_utc=due.isoformat(), started_at_utc=started,
           finished_at_utc=now().isoformat(), runs=runs)
(P/'CUT_EXECUTION.json').write_text(json.dumps(out, indent=2)+'\n')
print('Review04 and snapshot08 complete; writers may resume after root notification.', flush=True)
