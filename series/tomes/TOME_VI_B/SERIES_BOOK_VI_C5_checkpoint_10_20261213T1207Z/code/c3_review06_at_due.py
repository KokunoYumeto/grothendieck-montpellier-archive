#!/usr/bin/env python3
"""Execute Review06 at the fixed active-work schedule; no early review.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.
"""
from datetime import datetime, timezone
from pathlib import Path
import json, subprocess, sys, time
B = Path(__file__).resolve().parents[1]
P = B / 'records/C3_REVIEW06_PREPARATION'
due = datetime(2026, 12, 12, 13, 18, 51, tzinfo=timezone.utc)
def now(): return datetime.now(timezone.utc)
if any((P/name).exists() for name in ('EXECUTION.stdout.log', 'EXECUTION.json')):
    raise SystemExit('Existing Review06 execution evidence: preserve it before a separately recorded retry.')
print('Waiting for scheduled Review06; the review validates a stable input snapshot.', flush=True)
while now() < due:
    time.sleep(0.25)
started = now().isoformat()
with (P/'EXECUTION.stdout.log').open('w') as stream:
    run = subprocess.run([sys.executable, str(B/'code/c3_review06.py')], cwd=B,
                         stdout=stream, stderr=subprocess.STDOUT)
receipt = dict(scheduled_at_utc=due.isoformat(), started_at_utc=started,
               finished_at_utc=now().isoformat(), exit_code=run.returncode,
               attribution='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B',
               next_review_due_utc='2026-12-12T14:18:51+00:00',
               checkpoint_run=False,
               validation='Review script captures all inputs and rejects a changing snapshot before output.')
(P/'EXECUTION.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps(receipt), flush=True)
raise SystemExit(run.returncode)
