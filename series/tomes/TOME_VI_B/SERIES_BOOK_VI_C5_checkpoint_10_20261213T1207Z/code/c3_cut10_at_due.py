#!/usr/bin/env python3
"""Run checkpoint 10 at its scheduled cut after the root's actual pause receipt.

Prepared copy: install unchanged in TOME_VI_B/code only after root authorization.
This program waits; preparing or reviewing it does not launch a timer.
"""
from datetime import datetime, timezone
from pathlib import Path
import json, subprocess, sys, time

B = Path(__file__).resolve().parents[1]
assert B.name == 'TOME_VI_B' and Path(__file__).resolve().parent == B/'code', 'Install the reviewed script in TOME_VI_B/code before running it.'
P = B/'records/C3_CHECKPOINT10_PREPARATION'
due = datetime(2026, 12, 12, 12, 48, 51, tzinfo=timezone.utc)
pause_due = datetime(2026, 12, 12, 12, 48, 30, tzinfo=timezone.utc)
pause = P/'WRITERS_PAUSED.json'
assert not (P/'CUT_EXECUTION.json').exists(), 'Preserve the prior cut receipt.'

def now():
    return datetime.now(timezone.utc)

print('Timer waiting for CP10 cut 12:48:51 UTC and the actual writer-pause receipt; requested pause 12:48:30 UTC.', flush=True)
while now() < due or not pause.exists():
    time.sleep(0.25)
started = now().isoformat()
receipt = json.loads(pause.read_text())
assert receipt['all_active_writers_paused'] is True
assert datetime.fromisoformat(receipt['scheduled_cut_utc']) == due
assert datetime.fromisoformat(receipt['requested_pause_utc']) == pause_due
pause_at = datetime.fromisoformat(receipt['at_utc'])
assert pause_at.tzinfo is not None and pause_at <= now()
runs = []
for name in ['c3_snapshot10.py']:
    log = P/(name+'.stdout.log')
    assert not log.exists(), 'Preserve any earlier attempted-cut log.'
    at = now().isoformat()
    with log.open('x') as stream:
        run = subprocess.run([sys.executable, str(B/'code'/name)], cwd=B,
                             stdout=stream, stderr=subprocess.STDOUT)
    runs.append(dict(script=name, started_at_utc=at, finished_at_utc=now().isoformat(),
                     exit_code=run.returncode, log=str(log.relative_to(B))))
    print(json.dumps(runs[-1]), flush=True)
    if run.returncode:
        raise SystemExit(run.returncode)
out = dict(checkpoint=10, scheduled_at_utc=due.isoformat(),
           requested_pause_utc=pause_due.isoformat(),
           writers_paused_at_utc=receipt['at_utc'],
           started_at_utc=started, finished_at_utc=now().isoformat(),
           checkpoint_is_formal_review=False,
           next_review_due_utc='2026-12-12T13:18:51+00:00', runs=runs)
(P/'CUT_EXECUTION.json').write_text(json.dumps(out, indent=2)+'\n')
print('Snapshot10 complete; writers may resume after root notification. Review06 remains due 13:18:51 UTC.', flush=True)
