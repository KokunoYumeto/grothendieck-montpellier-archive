#!/usr/bin/env python3
"""Restore the original QA PNG files, or verify them with --verify-only."""
from pathlib import Path
import runpy
import sys

bundle = Path(__file__).resolve().parents[1] / "qa_bundle"
entry = bundle / "restore_qa.py"
if not entry.is_file():
    raise SystemExit("The qa_bundle directory must be beside the package's scripts directory.")
sys.path.insert(0, str(bundle))
sys.argv[0] = str(entry)
runpy.run_path(str(entry), run_name="__main__")
