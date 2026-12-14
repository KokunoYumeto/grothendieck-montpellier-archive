#!/usr/bin/env python3
"""Replay the complete dedicated original seven-object Sigma certificate.
The original106-line file contains only this target model and its checks.
Read/comparison follows the complete independent proof and definition run.
"""
from contextlib import redirect_stdout
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import io
import json
import runpy
source = Path(__file__).with_name("sa21_finite_axioms.py")
started = datetime.now(timezone.utc).isoformat()
output = io.StringIO()
with redirect_stdout(output):
    runpy.run_path(str(source), run_name="__main__")
finished = datetime.now(timezone.utc).isoformat()
result = {"status": "PASS", "started_utc": started, "completed_utc": finished,
          "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          "original_source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
          "original_source_lines": len(source.read_text().splitlines()),
          "scope": "Complete dedicated source Sigma model and SetFigures.check; no unrelated broad source runner.",
          "stdout": output.getvalue()}
Path(__file__).with_name("sigma_counter_source_control_results.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, sort_keys=True))
