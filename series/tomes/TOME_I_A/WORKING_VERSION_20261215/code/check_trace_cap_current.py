"""Replay the preserved finite control program without modifying its initial."""
from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import datetime, timezone
import hashlib
import json
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "records/C7_trace_cap_914_independent_checks.py"
with TemporaryDirectory(prefix="c7_trace_cap_", dir="/home/agent") as temp:
    replay = Path(temp) / SOURCE.name
    shutil.copyfile(SOURCE, replay)
    completed = subprocess.run(
        [sys.executable, str(replay)], check=True, capture_output=True, text=True
    )
    report = json.loads(replay.with_suffix(".json").read_text())
report["worker"] = "/root"
report["phase"] = "Source-aware root replay after independent and native proof reading"
report["replayed_source_sha256"] = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
report["wrapper_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
report["root_completed_utc"] = datetime.now(timezone.utc).isoformat()
output = ROOT / "records/C7_trace_cap_914_root_checks_output.json"
output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
print(json.dumps(report, indent=2, ensure_ascii=False))
