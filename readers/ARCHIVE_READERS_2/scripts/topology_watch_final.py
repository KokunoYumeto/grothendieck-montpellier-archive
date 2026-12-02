#!/usr/bin/env python3
"""Wait for qualifying current PDFs, then render selected pages for visual review.

This never marks pages as inspected. The reviewer must view each selected image.
"""
from pathlib import Path
import subprocess, sys, time
from topology_visual_gate import ready
from topology_visual_record import load
ROOT=Path(__file__).resolve().parents[1]
targets=['AR148_EN_full','AR148_FR_complet','AR148_EN_reading','AR148_FR_lecture','AR142_EN_full','AR142_EN_reading']
limit=time.monotonic()+3600
while targets and time.monotonic()<limit:
    _,gate=ready()
    for edition in list(targets):
        if edition in load()['editions']:
            targets.remove(edition);continue
        if not gate[edition]['ready']:continue
        subprocess.run([sys.executable,str(ROOT/'scripts/render_review_set.py'),edition],check=True)
        print('READY FOR ACTUAL VISUAL INSPECTION',edition,flush=True)
        targets.remove(edition)
    if targets:time.sleep(10)
if targets:raise SystemExit('Still awaiting: '+', '.join(targets))
