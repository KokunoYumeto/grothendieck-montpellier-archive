#!/usr/bin/env python3
"""Run checkpoint 11 at its scheduled cut after the root's actual pause receipt.

Prepared copy: install unchanged in TOME_VI_B/code only after root authorization.
This program waits; preparing or reviewing it does not launch a timer.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.
"""
from datetime import datetime, timezone
from pathlib import Path
import json, subprocess, sys, time

B = Path(__file__).resolve().parents[1]
assert B.name == 'TOME_VI_B' and Path(__file__).resolve().parent == B/'code', 'Install the reviewed script in TOME_VI_B/code before running it.'
P = B/'records/C3_CHECKPOINT11_PREPARATION'
due = datetime(2026, 12, 12, 13, 33, 51, tzinfo=timezone.utc)
soft_pause_due = datetime(2026, 12, 12, 13, 32, 45, tzinfo=timezone.utc)
pause_due = datetime(2026, 12, 12, 13, 33, 30, tzinfo=timezone.utc)
pause = P/'WRITERS_PAUSED.json'
assert not (P/'CUT_EXECUTION.json').exists(), 'Preserve the prior cut receipt.'

def now():
    return datetime.now(timezone.utc)

print('Timer waiting for CP11 cut 13:33:51 UTC and actual writer acknowledgments; soft pause 13:32:45, hard pause 13:33:30 UTC.', flush=True)
soft_notice_sent = False
hard_notice_sent = False
while now() < due or not pause.exists():
    if now() >= soft_pause_due and not soft_notice_sent:
        print('CP11 soft-pause boundary reached; root must collect actual acknowledgments from every active writer.', flush=True)
        soft_notice_sent = True
    if now() >= pause_due and not hard_notice_sent:
        print('CP11 hard-pause boundary reached; the cut still requires the complete actual no-process/no-pending-write receipt.', flush=True)
        hard_notice_sent = True
    time.sleep(0.25)
started = now().isoformat()
receipt = json.loads(pause.read_text())
assert receipt['all_active_writers_paused'] is True
assert datetime.fromisoformat(receipt['scheduled_cut_utc']) == due
assert datetime.fromisoformat(receipt['requested_pause_utc']) == pause_due
assert datetime.fromisoformat(receipt['soft_pause_utc']) == soft_pause_due
pause_at = datetime.fromisoformat(receipt['at_utc'])
assert pause_at.tzinfo is not None and pause_at <= now()
expected_writers = set(receipt['expected_active_writers'])
acknowledgments = receipt['acknowledgments']
assert 'root' in expected_writers
assert len(acknowledgments) == len(expected_writers)
assert {item['worker'] for item in acknowledgments} == expected_writers
for item in acknowledgments:
    at = datetime.fromisoformat(item['actual_pause_utc'])
    assert at.tzinfo is not None and at <= pause_at
    assert item['evidence'].strip()
    assert item['owned_processes_running'] == []
    assert item['pending_file_writes'] is False
runs = []
for name in ['c3_snapshot11.py']:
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
out = dict(checkpoint=11, scheduled_at_utc=due.isoformat(),
           soft_pause_utc=soft_pause_due.isoformat(),
           requested_pause_utc=pause_due.isoformat(),
           writers_paused_at_utc=receipt['at_utc'],
           started_at_utc=started, finished_at_utc=now().isoformat(),
           checkpoint_is_formal_review=False,
           timing_deviation_seconds=(datetime.fromisoformat(started)-due).total_seconds(),
           acknowledged_active_writers=sorted(expected_writers),
           next_review_due_utc='2026-12-12T14:18:51+00:00', runs=runs)
(P/'CUT_EXECUTION.json').write_text(json.dumps(out, indent=2)+'\n')
print('Snapshot11 complete; writers may resume after root notification. Review07 remains due 14:18:51 UTC.', flush=True)
